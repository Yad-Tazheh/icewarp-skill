# Server API properties (variables)

Contents: Naming | Where the full list is | Gotchas | Properties by documentation group | Not in the official variable pages, present on 14.3.0.16

Names used by COM/PHP/RPC `GetProperty/SetProperty`, `tool get/set`, API console and the XML API (`propname`). Src base: `https://docs.icewarp.com/Content/IceWarp-Server/IceWarp Server API/API Variables/`; per-group `[src: ...]` below is the path under it.

## Naming
No page defines the prefixes; this table is inferred from the variable tables.
| Prefix | Object |
|---|---|
| `C_` | server configuration (global, `tool ... system`) |
| `D_` | domain |
| `U_` | user account and attributes shared by all account types (`U_Type`, `U_Alias`, `U_Name`, `U_Backup`) |
| `M_` mailing list, `G_` group, `L_` list server, `E_` executable, `N_` notification, `R_` static route, `T_` catalog | per account type |
| `RA_` | remote account |
| `S_` | schedule |
| `ST_` | statistics (read) |
| `V_` | validation |
| `S_OK`, `E_FAILURE`... | function result codes (not properties) |

Docs examples use lower case (`u_name`), tables mixed case. Types: S string, B bool (1/0), I int, Sch schedule object. A trailing number in a description is probably the default (not stated by the docs). "LL" = log level 0 None, 1 Debug, 2 Summary, 3 Debug & Summary, 4 Extended (4 from `tool.sh search`). "PM" = processing mode bits 0 All, 1 All except selected, 3 Group, 5 Selected domains only, 9 Selected accounts only.

`U_Type`: 0 user, 1 mailing list, 2 executable, 3 notification, 4 static route, 5 catalog, 6 list server, 7 group.

## Where the full list is
1. `<InstallDir>/api/delphi/apiconst.pas` (authoritative, per version; with comments). Not present on the Windows console install available to us.
2. On a live server: API Console (console: right-click > Copy Name for exact name; WebAdmin: groups Accounts ... VoIP), `tool search <string>`, `tool get system *` style mask, XML `GetServerAPIConsole`/`GetDomainAPIConsole`/`GetAccountAPIConsole`/`GetAllAPIVariables`.
3. The docs pages below are a **subset** (API Console also has Collaboration, Conferences, Mobile Sync, Proxy, VoIP, WebDAV, Web Server groups with no docs page).

## Gotchas
- `C_AV_*`: only Sophos engine can be set to 1 since after 13.0.3.x (incl. Epos); Avast/AVG/Kaspersky/Symantec rows are legacy. [src: Anti-Virus/3000.htm]
- `C_SuiteType`, `C_AV_General_ActiveUpdate`, `...ActiveAddress` deprecated.
- `C_System_Services_POP3_Traffic` text says "SMTP traffic logs" (copy error). `C_Mail_Filter_RulesContentXML` text copies the relay IP list.
- `C_Mail_Security_Relay_RelayMode`: 0 = open relay, 1 = closed (as written).
- `CC_Mail_Security_Tarpit_BlockIP` is written with double C (probably typo; check with `tool search`).
- Scheduled items (`S_*`) are edited through the schedule object, not as plain strings.
- Read-only: `U_*Support`, version/install values, mailbox size.
- Remote COM (TokenObject) returns only a listed subset remotely; see api.md.
- KB-only names (not below) are listed in tool-sh-recipes.md.
- CONFLICT names: COM doc examples use `ra_pop3server` and `st_smtp_messagesout`; variable tables have `RA_Server` and `ST_SMTP_MessageOut`. Confirm with `tool search` before scripting. [src: API-COM-Object pages; API Variables pages]
- Doc defects: `C_Mail_SMTP_Delivery_MaxMsgSize` is listed twice; `E_INVALID` and `E_CONFLICT` share one description; date fields (`U_AccountValidTill`, `D_ExpiresOn` ...) give no epoch/format. `C_GW_ACLNotifications=1` e-mails users on every share change. [src: API Variables pages; KB guide 06]

## Properties by documentation group

**Accounts/Catalog-Account / Catalog** [src: Accounts/Catalog-Account/2925.htm]
`T_Alias` S Alias; `T_Name` S Description; `T_CatalogPass` S Password; `T_CatalogSubject` B Commands in subject 1; `T_CatalogFile` S Catalog file

**Accounts/Catalog-Account / Options** [src: Accounts/Catalog-Account/2926.htm]
`T_CatalogGet` B Get right 1; `T_CatalogDir` B Dir right 1; `T_CatalogSendTo` B SendTo right 1; `T_CatalogSender` I Originator 0 - Empty 1 - Sender 2 - Owner; `T_AVScan` B access: Antivirus 1; `T_AS` B access: Antispam; `T_QA` B access: Quarantine

**Accounts/Catalog-Account / Rules** [src: Accounts/Catalog-Account/2927.htm]
`T_BlackWhiteFilter` B Use B&W list 0

**Accounts/Executable-Account / Executable** [src: Accounts/Executable-Account/2911.htm]
`E_Alias` S Alias; `E_Name` S Description; `E_Application` S Application; `E_ExecType` I Application type 0 - Executable 1 - StdCall library 2 - Cdecl library 3 - URL; `E_Parameters` S Application parameters; `E_ExecPass` S Password; `E_ExecForwardCopy` S Forward to address; `E_AVScan` B access: Antivirus 1; `E_AS` B access: Antispam; `E_QA` B access: Quarantine

**Accounts/Executable-Account / Rules** [src: Accounts/Executable-Account/2912.htm]
`E_BlackWhiteFilter` B Use B&W list 0

**Accounts/Group-Account / Group** [src: Accounts/Group-Account/2894.htm]
`G_Name` S Folder name; `G_Description` S Description; `G_GroupwareShared` B GroupWare shared; `G_GroupwareDefaultRights` S GroupWare default rights; `G_GroupwareMailDelivery` B GroupWare mail delivery; `G_GroupwareMembers` B GroupWare members address book; `G_GroupDeleteOlder` B Enable delete messages older than; `G_GroupDeleteOlderDays` I Delete messages older than (days)

**Accounts/Group-Account / Members** [src: Accounts/Group-Account/2895.htm]
`G_ListFile` S List file

**Accounts/Group-Account / Options** [src: Accounts/Group-Account/2896.htm]
`G_Moderated` I Moderated mode 0 - None 1 - Client moderated 2 - Server moderated; `G_ModeratedPassword` S Password; `G_AVScan` B access: AntiVirus 1; `U_GW_DailyAgenda` B Sending of daily agenda to group members; `U_GW_Reminders` B Sending of reminders to group members

**Accounts/Group-Account / Rules** [src: Accounts/Group-Account/2897.htm]
`G_BlackWhiteFilter` B Use B&W list 0

**Accounts/List-Server-Account / List Server** [src: Accounts/List-Server-Account/2906.htm]
`L_Alias` S Alias; `L_Name` S Description; `L_OwnerAddress` S Owner address; `L_SendAllLists` I Members source 0 - List file 1 - All domain mailing lists; `L_ListFile` S Path to list file; `L_DigestConfirmed` Byte Subscription 0 - No confirmation 1 - User confirmation 2 - Owner confirmation; `L_ListSubject` B Commands in subject 1; `M_JoinR` B Join right 1; `M_LeaveR` B Leave right 1; `M_ListsR` B Lists right 1; `M_WhichR` B Which right 1; `M_ReviewR` B Review right 1; `M_VacationR` B Vacation right 1; `M_WLR` B Whitelist right 1; `M_BLR` B Blacklist right 1; `M_DeliverExternally` B Deliver externally 1

**Accounts/List-Server-Account / Lists** [src: Accounts/List-Server-Account/2907.htm]
`M_ListServer` B List server vs mailing list 1

**Accounts/List-Server-Account / Options** [src: Accounts/List-Server-Account/2908.htm]
`L_Moderated` B Moderated list server 0; `L_ModeratedPassword` S Moderated password; `M_HelpFile` S List server help file; `L_ListSender` I Originator 0 - Blank 1 - Sender 2 - Owner; `L_MaxList` B Suppress command responses 0; `L_AVScan` B access: Antivirus 1; `L_AS` B access: Antispam; `L_QA` B access: Quarantine

**Accounts/List-Server-Account / Rules** [src: Accounts/List-Server-Account/2909.htm]
`L_BlackWhiteFilter` B Use B&W list 0

**Accounts/Mailing-List-Account / Mailing List** [src: Accounts/Mailing-List-Account/2899.htm]
`M_Alias` S Alias; `M_Name` S Description; `M_OwnerAddress` S Owner address; `M_SendAllLists` I Members source 0 - List file 1 - All current domain users 2 - All system users 3 - All domain administrators 4 - All system administrators 5 - Members from ODBC; `M_ListFile` S Path to list file; `M_ODBC` S ODBC connection DSN,user,pwd,server,type; `M_SQL` S SQL statement

**Accounts/Mailing-List-Account / Message** [src: Accounts/Mailing-List-Account/2901.htm]
`M_SetSender` I Set From or Reply-to headers to sender 0 - Off 1 - Set From: to sender 2 - Set Reply-To: to sender; `M_SetValue` I Set From or Reply-to headers to value 0 - Off 1 - Set From: to value 2 - Set Reply-To: to value; `M_ValueMode` B Order of "header value" mode 0 - From: header set to value 1 - Reply To: header set to value; `M_HeaderValue` S From or Reply-to headers value; `FromValue` ReplyToValue; `M_SeparateTo` B Set Recipients to To: header 1; `M_AddToSubject` S Add to Subject value; `M_AddToHeader` S Add headers value; `M_ListSender` I Originator 0 - Blank 1 - Sender 2 - Owner; `M_HeaderFile` S Header file; `M_FooterFile` S Footer file

**Accounts/Mailing-List-Account / Security** [src: Accounts/Mailing-List-Account/2902.htm]
`M_MembersOnly` B Only members can post new messages 0; `M_Moderated` I Moderated mode 0 - None 1 - Client moderated 2 - Server moderated; `M_ModeratedPassword` S Moderated password; `M_AllowSubscribers` S Allow subscribers file; `M_DefaultRights` I Default rights 0 - Receive & post 3 bits - 1st (Receive), 2nd (Post), 3rd (Digest); `M_MaxList` B Enable Maximum message size 0; `M_MaxListSize` I Maximim message size value (kB); `M_MaxMembers` I Max members; `M_DenyEXPNList` B Deny EXPN 0; `M_AVScan` B access: Antivirus 1; `M_AS` B access: Antispam; `M_QA` B access: Quarantine

**Accounts/Mailing-List-Account / Options** [src: Accounts/Mailing-List-Account/2903.htm]
`M_SendToSender` B Send copy to Sender 1; `M_CopyToOwner` B Forward copy to owner 0; `M_DigestConfirmed` Byte Digest mailing list 0; `M_ListSubject` B Process mailing list variables 0; `M_Personalized` B Personalized mailing list 0; `M_RemoveDead` B Remove dead email addresses 0; `M_ListBatch` I Max # of messages sent out in 1 minute; `M_NotifyJoin` B Notify owner - Join 0; `M_NotifyLeave` B Notify owner - Leave 0; `M_SubListFile` S Join file; `M_LeaveFile` S Leave file

**Accounts/Mailing-List-Account / Rules** [src: Accounts/Mailing-List-Account/2904.htm]
`M_BlackWhiteFilter` B Use B&W list 0

**Accounts/Notification-Account / Notification** [src: Accounts/Notification-Account/2921.htm]
`N_Alias` S Alias; `N_Name` S Description; `N_NotifyTo` S Notify to:; `N_IMNotification` B IM notification; `N_Size` I Max message size (Bytes) 128; `N_Count` I Split to multiple messages (Messages) 1; `N_FilterType` I Filter 0 - All 1 - None 2 - Filter; `N_Send` B Send 0; `N_FilterFile` S Filter file path

**Accounts/Notification-Account / Options** [src: Accounts/Notification-Account/2922.htm]
`N_IntoSubject` B Insert information into subject 1; `N_SendTo` B Insert To: header 0; `N_SendFrom` B Insert From: header 0; `N_SendSubject` B Insert Subject 1; `N_SendDateTime` B Insert Date/Time 0; `N_SendBody` B Insert Body 1; `N_From` S From:; `N_Subject` S Subject; `N_Body` S Body; `N_File` S Text file; `N_ForwardCopy` S Forward to:; `N_Sender` I Originator 0 - Empty 1 - Sender 2 - Owner; `N_AVScan` B access: Antivirus 1; `N_AS` B access: Antispam; `N_QA` B access: Quarantine

**Accounts/Notification-Account / Rules** [src: Accounts/Notification-Account/2923.htm]
`N_BlackWhiteFilter` B Use B&W list 0

**Accounts/Remote-Account / Remote Account** [src: Accounts/Remote-Account/2914.htm]
`RA_Enabled` B Is this Account Active 0 - No 1 - Yes; `RA_Name` S Name; `RA_Server` S Server; `RA_IMAP` B Server type 0 - POP3 1 - IMAP; `RA_UserName` S Username; `RA_Password` S Password; `RA_APOP` B Logging using APOP 0; `RA_TLSSSL` I TLS/SSL 0 - Detect TLS/SSL 1 - Direct TLS/SSL 2 - Disable TLS/SSL; `RA_ForwardTo` S Forward to address; `RA_Schedule` ???? Schedule Remote account schedule

**Accounts/Remote-Account / Options** [src: Accounts/Remote-Account/2915.htm]
`RA_NotifyAdmin` B Notify administrator of session problems; `RA_Dedupe` B Dedupe collected emails 0; `RA_LeaveMessagesOnServer` B Leave messages on server 0; `RA_DeleteOlder` B Delete messages older than (Days); `RA_DeleteCount` I Delete if more than (Messages); `RA_ExtraForward` S Forward extra copy to address; `RA_ConvertDomains` B Convert domain names 0; `RA_Routing` B Email address routing 0

**Accounts/Remote-Account / DomainPop** [src: Accounts/Remote-Account/2916.htm]
`RA_DomainPOP` B Domain POP 0; `RA_NoReceived` B Do not processed Received: header 0; `RA_ReceiveAll` B Stop parsing if Received: yields a local address 0; `RA_XEnvelopeTo` B Parse these headers 0; `RA_NoNames` B Real name address matching 0; `RA_MatchEmail` S If email:; `RA_DomainString` S Domain it belongs to; `RA_LeaveMessageFile` S Path to file to keep uids; `RA_Backup` S Structure backup

**Accounts / Accounts, Shared** [src: Accounts/Shared-Accounts.htm]
`U_Type` I Account type 0 - User 1 - Mailing list 2 - Executable 3 - Notification 4 - Static Route 5 - Catalog 6 - List server 7 - User group; `U_Alias` S Account's alias; `U_Name` S Account's full name/description; `U_Backup` S Structure backup; `U_NonUserAS` B Non user account antispam access; `U_NonUserQA` B Non user account quarantine access

**Accounts/Static-Route-Account / Static Route** [src: Accounts/Static-Route-Account/Static Route.htm]
`R_Alias` S Alias; `R_Name` S Description; `R_Activity` I Action 0 - Forward to address 1 - Forward to domain 2 - Forward to host 3 - Delete 4 - Deliver to this domain; `R_ExternalDomain` B Forward; `R_ActivityValue` S Value; `R_SaveTo` S Forward to address; `R_ExternalFilter` I Filter 0 - Filter 1 - External 2 - All; `R_FilterFile` S Filter file; `R_ExternalFilterFile` S External filter file; `R_ExternalFilterType` I External filter type 0 - StdCall library 1 - Cdecl library 2 - Executable 3 - URL

**Accounts/User-Account / Read-only Variables** [src: Accounts/User-Account/2884.htm]
`U_QuarantineSupport` B Read only variable to check if the user has quarantine enabled; `U_ASSupport` B Read only variable to check if the user has antispam enabled; `U_SpamFolderSupport` B Read only variable to check if the user has spam folder enabled; `U_SIPSupport` B Read only variable to check if the user has SIP enabled; `U_AVSupport` B Read only variable to check if the user has IceWarp Antivirus enabled; `U_IMSupport` B Read only variable to check if the user has instant messaging enabled; `U_GWSupport` B Read only variable to check if the user has GroupWare enabled; `U_SyncMLSupport` B Read only variable to check if the user has syncML enabled

**Accounts/User-Account / User** [src: Accounts/User-Account/2885.htm]
`U_EmailAlias` S Email alias; `U_PhoneAlias` S Phone alias; `U_Mailbox` S Username; `U_Password` S Password; `U_AuthMode` I Authentication mode 0 - Standard 1 - NT domain 2 - Active Directory 3 - Any password; `U_AuthModeValue` S Authentication mode value This variable can also contain a full path to a file. If the path is valid and the file exists, its content is used as U_AuthModeValue . However, it is not possible to combine file paths with server definitions using the "|" (vertical bar) character. U_AuthModeValue is serialized to disk automatically since v11.4.1. Data is stored in authmodevalue.dat file in case of available storage size is exceeded (116 bytes).; `U_Comment` S User comment; `U_AccountType` I Mailbox protocol type 0 - POP3 1 - IMAP & POP3 2 - IMAP; `U_Admin` B Administrator permissions 0; `U_DomainAdmin` B Domain administrator permissions 0; `U_ForwardTo` S Forward to address; `U_GW_DailyAgenda` B Sending of daily agenda to a user; `U_GW_Reminders` B Sending of reminders to a user

**Accounts/User-Account / Mailbox** [src: Accounts/User-Account/2887.htm]
`U_MailBoxPath` S Mailbox path; `U_FullMailboxPath` S Full mailbox path; `U_UseRemoteAddress` B Mailbox local/remote 0 - Local mailbox 1 - Remote address; `U_RemoteAddress` S Remote address; `U_NULL` B Null account 0; `U_DeleteOlder` B Enable Delete messages older than 0; `U_DeleteOlderDays` I Delete messages older than (Days); `U_ForwardOlder` B Enable Forward messages older than 0; `U_ForwardOlderDays` I Forward messages older than (Days); `U_ForwardOlderTo` S Forward messages older then x to address; `U_MailIn` S Copy incoming email address; `U_MailOut` S Copy outgoing email address; `U_AlternateEmail` S Alternate email

**Accounts/User-Account / Limits** [src: Accounts/User-Account/2888.htm]
`U_MaxBox` B Enable mailbox size limit 0; `U_MaxBoxSize` I Mailbox size limit (kB); `U_MaxMessageSize` I User max message size (kB); `U_MegabyteSendLimit` I Send out data limit (MB/day); `U_NumberSendLimit` I Send out messages limit (#/day); `U_AccountDisabled` I Account state 0 - Enabled 1 - Disabled (Login) 2 - Disabled (Login, Receive) 3 - Disabled (Tarpitting); `U_InactiveFor` I Expires if inactive for (Days); `U_AccountValid` B Enable Expires on 0; `U_AccountValidTill` I Expires on (Date); `U_ValidityReport` B Enable Notify before exiration 0; `U_ValidityReportDays` I Notify before expiration (Days); `U_DeleteExpire` B Delete account when expired 0; `U_ValidReport` S Notification file

**Accounts/User-Account / Options** [src: Accounts/User-Account/2889.htm]
`U_SMTP` B access: SMTP 1; `U_POP3IMAP` B access: IMAP & POP3 1; `U_WebMail` B access: Webmail 1; `U_AVScan` B access: AV 1; `U_AS` B access: Antispam 1; `U_Quarantine` B access: Challenge response 1; `U_IM` B access: IM 1; `U_GW` B access: GroupWare 1; `U_SyncML` B access: SyncML 1; `U_SIP` B access: SIP 1; `U_QuarantineReports` I 0 - Disabled 1 - Default 2 - New Items only 3 - All items; `U_SpamFolder` I Spam folder mode 0 - Default 1 - Do not use Spam folder 2 - Use Spam folder; `U_SpamAdmin` B Spam administrator 0; `U_ETRN` B ETRN/ATRN account 0; `U_XEnvelopeTo` B Add X-Envelope-To header to all messages 0; `U_NoMailList` B No mailing lists 0 Setting this to 1 will have the effect of removing this User account from any Mailing list where it not explicitly specified as a member. For example, if this user is a Domain Admin and a Mailing List has been setup for "Domain Admins" then this user is included unless this variable is set to 1.; `U_LocalDomain` B User can send to local domains only 0

**Accounts/User-Account / Responder** [src: Accounts/User-Account/2890.htm]
`U_Respond` I Autoresponder mode 0 - Do not respond 1 - Respond always 2 - Respond once 3 - Respond once in period; `U_RespondPeriod` I Responder period (Days); `U_RespondWith` S Responder file; `U_ReplyFrom` S Reply from; `U_RespondBetweenFrom` S Responder active from (Date); `U_RespondBetweenTo` S Responder active till (Date); `U_RespondOnlyIfToMe` B Reply only if to me 0; `U_ResponderContent` S Auto responder content

**Accounts/User-Account / B&W List** [src: Accounts/User-Account/2892.htm]
`U_BlackWhiteFilter` B Use B&W list 0; `U_RulesContentXML` S Rules content xml; `U_IMAPMailbox` S IMAP mailbox settings; `U_PasswordExpired` B; `U_MailboxQuota` I; `U_MailboxSize` I

**Anti-Virus / General** [src: Anti-Virus/2996.htm]
`C_AV_General_IntegratedAV` B Enable Integrated AV scanner 1; `C_AV_General_ProcessingMode (NOT in 14.3.0.16)` I processing mode (PM); `C_AV_General_ProcessingGroup` S Access mode group; `C_AV_General_UpdateType` I Update Schedule 0 - Disabled 1 - Once at 2 - Every x hours; `C_AV_General_UpdateNotWeekdays` I List of days when server does not check for update bit 1 - Monday ... bit 7 - Sunday; `C_AV_General_UpdateTime` I Update time hours - upper byte minutes - lower byte; `C_AV_General_EveryHour` I Check for update every (Hours); `C_AV_General_ActiveUpdate` B Enable Active Update 0 Deprecated.; `C_AV_General_ActiveAddress` S Active update email trigger Deprecated.; `C_AV_Info_UpdateDate` S Update date; `C_AV_Info_UpdateSize` I Update size; `C_AV_Info_UpdateVersion` S Update version

**Anti-Virus / Action** [src: Anti-Virus/2997.htm]
`C_AV_Action_ScanAllParts (NOT in 14.3.0.16)` I Scan All message parts; `C_AV_Action_Mode` I AV Action mode 1 - Reject 2 - Remove infected attachments 3 - Delete; `C_AV_Action_CleanInfected` B Clean infected messages if possible 0; `C_AV_Action_InfoToAdmin` B Notification to Admin 0; `C_AV_Action_InfoToRecipient` B Notification to Recipient 0; `C_AV_Action_InfoToSender` B Notification to Sender 0; `C_AV_Action_UseQuarantine` B Quarantine infected messages 0; `C_AV_Action_QuarantineAddress` S Quarantine address/path; `C_AV_Action_QuarantineMode` B Virus Quarantine mode 0 - Quarantine whole infected messages 1 - Quarantine only infected attachments

**Anti-Virus / Filters** [src: Anti-Virus/2998.htm]
`C_AV_Filters_BlockFiles` B Block files with following extensions 0

**Anti-Virus / Other** [src: Anti-Virus/3000.htm]
`C_AV_Misc_RejectPassProtected` B Reject password protected files 0; `C_AV_Misc_ApplyAsLast` B Apply antivirus as the last filter 0; `C_AV_Misc_Outgoing` B Apply antivirus to outgoing messages; `C_AV_Misc_DisableExternalAV` B Disable External AV 1; `C_AV_MaxThreads` I Max number of concurrent threads 0; `C_AV_MaxFile` I Max message size; `C_AV_Avast` I Avast Antivirus usage 0 - Default 1 - Enabled 2 - Disabled; `C_AV_Symantec` I Symantec Antivirus usage 0 - Default 1 - Enabled 2 - Disabled; `C_AV_AVG` I AVG Antivirus usage 0 - Default 1 - Enabled 2 - Disabled; `C_AV_Kaspersky (NOT in 14.3.0.16)` I Kaspersky Antivirus usage 0 - Default 1 - Enabled 2 - Disabled; `C_AV_Sophos` I Sophos Antivirus usage 0 - Default 1 - Enabled 2 - Disabled

**AntiSpam / Antispam General** [src: AntiSpam/2985.htm]
`C_AS_General_Enable` B Enable Spam Engine 1; `C_AS_General_ProcessingMode (NOT in 14.3.0.16)` I processing mode (PM); `C_AS_General_ProcessingGroup` S Access mode group; `C_AS_Info_UpdateDate` S Update date; `C_AS_Info_UpdateVersion` S Update version; `C_AS_Info_EngineVersion` S Engine version; `C_AS_Info_UpdateSize` I; `C_AS_Info_BayesWords (NOT in 14.3.0.16)` I; `C_AS_Info_BayesSpamMessages (NOT in 14.3.0.16)` I; `C_AS_Info_BayesGenuineMessages (NOT in 14.3.0.16)` I; `C_AS_SpamMaxTextBytes` I This variable controls how many bytes from the beginning of the message will be processed by Antispam. The default value is 4096 bytes. When a mail message has more bytes than this setting and there is something spam significant behind the limit, it will not be found, Antispam checks only the first x bytes. This does not apply to Antispam live.

**AntiSpam / Antispam Quarantine** [src: AntiSpam/2987.htm]
`C_AS_Challenge_ProcessingMode (NOT in 14.3.0.16)` I processing mode (PM); `C_AS_Challenge_ProcessingGroup` S Access mode group; `C_AS_Challenge_ReportsSchedule` Sch

**Atomic Clock Sync** [src: Atomic Clock Sync.htm]
`C_System_Tools_AtomicClockSync_Enable` B Enable Atomic clock sync

**Configuration / Configuration** [src: Configuration/Version & License.htm]
`C_Version` S Server version; `C_Date` S Server release date; `C_Backup` S; `C_OS` B Server OS version 0 - Windows 1 - Linux; `C_TimeZone` I Time zone in seconds; `C_SuiteType` I IceWarp Email Server license type 1 - Pro 2 - Standard 3 - Lite Note: Deprecated.; `C_InstallPath` S IceWarp Email Server installation path; `C_ConfigPath` S Path to Config folder; `C_WebPath` S; `C_SpamPath` S; `C_CalendarPath` S; `C_PathServiceID` S; `C_GUI_RequireAuth` B Require authentification to access Admin console; `C_GUI_SafeConfirm` B Use Safe confirmation; `C_License_XMLFile (NOT in 14.3.0.16)` S XML license; `C_License` S Server license (read/export and add new license); `C_Reference` S Server refefence key; `C_OnlineLicense` S Retrieve online license using orderid

**Domains / Domain** [src: Domains/2874.htm]
`D_Description` S Domain description; `D_Type` I Domain Type 0 - Standard domain 1 - ETRN/ATRN queue 2 - Domain Alias 3 - Backup domain 4 - Distributed domain; `D_DomainValue` S Domain Type To value; `D_VerifyType` I User verification mode 0 - Default 1 - Issue RCPT 2 - Issue VRFY; `D_PostMaster` S Default Administrator's alias; `D_AdminEmail` S Administrator's email; `D_UnknownUsersType` I Unknown users action 0 - Reject 1 - Forward to address 2 - Delete; `D_UnknownForwardTo` S Unknown users Forward to Address; `D_InfoToAdmin` B Send information to administrator 0

**Domains / Limits** [src: Domains/2875.htm]
`D_AccountNumber` I Domain Admin account limit; `D_DiskQuota` I Domain disk quota (kB); `D_VolumeLimit` I Limit of data sent from domain per day; `D_NumberLimit` I Limit of emails sent from domain per day; `D_DisableLogin` B Disable login to this domain 0; `D_UserMailbox` I User Mailbox size (kB); `D_UserMsg` I User max message size (kb); `D_UserMB` I User send out data limit (MB/day); `D_UserNumber` I User send out messages limit (#/day); `D_Expires` B Enable domain expiration 0; `D_ExpiresOn` I Domain Expires On (Date); `D_NotifyExpire` B Enable Notify before expiration 0; `D_NotifyBeforeExpires` I Notify before expiration (Days); `D_DeleteExpired` B Delete Expired domains 0

**Domains / Options** [src: Domains/2876.htm]
`D_IPAddress` S; `D_Hostname` S Hostname; `D_Folderpath` S Folder path; `D_AVScan` B access: AV; `D_Antispam` B access: Antispam; `D_IM` B access: IM; `D_Calendar` B access: GW; `D_SyncML` B access: SyncML; `D_SIP` B access: SIP; `D_ChallengeResponse` B access: Challenge Response; `D_Backup` S Structure backup; `D_RulesContentXML` S

**Function Result Codes** [src: Function Result Codes.htm]
`S_OK`  Function Successful; `E_FAILURE`  Function failure; `E_LICENSE`  Insufficient license; `E_PARAMS`  Size of parameters too short; `E_PATH` ; `E_CONFIG`  Configuration not found; `E_PASSWORD`  Password policy; `E_CONFLICT`  Item already exists; `E_INVALID`  Item already exists

**Global-Settings / Accounts** [src: Global-Settings/2929.htm]
`C_Accounts_Global_Accounts_MaintenanceLog` B Maintenance log; `C_Accounts_Global_Accounts_DisableCache` B When the account cache is enabled, information about all accounts from a particular domain is loaded into memory immediately when information about one member of that domain is requested. This greatly improves speed of accessing the information next time. It works with DB account storage the same way as with file system account storage.

**Global-Settings / Domains** [src: Global-Settings/2930.htm]
`C_Accounts_Global_Domains_UseDiskQuota` B Use Domain disk quota 0; `C_Accounts_Global_Domains_UseDomainLimits` B Use Domain limits 0; `C_Accounts_Global_Domains_UseUserLimits` B Use Domain user limits 0; `C_Accounts_Global_Domains_UseExpiration` B Use Domain expiration 0; `C_Accounts_Global_Domains_OverrideGlobal` B Override global limits 0; `C_Accounts_Global_Domains_DomainKeys` B Enable DomainKeys support 0; `C_Accounts_Global_Domains_Literals` B Enable Domain literals 0; `C_Accounts_Global_Domains_Hostname` B Use domain hostnames for outgoing msgs 0; `C_Accounts_Global_Domains_IPAddress` B Use domain IP address for outgoing msgs 0; `C_Accounts_Global_Domains_WelcomeMsgs` B Use Welcome messages 0; `C_Accounts_Global_Domains_WarnMailboxUsage` I Warn when mailbox size exceeds (%); `C_Accounts_Global_Domains_WarnDomainSize` I Warn when domain size exceeds (%); `C_Accounts_Global_ActiveDirectorySyncInterval` I Minutes interval

**Global-Settings / Advanced** [src: Global-Settings/2934.htm]
`C_Accounts_Global_LDAP_Synchronize` B LDAP user synchronization 0; `C_Accounts_Global_LDAP_Host` S; `C_Accounts_Global_LDAP_Base` S; `C_Accounts_Global_LDAP_User` S; `C_Accounts_Global_LDAP_Pass` S; `C_Accounts_Global_LDAP_SyncPrimaryAliasOnly` B If enabled, only primary alias is synchronized to the LDAP server.; `C_Accounts_Global_Console_ShowAccounts` I Number of shown accounts in a domain 1000; `C_Accounts_Global_Console_AccountsPosition` I Database account display start position 0; `C_Accounts_Global_Console_DomainDescription` I Domain list display mode 0 - Domain 1 - Description + Domain 2 - Domain + Description; `C_Accounts_Global_SpaceReplaceChar` S One char only! Default character replacing spaces in alias. Some characters are forbidden e.g. @. More information: http://tools.ietf.org/html/rfc5322 <http://tools.ietf.org/html/rfc5322>, http://tools.ietf.org/html/rfc5321 <http://tools.ietf.org/html/rfc5321>. WARNING: Alias must not begin with a white space the corresponding email address would be invalid.

**Mailing List** [src: Mailing List.htm]
`M_GroupwareDefaultRights` S GroupWare default rights; `C_AS_Mailinglist_Quarantine_Disable` B Disables quarantine for all account types except for user accounts (not only for mailing lists) 0 enabled, 1 disabled; `C_AS_Mailinglist_Antispam_Disable` B Disables AntiSpam for all account types except for user accounts (not only for mailing lists) 0 enabled, 1 disabled; `G_CR` B Quarantine access mode for groups 0 enabled, 1 disabled; `G_AS` B AntiSpam access mode for groups 0 enabled, 1 disabled; `M_CR` B Quarantine access mode for mailing lists 0 enabled, 1 disabled; `M_AS` B AntiSpam access mode for mailing lists 0 enabled, 1 disabled

**Notification** [src: Notification.htm]
`C_System_Adv_Notification_Active` B Notification messages active; `C_System_Adv_Notification_Host` S Notification messages host

**Policies / Login Policy** [src: Policies/2936.htm]
`C_Accounts_Policies_Login_Enable` B Enable Login policy 0; `C_Accounts_Policies_Login_Attempts` I Number of failed logins; `C_Accounts_Policies_Login_BlockPeriod` I Block user login for (Min); `C_Accounts_Policies_Login_Block` B 0 - Do not block but delay authentication 1 - Block account for specified time; `C_Accounts_Policies_Login_LoginSettings` B Login settings mode 0 - login with username 1 - login with full email address; `C_Accounts_Policies_Login_ConvertChars` B Convert chars %/ to @ in username 0; `C_Accounts_Policies_Login_IPRestriction` B Enables account IP restriction; `C_Accounts_Policies_Login_RevealPasswords (NOT in 14.3.0.16)` B; `C_Accounts_Policies_Login_DisableDomainIPLogin` B; `C_Accounts_Policies_SuperUser` B; `C_Accounts_Policies_SuperUserPassword` S; `C_Accounts_Policies_Login_AuthWISIDDisable` B

**Policies / Password Policy** [src: Policies/2937.htm]
`C_Accounts_Policies_Pass_Enable` B Enable Password policy 0; `C_Accounts_Policies_Pass_UserAlias` B Check password against username/alias 0; `C_Accounts_Policies_Pass_Encrypt` B Password database encryption 0; `C_Accounts_Policies_Pass_MinLength` I Min password length; `C_Accounts_Policies_Pass_Digits` I Number of numeric chars in password; `C_Accounts_Policies_Pass_NonAlphaNum` I Number of non alphanumeric characters; `C_Accounts_Policies_Pass_Alpha` I Number of alpha characters; `C_Accounts_Policies_Pass_Expiration` B Enable password expiration 0; `C_Accounts_Policies_Pass_ExpireAfter` I Expire after (Days); `C_Accounts_Policies_Pass_DenyExport (NOT in 14.3.0.16)` B Passwords cannot be read or exported 0; `C_Accounts_Policies_Pass_AllowAdminPass (NOT in 14.3.0.16)` B Allow Admin's password to be exported 0

**SMTP-Service/SMTP Archive / SMTP Archive** [src: SMTP-Service/SMTP Archive/SMTP Archive.htm]
`C_System_Tools_AutoArchive_Enable` B Enable Auto archive 0; `C_System_Tools_AutoArchive_Path` S Auto archive path; `C_System_Tools_AutoArchive_DeleteOlder` I Delete archive older than (Days); `C_System_Tools_AutoArchive_Outgoing`  (ammIncoming, ammBoth, ammOutgoing); `C_System_Tools_AutoArchive_Backup_Active` B Backup archive; `C_System_Tools_AutoArchive_Backup_DeleteOlder` I Delete old archive backups; `C_System_Tools_AutoArchive_Backup_File` S Archive backup file; `C_System_Tools_AutoArchive_Backup_Password` S Password; `C_System_Tools_AutoArchive_Backup_Domains (NOT in 14.3.0.16)` B Archive specified domains; `C_System_Tools_AutoArchive_IMAPArchiveSent` S Archive subfolders rename; `C_System_Tools_AutoArchive_IMAPArchiveInbox` S Archive subfolders rename; `C_System_Tools_AutoArchive_UnknownUsers` B Archive emails for unknown users. Note: Applies only for backup domains or distributed ones, as standard domains do not accept such emails.

**SMTP-Service/SMTP ETRN Download / SMTP ETRN Download** [src: SMTP-Service/SMTP ETRN Download/SMTP ETRN Download.htm]
`C_Mail_ETRN_Count (NOT in 14.3.0.16)` I Number of ETRN connections 0; `C_Mail_ETRN_Config (NOT in 14.3.0.16)` I Pointer to ETRN conn configuration; `C_Mail_ETRN_Schedule` Sch ETRN Schedule

**SMTP-Service/SMTP Filters / SMTP Filters** [src: SMTP-Service/SMTP Filters/SMTP Filters.htm]
`C_Mail_Filter_Content_Enable` B Enable Content filters 0; `C_Mail_Filter_BW_Enable` B Enable B&W lists 0; `C_Mail_Filter_RulesContentXML` S List of relayed IP addresses; `C_Mail_Filter_MaxThreads` I Number of filter threads 0

**SMTP-Service/SMTP Security / SMTP Security** [src: SMTP-Service/SMTP Security/SMTP Security.htm]
`C_Mail_Security_Relay_RelayMode` B Relay mode (0 - Open relay; 1 - Close relay); `C_Mail_Security_Relay_IPList` S List of relayed IP addresses; `C_Mail_Security_Relay_POPSMTP` B Enable POP before SMTP; `C_Mail_Security_Relay_POPSMTPInt` I POP before SMTP interval (Min); `C_Mail_Security_Relay_POPSMTPGlobal` B Enable POP before SMTP global mode; `C_Mail_Security_Relay_RejectLocalUnauth` B Reject if orig's domain is local&unauth 0; `C_Mail_Security_Protection_DNSBL` B Enable DNSBL 0; `C_Mail_Security_Protection_CloseDNSBLConn` B Close connection for DNSBL sessions 0; `C_Mail_Security_Protection_RejectrDNS` B Reject if sender's IP has no rDNS 0; `C_Mail_Security_Protection_RejectMX` B Reject if orig's domain has no MX rec 0; `C_Mail_Security_Protection_SMTPWait` I Wait before processing a new conn 0; `C_Mail_Security_Protection_LocalDomain` B Relay only if orig's domain's local 0; `C_Mail_Security_Protection_DomainIPShield` B Use Domain IP shielding 0; `C_Mail_Security_Protection_RejectSMTPAuthSender` B Reject if SMTP AUTH different from sender; `C_Mail_Security_Protection_HELOEHLO` B Require HELO/EHLO 0; `C_Mail_Security_Protection_IgnoreBlankHeloHost` B Igonore Blank Helo Host; `C_Mail_Security_Tarpit_Enable` B Enable tarpitting 0; `C_Mail_Security_Tarpit_Count` I Number of attempts; `C_Mail_Security_Tarpit_Period` I Tarpitting interval (intrusion prevention); `C_Mail_Security_Tarpit_RelayTarpit` B Tarpit relay rejected IPs 0; `CC_Mail_Security_Tarpit_BlockIP` B Block IPs that establish more than BlockIPValue connections within a minute 0; `C_Mail_Security_Tarpit_BlockIPValue` I Number of limited of connections; `C_Mail_DoNot_Tarpit_IPs` B Do not tarpit IP addresses 0; `C_Mail_Security_Tarpit_CloseConnection` B Close tarpitted connections 0; `C_Mail_Security_Tarpit_CrossSession` B Cross session processing 0; `C_Mail_Security_Tarpit_Msg_Enabled` B Tarpit message size; `C_Mail_Security_Tarpit_Msg_Value` I Tarpit message size value; `C_Mail_Security_Tarpit_Spam` B Tarpit spam; `C_Mail_Security_Tarpit_SpamScore` I Tarpit spam score (* 100); `C_Mail_Security_Tarpit_DNSBL` B Tarpit DNSBL; `C_Mail_Security_Tarpit_RSET` B Tarpit RSET; `C_Mail_Security_Tarpit_RSETCount` I Tarpit RSET count; `C_Mail_Security_Protocols_DenyESMTP` B Deny ESMTP protocol 0; `C_Mail_Security_Protocols_AllowSMTPAuth` B Allow SMTP Auth 1; `C_Mail_Security_Protocols_DenyVRFY` B Deny VRFY command 0; `C_Mail_Security_Protocols_DenyEXPN` B Deny EXPN command 0; `C_Mail_Security_Protocols_DenyTelnet` B Deny Telnet access 0

**SMTP-Service / SMTP Service** [src: SMTP-Service/SMTP Service.htm]
`C_Mail_SMTP_Delivery_UseTLSSSL` B Use YLS/SSL 0; `C_Mail_SMTP_Delivery_RetrySMTP` B Retry with SMTP when ESMTP failed; `C_Mail_SMTP_Delivery_LimitMsgSize` B Enable Max message size 0; `C_Mail_SMTP_Delivery_MaxMsgSize` I CMax message size (B); `C_Mail_SMTP_Delivery_MaxMsgSize` I Max message size (B); `C_Mail_SMTP_Delivery_MXReconnectFailure` B Deliver message via relay server when direct delivery fails; `C_Mail_SMTP_Delivery_HideIP` B Hide IP from received header; `C_Mail_SMTP_Delivery_RDNSLookup` B; `C_Mail_SMTP_Delivery_UndelivAfter` I Undeliverable after (Minutes) 0; `C_Mail_SMTP_Delivery_UndelivWarning` I Undeliverable warning (Minutes) 0; `C_Mail_SMTP_Delivery_DaemonAlias` S Mailer Daemon report alias MAILER-DAEMON; `C_Mail_SMTP_Delivery_DaemonName` S Mailer Daemon report name Mail Delivery Subsystem; `C_Mail_SMTP_Delivery_BadMail` S Bad mail address; `C_Mail_SMTP_Delivery_DoNoTruncate` B Do not truncate mailer daemon's msgs 0; `C_Mail_SMTP_Delivery_InfoToAdmin` B Send info to admin 0; `C_Mail_SMTP_Delivery_UseIncomingQueue` B Use incoming mail queue; `C_Mail_SMTP_Delivery_IncomingQueueSize` I Size of the queue (# threads); `C_Mail_SMTP_Delivery_MDAInternal` B Use MDA queue for internal delivery 0; `C_Mail_SMTP_Delivery_ReturnPath` B Add return-path; `C_Mail_SMTP_HeaderFooter_Enable` B Enable Header/Footer 0

**Schedule** [src: Schedule.htm]
`S_ForceDial` B; `S_WeekDays_Mo` B; `S_WeekDays_Tu` B; `S_WeekDays_We` B; `S_WeekDays_Th` B; `S_WeekDays_Fr` B; `S_WeekDays_Sa` B; `S_WeekDays_Su` B; `S_ScheduleType`  (stEvery, stOnce, stDisabled); `S_ScheduleWhen`  (stWeekdays, stDaysInMonth,stDisabled); `S_DaysInMonth` S; `S_OnceAt` I; `S_Every` I; `S_WholeDay` B; `S_BetweenFrom` I; `S_BetweenTo` I; `S_Backup` S

**Services** [src: Services.htm]
`C_System_Services_Firewall` B Restrict access to all services 0; `C_System_Services_BindIPAddress` S IP addresses to bind services to; `C_system_log_services_syncpush`  API for logging of Groupware Notification service. Files are saved in /logs/syncpush/

**Services / Web Service** [src: Services/3001.htm]
`C_WebService_AppMaxThreads` I Number of web service application threads

**Services / FTP Service** [src: Services/3002.htm]
`C_FTPService_Active` B Activate FTP service

**Services / GroupWare** [src: Services/3003.htm]
`C_GW_General_Disable` B Disable GW service 0; `C_GW_ProcessingMode (NOT in 14.3.0.16)` I processing mode (PM); `C_GW_ProcessingGroup` S; `C_GW_SuperUser` S; `C_GW_SuperPass` S; `C_GW_ACLNotifications` B 0  ACL notifications (folder sharing) are not sent 1  ACL notifications (folder sharing) are sent  default value

**Services / SyncML** [src: Services/3004.htm]
`C_SyncML_Push_Active (NOT in 14.3.0.16)` B Set SyncML PUSH active: 1 = Active 0 = Inactive; `C_SyncML_Push_Port (NOT in 14.3.0.16)` I Set port for SyncML PUSH; `C_SyncML_URL` S Set URL for SyncML PUSH

**Services / Welcome Message** [src: Services/3005.htm]
`C_SMSService_Active` B; `C_SMSService_RequireAuth` B

**Services / SIP Service** [src: Services/3011.htm]
`C_System_Services_SIP_Enable` B; `C_System_Services_SIP_Port` I; `C_System_Services_SIP_DebugFile` S; `C_System_Services_SIP_NoRecordRoute` B; `C_System_Services_SIP_LocalNet` S; `C_System_Services_SIP_RemoteAccessHost` S; `C_System_Services_SIP_LocalAccessHost` S; `C_System_Services_SIP_OtherProxy` S; `C_System_Services_SIP_UseOtherProxy` B; `C_System_Services_SIP_DisableAnonymousAccess` B; `C_System_Services_SIP_DisableRegistrar` B; `C_System_Services_SIP_DisableSymmetricResponseRouting` B; `C_System_Services_SIP_Calls` B; `C_System_Services_SIP_CallsFile` S; `C_System_Services_SIP_UserCalls` B; `C_System_Services_SIP_AwayPrefix (NOT in 14.3.0.16)` S; `C_System_Services_SIP_ResetPrefix (NOT in 14.3.0.16)` S; `C_System_Services_SIP_RedialPrefix (NOT in 14.3.0.16)` S; `C_System_Services_SIP_ENUM` B; `C_System_Services_SIP_SDPProxy` B; `C_System_Services_SIP_SDPRemoteAccessHost` S; `C_System_Services_SIP_Mode` I; `C_System_Services_SIP_RTPProxy` I; `C_System_Services_SIP_RTPStart` I; `C_System_Services_SIP_RTPMax` I; `C_System_Services_SIP_MaxCalls` I; `C_System_Services_SIP_DNSEnabled` B; `C_System_Services_SIP_AccessGroup` S; `C_System_Services_SIP_SSLPort` I; `C_System_Services_SIP_List` S; `C_System_Services_SIP_Grant` B; `C_System_Services_SIP_DisableRTPProxy (NOT in 14.3.0.16)` B; `C_System_Services_SIP_ContactExpires` I; `C_System_Services_SIP_RTPDumpFlags (NOT in 14.3.0.16)` I Decide if a call would be stored as WAV or MP3

**Services/Instant-Messaging / General** [src: Services/Instant-Messaging/3007.htm]
`C_IM_General_Disable` B Disable IM service 0; `C_IM_General_Redirectunknown (NOT in 14.3.0.16)` B Redirect unknown domain to local domain 0; `C_IM_General_Anonymous (NOT in 14.3.0.16)` B Enable Anonymousserver to server communication 0; `C_IM_General_FileTransfer (NOT in 14.3.0.16)` B Enable Server file transfer 0; `C_IM_General_AccountRegistration (NOT in 14.3.0.16)` B Enable Account registration 0; `C_IM_General_ServerOSReport (NOT in 14.3.0.16)` B Enable Server OS report 0; `C_IM_ProcessingMode (NOT in 14.3.0.16)` I processing mode (PM); `C_IM_ProcessingGroup` S; `C_IM_EmailTransportNode (NOT in 14.3.0.16)` S; `C_IM_SocksServerIP` S

**Services/Instant-Messaging / Archive / History** [src: Services/Instant-Messaging/3010.htm]
`C_IM_Archive_Enable (NOT in 14.3.0.16)` B Enable IM archive; `C_IM_Archive_DeleteAfter (NOT in 14.3.0.16)` I Delete IM archive after (Days); `C_IM_Presence_History (NOT in 14.3.0.16)` B; `C_IM_Presence_HistoryDelete (NOT in 14.3.0.16)` I

**Statistics** [src: Statistics.htm]
`ST_Time` I Unix time; `ST_ServerOut` I kB; `ST_ServerIn` I kB; `ST_ClientOut` I kB; `ST_ClientIn` I kB; `ST_Server` I; `ST_ServerPeak` I; `ST_Client` I; `ST_ClientPeak` I; `ST_ServerConns` I; `ST_PeakWorkingSetSize` I; `ST_PageFileUsage` I; `ST_WorkingSetSize` I; `ST_RunningTime` I; `ST_SMTP_MessageOut` I; `ST_SMTP_MessageIn` I; `ST_SMTP_MessageFailed` I; `ST_SMTP_FailedGL` I; `ST_SMTP_FailedVirus` I; `ST_SMTP_FailedCF` I; `ST_SMTP_FailedStaticFilter` I; `ST_SMTP_FailedFilter` I; `ST_SMTP_FailedRBL` I; `ST_SMTP_FailedTarpit` I; `ST_SMTP_FailedSpam` I; `ST_SMTP_FailedSpamQuarantine` I; `ST_SMTP_FailedSpamRefused` I; `ST_SIP_PacketsIn` I; `ST_SIP_PacketsOut` I; `ST_SIP_RTPPacketsIn` I; `ST_SIP_RTPPacketsOut` I

**System / System Internet Connection** [src: System/2965.htm]
`C_System_Conn_Type` I Connection mode 0 - Network connection 1 - Dial-up 2 - Dial-up on demand router; `C_System_Conn_UpName` S Connection name; `C_System_Conn_UpUsername` S Username; `C_System_Conn_UpPassword` S Password; `C_System_Conn_UpHangUpAfter` I Hang up after (sec); `C_System_Conn_UpOlderthan` I COnnect if msg waits for more than (Min); `C_System_Conn_DialOnDemandExceed` I Connect if number of msgs exceeds; `C_System_Conn_DialOnDemandHeader` B Connect if message with this header; `C_System_Conn_Schedule`  Schedule Connection schedule; `C_System_Conn_GlobalSchedule`  Schedule Global schedule

**System / System Advanced** [src: System/2967.htm]
`C_System_Adv_Protocols_SessionTimeOut` I Session timeout 300; `C_System_Adv_Protocols_ResponseDelay` I Protocol response delay 0; `C_System_Adv_Protocols_MaxBadCommands` I Max number of bad commands 8; `C_System_Adv_Protocols_BackLog` I Listen back logs 5; `C_System_Adv_Protocols_DNSTimeout` I DNS Timeout 5; `C_System_Adv_Protocols_DNSCache` B Use DNS smart cache 1; `C_System_Adv_Protocols_DNSRetry` I DNS retries 1; `C_System_Adv_Protocols_DNSCacheLimit` I DNS cache items limit 128; `C_System_Adv_Protocols_IMAPTimeout` I IMAP timeout; `C_System_Adv_Ext_DisableSSLTLS` B Disable SSL/TLS 1; `C_System_Adv_Ext_EnableIPv6` B Enable IPv6 Protocol 0; `C_System_Adv_Ext_ChangePassServer` B Enable Change password server 0; `C_System_Adv_Ext_DaytimeServer` B Enable Daytime server 0; `C_System_Adv_Ext_DayTimePort` I Daytime port; `C_System_Adv_Ext_DisableMultiCPU` B Disable Multiple CPU 1; `C_System_Adv_Ext_SNMPServer` B Enable SNMP server; `C_System_Adv_Ext_SNMPPort` I SNMP port; `C_System_Adv_Ext_SocksServer (NOT in 14.3.0.16)` B Enable Socks server; `C_System_Adv_Ext_SocksPort (NOT in 14.3.0.16)` I Socks port; `C_System_Adv_Ext_SSLServerMethod` I Supported Server SSL Protocol 0 Default (currently the same as 6, but will be increased in the future according to the actual security trends) 1 Deprecated (the same as 3) 2 Deprecated (the same as 3) 3 Supports SSL3 and newer (SSL3,TLS1,TLS1.1.TLS1.2) 4 Supports TLS1 and newer (TLS1,TLS1.1.TLS1.2) 5 Supports TLS1.1 and newer (TLS1.1.TLS1.2) 6 Supports TLS1.2 and newer (TLS1.2) 7 Same as 6 but TLS1.3 will be disabled (required for client renegotiation for HTTP service and - requires client certificate); `C_System_Adv_Ext_SSLClientMethod` I Supported Client SSL Protocol 0 Default (currently the same as 6, but will be increased in the future according to the actual security trends) 1 Deprecated (the same as 3) 2 Deprecated (the same as 3) 3 Supports SSL3 and newer (SSL3,TLS1,TLS1.1.TLS1.2) (Client will send out TLSv1 client hello messages including extensions and will indicate that it also understands TLSv1.1, TLSv1.2 and permits a fallback to SSLv3) 4 Supports TLS1 and newer (TLS1,TLS1.1.TLS1.2) (Client will send out TLSv1 client hello messages including extensions and will indicate that it also understands TLSv1.1, TLSv1.2) 5 Supports TLS1.1 and newer (TLS1.1.TLS1.2) (Client will send out TLSv1.1 client hello messages including extensions and will indicate that it also understands TLSv1.2) 6 Supports TLS1.2 and newer (TLS1.2) (Client will send out TLSv1.2 client hello messages) - same as 5), Same as 6 but TLS1.3 will be disabled

**System / System Active Directory** [src: System/System Active Directory.htm]
`C_System_ADSyncLogType` I AD synchronization logging level. 0 – none, 1 – debug, 2 – summary, 3 – debug & summary.; `C_System_ADSyncIgnoreSearchError` B If AD synchronization search returns error, but still some data returned, by default (false), synchronization does not perform any delete operation. Set to true, delete operations are enabled fro these cases.; `C_System_ADSyncMaxDeleteThreshold` I If set to value greater than 0 (zero), AD synchronization does not perform any account delete, if the number should exceed this value.; `C_System_ADSyncDisableVCardSync` I This variable disables personal data synchronization from AD, only accounts are then synchronized from AD.; `C_System_ADSyncPageSize` I This variable enables page size settings. Page size can be set: -1 - no paging when fetching data from AD 0 - default page size apply (500 items) any other value - requested page size

**System/System-Logging / General** [src: System/System-Logging/2949.htm]
`C_System_Logging_General_AppendFiles` B Append logs to files 1; `C_System_Logging_General_DeleteOlder` I Delete logs after (Days) 7; `C_System_Logging_General_Archive` B; `C_System_Logging_General_ArchiveTo` S; `C_System_Logging_General_LogCache` I Logging cache (B) 0; `C_System_Logging_General_LogRotation` I Size of the log file (kB) 0; `C_System_Logging_General_SystemLogFunction` B Send logs to system log function 0; `C_System_Logging_Syslog_Active` B Send logs to server 0; `C_System_Logging_Syslog_Server` S Syslog server name; `C_System_Logging_Syslog_Facility` I Allows to select syslog server index of Local facility used for logging. Allowed values are 0-7, default value is set 7.; `C_System_Logging_General_EnableODBCLog` B Enable ODBC logging; `C_System_Logging_General_ODBCLogConn` S ODBC logging connection; `C_System_Logging_General_LogTimeFormat` I Log time format 0 - sltfTime 1 - sltfScientific 2 - sltfRFC822; `C_System_Sessions_DisableHistory` B Disable session history

**System/System-Logging / Services** [src: System/System-Logging/2950.htm]
`C_System_Log_Services_SMTP` log level (LL); `C_System_Log_Services_POP3` log level (LL); `C_System_Log_Services_IMAP` log level (LL); `C_System_Log_Services_IM` log level (LL); `C_System_Log_Services_GW` log level (LL); `C_System_Log_Services_Control` log level (LL); `C_System_Log_Services_FTP` log level (LL); `C_System_Log_Services_LDAP` log level (LL); `C_System_Log_Services_AV` log level (LL); `C_System_Log_Services_AS` log level (LL); `C_System_Log_Services_SIP` log level (LL); `C_System_Log_Services_SMS` log level (LL); `C_System_Log_Services_SyncMLPush (NOT in 14.3.0.16)` log level (LL); `C_System_Log_MailQueue` B Debug logging - internal usage only

**System/System-Services / SMTP Service** [src: System/System-Services/2939.htm]
`C_System_Services_SMTP_Port` I SMTP service port 25; `C_System_Services_SMTP_SSLPort` I SMTP service SSL port 465; `C_System_Services_SMTP_AltPort` I SMTP service alternative port 366; `C_System_Services_SMTP_Traffic` B Enable SMTP traffic logs 1; `C_System_Services_SMTP_IPList` S IP list; `C_System_Services_SMTP_AccessMode` B access mode 0 - Deny 1 - Grant; `C_System_Services_SMTP_ThreadCache` I SMTP service Thread cache 40; `C_System_Services_SMTP_MonitorData` I traffic monitor; `C_System_Services_SMTP_MonitorConn` I conn monitor; `C_System_Services_SMTP_MaxInConn` I max Incoming conns 256; `C_System_Services_SMTP_MaxOutConn` I max Outgoing conns 256; `C_System_Services_SMTP_Bandwidth` I bandwidth (kB/s) 0

**System/System-Services / POP3 Service** [src: System/System-Services/2940.htm]
`C_System_Services_POP3_Port` I POP3 service port 110; `C_System_Services_POP3_SSLPort` I POP3 service SSL port 995; `C_System_Services_POP3_Traffic` B Enable SMTP traffic logs 1; `C_System_Services_POP3_IPList` S IP list; `C_System_Services_POP3_Accessmode` B access mode 0 0 - Deny 1 - Grant; `C_System_Services_POP3_ThreadCache` I POP3 service thread cache 40; `C_System_Services_POP3_MaxInConn` I max Incoming conns 256; `C_System_Services_POP3_MaxOutConn` I max Outgoing conns 1; `C_System_Services_POP3_Bandwidth` I bandwidth (kb/s) 0; `C_System_Services_POP3_MonitorData` I traffic monitor; `C_System_Services_POP3_MonitorConn` I conn monitor

**System/System-Services / IMAP Service** [src: System/System-Services/2941.htm]
`C_System_Services_IMAP_Port` I IMAP service port 143; `C_System_Services_IMAP_SSLPort` I IMAP service SSL port 993; `C_System_Services_IMAP_Traffic` B Enable IMAP traffic logs 1; `C_System_Services_IMAP_ThreadCache` I IMAP service thread cache 40; `C_System_Services_IMAP_MaxInConn` I max Incoming conns 256; `C_System_Services_IMAP_MaxOutConn` I max Outgoing conns 1; `C_System_Services_IMAP_Bandwidth` I bandwidth (kB/s) 0; `C_System_Services_IMAP_IPList` S IP list; `C_System_Services_IMAP_Accessmode` B access mode 0; `C_System_Services_IMAP_MonitorData` I traffic monitor; `C_System_Services_IMAP_MonitorConn` I conn monitor; `C_System_Services_IMAP_FileNameFlags` B

**System/System-Services / Web / Control Service** [src: System/System-Services/2942.htm]
`C_System_Services_Control_Port` I Control service port 32000; `C_System_Services_Control_SSLPort` I Control service SSL port 32001; `C_System_Services_Control_Traffic` B Enable Control traffic logs 1; `C_System_Services_Control_IPList` S IP list; `C_System_Services_Control_AccessMode` B access mode 0 - Deny 1 - Grant; `C_System_Services_Control_ThreadCache` I Control service Thread cache 40; `C_System_Services_Control_MaxInConn` I max Incoming conns 256; `C_System_Services_Control_Bandwidth` I bandwidth (kB/s) 0; `C_System_Services_Control_MonitorData` I traffic monitor; `C_System_Services_Control_MonitorConn` I conn monitor

**System/System-Services / FTP Service** [src: System/System-Services/2943.htm]
`C_System_Services_FTP_Port` I FTP service port 21; `C_System_Services_FTP_SSLPort` I FTP service SSL port 990; `C_System_Services_FTP_Traffic` B Enable FTP traffic logs 1; `C_System_Services_FTP_IPList` S IP list; `C_System_Services_FTP_AccessMode` B access mode 0  Deny 1 - Grant; `C_System_Services_FTP_ThreadCache` I Service thread cache 40; `C_System_Services_FTP_MaxInConn` I max Incoming conns 256; `C_System_Services_FTP_MaxOutConn` I max Outgoing conns 256; `C_System_Services_FTP_Bandwidth` I bandwidth (kB/s) 0; `C_System_Services_FTP_MonitorData` I traffic monitor; `C_System_Services_FTP_MonitorConn` I conn monitor

**System/System-Services / GroupWare Service** [src: System/System-Services/2944.htm]
`C_System_Services_GW_Port` I GW service port 5229; `C_System_Services_GW_Traffic` B Enable GW traffic logs 1; `C_System_Services_GW_IPList` S IP list; `C_System_Services_GW_AccessMode` B access mode 0 - Deny 1 - Grant; `C_System_Services_GW_ThreadCache` I GW service Thread cache 40; `C_System_Services_GW_MaxInConn` I max Incoming conns 256; `C_System_Services_GW_Bandwidth` I bandwidth (kB/s) 0; `C_System_Services_GW_MonitorData` I traffic monitor; `C_System_Services_GW_MonitorConn` I conn monitor; `C_System_Services_SyncML_AccessMode (NOT in 14.3.0.16)` B access mode 0; `C_System_Services_SyncML_AccessGroup (NOT in 14.3.0.16)` S

**System/System-Services / Instant Messaging Service** [src: System/System-Services/2945.htm]
`C_System_Services_IM_Port` I IM service port 5222; `C_System_Services_IM_SSLPort` I IM service SSL port 5223; `C_System_Services_IM_AltPort` I IM service alternative port 5269; `C_System_Services_IM_Traffic` B Enable IM traffic logs 1; `C_System_Services_IM_IPList` S List of Granted?Denied IPs; `C_System_Services_IM_AccessMode` B access mode 0 - Deny 1 - Grant; `C_System_Services_IM_ThreadCache` I Service thread cache 40; `C_System_Services_IM_MaxInConn` I max Incoming conns 256; `C_System_Services_IM_Bandwidth` I bandwidth (kB/s) 0; `C_System_Services_IM_MonitorData` I traffic monitor; `C_System_Services_IM_MonitorConn` I conn monitor

**System/System-Services / LDAP Service** [src: System/System-Services/2947.htm]
`C_System_Services_LDAP_Enable` B Enable LDAP service 0; `C_System_Services_LDAP_Port` I LDAP service port 389; `C_System_Services_LDAP_SSLPort` I LDAP service SSL port 636; `C_System_Services_LDAP_MaxInConn` I max Incoming conns 256; `C_System_Services_LDAP_Bandwidth` I bandwidth (kB/s) 0

**System/System-Storage / Accounts** [src: System/System-Storage/2961.htm]
`C_System_Storage_Accounts_StorageMode (NOT in 14.3.0.16)` I (stProfessional, stFileSystem, stODBC) 1 Accounts storage mode 0 - Professional file system 1 - Standard file system 2 - ODBC; `C_System_Storage_Accounts_ProModeCache` I Professional file system memory cache 10; `C_System_Storage_Accounts_ODBCConnString` S ODBC connection string; `C_System_Storage_Accounts_ODBCMultithread` B Use Multithreaded ODBC 0; `C_System_Storage_Accounts_ODBCMaxThreads` I

**System/System-Storage / Directories** [src: System/System-Storage/2962.htm]
`C_System_Storage_Dir_MailPath` S Path to mail folder; `C_System_Storage_Dir_TempPath` S Path to temp folder; `C_System_Storage_Dir_LogPath` S Path to log folder; `C_System_Storage_Mailbox_UseSorting` B Enables mailbox path alphabetical sorting; `C_System_Storage_Mailbox_PrefixLen` I Number of characters from alias to prefix

**System/System-Storage / Load Balancing** [src: System/System-Storage/2963.htm]
`C_System_Storage_LB_ServerID` S Server ID; `C_System_Storage_LB_AutoCheckConfig` B Periodically check if settings have been changed and auto-reloaded 0; `C_System_MySQLDefaultCharset` S Default charset for direct mysql client library - as of v5 the default is latin1 so this needs to be changed to utf8

**System/System-Tools / System Backup Tool** [src: System/System-Tools/2951.htm]
`C_System_Tools_AutoBackup_Enable` B Enable Auto backup 0; `C_System_Tools_AutoBackup_BackupTo` S Path to backup file; `C_System_Tools_AutoBackup_Password` S Password; `C_System_Tools_AutoBackup_Schedule`  Schedule Auto backup Schedule; `C_System_Tools_AutoBackup_DeleteAfter` I Delete backup file after (Days); `C_System_Tools_IncludeMailDir` B Include mail folder settings to backup 0; `C_System_Tools_ExcludeLicense` B Do not include license to backup file 0; `C_System_Tools_Backup_Emails` B Backup emails; `C_System_Tools_Backup_SkipLarger` I Skip emails larger (MB); `C_System_Tools_Backup_SkipOlder` I Skip emails older (Days); `C_System_Tools_Backup_Dirs` S Additional directories to backup; `C_System_Tools_Backup_Logs` B Backup logs

**System/System-Tools / Server Watchdog Tool** [src: System/System-Tools/2952.htm]
`C_System_Tools_WatchDog_SMTP` B Enable Watchdog for SMTP 0; `C_System_Tools_WatchDog_POP3` B Enable Watchdog for POP3 0; `C_System_Tools_WatchDog_IM` B Enable Watchdog for IM 0; `C_System_Tools_Watchdog_GW` B Enable Watchdog for GW 0; `C_System_Tools_Watchdog_Control` B Enable Watchdog for Control 0; `C_System_Tools_Watchdog_Int` I Watchdog Interval

**System/System-Tools / System Monitor Tool** [src: System/System-Tools/2953.htm]
`C_System_Tools_Monitor_Enable` B Enable System monitor 0; `C_System_Tools_Monitor_ReportAddress` S Disk monitor report address; `C_System_Tools_Monitor_FreeMem` I Alert if free memory drops below (kB) 0; `C_System_Tools_Monitor_DiskSize` I Alert if free disk space drops below (MB) 0; `C_System_Tools_Monitor_CPUUsagePerc` I CPU utilization threshold (%) 0; `C_System_Tools_Monitor_CPUUsagePeriod` I Alert if CPU usage exceeds threshold for (Min) 0

**System/System-Tools / Remote Server Watchdog Tool** [src: System/System-Tools/2955.htm]
`C_System_Tools_RemoteServer_Enable` B Enable Remote server watchdog 0; `C_System_Tools_RemoteServer_MoreThan` I Server is down if unreachable for (Min) 0; `C_System_Tools_RemoteServer_Email` S Report Email address; `C_System_Tools_RemoteServer_Schedule`  Schedule Remote Server Watchdog Schedule; `C_System_Tools_RemoteServer_NotifyAgain` B Notify when server is back online 0

**System/System-Tools / TCP/IP Tunnel Tool** [src: System/System-Tools/2956.htm]
`C_System_Tools_Tunnel_Enable` B Enable TCP/IP tunnel 0

**System/System-Tools / Server Migration Tool** [src: System/System-Tools/2957.htm]
`C_System_Tools_Migration_Active` B Enable Migration 0; `C_System_Tools_Migration_Server` S Migration source host; `C_System_Tools_Migration_MigrateService` I Migration service 0 - Both 1 - POP3 2 - IMAP; `C_System_Tools_Migration_InfoAccount` S Migration account; `C_System_Tools_Migration_LogFile` S Path to log file; `C_System_Tools_Migration_MessageProcessType` I Access mode 0 - Standard 1 - Extended alias resolving 2 - Username; `C_System_Tools_Migration_NoXEnvelopeTo` B Do not use X-Envelope-To header 0; `C_System_Tools_Migration_NoReceived` B Do not process received header 0; `C_System_Tools_Migration_MultiDomain` B Multidomain migration 0

**System/System-Tools / Statistics** [src: System/System-Tools/2958.htm]
`C_System_Tools_Migration_Stat_Start` I Unix time of start; `C_System_Tools_Migration_Stat_TotalUsers` I Total number of migrated mailboxes; `C_System_Tools_Migration_Stat_Users` I Number of migrated mailboxes; `C_System_Tools_Migration_Stat_Aliases` I Number of migrated aliases; `C_System_Tools_Migration_Stat_Messages` I Number of messages migrated; `C_System_Tools_Migration_Stat_Last` I Unix time of last migrated mailbox; `C_System_Tools_Migration_Stat_Errors` I Number of migration errors

**Validation** [src: Validation.htm]
`V_Account_PassPolicy`

## Not in the official variable pages, present on 14.3.0.16
`c_accounts_policies_pass_upperalpha` (int, number of uppercase characters). For any other missing name look in `property-catalog.txt`.
