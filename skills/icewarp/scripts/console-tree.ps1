<# Print the live accessibility tree of the IceWarp Remote Console: what is on screen, its state and where to click.
Read-only: it sends no clicks and no keys. Run it with Windows PowerShell:
  powershell -NoProfile -ExecutionPolicy Bypass -File console-tree.ps1 [-Find text] [-Rows 40] [-Values] [-Width 1456]
-Width   width of the screenshot frame your click tool uses; x,y are scaled to it (default: real screen pixels)
-Values  also print the text of input fields (they can hold connection strings; password fields are never read)
#>
param([string]$Find, [int]$Rows = 40, [switch]$Values, [int]$Width = 0, [int]$ProcessId = 0)
Add-Type -ReferencedAssemblies Accessibility -TypeDefinition @'
using System; using System.Text; using System.Collections.Generic; using System.Runtime.InteropServices; using Accessibility;
public static class ConsoleTree {
  delegate bool Each(IntPtr h, IntPtr l);
  [DllImport("user32")] static extern bool EnumWindows(Each e, IntPtr l);
  [DllImport("user32")] static extern IntPtr GetWindow(IntPtr h, uint cmd);
  [DllImport("user32")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32")] static extern bool IsIconic(IntPtr h);
  [DllImport("user32")] static extern bool SetProcessDPIAware();
  [DllImport("user32")] static extern int GetSystemMetrics(int i);
  [DllImport("user32")] static extern uint GetWindowThreadProcessId(IntPtr h, out int pid);
  [DllImport("user32", CharSet = CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
  [DllImport("oleacc")] static extern int AccessibleObjectFromWindow(IntPtr h, uint id, ref Guid g, [MarshalAs(UnmanagedType.Interface)] out IAccessible a);
  [DllImport("oleacc")] static extern int AccessibleChildren(IAccessible a, int start, int n, [Out, MarshalAs(UnmanagedType.LPArray, SizeParamIndex = 2)] object[] kids, out int got);
  static Guid IID = new Guid("618736E0-3C3D-11CF-810C-00AA00389B71");
  static readonly Dictionary<int, string> Roles = new Dictionary<int, string> { {2,"menubar"},{3,"scrollbar"},{9,"window"},{11,"menu"},{12,"menuitem"},{20,"group"},{22,"toolbar"},
    {25,"column"},{33,"list"},{34,"row"},{35,"tree"},{36,"treeitem"},{37,"tab"},{41,"text"},{42,"edit"},{43,"button"},{44,"checkbox"},{45,"radio"},{46,"combo"},{57,"menubutton"},{60,"tabs"},{62,"splitbutton"} };
  static List<string> Out; static int Rows; static bool Values; static double Scale;

  public static List<string> Run(int pid, int rows, bool values, int width) {
    SetProcessDPIAware(); Out = new List<string>(); Rows = rows; Values = values;
    Scale = width > 0 ? (double)width / GetSystemMetrics(0) : 1;
    EnumWindows((h, l) => {
      int p; GetWindowThreadProcessId(h, out p);
      if (p == pid && IsWindowVisible(h)) {
        if (IsIconic(h)) Out.Add("window MINIMIZED: restore it first (" + Cls(h) + ")");
        else {
          Walk(h, 0); IAccessible m;                    // the menu bar belongs to the window frame, not to a child window
          try { if (AccessibleObjectFromWindow(h, 0xFFFFFFFD, ref IID, out m) == 0 && m.accChildCount > 0) { Out.Add("  menubar"); Menu(m); } } catch { }
        }
      }
      return true;
    }, IntPtr.Zero);
    return Out;
  }
  static string Cls(IntPtr h) { var s = new StringBuilder(128); GetClassName(h, s, 128); return s.ToString(); }

  static void Walk(IntPtr h, int depth) {
    string cls = Cls(h); IAccessible a = null; int role = 0;
    try { if (AccessibleObjectFromWindow(h, 0xFFFFFFFC, ref IID, out a) == 0) role = Convert.ToInt32(a.get_accRole(0)); } catch { }
    if (cls == "TVirtualStringTree") { Line(a, 0, "MENU-TREE (content not readable, see console-ui.md)", cls, depth); return; }
    bool plain = role == 0 || role == 10;               // panels only add noise, except forms and named tab pages
    if (depth == 0 || cls == "TTabSheet" || !plain) { Line(a, 0, depth == 0 ? "window" : cls == "TTabSheet" ? "page" : null, cls, depth); depth++; }
    if (a != null && role != 46 && cls != "SysHeader32") Items(a, depth);
    for (IntPtr c = GetWindow(h, 5); c != IntPtr.Zero; c = GetWindow(c, 2)) if (IsWindowVisible(c)) Walk(c, depth);
  }
  static void Items(IAccessible a, int depth) {         // parts without a window of their own: tabs, rows, tool buttons, menu items
    int n = 0, got = 0, shown = 0, own = 0; try { n = a.accChildCount; } catch { }
    if (n <= 0) return;
    int ask = Math.Min(n, 2000); var kids = new object[ask];
    try { AccessibleChildren(a, 0, ask, kids, out got); } catch { return; }
    for (int i = 0; i < got; i++) {
      if (!(kids[i] is int)) continue; own++;
      int st = State(a, (int)kids[i]); if ((st & 0x18000) != 0) continue;   // invisible or scrolled away
      if (++shown > Rows) { Out.Add(new string(' ', depth * 2) + "... more rows on screen, use -Rows"); return; }
      Line(a, (int)kids[i], null, null, depth);
    }
    if ((own > shown || n > ask) && Role(a, 0) == 33) Out.Add(new string(' ', depth * 2) + "(" + shown + " of " + (n > ask ? n : own) + " rows on screen)");
  }
  static void Menu(IAccessible m) {
    int got; var kids = new object[m.accChildCount]; AccessibleChildren(m, 0, kids.Length, kids, out got);
    for (int i = 0; i < got; i++) { var sub = kids[i] as IAccessible; if (sub != null) Line(sub, 0, "menu", null, 2); else if (kids[i] is int) Line(m, (int)kids[i], "menu", null, 2); }
  }
  static int Role(IAccessible a, object id) { try { return Convert.ToInt32(a.get_accRole(id)); } catch { return 0; } }
  static int State(IAccessible a, object id) { try { return Convert.ToInt32(a.get_accState(id)); } catch { return 0; } }

  static void Line(IAccessible a, object id, string label, string cls, int depth) {
    string name = null, val = null, xy = ""; int role = 0, st = 0, x, y, w, t;
    if (a != null) {
      role = Role(a, id); st = State(a, id);
      try { name = a.get_accName(id); } catch { }
      try { a.accLocation(out x, out y, out w, out t, id); xy = " @" + (int)((x + w / 2) * Scale) + "," + (int)((y + t / 2) * Scale); } catch { }
      if ((role == 42 || role == 46 || role == 34) && (st & 0x20000000) == 0) try { val = role == 34 ? a.get_accDescription(id) : a.get_accValue(id); } catch { }
    }
    string r; if (label == null && !Roles.TryGetValue(role, out r)) r = "role" + role; else r = label ?? Roles[role];
    var s = new StringBuilder(new string(' ', depth * 2) + r);
    if (role == 44 || role == 45) s.Append((st & 0x20) != 0 ? " [mixed]" : (st & 0x10) != 0 ? " [x]" : " [ ]");
    if (!string.IsNullOrEmpty(name)) s.Append(" \"" + name.Replace("\r", " ").Replace("\n", " ") + "\"");
    if (role == 42) s.Append((st & 0x20000000) != 0 ? " (password field)" : string.IsNullOrEmpty(val) ? " (empty)" : Values ? " = " + Cut(val) : " (filled)");
    else if (!string.IsNullOrEmpty(val)) s.Append(" = " + Cut(val));
    if ((st & 1) != 0) s.Append(" DISABLED"); if ((st & 2) != 0) s.Append(" SELECTED"); if ((st & 0x40) != 0) s.Append(" READONLY");
    s.Append(xy); if (cls != null && depth == 0) s.Append(" (" + cls + ")");
    Out.Add(s.ToString());
  }
  static string Cut(string s) { s = s.Replace("\r", " ").Replace("\n", " "); return s.Length > 160 ? s.Substring(0, 160) + "..." : s; }
}
'@
if (-not $ProcessId) {
  $p = @(Get-Process config -ErrorAction SilentlyContinue | Where-Object { $_.MainModule.FileVersionInfo.CompanyName -like '*IceWarp*' -or $_.Path -like '*icewarp*' })
  if (-not $p) { Write-Error 'The IceWarp console (config.exe) is not running.'; exit 1 }
  if ($p.Count -gt 1) { Write-Error "Several consoles run, add -ProcessId: $($p.Id -join ', ')"; exit 1 }
  $ProcessId = $p[0].Id
}
$lines = [ConsoleTree]::Run($ProcessId, $Rows, [bool]$Values, $Width)
if ($Find) { $lines = $lines | Where-Object { $_ -like "*$Find*" -or $_ -like "*MINIMIZED*" } }
if (-not $lines) { 'nothing found'; exit 2 }
$lines
