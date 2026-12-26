# E - Office editors (end-user pages), short

## What it is
- "Desktop Office" = Document, Spreadsheet, Presentation editors; part of Desktop Suite (with IceWarp Desktop Client). Download: https://www.icewarp.com/downloads/apps/ . The same pages describe an "online version" and a "desktop version". [src: https://docs.icewarp.com/Content/Desktop_Office/What is Desktop Office.htm]
- ONLYOFFICE underneath (macro API api.onlyoffice.com, plugins github.com/ONLYOFFICE/sdkjs-plugins, "ONLYOFFICE Docs"). [src: https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Program Interface/Plugins tab.htm, https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Tools and settings/AutoCorrect Features.htm]
- Some features are marked "paid version only": document Compare (online, "Document Server v. 5.5" on), sheet view presets (6.1 on). UNCLEAR: how this maps to IceWarp licences. [src: https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Document Co-editing/Compare documents.htm, https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Spreadsheet co-editing/Manage sheet view presets.htm]
- UNCLEAR: no page covers the server side (service, ports, config files, file size limits, concurrent-user limits, enabling/disabling editors).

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
- CONFLICT: `Autorecover` is described as desktop-only in https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Advanced Settings of the Document.htm, but https://docs.icewarp.com/Content/Desktop_Office/Document Editor/Tools and Settings/Save download print your document.htm tells online users to turn it on.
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
- Missing fonts: the pages say install them on the operating system; server-side fonts for the online editor not covered (UNCLEAR). Presentation audio/video insert: desktop only, not macOS; playback needs codecs (e.g. K-Lite). [src: https://docs.icewarp.com/Content/Desktop_Office/Presentation Editor/Program Interface/Insert tab.htm]
- Spreadsheet: conditional formatting rules cannot be created or edited. [src: https://docs.icewarp.com/Content/Desktop_Office/Spreadsheet Editor/Edit rows columns/Conditional Formatting.htm]
