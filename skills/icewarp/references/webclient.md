# E - WebClient (end-user side)

Contents: 1. Admin levers named in these pages (what can be enabled / disabled / forced) | 1b. Delete and recover | 2. Login and session | 3. Layout and navigation | 4. Mail | 5. Calendar | 6. Contacts, Tasks, Notes | 7. Files & Documents | 8. Sharing and permissions | 9. Chat and TeamChat | 10. Conferences and webinars | 11. AI (ChatGPT) | 12. Options dialog (avatar > Options) | 13. Keyboard shortcuts (message list must have focus) | 14. Names and steps in the user's own words

Scope: official end-user pages "WebClient Topics". They give UI paths, not server property names.

## 1. Admin levers named in these pages (what can be enabled / disabled / forced)

| Feature | Where the admin sets it | Effect / note | src |
|---|---|---|---|
| "Contact administrator" link on login | WebAdmin > White Labeling > Login page options > Support Link, AND `Disable support link on login` unchecked in Administrator Options > General > Login Screen | Both needed. Dialog: reply e-mail, description, captcha | https://docs.icewarp.com/Content/WebClient Topics/WebClient/Contact Administrator.htm |
| "Create an account" (self sign-up) | WebAdmin > White Labeling > Login page options > Sign up, AND `Sign up` checkbox NOT checked in Administrator Options > General > Login Screen | Without it only admins create accounts | https://docs.icewarp.com/Content/WebClient Topics/WebClient/New Account Sign Up.htm |
| Password recovery ("Forgot?") | WebClient Administrator Options > General > Password Reset | Needs the user's alternate e-mail | https://docs.icewarp.com/Content/WebClient Topics/WebClient/Forgot Your Password.htm |
| Alternate (recovery) e-mail | Remote Console > Domains&Accounts > Management > Users > {user} > Options; WebAdmin > Users&Domains > {domain} > {account} > Email; user: Options > Accounts | | same |
| Password policy | Remote Console > Domains&Accounts > Policies > Password Policy; WebAdmin > Server Settings > Policies | Applies to reset and change | same |
| 2-step authentication | Must be enabled at domain level | Otherwise the button is not shown under Options > Accounts > My Account | https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/Accounts.htm |
| 2FA by SMS | SMS gateway must be configured first | | https://docs.icewarp.com/Content/WebClient Topics/WebClient/How to Guides/How to configure 2 factor authentication.htm |
| 2FA reset (lost phone) | Administrator performs "2-factor authentication reset" | menu path not given | same |
| "Send with delay" for Ctrl+Enter | API console: variable `c_mail_smtp_other_headerfunctions` (turns delayed sending on for the whole server) | Without it Ctrl+Enter offers only Send / Send now | https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/Mail.htm |
| Deleted-item retention | User: Options; admin: Administrator Options. Forced values cannot be changed by users | Item recoverable until permanently deleted by these limits | https://docs.icewarp.com/Content/WebClient Topics/Recovery.htm |
| Calendar holidays | Admin uploads holiday files | Users then pick a country | https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/Calendar.htm |
| Creating Public folders | Admin grants permission | By default users create folders only in "Yours" | https://docs.icewarp.com/Content/WebClient Topics/WebClient/How to Guides/How to create a new folder.htm |
| Renaming default folders | Admin permission | Forbidden by default | https://docs.icewarp.com/Content/WebClient Topics/WebClient/How to Guides/How to rename a folder.htm |
| Archive visibility to users | Admin can expose archive to users via IMAP | Archived mail (and SMS) stored as `.imap` files | https://docs.icewarp.com/Content/WebClient Topics/Email/Navigation Pane with Tree.htm |
| Guest accounts | Admin can manage guests (Members tab, guest section) | see TeamChat | https://docs.icewarp.com/Content/WebClient Topics/TeamChat/Guest Account Invitation Process.htm |
| Mobile devices wipe | Admin: Soft wipe (server data only) or Hard wipe (factory reset incl. SD card) | Destructive | https://docs.icewarp.com/Content/WebClient Topics/Options/Mobile Devices/Mobile Devices.htm |
| Licence keys for Outlook Sync / Desktop Client | Server or domain admin e-mails the activation key | User sees it in Options > Licenses | https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/Licenses.htm |

- WebClient Administrator Options opens from an extra icon shown to users with admin rights; the same menu links to `https://<host>/admin/#menu=server_settings`, `#menu=management` (domains), `#menu=domaindetail&domain=<domain>` (users), `#menu=subscription` (billing). [src: https://docs.icewarp.com/Content/WebClient Topics/Dashboard/Admin view.htm]
- Not documented: these pages do not list the Administrator Options settings themselves, nor the property names behind them; use the admin-side notes.

## 1b. Delete and recover
- Del (macOS fn+Delete) or drag to Trash. Trash exists in Mail, Calendar, Contacts, Files & Documents, Tasks. Recover: Mail = right-click > Move to Folder; others = right-click > Recover, or double-click. [src: https://docs.icewarp.com/Content/WebClient Topics/Recovery.htm]
- Folder deletion: the WebClient of 14.3.0.16 asks "Are you sure you want to delete the folder? (All subfolders will be permanently deleted too)", so treat it as permanent and have a backup. For a mail folder the server code deletes the mailbox at once, with no step through Trash. The docs differ: the mail context menu says `Delete Folder` permanently deletes the folder (https://docs.icewarp.com/Content/WebClient Topics/Email/Context Menu.htm), while the recovery page lists folders among items that go to Trash (https://docs.icewarp.com/Content/WebClient Topics/Recovery.htm).

## 2. Login and session
- Login page: Username, Password, `Keep me signed in`, language drop-down (per user), `Choose different account`, `Forgot?`, `Create an account`, `Contact administrator`. [src: https://docs.icewarp.com/Content/WebClient Topics/WebClient/Logging into WebClient.htm]
- 2FA: password, then a 6-digit code (IceWarp Authenticator app iOS/Android, or SMS). Enable: avatar > Security > Set > device type > Next > enter code > Verify. Disable: avatar > Options > Accounts > My account > 2-Step Authentication > code > Reset. Red cross on the button = not set up. [src: https://docs.icewarp.com/Content/WebClient Topics/WebClient/How to Guides/How to configure 2 factor authentication.htm]
- Change password: avatar > Options > Accounts > Change password. "National characters are not supported". [src: https://docs.icewarp.com/Content/WebClient Topics/Options/Options - How to Guides/How to change password.htm]

## 3. Layout and navigation
- Main menu: Dashboard, Email, TeamChat, Conferences, Calendar, Contacts, Files & Documents, Tasks, Notes, Marketplace, WebAdmin (admins only). `New` button: Email, Conference, Appointment, Note, Task; Document, Spreadsheet, Presentation; Email Template, TeamChat Room, Contact, Distribution List, Booking, Send SMS. [src: https://docs.icewarp.com/Content/WebClient Topics/WebClient/WebClient.htm]
- Top bar: Followed (TeamChat activity), Chat, Calendar, Upload Center (files shared by IM), avatar (status + settings). [src: same]
- Avatar menu: Edit profile; Inbox (out of office, auto-forward); Security (2FA); Theme (Light/Dark/auto); Appearance (wallpaper, interface colors, compact view, autohide tree); Activity feed; Layout (Mail, Calendar, Contacts, Documents, Tasks); Initial page; Devices synchronization; Mobile app; Help; Options; Log out. [src: https://docs.icewarp.com/Content/WebClient Topics/Options/Options.htm]
- Dashboard: activity feed, pinned files/folders/documents, drag & drop upload, `Reset layout`, custom background (.jpeg .jpg .png .bmp .gif; also changes IceWarp Mobile). Documents/folders created there live in Files & Documents, notes in Notes. [src: https://docs.icewarp.com/Content/WebClient Topics/Dashboard/Dashboard.htm, https://docs.icewarp.com/Content/WebClient Topics/Dashboard/How to guides/How to change background.htm]
- Folder trees: `Yours` and `Public` (also Shared tab). Folder names: utf8mb4 allowed; forbidden `< > : / \ | ? * "`. Moving folders between groups is prohibited. [src: https://docs.icewarp.com/Content/WebClient Topics/WebClient/How to Guides/How to create a new folder.htm, How to move a folder.htm]
- Search folders: right-click account > Create new search folder (Mail, Contacts, Notes, Tasks, Documents). Tags work in Mail, Calendar, Contacts, Notes, Tasks, Documents. [src: https://docs.icewarp.com/Content/WebClient Topics/Search/Search.htm]

## 4. Mail
- Standard folders: Inbox, Drafts, Sent, Spam, Trash. Types: private, public (group folders, created by admins or permitted users), shared. [src: https://docs.icewarp.com/Content/WebClient Topics/Email/Navigation Pane with Tree.htm]
- Spam/blacklist: drag between Inbox and Spam, or right-click > Manage Sender to whitelist/blacklist sender or whole domain. "Move to blacklist" button. [src: same]
- Compose modes: HTML (clickable links, open-rate tracking), Text, Source. Options: read confirmation, direct attachment. [src: https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to create an email message.htm]
- Autocomplete comes from Sent folder + GAL; cannot be fully cleared. [src: same]
- Send: default 5 s delay with `Undo`. Menu: Send now / Send with delay / Save to Drafts / Send to Teamchat (`Bcc to TeamChat` field). A delayed message sits in Sent: Delivery report > Send now / Edit / Revoke (revoked is NOT moved to Trash). [src: https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to schedule sending.htm]
- Export: More Options > Save As (.eml, .html, text); folder: More Options > Export folder (zipped .eml). [src: https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to export an email message.htm]
- Also: Redirect (Forward > Redirect, keeps original), Resend, Copy to TeamChat, edit office attachments in browser and send back. [src: https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to redirect emails.htm, https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to copy your email to TeamChat.htm, https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to reply to a received email.htm]
- Secondary/external accounts: Options > Accounts > Other Accounts > Add; choose From in the composer. WebClient fetches their mail. [src: https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to work with multiple accounts.htm]
- Shared (department) account: create a group on the server, then Options > Mail > Aliases > Add new Alias > confirm by e-mail; then right-click account > Add Shared Account > pick alias > restart WebClient; folder appears under Public. [src: https://docs.icewarp.com/Content/WebClient Topics/WebClient/How to Guides/How to add shared account.htm]

### Send from another address (From: alias, group, shared account)
- Own alias: the administrator adds the alias to the user (User tab > Alias); the user then finds it under Options > Mail > Aliases, with its own full name and signature.
- Group or department address, for all members at once: Administrator Options > Mail > Groups > Add > the group's address. It then shows in the From: field of the group members only. One member alone: Options > Mail > Aliases > add the group address (delegated alias). Creating the group: `webadmin.md` section 6.
- Copies go to the sender's own Sent folder until each member picks the group's Sent folder under Options > Mail > Aliases. The group has only an Inbox at first: add a folder called Sent to it (needs the right to modify the group).
- Another mailbox elsewhere: Options > Accounts > Other Accounts > Add, then choose From in the composer.
- Refused by the server (`501 5.7.1 Permission denied`): "Reject if SMTP AUTH different from sender" (Mail > Security > Advanced, `c_mail_security_protection_rejectsmtpauthsender`) turns sending on behalf of others off. It also stops forged senders, so do not switch it off without the owner's yes.
[src: https://support.icewarp.com EPOS email and messaging, "How to email on behalf of the group"; https://docs.icewarp.com/Content/WebAdmin Topics/How to Guides/How to Email on behalf of.htm]

### SmartAttach
- Sends a download link to a file stored in Files & Documents instead of the attachment; up to 2 GB; deleting or moving the file breaks the link; disabling SmartAttach sends direct attachments. Toggle also in Options > Mail > Mail compose. No server-side settings in these pages. [src: https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to send a message with attachment.htm]

- Search: current folder only unless `Search in All Folders` is checked; From/To/Subject or all fields incl. body; `Has attachment`. [src: https://docs.icewarp.com/Content/WebClient Topics/Search/Search.htm]
- `R` = reply, `Shift+R` = reply to all, `W` / `Shift+W` = the same with a template (14.3.0.16 code). Wrong: the reply how-to shows the same shortcut (Shift+R) for Reply and Reply to all (https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to reply to a received email.htm); Keyboard Shortcuts gives `r` / `R` (https://docs.icewarp.com/Content/WebClient Topics/WebClient/Keyboard Shortcuts.htm).
- SmartAttach storage: on the server, in the user's Upload folder (14.3.0.16 code), so it counts there and must stay there while the link is needed. The pages differ: "How to create an email" says the file is stored on your computer (https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to create an email message.htm); the attachment page says in Files & Documents (https://docs.icewarp.com/Content/WebClient Topics/Email/Email - How To Guides/How to send a message with attachment.htm).

## 5. Calendar
- Views Day/Week/Work week/Month; own, shared and resource calendars (rooms, equipment); print as grid or list; per-user persistent calendar colors. [src: https://docs.icewarp.com/Content/WebClient Topics/Calendar/WebClient Calendar.htm, https://docs.icewarp.com/Content/WebClient Topics/Search/Printing options.htm]
- Invitations: Accept / Tentative / Decline / Propose new time. [src: https://docs.icewarp.com/Content/WebClient Topics/Calendar/Calendar - How to Guides/How to accept incoming appointment.htm]
- Work week view exists on 14.3.0.16 (`Work Week`, with "Work week starts on" and "ends on"); the how-to that says "in future releases" is old. [src: https://docs.icewarp.com/Content/WebClient Topics/Calendar/Calendar - How to Guides/How to display multiple calendars.htm]
- Appointment Booking (Calendar > Booking): public link where guests book slots into a chosen calendar. Location = Conference (recording, lobby) or In-person (address, resources). Options: duration, auto-accept, lead time, date range, interval, buffer, weekly hours, time zone, active period, unavailable dates, custom hours, background, share phone/e-mail with anyone holding the link. [src: https://docs.icewarp.com/Content/WebClient Topics/Calendar/Appointment Booking.htm]

## 6. Contacts, Tasks, Notes
- Contacts: tabs General, Personal, Business, Notes, Attachments, Certificates. Import CSV or vCard: Options > Import/Export > file + destination folder > Load. Actions: Send email, Call, Invite to TeamChat. [src: https://docs.icewarp.com/Content/WebClient Topics/Contacts/Contacts - How to Guides/How to create new contact.htm, https://docs.icewarp.com/Content/WebClient Topics/Contacts/Contacts - How to Guides/How to import contacts.htm]
- My Details (avatar > name) feeds the GAL and the IM vCard. [src: https://docs.icewarp.com/Content/WebClient Topics/Options/My Details.htm]
- Tasks: start/due, priority, reminders, repeat (daily/weekly/monthly/yearly), participants with role and status, attachments. [src: https://docs.icewarp.com/Content/WebClient Topics/Tasks/Tasks - How to Guides/How to create a new task.htm]
- Notes: text, files, screenshots, tags, pin to Dashboard, share with accounts or TeamChat groups; search covers title, description, tag. [src: https://docs.icewarp.com/Content/WebClient Topics/Notes/Notes.htm]

## 7. Files & Documents
- In-browser view/edit of documents, spreadsheets, presentations (no office suite needed). Preview pane: Properties, History, Notes. Types listed: xlsx, pptx, docx, ods, odt, odp, DOC, PDF, IMAP, TXT, HTML. [src: https://docs.icewarp.com/Content/WebClient Topics/Files and Documents/Files and Documents - How to Guides/How to edit a document online.htm]
- History: revisions listed with who/when; old revisions cannot be viewed online (download); `Add new version`. [src: same]
- Open documents with: WebDocuments, WebDocuments (Read) or Office Suite (Options > General > Documents). [src: https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/_General.htm]

## 8. Sharing and permissions
- Folder sharing between users of the same system only (folder context menu > Share Folder). Document/folder can also be shared to external e-mails (e.g. Gmail): always read-only, the external person signs in (Google, Microsoft, Apple or e-mail) into a limited IceWarp environment. Share a whole account: right-click account name > Share Account. [src: https://docs.icewarp.com/Content/WebClient Topics/Files and Documents/Files and Documents - How to Guides/How to share a document.htm]
- Document share: allow editing, link expiration date, password. [src: same]

Folder permissions [src: https://docs.icewarp.com/Content/WebClient Topics/WebClient/How to Guides/How to share a folder with other accounts.htm]:

| Level | Rights |
|---|---|
| Read | view and read |
| Author | read + insert new items (not folders); no modify/delete |
| Write | read, insert, create, modify; no delete |
| All | Write + delete folders/items |
| Full | All + change permissions / re-share |
| Custom | own combination |
| None | shared but no read/edit/delete |

What the presets really give (14.3.0.16 `frm_sharing.js`, IMAP rights letters): Read `lr`; Author `ilr` = read, add and edit the own items (`i` is "Items - Write" on the server's permission page), **no change or delete of other people's items**; Write `iklrw` = also change and create subfolders; Owner `iklrwx`; All `iklrtwx` = also delete items and folders; Full `aiklrtwx` = also manage the rights. Mail folders have their own set without Author. The calendar how-to defines Author wrongly as read + write + delete. [src: https://docs.icewarp.com/Content/WebClient Topics/Calendar/Calendar - How to Guides/How to display multiple calendars.htm]

- Privacy default: Options > Calendar > Default Options `Private` checkbox; unchecked = details of appointments, contacts, notes, files, tasks are visible to all. [src: https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/Calendar.htm]

## 9. Chat and TeamChat
- Chat (IM): history kept, files, GIFs (Tenor, external service), location, code blocks, conference start; contact actions include `Add Gateway` (Facebook Transport, Email/SMS), `Subscription` (presence). [src: https://docs.icewarp.com/Content/WebClient Topics/Chat/Chat.htm]
- TeamChat rooms: Public (anyone in your group) or Private (invited only); creator = owner; moderator rights needed to remove members; Archive = right-click > Move to Archive, `Activate` to restore. Views: Documents, Events, Pins, Mentions, Threads; `@name`, `@All members`; public/private pins; edit/delete own messages only. Multiple TeamChat accounts at once. [src: https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat.htm, https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat How-To Guides/How to chat.htm, https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat How-To Guides/How to subscribe unsubscribe.htm, https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat How-To Guides/How to add members.htm]
- Guests: invite by e-mail (Members > +) > guest creates account > verifies e-mail > logs in to WebClient. Guests see only invited rooms, including earlier history; room owner sets guest read or write. [src: https://docs.icewarp.com/Content/WebClient Topics/TeamChat/Guest Account Invitation Process.htm, https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat How-To Guides/How to chat.htm]
- Notifications: per room options; Options > TeamChat > General and > Notification Emails; end-of-day digest of unread rooms. [src: https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat Notifications.htm]
- Live collaboration sidebar on documents shared into a room ("TeamChat Stream"). [src: https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat Stream.htm]

## 10. Conferences and webinars
- WebRTC. Client needs OUTGOING 443/TCP, 4443/TCP, 10000/UDP, 19302/UDP; UDP and WebRTC (ICE, STUN) not blocked. Video calls not supported in Safari. Browsers need HTTPS for microphone. [src: https://docs.icewarp.com/Content/WebClient Topics/Conferences/Conferences.htm]
- Meet now / Schedule a meeting; options: password, auto recording, lobby. External people join by one-time web access or dial-in number. Upcoming and History tabs (recordings; password also protects the shared recording). [src: https://docs.icewarp.com/Content/WebClient Topics/Conferences/Schedule a Conference.htm, Start a Conference.htm, Conference History.htm]
- In call: screen share, recording, virtual background, polls, reactions, co-edit documents, chat/private messages; moderator: grant moderator, mute, stop video, pin, kick, block audio/video for all, approve/reject lobby. [src: https://docs.icewarp.com/Content/WebClient Topics/Conferences/Start a Conference.htm]
- Webinar mode (setting on a meeting): attendees watch; choose Chat+Polls or Q&A (Reply / Live Answer / Won't Answer). [src: https://docs.icewarp.com/Content/WebClient Topics/Conferences/Webinars.htm]
- Not documented: server-side conference service, recording storage and dial-in setup.

## 11. AI (ChatGPT)
- Needs Epos 14.1.0.0 or newer. Models named as supported: gpt-4 and dall-e3; model selectable in settings. Used in Email, TeamChat, Chat, Files & Documents, "AI Buddy". [src: https://docs.icewarp.com/Content/WebClient Topics/AI integration/AI Integration.htm]
- Enabled per user in WebClient: Integrations > Enable ChatGPT > paste the user's own OpenAI secret key (paid account with credit) > agree to share data. Change model / Deactivate: Integrations > ChatGPT Settings. [src: https://docs.icewarp.com/Content/WebClient Topics/AI integration/How to ChatGPT guides/How to enable ChatGPT.htm, https://docs.icewarp.com/Content/WebClient Topics/AI integration/How to ChatGPT guides/How to change a language model.htm, https://docs.icewarp.com/Content/WebClient Topics/AI integration/How to ChatGPT guides/How to deactivate ChatGPT.htm]
- Data: content goes to OpenAI; on enabling, IceWarp disclaims responsibility for data shared with the third party; chat history is stored "in the IceWarp cloud". Hardening/privacy point. Not documented: an admin on/off switch. 14.3.0.16 has the properties `d_aiagent` and `u_aiagent` (access mode for AI agents, domain and user); whether they also cover the ChatGPT toolbar was not tested. [src: same]

## 12. Options dialog (avatar > Options)

| Tab | Settings | src (https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/) |
|---|---|---|
| General | colors, skins (Global settings; "Bigger RTL" skin for Arabic), Documents opener | _General.htm |
| Accounts > My Account | change password, 2-step authentication, description of primary address | Accounts.htm |
| Accounts > Private Certificates | manage certificates | Accounts.htm |
| Accounts > Other Accounts | external accounts to download | Accounts.htm |
| Mail | sound, new-mail check interval, delete spam; Mail Compose (signatures, SmartAttach, Ctrl+Enter, `Always show address lines` Cc/Bcc) | Mail.htm |
| Mail > Autoresponder | out-of-office reply | Mail.htm |
| Mail > Forwarder | keep copy option; "Forward mail older than" covers INBOX only (no subfolders), does not delete | Mail.htm |
| Mail > Rules | conditions/actions; also Read Confirmation | Mail.htm |
| Mail > Signature / Aliases | several signatures; per alias full name, signature, sent folder (real aliases only) | Mail.htm |
| Calendar | Default Options (Private), Default Reminder (new reminders only), Holidays, Weather | Calendar.htm |
| Chat | send with Enter, emoticons, GIF picker, editor WYSIWYG/Plain | Chat.htm |
| TeamChat | notifications, emoticons, digest e-mails | TeamChat.htm |
| WebPhone | VoIP account, call forwarding | WebPhone_1.htm |
| Import/Export | contacts and groupware data (backup/migration by user) | Import-Export.htm |
| Licenses | Outlook Sync / Desktop Client keys | Licenses.htm |

- Mobile Devices: lists every ActiveSync device; Properties > Folders, Synchronization, Device (rename, reset, Remote wipe). **Remote wipe deletes everything on the device, not only the mail**; it runs when the device next contacts the server, so a user who only wants the mail gone should remove the account on the phone instead (general advice, not from the page). [src: https://docs.icewarp.com/Content/WebClient Topics/Options/Mobile Devices/Device options dialog.htm]

## 13. Keyboard shortcuts (message list must have focus)
Enter open; Ctrl+Enter new window; Ctrl+A all; hold Shift+left click select series in list; hold Ctrl(Cmd)+left click (un)select multiple messages; Home/End; `+`/`-` flag on/off; keypad 0-5 color flag; r reply; R reply all; f forward; F forward as attachment; e read; u unread; c copy; m move; n new; Delete; Esc close. macOS delete: fn+Delete. [src: https://docs.icewarp.com/Content/WebClient Topics/WebClient/Keyboard Shortcuts.htm]

## 14. Names and steps in the user's own words
Labels exactly as WebClient or its guide writes them, for "where is ...?" questions.

### Calendar and Appointment Booking
- Collapse menu (hides the left panel), Create appointment, Open Booking, Add to favorites. `All day` box in an appointment.
- Private calendar: others cannot see the details of its items. [src: https://docs.icewarp.com/Content/WebClient Topics/Calendar/Calendar - How to Guides/How to display multiple calendars.htm]
- Print: Calendar print = the grid as on screen; List print = entries only. [src: https://docs.icewarp.com/Content/WebClient Topics/Search/Printing options.htm]
- Booking pages: Manage bookings (create, edit, remove types), Booking list (upcoming and past), My working hours (default availability). Path: Calendar > Booking > Create new booking.

| Booking option | Meaning |
|---|---|
| Meeting duration; Available days and times | length; weekly hours, several ranges per day |
| Automatically accept bookings | goes straight into the calendar |
| Booking lead time (Advanced settings); Booking date range (Advanced settings) | how early and how far ahead people can book |
| Booking intervals (Advanced settings); Time between bookings (Advanced settings) | how often a slot starts; pause between meetings |
| Booking availability period (Advanced settings) | how long the link works: No end date, or Date range |
| Unavailable dates (Advanced settings); Custom available hours (Advanced settings) | days off; special hours that beat the weekly ones |
| Landing page background | ready picture or own upload |
| Sharing contact details | shows phone and e-mail to anyone who has the link |
[src: https://docs.icewarp.com/Content/WebClient Topics/Calendar/Appointment Booking.htm]

### Mail
- Click on an address in a mail: Call / Mail / Chat, Copy Email Address, Show Contact Card, Add to existing contact, Invite to new event. Right-click a mail > More options > Add Sender to Address Book.
- Signature: avatar > Options > Mail > Signature > Add. Attachment sources: From Computer, Files & Documents, TeamChat.
- Rules can test an empty body ("Message body is blank"). Autoresponder also answers spam, which confirms the address exists.

### Chat and TeamChat
- Chat panel: New Conference, Show Contact Info, Show Offline Contacts, Add / Share Menu (file, conference, location, code block), Formatting Toolbar, Emoji Menu, GIF Selector.
- New message signs: Browser Tab Alerts (tab title), Chats List Highlights, Collapsed Chat Notification (lower left).
- TeamChat list tabs: All, Recent, Archive. Public Room = anyone in the group; Private Room = invited people only.
- Plus menu in a room: Create new Document, Share File or Document, Insert Code block, Create new Conference, Create new Event, Create new Email.
- A guest who is already in another room gets `JOIN THE TEAM` instead of `Create TeamChat account`. What a guest enters under My details appears in the GAL. [src: https://docs.icewarp.com/Content/WebClient Topics/TeamChat/Guest Account Invitation Process.htm]
- Options > Chat: Send message with Enter, Use emoticons, Show GIF picker, Editor type. The same settings apply to IM and TeamChat. [src: https://docs.icewarp.com/Content/WebClient Topics/Options/WebClient options/Chat.htm]
- No notification mails: check Options of that room first. [src: https://docs.icewarp.com/Content/WebClient Topics/TeamChat/TeamChat Notifications.htm]

### Conferences and webinars
- Schedule options: Password protection, Auto enable recording, Turn on Lobby. `Show more options` opens the full calendar entry.
- Controls: Add (+), Microphone, Camera, Screen Sharing, More options, End Call; corner buttons: Fullscreen, Copy link, Manage attendees, Hide thumbnails.
- People are listed as in room, not joined, waiting room. For everyone the moderator can mute or block audio, and switch off or block video.
- Webinar Mode: Moderator speaks and shares, Attendee watches. Enable Chat and Polls (chat goes to all, Private Message to one person) or Enable Q&A.
- History: right-click a past conference to join again or plan a follow-up; recordings can be queued. [src: https://docs.icewarp.com/Content/WebClient Topics/Conferences/Webinars.htm, Conference History.htm]

### Files, notes, dashboard, shortcuts
- Share an item: by e-mail, by link through chat, or to a TeamChat room. Pin a file or a note to show it on the Dashboard; pinned notes have a red icon. [src: https://docs.icewarp.com/Content/WebClient Topics/Dashboard/How to guides/How to share.htm]
- New folder: menu of the parent folder > Add Folder, or Create Folder and pick the Parent Folder. Remove a tag: click it > Remove Tag.
- User avatar: online status, opens the user settings. Weather (Options > Calendar): four-day forecast in the views.
- More keys: Shift+Up, Shift+Down and Shift+click select a range; Ctrl+click / Cmd+click picks single mails; Home / Fn+Left Arrow first, End / Fn+Right Arrow last; 0..5 (keypad) color flag.
- ChatGPT key steps: Integrations > Enable ChatGPT; the secret key is shown only once on the OpenAI site; Integrations > ChatGPT Settings > Language model change, or Deactivate.
