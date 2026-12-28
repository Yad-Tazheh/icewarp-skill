# E - Office editors

Contents: What it is | Read this first: whose words these are | Formats | Saving | Collaboration | Admin / security points | Online or desktop: what works where | Complaints and their usual cause | Advanced Settings (File > Advanced Settings), per user | Document editor: features and limits | Spreadsheet editor: features and limits | Presentation editor: features and limits | Keyboard shortcuts of the Office editors (document, spreadsheet, presentation)

## What it is
- "Desktop Office" = Document, Spreadsheet, Presentation editors; part of Desktop Suite (with IceWarp Desktop Client). Download: https://www.icewarp.com/downloads/apps/ . The same pages describe an "online version" and a "desktop version". [src: https://docs.icewarp.com/Content/Desktop_Office/What is Desktop Office.htm]
- ONLYOFFICE underneath (macro API api.onlyoffice.com, plugins github.com/ONLYOFFICE/sdkjs-plugins, "ONLYOFFICE Docs"). [src: https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Program Interface/Plugins tab.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Tools and settings/AutoCorrect Features.htm]
- Some features are marked "paid version only": document Compare (online, "Document Server v. 5.5" on), sheet view presets (6.1 on). Not documented: which IceWarp licence includes them; ask IceWarp sales. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Document Co-editing/Compare documents.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Spreadsheet co-editing/Manage sheet view presets.htm]
- Server side: property `c_webdocuments_enabled` (0 on the studied server, which had no document server); `c_webdocuments_connection` holds the address of the external document server; find them with `scripts/find.py webdocuments`, meaning in `property-catalog.txt`, setup in `groupware.md`. Not documented: no Office page covers the server side (service, ports, config files, file size limits, concurrent-user limits, enabling/disabling editors).

## Read this first: whose words these are
The pages describe the ONLYOFFICE portal ("portal", "Documents module", "Mail module", "Talk"). In IceWarp the files live in WebClient Files. Whether portal-only features (Mail Merge, Document from Storage, mentions by mail) work in a given IceWarp WebClient is NOT stated: open the editor there and look before promising it to a user. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Mail merge.htm]

## Formats

| Editor | View + edit + download | View + edit, no download | View only | View + download, no edit | Download only |
|---|---|---|---|---|---|
| Document | DOCX DOTX ODT OTT RTF TXT HTML (HTML download online only) | DOC | FB2 EPUB XPS DjVu | PDF, PDF/A | - |
| Spreadsheet | XLSX XLTX ODS OTS CSV | XLS | - | PDF/A | PDF |
| Presentation | PPTX POTX ODP OTP | PPT | - | - | PDF, PDF/A |

- CSV keeps plain values only (no formatting/formulas); default UTF-8, comma. [src: https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Tools and settings/Save print download your spreadsheet.htm]

[src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Helpful hints/Supported Formats of Electronic.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Helpful Hints/Supported Formats of Electronic.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Helpful hints/Supported Formats of Spreadsheets.htm]

## Saving
- Online autosave on by default: every 2 s; in Fast co-editing checks for updates 25 times a second and saves changes; in Strict co-editing saves every 10 minutes. Users can disable it (Advanced Settings). [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Save download print your document.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Tools and settings/Save print download your spreadsheet.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Tools and settings/Save print download your presentation.htm]
- Online printing generates a PDF. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Save download print your document.htm]

## Collaboration
- Simultaneous editing, session-only chat, persistent comments (also offline). Desktop app joins via `Connect to cloud` with the account login. Modes: `Fast` (default, live) and `Strict` (others' changes appear after Save). Fast: no Redo (documents, presentations), no Undo/Redo (spreadsheets). [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Document Co-editing/Document co editing.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Spreadsheet co-editing/Spreadsheet co editing.htm]
- Permissions from the editor: documents edit / read / comment / fill forms / review / deny; spreadsheets edit / read / comment / deny. `@`/`+` mention in a comment e-mails the user and offers sharing (default Read only). [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Document Co-editing/Document co editing.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Spreadsheet co-editing/Spreadsheet co editing.htm]
- Documents: Track Changes (cannot be disabled for review-only users, who cannot accept/reject); Compare (from file, portal storage or a direct URL). [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Document Co-editing/Document Review.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Document Co-editing/Compare documents.htm]
- Version history with Restore: online only, not for Read Only users. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Tools and settings.htm]

## Admin / security points
- Macros are JavaScript (VBA must be rewritten). Per-user Advanced Settings: `Disable all` / `Show notification` / `Enable all` (runs automatically). No default and no admin lock stated. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Advanced Settings of the Document.htm]
- Users can view, manage and add their own plugins (Plugins > Settings) and write macros. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Program interface/Plugins tab.htm]
- Plugins that connect outside: YouTube, WordPress (publishes the document), Mendeley and Zotero (user account / API key), EasyBib (source search). "Wordpress and EasyBib ... can be used if you connect the corresponding services in your portal settings". [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Program interface/Plugins tab.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Plugins/Insert references.htm]
- Where processing happens is not stated for Translator, Thesaurus, OCR, Speech, Photo Editor, Highlight code. Translator does not work in Internet Explorer; `Send` (mail) is desktop only.
- File password (set/change/remove): desktop version only. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Program interface/File tab.htm]
- Mail merge (online only): needs a mail account in the Mail module; max 100 recipients per run. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Mail merge.htm]
- Missing fonts: the pages say install them on the operating system; not documented: server-side fonts for the online editor. Presentation audio/video insert: desktop only, not macOS; playback needs codecs (e.g. K-Lite). [src: https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Program Interface/Insert tab.htm]
- Spreadsheet: conditional formatting rules cannot be created or edited (existing ones are shown). [src: https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Conditional Formatting.htm]

## Online or desktop: what works where
| Feature | Online | Desktop |
|---|---|---|
| Autosave | yes | no, it has Autorecover |
| Save copy as, Rename, Manage access rights, Version history, Chat, Fast/Strict | yes | no (Connect to cloud first) |
| Save as (other name, place, format) | see conflict | yes |
| File password | no | yes |
| Mail Merge, Compare, Document from URL / Storage | yes, Compare "paid" | no |
| Print | makes a PDF first; Chrome and Opera can print directly | directly |
| Copy/paste by buttons and menu | only inside the same file; for other files or programs use Ctrl+C, Ctrl+X, Ctrl+V | both ways everywhere |
| Custom spelling dictionary (shared by the three editors) | no | yes |
| Fonts installed on the PC | no | yes |
| Presenter view | yes | only with a second monitor connected |
| Send plugin (mail by the default mail program) | no | yes |

Desktop only: the document page puts `Save as...` and `Autorecover` under "online"; the spreadsheet and presentation pages say desktop. Trust the latter; the Advanced Settings page of the document editor also calls Autorecover a desktop option. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Save download print your document.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Advanced Settings of the Document.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Program interface/File tab.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Basic operations/Copy paste text passages undo.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Tools and settings/Save print download your presentation.htm]

## Complaints and their usual cause
| User says | Look at |
|---|---|
| Undo or Redo is grey | Fast co-editing: no Redo in documents and presentations, no Undo/Redo in spreadsheets. Switch to Strict |
| I do not see my colleague's changes or comments | Strict mode: both press Save |
| Chat history is gone | chat lives for one session only; comments stay until deleted |
| A comment is not shown | resolved comments are hidden by default: Advanced Settings > Turn on display of the resolved comments |
| Paste by the menu does nothing from another file | online: use the keyboard, see table above |
| Tracked changes disappeared after Compare | Compare accepts the original's tracked changes first (it warns). Compare a copy |
| Reviewer cannot accept or reject | by design with review-only rights; they can only delete their own changes |
| CSV lost formulas, sheets look plain | CSV keeps text only; pick encoding and delimiter in Choose CSV Options |
| Merged cells lost data | only the upper-left cell's value is kept |
| Filter seems to skip rows when I format, fill or delete | filtered-out rows are not touched; manually hidden rows ARE |
| Filter shows old rows | Filter button > Reapply |
| Pivot table shows old numbers | select it > Refresh; it does not follow the source by itself |
| Pivot table is wrong or refused | source needs a header row and no empty rows or columns |
| Formula in a document table is old | not automatic: select, F9 or Update field |
| Table of contents shows old pages | References > Refresh (page numbers only, or entire table) |
| Print shows only part of the sheet | a saved Print Area: tick Ignore Print Area, or Layout > Print Area > Clear Print Area |
| Old equation cannot be edited | made with a pre-2007 editor: double-click, Yes = convert to Office Math ML |
| Text looks broken in Chrome | hardware acceleration: try Advanced Settings > Default cache mode; otherwise leave it alone |
| Slide show ends in a black screen | normal end; Show Settings > Loop continuously until 'Esc' is pressed |
| Date or decimal sign is wrong | spreadsheet Advanced Settings > Regional Settings, Separator, Formula Language |
| Cells show R1C1 addresses | Advanced Settings > Reference Style |

[src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Document Co-editing/Compare documents.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Spreadsheet co-editing/Spreadsheet co editing.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Basic Operations/Undo redo your actions.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Sort and filter data.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Create and edit pivot tables.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Tools and settings/Advanced Settings of the Spreadsheet.htm]

## Advanced Settings (File > Advanced Settings), per user
| Setting | Meaning |
|---|---|
| Commenting Display | live comments on/off; resolved comments off by default |
| Spell Checking; Proofing > AutoCorrect Options | spelling; Math AutoCorrect (codes are case sensitive), Recognized Functions, AutoFormat As You Type (lists, quotes, dashes; in spreadsheets: table auto-expansion). Reset to default drops the user's own entries |
| Alternate Input | hieroglyphs |
| Alignment Guides | guide lines while moving objects |
| Compatibility | DOCX for older MS Word |
| Autosave (online); Autorecover (desktop) | see Saving |
| Co-editing Mode | Fast / Strict |
| Real-time Collaboration Changes | highlight None / All / Last (Last only in Strict) |
| Default Zoom Value | 50% to 200%, or fit |
| Font Hinting | As Windows / As OS X / Native |
| Default cache mode | how letters are cached; do not change without a reason |
| Unit of Measurement | Centimeter / Point / Inch |
| Cut, copy and paste | show the Paste Options button |
| Macros Settings | Disable all / Show notification / Enable all |
| Reference Style, Formula Language, Regional Settings, Separator, Page Settings | spreadsheets only |

[src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Advanced Settings of the Document.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Tools and settings/Advanced Settings of the Spreadsheet.htm]

## Document editor: features and limits
- Mail Merge: XLSX with a header row (each column = a field), an address column for mail. Home > Mail Merge > Insert Merge Field > Preview results > Merge to PDF, Docx or Email (HTML, Attach as DOCX, Attach as PDF). Over 100 recipients: run 1-100, 101-200 and so on with From ... To.
- Compare: Collaboration > Compare > Document from File / from URL (must be a direct download link) / from Storage. It compares whole words; the result is saved as a new version. Display Mode: Markup is editable, Final and Original are only previews and change nothing.
- Content controls (Insert tab, compatible with Word): Plain Text (one paragraph), Rich Text, Picture, Combo box (value can be edited), Drop-down list (cannot), Date, Checkbox. Control Settings > Locking: Content control cannot be deleted; Contents cannot be edited. This guides users; it is no replacement for file rights.
- Table of contents needs Heading 1-9 styles or chosen styles, levels 1-9. Ctrl+click jumps. Cross-reference, captions, Table of Figures, footendnotes (convertible both ways) are on the References tab.
- Bookmark > Get Link copies a link that opens the file at that place; the other person still needs access rights. Names: start with a letter, no spaces.
- Section break holds the formatting of the text BEFORE it: deleting it gives that text the formatting of the next section. Different headers per section: untick Link to Previous.
- Insert table: 10 by 8 cells by mouse, larger through the custom option. Images: BMP, GIF, JPEG, JPG, PNG. Font size up to 300 pt (spreadsheet cells 409). Equations: no linear input such as \sqrt(4).
- Font, Font size, Increment / Decrement font size, Font color, Highlight color, Subscript/Superscript, text styles: Home tab. Changing a style (Formatting as Style > Update) changes every paragraph that uses it; Restore to default undoes that.
- Formulas in a table: Table settings > Add formula. Functions: ABS, AND, AVERAGE, COUNT, DEFINED, FALSE, IF, INT, MAX, MIN, MOD, NOT, OR, PRODUCT, ROUND, SIGN, SUM, TRUE. Ranges ABOVE, LEFT, BELOW, RIGHT work with AVERAGE, COUNT, MAX, MIN, PRODUCT, SUM; also A1:B3 or a bookmark.

| Nonprinting mark | What it shows |
|---|---|
| Spaces; Nonbreaking spaces | Spacebar; Ctrl+Shift+Spacebar (keeps two words on one line) |
| Tabs | Tab key |
| Paragraph marks (i.e. hard returns) | Enter; carries the paragraph's formatting |
| Line breaks (i.e. soft returns) | Shift+Enter; new line, same paragraph |
| Page breaks; Section breaks; Column breaks | Breaks icon on Insert or Layout |
| End-of-cell and end-of row markers in tables | cell and row formatting |
| Small black square in the margin to the left of a paragraph | a rule such as Keep lines together or Page break before is on: a cause of "strange empty space" |
| Anchor symbols | where a floating object is attached |

[src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Mail merge.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Operations on objects/Insert content controls.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Operations on objects/Create a Table of Contents.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Operations on objects/Use formulas in tables.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Page Formatting/Show hide nonprinting characters.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Page Formatting/Insert section breaks.htm, https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Page Formatting/Add bookmarks.htm]

## Spreadsheet editor: features and limits
- Conditional formatting made in Excel is displayed (cell value, top/bottom, average, unique/duplicates, icon sets, data bars, color scale, formula) but rules cannot be made or changed here.
- Pivot table: Pivot Table tab > Insert Table; fields go to Filters, Columns, Rows, Values. Summarize by Sum (numbers), Count (text), Average, Max, Min, Product, Count Numbers, StdDev, StdDevp, Var, Varp. Report Layout: Compact, Outline, Tabular.
- Slicer (tables and pivot tables): Insert > Slicer; Alt+S multi-select, Alt+C clear.
- Formatted table: grows by itself when you type next to it; stop it under AutoFormat As You Type. Convert to range removes the filter and keeps the look.
- Sort: Data > Custom Sort for several levels, by value, cell color or font color, by rows through Options. Filter: Number/Text filter, Top 10 (1 to 500 items or percent), by color.
- Sheet view (View tab): own filter view that does not disturb co-editors; marked paid, from 6.1.
- Group rows/columns: Data > Group, up to 8 levels. Remove Duplicates and Text to columns: Data tab. "Remove in selected" leaves neighbour cells alone, so rows can get mixed up: choose Expand.
- Named ranges: no spaces, no punctuation except underscore, not starting with a digit; scope workbook or one sheet. A print area appears as Print_Area.
- Paste Special: only formula, only value, formats, column widths, Transpose, Skip blanks, and Add / Subtract / Multiply / Divide onto existing numbers.
- Hidden sheet: right-click any tab > Hidden. At least one sheet must stay visible.
- Print: Print Range (Current Sheet, All Sheets, Selection), Scaling (Fit Sheet on One Page and others), Print titles (Repeat rows at top). Headers and footers show only in print.
- Search: Within Sheet or Workbook, Look in Value or Formulas, Entire cell contents.
- Calculation is automatic; F9 workbook, Shift+F9 sheet.

### Data validation (Data > Data Validation)
Tabs: Settings, Input Message (shown at the cell), Error Alert (Stop, Alert, Message). Allow: Any value, Whole number, Decimal, List, Date, Time, Text length, Other (formula).

| Validation condition | Fields to fill |
|---|---|
| Between / not between | Minimum and Maximum; Start date / End date; Start time / End time |
| Equals / does not equal | Compare to; Date; Elapsed time; Length |
| Greater than / greater than or equal to | Minimum; Start date; Start time |
| Less than / less than or equal to | Maximum; End date; End time |

[src: https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Data validation.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Conditional Formatting.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Remove duplicates.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Group data.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Work with functions/Use named ranges.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Tools and settings/Save print download your spreadsheet.htm]

### Spreadsheet functions on the official list
Not on this list, so test an Excel file that uses them: XLOOKUP, FILTER, SORT, SORTBY, SEQUENCE, LET, LAMBDA. F1 in the editor explains each function.

| Group | Functions |
|---|---|
| Text and Data Functions | ASC, CHAR, CLEAN, CODE, CONCATENATE, CONCAT, DOLLAR, EXACT, FIND, FINDB, FIXED, LEFT, LEFTB, LEN, LENB, LOWER, MID, MIDB, NUMBERVALUE, PROPER, REPLACE, REPLACEB, REPT, RIGHT, RIGHTB, SEARCH, SEARCHB, SUBSTITUTE, T, TEXT, TEXTJOIN, TRIM, UNICHAR, UNICODE, UPPER, VALUE |
| Statistical Functions | AVEDEV, AVERAGE, AVERAGEA, AVERAGEIF, AVERAGEIFS, BETADIST, BETA.DIST, BETA.INV, BETAINV, BINOMDIST, BINOM.DIST, BINOM.DIST.RANGE, BINOM.INV, CHIDIST, CHIINV, CHISQ.DIST, CHISQ.DIST.RT, CHISQ.INV, CHISQ.INV.RT, CHITEST, CHISQ.TEST, CONFIDENCE, CONFIDENCE.NORM, CONFIDENCE.T, CORREL, COUNT, COUNTA, COUNTBLANK, COUNTIF, COUNTIFS, COVAR, COVARIANCE.P, COVARIANCE.S, CRITBINOM, DEVSQ, EXPON.DIST, EXPONDIST, F.DIST, FDIST, F.DIST.RT, F.INV, FINV, F.INV.RT, FISHER, FISHERINV, FORECAST, FORECAST.ETS, FORECAST.ETS.CONFINT, FORECAST.ETS.SEASONALITY, FORECAST.ETS.STAT, FORECAST.LINEAR, FREQUENCY, FTEST, F.TEST, GAMMA, GAMMA.DIST, GAMMADIST, GAMMA.INV, GAMMAINV, GAMMALN, GAMMALN.PRECISE, GAUSS, GEOMEAN, GROWTH, HARMEAN, HYPGEOMDIST, HYPGEOM.DIST, INTERCEPT, KURT, LARGE, LINEST, LOGEST, LOGINV, LOGNORM.DIST, LOGNORM.INV, LOGNORMDIST, MAX, MAXA, MAXIFS, MEDIAN, MIN, MINA, MINIFS, MODE, MODE.MULT, MODE.SNGL, NEGBINOMDIST, NEGBINOM.DIST, NORMDIST, NORM.DIST, NORMINV, NORM.INV, NORMSDIST, NORM.S.DIST, NORMSINV, NORM.S.INV, PEARSON, PERCENTILE, PERCENTILE.EXC, PERCENTILE.INC, PERCENTRANK, PERCENTRANK.EXC, PERCENTRANK.INC, PERMUT, PERMUTATIONA, PHI, POISSON, POISSON.DIST, PROB, QUARTILE, QUARTILE.EXC, QUARTILE.INC, RANK, RANK.AVG, RANK.EQ, RSQ, SKEW, SKEW.P, SLOPE, SMALL, STANDARDIZE, STDEV, STDEV.S, STDEVA, STDEVP, STDEV.P, STDEVPA, STEYX, TDIST, T.DIST, T.DIST.2T, T.DIST.RT, T.INV, T.INV.2T, TINV, TREND, TRIMMEAN, TTEST, T.TEST, VAR, VARA, VARP, VAR.P, VAR.S, VARPA, WEIBULL, WEIBULL.DIST, ZTEST, Z.TEST |
| Math and Trigonometry Functions | ABS, ACOS, ACOSH, ACOT, ACOTH, AGGREGATE, ARABIC, ASIN, ASINH, ATAN, ATAN2, ATANH, BASE, CEILING, CEILING.MATH, CEILING.PRECISE, COMBIN, COMBINA, COS, COSH, COT, COTH, CSC, CSCH, DECIMAL, DEGREES, ECMA.CEILING, EVEN, EXP, FACT, FACTDOUBLE, FLOOR, FLOOR.PRECISE, FLOOR.MATH, GCD, INT, ISO.CEILING, LCM, LN, LOG, LOG10, MDETERM, MINVERSE, MMULT, MOD, MROUND, MULTINOMIAL, MUNIT, ODD, PI, POWER, PRODUCT, QUOTIENT, RADIANS, RAND, RANDARRAY, RANDBETWEEN, ROMAN, ROUND, ROUNDDOWN, ROUNDUP, SEC, SECH, SERIESSUM, SIGN, SIN, SINH, SQRT, SQRTPI, SUBTOTAL, SUM, SUMIF, SUMIFS, SUMPRODUCT, SUMSQ, SUMX2MY2, SUMX2PY2, SUMXMY2, TAN, TANH, TRUNC |
| Date and Time Functions | DATE, DATEDIF, DATEVALUE, DAY, DAYS, DAYS360, EDATE, EOMONTH, HOUR, ISOWEEKNUM, MINUTE, MONTH, NETWORKDAYS, NETWORKDAYS.INTL, NOW, SECOND, TIME, TIMEVALUE, TODAY, WEEKDAY, WEEKNUM, WORKDAY, WORKDAY.INTL, YEAR, YEARFRAC |
| Engineering Functions | BESSELI, BESSELJ, BESSELK, BESSELY, BIN2DEC, BIN2HEX, BIN2OCT, BITAND, BITLSHIFT, BITOR, BITRSHIFT, BITXOR, COMPLEX, CONVERT, DEC2BIN, DEC2HEX, DEC2OCT, DELTA, ERF, ERF.PRECISE, ERFC, ERFC.PRECISE, GESTEP, HEX2BIN, HEX2DEC, HEX2OCT, IMABS, IMAGINARY, IMARGUMENT, IMCONJUGATE, IMCOS, IMCOSH, IMCOT, IMCSC, IMCSCH, IMDIV, IMEXP, IMLN, IMLOG10, IMLOG2, IMPOWER, IMPRODUCT, IMREAL, IMSEC, IMSECH, IMSIN, IMSINH, IMSQRT, IMSUB, IMSUM, IMTAN, OCT2BIN, OCT2DEC, OCT2HEX |
| Database Functions | DAVERAGE, DCOUNT, DCOUNTA, DGET, DMAX, DMIN, DPRODUCT, DSTDEV, DSTDEVP, DSUM, DVAR, DVARP |
| Financial Functions | ACCRINT, ACCRINTM, AMORDEGRC, AMORLINC, COUPDAYBS, COUPDAYS, COUPDAYSNC, COUPNCD, COUPNUM, COUPPCD, CUMIPMT, CUMPRINC, DB, DDB, DISC, DOLLARDE, DOLLARFR, DURATION, EFFECT, FV, FVSCHEDULE, INTRATE, IPMT, IRR, ISPMT, MDURATION, MIRR, NOMINAL, NPER, NPV, ODDFPRICE, ODDFYIELD, ODDLPRICE, ODDLYIELD, PDURATION, PMT, PPMT, PRICE, PRICEDISC, PRICEMAT, PV, RATE, RECEIVED, RRI, SLN, SYD, TBILLEQ, TBILLPRICE, TBILLYIELD, VDB, XIRR, XNPV, YIELD, YIELDDISC, YIELDMAT |
| Lookup and Reference Functions | ADDRESS, CHOOSE, COLUMN, COLUMNS, FORMULATEXT, HLOOKUP, HYPERLINK, INDEX, INDIRECT, LOOKUP, MATCH, OFFSET, ROW, ROWS, TRANSPOSE, UNIQUE, VLOOKUP |
| Information Functions | CELL, ERROR.TYPE, ISBLANK, ISERR, ISERROR, ISEVEN, ISFORMULA, ISLOGICAL, ISNA, ISNONTEXT, ISNUMBER, ISODD, ISREF, ISTEXT, N, NA, SHEET, SHEETS, TYPE |
| Logical Functions | AND, FALSE, IF, IFERROR, IFNA, IFS, NOT, OR, SWITCH, TRUE, XOR |

[src: https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Work with functions/Working with functions.htm]

### Move a VBA macro to JavaScript
VBA does not run. Plugins > Macros > new macro. Range/Cells = `sheet.GetRange("A1")`, `.Value` = `GetValue()` / `SetValue()`, For Each = `range.ForEach(function (cell) {...})`, ActiveSheet = `Api.GetActiveSheet()`, Offset = build the address from `cell.GetRow()` and a column letter. Own example:

```js
(function () {
  var sheet = Api.GetActiveSheet();
  sheet.GetRange("B2:B50").ForEach(function (cell) {
    if (cell.GetValue() === "open") sheet.GetRange("C" + cell.GetRow()).SetValue("check");
  });
})();
```

Try it on a copy: co-editors see the result at once in Fast mode. [src: https://docs.icewarp.com/Content/Desktop_Office/What is Desktop Office.htm]

## Presentation editor: features and limits
- Start slideshow (Home or status bar) starts at the selected slide; the arrow has Show from Beginning, Show from Current slide, Show presenter view (notes, timer, pointer; hidden slides are crossed out in the list and can still be clicked).
- Transitions: Start on click and Delay are separate; both ticked = automatic, and a click goes on earlier.
- Footer: Apply = this slide, Apply to all = every slide. The panel options Show slide Number and Show Date and Time affect the current slide only.
- Paste text: Use destination theme (default), Keep source formatting, Picture, Keep text only.
- Objects that come from the slide layout cannot be selected or moved on the slide.

[src: https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Working with slides/Preview your presentation.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Working with slides/Apply transitions.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Working with slides/Insert footers.htm]

## Keyboard shortcuts of the Office editors (document, spreadsheet, presentation)
D = document, S = spreadsheet, P = presentation. "-" = the page lists none for Mac. The pages give `Tab/Shift+Tab` for Zoom Out (P) and Close file (S); that is a slip in the pages, corrected here from the other editors. On the Mac, Scroll down / Scroll up in documents are given as Option+Fn+↑ / Option+Fn+↓, which looks swapped (Fn+↓ is Page Down).

### Office shortcuts: file, panels, save, print, zoom
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Open 'File' panel | D P S | Alt+F | Option+F |
| Open 'Find and Replace' dialog box | D S | Ctrl+F | Ctrl+F, Cmd+F |
| Open 'Find and Replace' dialog box with replacement field | D S | Ctrl+H | Ctrl+H |
| Repeat the last 'Find' action | D | Shift+F4 | Shift+F4, Cmd+G, Cmd+Shift+F4 |
| Open 'Comments' panel | D P S | Ctrl+Shift+H | Ctrl+Shift+H, Cmd+Shift+H |
| Open comment field | D P S | Alt+H | Option+H |
| Open 'Chat' panel | D P S | Alt+Q | Option+Q |
| Save document | D | Ctrl+S | Ctrl+S, Cmd+S |
| Print document | D | Ctrl+P | Ctrl+P, Cmd+P |
| Download As... | D P | Ctrl+Shift+S | Ctrl+Shift+S, Cmd+Shift+S |
| Full screen | D P S | F11 | - |
| Help menu | D P S | F1 | F1 |
| Open existing file (Desktop Editors) | D P S | Ctrl+O | - |
| Close file (Desktop Editors) | D P S | Ctrl+W, Ctrl+F4 | Ctrl+W, Cmd+W |
| Element contextual menu | D P S | Shift+F10 | Shift+F10 |
| Reset the ‘Zoom’ parameter | D P S | Ctrl+0 | Ctrl+0 or Cmd+0 |
| Open 'Search' dialog box | P | Ctrl+F | Ctrl+F, Cmd+F |
| Save presentation | P | Ctrl+S | Ctrl+S, Cmd+S |
| Print presentation | P | Ctrl+P | Ctrl+P, Cmd+P |
| Save spreadsheet | S | Ctrl+S | Ctrl+S, Cmd+S |
| Print spreadsheet | S | Ctrl+P | Ctrl+P, Cmd+P |
| Download as... | S | Ctrl+Shift+S | Ctrl+Shift+S, Cmd+Shift+S |

### Office shortcuts: moving around
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Jump to the beginning of the line | D P | Home | Home |
| Jump to the beginning of the document | D | Ctrl+Home | Ctrl+Home |
| Jump to the end of the line | D P | End | End |
| Jump to the end of the document | D | Ctrl+End | Ctrl+End |
| Jump to the beginning of the previous page | D | Alt+Ctrl+Page Up | - |
| Jump to the beginning of the next page | D | Alt+Ctrl+Page Down | Option+Cmd+Shift+Page Down |
| Scroll down | D | Page Down | Page Down, Option+Fn+↑ |
| Scroll up | D | Page Up | Page Up, Option+Fn+↓ |
| Next page | D | Alt+Page Down | Option+Page Down |
| Previous page | D | Alt+Page Up | Option+Page Up |
| Zoom In | D P S | Ctrl++ | Ctrl+=, Cmd+= |
| Zoom Out | D P S | Ctrl+- | Ctrl+-, Cmd+- |
| Move one character to the left | D P | ← | ← |
| Move one character to the right | D P | → | → |
| Move to the beginning of a word or one word to the left | D | Ctrl+← | Ctrl+←, Cmd+← |
| Move to the beginning of a word or one word to the left | P | Ctrl+← | Cmd+← |
| Move one word to the right | D | Ctrl+→ | Ctrl+→, Cmd+→ |
| Move one word to the right | P | Ctrl+→ | Cmd+→ |
| Move one line up | D P | ↑ | ↑ |
| Move one line down | D P | ↓ | ↓ |
| Navigate between controls in modal dialogues | D P S | Tab/ Shift+Tab | Tab/ Shift+Tab |
| The first slide | P | Home | Home, Fn+← |
| The last slide | P | End | End, Fn+→ |
| Next slide | P | Page Down | Page Down, Fn+↓ |
| Previous slide | P | Page Up | Page Up, Fn+↑ |
| Move to next placeholder | P | Ctrl+Enter | Ctrl+Return, Cmd+Return |
| Jump to the beginning of the text box | P | Ctrl+Home | - |
| Jump to the end of the text box | P | Ctrl+End | - |
| Move one cell up, down, left, or right | S | ← → ↑ ↓ | ← → ↑ ↓ |
| Jump to the edge of the current data region | S | Ctrl+← → ↑ ↓ | Cmd+← → ↑ ↓ |
| Jump to the beginning of the row | S | Home | Home |
| Jump to the beginning of the spreadsheet | S | Ctrl+Home | Ctrl+Home |
| Jump to the end of the row | S | End, Ctrl+→ | End, Cmd+→ |
| Jump to the end of the spreadsheet | S | Ctrl+End | Ctrl+End |
| Move to the previous sheet | S | Alt+Page Up | Option+Page Up |
| Move to the next sheet | S | Alt+Page Down | Option+Page Down |
| Move up one row | S | ↑, Shift+Enter | Shift+Return |
| Move down one row | S | ↓, Enter | Return |
| Move left one column | S | ←, Shift+Tab | ←, Shift+Tab |
| Move right one column | S | →, Tab | →, Tab |
| Move down one screen | S | Page Down | Page Down |
| Move up one screen | S | Page Up | Page Up |

### Office shortcuts: typing, deleting, inserting, date and time
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| End paragraph | D | Enter | Return |
| Add line break | D | Shift+Enter | Shift+Return |
| Delete | D | Backspace, Delete | Backspace, Delete |
| Delete word to the left of cursor | D | Ctrl+Backspace | Ctrl+Backspace, Cmd+Backspace |
| Delete word to the right of cursor | D | Ctrl+Delete | Ctrl+Delete, Cmd+Delete |
| Create nonbreaking space | D | Ctrl+Shift+Spacebar | Ctrl+Shift+Spacebar |
| Create nonbreaking hyphen | D | Ctrl+Shift+_ | Ctrl+Shift+Hyphen |
| Insert formula | D | Alt+= | - |
| Insert an em dash | D | Alt+Ctrl+Num- | - |
| Insert a non-breaking hyphen | D | Ctrl+Shift+_ | Ctrl+Shift+Hyphen |
| Insert a no-break space | D | Ctrl+Shift+Spacebar | Ctrl+Shift+Spacebar |
| Complete cell entry and move down | S | Enter | Return |
| Complete cell entry and move up | S | Shift+Enter | Shift+Return |
| Start new line | S | Alt+Enter | - |
| Cancel | S | Esc | Esc |
| Delete to the left | S | Backspace | Backspace |
| Delete to the right | S | Delete | Delete, Fn+Backspace |
| Clear cell content | S | Delete, Backspace | Delete, Backspace |
| Complete a cell entry and move to the right | S | Tab | Tab |
| Complete a cell entry and move to the left | S | Shift+Tab | Shift+Tab |
| Insert cells | S | Ctrl+Shift+= | Ctrl+Shift+= |
| Delete cells | S | Ctrl+Shift+- | Ctrl+Shift+- |
| Insert the current date | S | Ctrl+; | Ctrl+; |
| Insert the current time | S | Ctrl+Shift+; | Ctrl+Shift+; |
| Insert the current date and time | S | Ctrl+; then Spacebar then Ctrl+Shift+; | Ctrl+; then Spacebar then Ctrl+Shift+; |

### Office shortcuts: undo, cut, copy, paste
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Undo | D P | Ctrl+Z | Ctrl+Z, Cmd+Z |
| Undo | S | Ctrl+Z | Cmd+Z |
| Redo | D | Ctrl+Y | Ctrl+Y, Cmd+Y, Cmd+Shift+Z |
| Redo | P | Ctrl+Y | Ctrl+Y, Cmd+Y |
| Redo | S | Ctrl+Y | Cmd+Y |
| Cut | D | Ctrl+X, Shift+Delete | Cmd+X, Shift+Delete |
| Cut | P S | Ctrl+X, Shift+Delete | Cmd+X |
| Copy | D P S | Ctrl+C, Ctrl+Insert | Cmd+C |
| Paste | D P S | Ctrl+V, Shift+Insert | Cmd+V |
| Insert hyperlink | D | Ctrl+K | - |
| Insert hyperlink | P | Ctrl+K | Ctrl+K, Cmd+K |
| Copy style | D | Ctrl+Shift+C | Cmd+Shift+C |
| Copy style | P | Ctrl+Shift+C | Ctrl+Shift+C, Cmd+Shift+C |
| Apply style | D | Ctrl+Shift+V | Cmd+Shift+V |
| Apply style | P | Ctrl+Shift+V | Ctrl+Shift+V, Cmd+Shift+V |

### Office shortcuts: selecting
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Select all | D | Ctrl+A | Cmd+A |
| Select all | P | Ctrl+A | Ctrl+A, Cmd+A |
| Select all | S | Ctrl+A, Ctrl+Shift+Spacebar | Cmd+A |
| Select fragment | D S | Shift+→ ← | Shift+→ ← |
| Select from cursor to beginning of line | D | Shift+Home | Shift+Home |
| Select from cursor to end of line | D | Shift+End | Shift+End |
| Select one character to the right | D P | Shift+→ | Shift+→ |
| Select one character to the left | D P | Shift+← | Shift+← |
| Select to the end of a word | D P | Ctrl+Shift+→ | - |
| Select to the beginning of a word | D P | Ctrl+Shift+← | - |
| Select one line up | D P | Shift+↑ | Shift+↑ |
| Select one line down | D P | Shift+↓ | Shift+↓ |
| Select the page up | D | Shift+Page Up | Shift+Page Up |
| Select the page down | D | Shift+Page Down | Shift+Page Down |
| Add to the selected fragment | P | Shift | Shift |
| Select text fragment | P | Shift+→ ← | Shift+→ ← |
| Select text from cursor to beginning of line | P | Shift+Home | - |
| Select text from cursor to end of line | P | Shift+End | - |
| Select column | S | Ctrl+Spacebar | Ctrl+Spacebar |
| Select row | S | Shift+Spacebar | Shift+Spacebar |
| Select from cursor to beginning of row | S | Shift+Home | Shift+Home |
| Select from cursor to end of row | S | Shift+End | Shift+End |
| Extend the selection to beginning of worksheet | S | Ctrl+Shift+Home | Ctrl+Shift+Home |
| Extend the selection to the last used cell | S | Ctrl+Shift+End | Ctrl+Shift+End |
| Select one cell to the left | S | Shift+Tab | Shift+Tab |
| Select one cell to the right | S | Tab | Tab |
| Extend the selection to the nearest nonblank cell to the right | S | Shift+Alt+End, Ctrl+Shift+→ | Shift+Option+End |
| Extend the selection to the nearest nonblank cell to the left | S | Shift+Alt+Home, Ctrl+Shift+← | Shift+Option+Home |
| Extend the selection to the nearest nonblank cell up/down the column | S | Ctrl+Shift+↑ ↓ | - |
| Extend the selection down one screen | S | Shift+Page Down | Shift+Page Down |
| Extend the selection up one screen | S | Shift+Page Up | Shift+Page Up |

### Office shortcuts: text and cell style (bold, heading, indent, page break)
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Bold | D P S | Ctrl+B | Ctrl+B, Cmd+B |
| Italic | D P S | Ctrl+I | Ctrl+I, Cmd+I |
| Underline | D P S | Ctrl+U | Ctrl+U, Cmd+U |
| Strikeout | D P S | Ctrl+5 | Ctrl+5, Cmd+5 |
| Subscript | D | Ctrl+. | Ctrl+Shift+>, Cmd+Shift+> |
| Subscript | P | Ctrl+Shift+> | Cmd+Shift+> |
| Superscript | D | Ctrl+, | Ctrl+Shift+<, Cmd+Shift+< |
| Superscript | P | Ctrl+Shift+< | Cmd+Shift+< |
| Heading 1 style | D | Alt+1 | Option+Ctrl+1 |
| Heading 2 style | D | Alt+2 | Option+Ctrl+2 |
| Heading 3 style | D | Alt+3 | Option+Ctrl+3 |
| Bulleted list | D P | Ctrl+Shift+L | Ctrl+Shift+L, Cmd+Shift+L |
| Remove formatting | D P | Ctrl+Spacebar | - |
| Increase font | D | Ctrl+] | Cmd+] |
| Increase font | P | Ctrl+] | Ctrl+], Cmd+] |
| Decrease font | D | Ctrl+[ | Cmd+[ |
| Decrease font | P | Ctrl+[ | Ctrl+[, Cmd+[ |
| Align center/left | D | Ctrl+E | Ctrl+E, Cmd+E |
| Align justified/left | D | Ctrl+J, Ctrl+L | Ctrl+J, Cmd+J |
| Align right/left | D | Ctrl+R | Ctrl+R |
| Apply subscript formatting (automatic spacing) | D | Ctrl+= | - |
| Apply superscript formatting (automatic spacing) | D | Ctrl+Shift++ | - |
| Insert page break | D | Ctrl+Enter | Ctrl+Return |
| Increase indent | D | Ctrl+M | Ctrl+M |
| Decrease indent | D | Ctrl+Shift+M | Ctrl+Shift+M |
| Add page number | D | Ctrl+Shift+P | Ctrl+Shift+P |
| Nonprinting characters | D | Ctrl+Shift+Num8 | - |
| Delete one character to the left | D P | Backspace | Backspace |
| Delete one character to the right | D | Delete | Delete |
| Delete one character to the right | P | Delete | Fn+Delete |
| Align center | P | Ctrl+E | - |
| Align justified | P | Ctrl+J | - |
| Align right | P | Ctrl+R | - |
| Align left | P | Ctrl+L | - |
| Increase left indent | P | Ctrl+M | Ctrl+M |
| Decrease left indent | P | Ctrl+Shift+M | Ctrl+Shift+M |
| Add Hyperlink | S | Ctrl+K | Cmd+K |
| Edit active cell | S | F2 | F2 |

### Office shortcuts: objects and shapes
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Constrain movement | D P S | Shift + drag | Shift + drag |
| Set 15-degree rotation | D S | Shift + drag (when rotating) | Shift + drag (when rotating) |
| Maintain proportions | D P S | Shift + drag (when resizing) | Shift + drag (when resizing) |
| Draw straight line or arrow | D P S | Shift + drag (when drawing lines/arrows) | Shift + drag (when drawing lines/arrows) |
| Movement by one-pixel increments | D S | Ctrl+← → ↑ ↓ | - |
| Create a copy | P | Ctrl + drag, Ctrl+D | Ctrl + drag, Ctrl+D, Cmd+D |
| Group | P | Ctrl+G | Cmd+G |
| Ungroup | P | Ctrl+Shift+G | Cmd+Shift+G |
| Select the next object | P | Tab | Tab |
| Select the previous object | P | Shift+Tab | Shift+Tab |
| Set 15-degree-rotation | P | Shift + drag (when rotating) | Shift + drag (when rotating) |
| Movement pixel by pixel | P | Ctrl+← → ↑ ↓ | Cmd+← → ↑ ↓ |

### Office shortcuts: moving in tables
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Move to the next cell in a row | D P | Tab | Tab |
| Move to the previous cell in a row | D P | Shift+Tab | Shift+Tab |
| Move to the next row | D P | ↓ | ↓ |
| Move to the previous row | D P | ↑ | ↑ |
| Start new paragraph | D P | Enter | Return |
| Add new row | D P | Tab in the lower right table cell. | Tab in the lower right table cell. |

### Office shortcuts: slides and slideshow (start, next, close)
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| New slide | P | Ctrl+M | Ctrl+M |
| Duplicate slide | P | Ctrl+D | Cmd+D |
| Move slide up | P | Ctrl+↑ | Cmd+↑ |
| Move slide down | P | Ctrl+↓ | Cmd+↓ |
| Move slide to beginning | P | Ctrl+Shift+↑ | Cmd+Shift+↑ |
| Move slide to end | P | Ctrl+Shift+↓ | Cmd+Shift+↓ |
| Start preview from the beginning | P | Ctrl+F5 | Ctrl+F5 |
| Navigate forward | P | Enter, Page Down, →, ↓, Spacebar | Return, Page Down, →, ↓, Spacebar |
| Navigate backward | P | Page Up, ←, ↑ | Page Up, ←, ↑ |
| Close preview | P | Esc | Esc |

### Office shortcuts: filter, functions, number formats
| Action | Editor | Windows, Linux | Mac |
|---|---|---|---|
| Enable/Remove Filter | S | Ctrl+Shift+L | Ctrl+Shift+L, Cmd+Shift+L |
| Format as table template | S | Ctrl+L | Ctrl+L, Cmd+L |
| Insert function | S | Shift+F3 | Shift+F3 |
| SUM function | S | Alt+= | Option+= |
| Open drop-down list | S | Alt+↓ | - |
| Open contextual menu | S | Menu | - |
| Recalculate functions (workbook) | S | F9 | F9 |
| Recalculate functions (sheet) | S | Shift+F9 | Shift+F9 |
| Open the 'Number Format' dialog box | S | Ctrl+1 | Ctrl+1 |
| Apply the General format | S | Ctrl+Shift+~ | Ctrl+Shift+~ |
| Apply the Currency format | S | Ctrl+Shift+$ | Ctrl+Shift+$ |
| Apply the Percentage format | S | Ctrl+Shift+% | Ctrl+Shift+% |
| Apply the Exponential format | S | Ctrl+Shift+^ | Ctrl+Shift+^ |
| Apply the Date format | S | Ctrl+Shift+# | Ctrl+Shift+# |
| Apply the Time format | S | Ctrl+Shift+@ | Ctrl+Shift+@ |
| Apply the Number format | S | Ctrl+Shift+! | Ctrl+Shift+! |

[src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Helpful hints/Keyboard Shortcuts.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Helpful hints/Keyboard shortcuts.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Helpful Hints/Keyboard shortcuts.htm]
