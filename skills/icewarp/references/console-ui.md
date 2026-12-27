# Operating the Windows Remote Console by its accessibility tree (seen on 14.3.0.16)

Use this when a task has to be done in the console itself. If the setting has a property, `tool.sh` over SSH is quicker and leaves a clear record: look in `property-catalog.txt` first.

## The live tree: `scripts/console-tree.ps1`
Prints what the open console shows right now, in about half a second, instead of reading a screenshot. Read-only: it sends no clicks and no keys. Runs on the Windows PC where the console is open.
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\console-tree.ps1                # everything on screen
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\console-tree.ps1 -Find Apply    # one control
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\console-tree.ps1 -Width 1456    # x,y in the frame of a 1456 px wide screenshot
```
Example (shortened):
```
tabs @621,415
  tab "Extension Filters" @445,169
  tab "External Filters" SELECTED @508,169
  page "External Filters" @621,423
    list @622,417
      row "/usr/local/libexec/filter.py" = Parameters: %s @541,219
    button "Edit..." DISABLED @433,653
button "Apply" DISABLED @872,707
menubar
  menu "File" @168,106
```
- `@x,y` is the centre of the control. Default is real screen pixels; give `-Width` = the width of the frame your click tool uses, or the clicks land in the wrong place.
- `[x]` / `[ ]` = checkbox state. `SELECTED` = the open tab or chosen row. `DISABLED` = greyed.
- Input fields show only `(filled)` or `(empty)`: they can hold database connection strings. `-Values` prints them; password fields are never read. Lists can show real domains and addresses: do not copy them into reports.
- Lists give only the rows on screen; scroll in the console for more. `-Rows` raises the limit of 40.
- An open dialog is listed first, as its own `window`; the main window is then `DISABLED` until you close the dialog.

## What the tree cannot show
| Missing | Do this |
|---|---|
| Content of the menu tree on the left (`MENU-TREE`; the program draws it itself) | Take the node from "Navigation tree" in `console-map.md`. Type the name or one of its search words in the Search box above the tree, then click the node. The box is the `edit` just above `MENU-TREE`. Read the node's place from a screenshot |
| Plain text labels next to fields | Find the tab in `console-map.md`: it lists the labels in order |
| Icons without a name | Toolbar, left to right: Back, Forward, New, then connect, SQL manager, DNS tool (the last three judged by their pictures). The arrows beside a list move a row up or down |
| `Advanced` / `Basic` bars under the tree | They switch the menu. Use `Advanced` |

## Working loop
1. Look up the option in `console-map.md` (dialog, tab, label).
2. Run `console-tree.ps1`. Check the title for the right server, and note the old state.
3. Go to the node, click the tab, run the tool again: the wanted tab must be `SELECTED`.
4. Click with the computer-use tool at `@x,y`, one change at a time. The console must be in front. Do not send clicks by script.
5. Run the tool again and compare. Only then press Apply, with the owner's permission: it changes the live server at once.
6. Check the result on the server, not only in the console.

The coordinates are valid only until the window moves or another page opens: run the tool again after every step that changes the page.

## Traps
- Clear the Search box with Backspace (repeat it): select and Delete left the old word in place. While a word is there, the menu shows only the matching nodes.
- Search finds only the console's own words: `relay` gives Mail > General, `dnssec` gives nothing. No hit does not mean the option is missing: use `console-map.md`.
- The mouse wheel may not scroll the menu tree when another control has focus. Use the Search box.
- `Apply` can light up just from opening pages, without a change. Do not press it, and answer No to "Save changes in the configuration?".
- Different question, opposite answer: "The main config file has changed (API / WebAdmin) ... reload?" means someone changed the server after the console opened. `No` writes the console's old settings over the newer ones. Answer `Yes` (reload, loses only unsaved console edits) or `Cancel`. After a reload `Apply` lights up by itself.
- API Console (File menu) over a remote connection: the whole console stops responding for 4 to 5 minutes while it loads, and it closed or hung during that twice. Use WebAdmin > menu > API Console instead: search box, Enter, one row in about 3 seconds, `Edit`, `Save`; saved at once. In both, the unfiltered list can show passwords, so filter before any screenshot. In the Windows one, type the filter and press Enter; closing it with OK saves the changed value, answer No to the extra save question.
- Hide name and version in the SMTP/POP3/IMAP greeting: Mail > Security > Advanced > `Server Title...`, type a title such as `Mail Server`, File > Save, then `Restart Module` for SMTP and POP3 (that one includes IMAP). No Apply needed. Checked on 14.3.0.16: ports 25, 465, 587, 110, 995, 143, 993. `c_mail_smtp_delivery_hideserverversion` covers only the Received header. The web headers `Server` and `X-Version` still show the version. `c_webservice_customhttpincludetext` does not hide it: it only appends its text (`Server: IceWarp/14.3.0.16 Web Server`), tested live and set back. No other property for it was found; a reverse proxy that removes both headers is the likely way (not tested).
- Restart one service: System > Services, right-click the row, `Restart Module "..."`. `Restart All Modules` is right below it. The row shows the old running time for some seconds.
- In an Add dialog, Enter before the name field has focus creates an empty rule.
- `Send EICAR`, `Start`, `Stop` (Anti-Virus) act at once, without Apply.
- Some files take effect only through Apply in the console, for example the external antivirus filter (`scan.dat`), see `antivirus-attachments.md`.
- Do not read or click in the API Console and database dialogs without need: they show connection strings with passwords.

## Checked and not checked
Checked on the live console: Search box, opening pages, clicking tabs and buttons at the tree's coordinates, checkbox states (all 15 on Mail > Security > Intrusion Prevention), an Add dialog closed with Cancel. Pages read: Anti-Virus > External Filters, Greylisting, Mail > Security. Checked only on a test window: radio states, password fields staying unread. Not checked: changing a value and pressing Apply, account and domain dialogs, all other pages. If a line looks wrong, compare with a screenshot and trust the screenshot.
