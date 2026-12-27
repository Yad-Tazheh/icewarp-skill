# Option names exactly as IceWarp writes them (server administration)

Contents: Rules, Content Filters, Auto Clean: conditions | Rules: actions and buttons | SMTP security | Anti-spam and antivirus | Domains, accounts, login | GroupWare rights and folders | System | Web service | SMS gateway parameters | VoIP | Command line and variables | WebAdmin

Use it when a user quotes a label from the console or the docs and the other references use shorter words. Meaning is from the official pages, not tested here. "More" names the reference with the full story.

## Rules, Content Filters, Auto Clean: conditions
More: `mail-service.md` section 8. Click the underlined word in Description to set the value.
| Name | Meaning |
|---|---|
| Where From: message header matches some words; Where To: message header matches some words; Where Cc: message header matches some words; Where Subject: message header matches some words; Where Reply-To: message header matches some words; Where Date: message header matches some words | text test on that header (what the reader sees, not the envelope) |
| Where Custom message header matches some words; Where Any message header matches some words | one named header; all headers |
| Where Sender matches some words; Where Recipient matches some words | SMTP envelope; with "Starts with" begin the text with `<` |
| Where Message body matches some words | whole body, slow; put a size condition first; Parse XML removes the HTML tags |
| Where Attachment name matches some words; Where Message contains attachment | attachment name; any attachment |
| Strip Attachment where name matches some words; Rename Attachment where name matches some words | these change the mail although they are listed as conditions |
| Where Message charset matches some words | character set name |
| Where Message priority is value; Where Message is Spam; Where message is size | priority header; already marked as spam; greater or less than |
| Where Sender/Recipient is local/remote | pick Sender or Recipient, Local or Remote, then Ignore, Account exists, Account does not exist or Member of |
| Where Sender's hostname matches some words; Where Sender's IP address matches some words; Where rDNS (PTR) matches some words | about the connecting server; the page's text for hostname talks about sender and recipient: UNCLEAR |
| Where Sender's IP address is trusted; Where session is trusted; Where SMTP AUTH | in the trusted list; trusted session; logged in |
| Where Spam score is Value; Where Bayes score is percentage | greater or lower than |
| Where message violates RFC2822 | choose from five violations known to hang mail clients |
| Where Local time meets criteria | dates, weekdays, hours, by server time |
| Where Condition is execution of application | the program gets the mail file path; result 0 = not met |
| Where SQL returns records value | met when the query returns a row |
| Contains list of strings (semicolon separated); Contains value from a list (semicolon separated); Contains list from file or pattern; Starts with string; Ends with string | text functions; the file has one string per line and needs its full path |
| Where Message is size; Where Message is older than (days); Where Message resides in folder; Where Message belongs to owner | Auto Clean only; the first two act on all system users when met |

## Rules: actions and buttons
| Name | Meaning |
|---|---|
| Set message priority to value | writes the `X-Priority` header |
| Set message flags | choose the flags to set |
| Execute SQL statement value | connection and query to run |
| Up and Down arrows; Up / down arrows; Logic buttons | rule order (top first); `!` negates the condition at the cursor, X deletes it |
| Rule Title | only filters with a tick are applied |

## SMTP security
More: `mail-service.md` section 7.
| Name | Meaning |
|---|---|
| Perform a greeting delay for new SMTP connection | seconds to wait before the banner; many spam programs give up |
| "B' (Bypass) button | opens the bypass file. Authenticated and trusted sessions are bypassed even when it is empty. A Local Sender entry cannot bypass the failed-login block, because the sender is not known yet at login |

## Anti-spam and antivirus
More: `antispam-antivirus.md`.
| Name | Meaning |
|---|---|
| Index spam message if score higher than; Index genuine message if score lower than | automatic Bayes training limits |
| Bayesian indexed words; Bayesian indexed messages (Genuine/Spam) | size of the Bayes database, information only |
| Process with full Antispam and refuse | outgoing mail is checked and spam is refused |
| Score messages where sender's domain does not exist | adds the given score |
| Score messages where SMTP callback verification fails | connects to port 25 of the sender's domain; can wait up to 5 seconds, so it can slow the server |
| RBL server list | tick few servers: each one is queried for each incoming mail |
| Block Sender of outgoing virus message | Never; Suspected and confirmed virus; Confirmed virus |
| Maximum message size to proceed with antivirus | bigger mails are NOT scanned (`c_av_maxfile`, see `antivirus-attachments.md`) |
| Show message | quarantine report: opens the mail as text with headers |
| Do not forward spam messages | user > Mail |
| Override global Antispam thresholds | domain > Options: own limits for this domain |

LIVE classes in the log (Spam= and VOD=, VOD is the malware estimate). LIVE ran on Cyren, see `security.md` before relying on it.
| Name | Meaning | Shown as |
|---|---|---|
| Spam=Suspect | not a known source, but sent unusually widely | LIVE=N |
| Spam=Unknown | not a known source, normal spread | LIVE=N |
| Spam=Non-spam | trusted source | LIVE=N |
| VOD=High | very probably malware | LIVE=H |
| VOD=Medium; VOD=Unknown | suspected; cannot tell | LIVE=N |
| VOD=Non-virus | confirmed clean | LIVE=N |

## Domains, accounts, login
More: `domains-accounts.md`.
| Name | Meaning |
|---|---|
| Users login with their usernames/ email addresses | username mode accepts both forms; address mode accepts only the address, finds accounts faster and allows the same user and password in several domains |
| Password can not contain Username and Alias | refuses a password equal to the username or alias |
| Services and System options | domain policy. Activation keys for Outlook Sync and Desktop Client must be ticked for the domain and for the user |
| Filter (for both users and groups) | directory sync: an objectClass such as `User` or `inetOrgPerson`, or a full LDAP filter in brackets. A wrong filter can delete accounts: set `c_system_adsyncmaxdeletethreshold` first |
| Local username source, Basic property | Primary Alias (mail attribute), Login, or CN of the AD account. Custom AD property overrides it (`USERNAMEFROMSPECIALFIELD` in `syncad.dat`) |
| From: Header (Action); Reply-To: Header (Action) | mailing list: No Change, Set to sender, Set to Value |
| Text file button | opens the member file for editing |

## GroupWare rights and folders
More: `groupware.md`.
| Name | Meaning |
|---|---|
| Items - Insert; Items - Modify; Items - Delete | add; edit; delete items, also those of other users |
| Items - Expunge; Items - Keep Seen; Items - Post | mail folders, for IMAP clients: remove for good; mark as read; send by SMTP |
| Items - Edit docs; Folder - Rename; Admin - Kick | TeamChat: edit documents; rename the room; remove a member |
| Folder - Write; Folder - Delete | create a folder; rename, move and delete a folder |
| Admin - Administer | may set the rights of others |
| Inherit button | takes the parent's rights; on the root folder it gives no access. Any manual change ends the inheritance |
| Set as GAL | makes the chosen contacts folder the Global Address List |
| Synchronize Specific Groups to LDAP Now ... | pushes the chosen groups to LDAP |
| GW default folders | rename the default folders |
| Force settings, Set as default, Save | Outlook Sync policy buttons |
| - blocked device; - quarantined device | icons in the ActiveSync device list |

## System
More: `system.md`.
| Name | Meaning |
|---|---|
| Alert if service data transfer increased by (Multiplier) | whole number; the mail goes to the System Monitor address |
| Maximum transfer bandwidth (kB/sec) | per service, 0 = no limit; trusted IPs are not limited |
| Start button; Stop button | makes the service available or not; the module keeps running. Control cannot be stopped from a remote console |
| Restart Module "{module}"; Restart All Modules button | a module can hold several services; remote: Control is skipped |
| Properties button; Show/Hide statistics button | same as a double-click on the row; only for services that have statistics |
| Number of characters from alias to path prefix | with "Use mailbox path alphabetical sorting" |
| Backup Account database to; Backup Antispam database to | copy to another database server |
| Database (field); Database (list); Database (button); Result table | SQL Manager: chosen database, its type, its connection, the rows found |
| Timeout (Secs); Name, TTL (time to live), Class, Type, Result | DNS Tool: query time limit; the answer |
| Disconnect after max idle time | dial-up only |
| Test Connection (button) | always test before saving a database connection |
| Show splash screen at startup; Navigation bar | console look |
| `/ftpsync=<item_no>` | `config.exe` switch: runs that FTP synchronization |
| Server Data Transferred | statistics: data of server connections |

## Web service
More: `web-service.md`.
| Name | Meaning |
|---|---|
| Use Default Settings; Use Custom Settings | a new site; with custom settings the default rewrites are still inherited |
| [R]edirect; [L]ast; [F]orbidden | redirect; stop after this rule; answer 403 |
| [C]hain; [V=VARNAME]; [] (void flag) | no match: skip the following [C] rules; test a server variable; go on with the next rules |

## SMS gateway parameters
More: `im-voip-sms-ftp.md`.
| Name | Meaning |
|---|---|
| `<number>` or number=`<number>` | receiver |
| data=`<message>` | text; not for `sms:` addresses; modifiers `;hex` `;b64` `;len` |
| binary=`<bin>` | 1 = 8-bit content, for system integrators |
| user=`<username>`; pass=`<password>` | needed when authentication is on. They travel in the URL: use HTTPS |
| authenticated=`<authenticated>` | 1 skips the login check, so never let outside callers set it |
| maxmsgs=`<N>` | parts allowed for a long text; without it HTTP has no limit, `sms:` sends 1 part, WebClient at most 5 |
| reply=`<reply>` | address for answers |
| value=`<string>` | passed on unchanged to the other gateway, may be repeated |

## VoIP
| Name | Meaning |
|---|---|
| Number first field | Equals, Matches (RegEx), Starts with, Ends with, Contains |
| Number second field | the number; several with `;` (not for RegEx); without a domain, any domain matches |
| Echo audio without recording and playback | direct echo |
| Test TTS engine /Test expiration (Sec) | plays the text; not possible for every action |
| Enter ID; Correct ID; Incorrect ID; Not Active; New Participant; Zero to 5+ Participants; Conference full | WebMeetings voice prompts |

## Command line and variables
More: `tool-sh-recipes.md`, `config-files.md`.
| Name | Meaning |
|---|---|
| BATCH batchfile | one command per line, without the word `tool` |
| USERSTATISTICS fromdate todate filterstring outputfile | dates `yyyy/mm/dd`; without `@` the filter is a domain name |
| `-f` (`--filter=`) value | e.g. `(U_Name like 'John%') AND (U_AccountDisabled <> '0')` |
| `tool search <text>` | finds names in the API |
| `tool upgrade <old version>` | moves the database up from that version; back up first |
| `%%Header HeaderItem%%` | any header, e.g. `%%Header X-Mailer%%` |
| `%%FormatDateTime Format%%` | e.g. `yyyy-mm-dd hh:nn:ss` |
| `%%vcard FIELD%%` | contact card of the sender: found by the From header, then the envelope sender, then the logged-in user, else empty |
| `%%vcard FIELD#ATTR~VAL%%` | when a field occurs more than once, e.g. `%%vcard TEL#TYPE~WORK%%` |

## WebAdmin
More: `webadmin.md`.
| Name | Meaning |
|---|---|
| Collaboration services | SmartDiscover addresses for Free/Busy, Internet Calendar, TeamChat, SMS and conferences |
| License holder details; Invoice number; Issue date; Due date; Price | Manage Billing |
| Automatic actions | WebClient: delete spam or trash after a period |
| Theme and layout; Session options; Week configuration; Event behavior | WebClient defaults: look; logout; week number and first day; reminders and meetings |
| Filter sender; Filter owner; Filter domain; Filter results | Spam Queues: by sender address; by recipient account; by the SENDING domain; apply |
| Select action; Add | Spam Queues: Deliver, Delete, Whitelist, Blacklist for the ticked rows; add a sender with its owner (recipient) by hand |
| All Types | domain list filter: Standard, Domain Alias, Backup Domain, Distributed Domain, ETRN/ATRN Queue |
