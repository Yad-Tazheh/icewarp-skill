# IceWarp 14.3 databases (schema only; no row was read)

Contents: 0. State changed during the study: check which engine is live first | 1. Connection settings | 2. Databases and tables | 3. Appendix: full column lists (`*` = primary key)

Labels: table/column names and file paths are **observed**; purposes, relations and owners are **inferred from names** unless marked.

## 0. State changed during the study: check which engine is live first
- **[obs] The studied server was moved from SQLite to an external MySQL/MariaDB during the study.** Logs: `logs/migration/mig_YYYYMMDD_HHNNSS_{Storage,ChallengeResponse,GroupWare,DirectoryCache,ActiveSync,Antispam Reports,Webclient}.log`.
- After it, 16 established connections to 3306 from `cal` 5, `pop3` 4, `control` 3, `im` 2, `smtp` 2 (snapshot; PHP may add more).
- The old SQLite files stay on disk and go stale. `control`/`cal` still held some of them open (`accounts.db`, `directorycache.db`, `antispam.db`, `groupwarev2.db`) in processes started before the migration. **Do not read them as current data.**
- Check: `tool.sh get system c_system_storage_accounts_odbcconnstring_real` (ends `;7;3` SQLite, `;3;2` MySQL). The value holds the DB password: mask it.

## 1. Connection settings
Format `database;user;password;host;DRIVER;SYNTAX`. SQLite `path;;;;7;3`, MySQL `name;user;pass;host;3;2`. [file: `scripts/wizard/db_sqlite.sh`, `db_mysql.sh`; `webmail/client/inc/obj_dashboard.js` treats field 6 = 3 as SQLite and disables TeamChat]
| Data | Property | Env override (name in binary) |
|---|---|---|
| accounts | `c_system_storage_accounts_odbcconnstring` | `IW_DB_STORAGE` |
| groupware | `c_gw_connectionstring` | `IW_DB_GW` |
| anti-spam / challenge | `c_as_challenge_connectionstring` | `IW_DB_AS` |
| directory cache | `c_accounts_global_accounts_directorycacheconnectionstring` | `IW_DB_DIRCACHE` |
| ActiveSync | `c_activesync_dbconnection` (PDO style `sqlite:`/`mysql:`) | `IW_DB_EAS` |
| spam reports | `c_as_spamreportsdbconn` (PDO; empty = sqlite) | `IW_DB_REPORTS` |
| WebClient cache | `c_webmail_dbconnection`; also `dbconn,dbuser,dbpass,dbsyntax` in `config/_webmail/server.xml`; per domain `D_WC_DB_Conn` column | `IW_DB_WC` |
| SQL/ODBC logging | `c_system_logging_general_odbclogconn` | `IW_DB_LOGS` |
| statistics | `c_system_tools_wcstatistics_connectionstring` (empty = sqlite) | - |
`*_real` read-only properties show the effective value; their help says it is calculated from env variable + setting for `IW_DB_STORAGE` and `IW_DB_LOGS`. The other env-to-property pairs in the table, and env overriding the setting, are inferred from names. Each env var also has an `_UPGRADE` variant. Backup targets `c_system_tools_backup_db_{accounts,gw,as,directorycache}` stay SQLite files in `backup/`.
Tuning: `c_system_storage_accounts_odbcmultithread=1`, `..._odbcmaxthreads=20`. SQL log `c_system_sqllogtype` 0 none, 1 all, 2 failed only, 3 connection maintenance.

## 2. Databases and tables
Columns below from the SQLite files (opened `mode=ro&immutable=1`); the MySQL schema should be the same logical one [inf, not verified]. Most have `MetaData(item_key,item_value)` (not `sync.db` or `reports.db`).

### accounts (`config/accounts.db`, ~190 KB) - all daemons + PHP
| Table | Key columns | Purpose |
|---|---|---|
| `Users` | `U_ID*`, `U_Alias`, `U_Domain`, `U_Type`, `U_Name`, `U_Mailbox`, `U_MailboxPath`, `U_AccountDisabled`, `U_AccountType`, `U_Admin`, `U_DomainAdmin`, `U_Password`, `U_AuthMode`, `U_MaxBoxSize`, `U_ForwardTo`, `U_AVScan`, `U_LastPasswordChanged`, `U_Created`, `G_*` (group) | accounts, groups, lists, resources (by `U_Type`) |
| `Aliases` | `A_Alias*`,`A_Domain*`,`A_UserID` -> Users.U_ID | aliases |
| `Domains` | `D_ID*`,`D_Domain` (unique),`D_DomainType`,`D_AdminEmail`,`D_UnknownUsersForward*`,`D_DiskQuota`,`D_UserNumber`,`D_Expires*`,`D_AntiSpamTresholds`,`D_WC_DB_Conn`,`D_SmartDiscover_JSON`,`D_Tenant_ID`,`D_ParentDomain_ID` | domains; `Users.U_Domain` relates by name |
| `UserAccess` | `UA_U_ID*`,`UA_LastSent/Received/Login/IP`,`UA_LastPOPIMAP*` | last activity |
| `Logins` | `LO_ID*`,`LO_Value`,`LO_Expiration`,`LO_User_ID` | login tokens |
| `apisessions` | `apisess_id*`,`_email`,`_is_persistent`,`_is_gateway*`,`_lastack`,`_pwd` | admin RPC sessions |
| `APIToken` | `TokHash*`,`Tok_User_ID`,`TokExpiration` | API tokens |
| `OauthClients`, `OauthAuthorizations`, `OauthTokens`, `OauthRefreshTokens` | OC_/OA_/OT_/ORT_ | OAuth provider |
| `ADSync`, `GeneralSync` | `AD_UID*`,`AD_GUID`, timestamps | directory sync state |
| `TeamChatPush` | `TP_UID*`,`TpApp*`,`TpDevice*`,`TpCipher` | mobile push registrations |
| `RecentCalls` | `RC_ID*`,`RC_User_ID`,`RC_RoomID` | call history |
Edit accounts only through tool.sh / API, never by SQL.

### groupware (`calendar/groupwarev2.db`, ~6 MB; `groupware.db` = old v1, see `logs/gwv2migrate.log`; template `calendar/default/db/`) - owner `cal`
| Tables | Purpose; relations |
|---|---|
| `EventOwner(OWN_ID*,OWN_Email,OwnTZID,..)` | one per user |
| `EventGroup(GRP_ID*,GRPOWN_ID,GrpTitle,..)` | groupware account; -> owner |
| `Folders(FDR_ID*,FDRGRP_ID*,FDR_PARENT,FdrType,FdrDisplay,..)`, `FolderRights(FRTFDR_ID,FRTGRP_ID,FrtEmail,FrtRight)` | folders + ACL (TeamChat rooms are folders) |
| `Event(EVN_ID*,EVNGRP_ID,EVNOWN_ID,EVNRCR_ID,EvnFolder,EvnType,EvnStart*/End*,EvnTitle,EvnNote,EvnUID,Evn_Deleted,..)` + `EventContact` (attendees), `EventRecurrence`, `EventException`, `EventReminder`, `EventHoliday` | events, tasks, notes, journals, files (by `EvnType`) |
| `EventChat` (same columns as Event) + `TeamChatThread`, `TeamChatOwnerChannel`, `TeamChatOwnerThread`, `GlobalEventPin`, `EventPin`, `EventMyMention`, `EventMyReaction`, `ChatRoster`, `ChatBinding` | chat messages and state |
| `ContactItem(ITM_ID*,ITMGRP_ID,..)` + `ContactLocation(LCTITM_ID,..)` | contacts |
| `ItemAttr`, `ItemAttrData`, `Tags`, `TagLinks` | attachments/custom data, tags |
| `Conference`, `OnlineDocumentEditing`, `DocumentEditing{Permission,Status}` | meetings, shared editing |
| `Tickets(TCK_ID*,Tck_Params,..)` | one-time download/share tickets |
| `Teamchat{Plugin,PluginSubscription,PluginUserConfig}` | bots/plugins |

### directory cache (`config/directorycache.db`, ~50 KB) - `control`
`DirectoryCacheRoots(root_id,root_path)`, `DirectoryCache(root_id,search_path,dirname,depth,ownsize,owncount,childrensize,..)` (mailbox sizes/quota), `DirectoryCacheSchedule`, `DirectoryCacheJournal` (rebuild runs), `AccountCacheJournals`.

### anti-spam (`spam/antispam.db`, ~25 KB; template `spam/default/db/`) - `control`, `smtp`
`Senders(SndEmail,SndAuthorized,SndOwner,SndDomain,SndIP,SndSubject,SndFolder,SndCreatedOn/At,SndWord)` (white/black/quarantine list), `IPs` (greylisting [inf]), `Tarpit(tarpitIP*,tarpitReason,tarpitExpireDate)`, `dmarc_reports`, `dmarc_aggregate_reports`.
`spam/spam.db` (~650 KB) is **not** SQLite (own format; reference/Bayes base [inf]).

### spam reports (`spam/reports/reports.db`) - PHP `html/reports`
`report`, `spam`, `quarantine` (`itm_report_id` -> report.id), `admin`, `spam_admin`, `quarantine_admin`, `challenge_metadata`.

### ActiveSync (`calendar/activesync/db/sync.db`, ~70 KB) - PHP activesync
`devices(device_id*,user_id,type,model,os,access_level,remote_wipe,protocol_version,last_sync,synckey,..)`, `folders(device_id*,folder_id*,merak_id,gw_id,synckey,..)`, `items(device_id*,folder_id*,item_id*,..)`, `dummy_folders`, `push`, `provisions(domain,user,device,provision)`, `rules(rule_id*,..)` (device access rules), `sms_gateways`, `p_internals`, `d_internals`.

### WebClient cache (per user `cache.db` under the user's `~webmail` folder [inf from `sqlite:%WMUSERPATH%cache.db`]; MB to tens of MB each) - PHP webmail
`folder(folder_id*,parent_folder_id,account_id,name,path,uid_validity,messages,unseen,..)`, `item(item_id*,folder_id,message_id,header_*,subject,body,flags,msg_file,taglist,..)`, `snoozed_item`, `wm_metadata`. A cache of the IMAP store. It contains message text.

No separate IM database file was found. The groupware DB has `ChatRoster`/`ChatBinding` and TeamChat tables; whether classic XMPP rosters are there or in files (`roster.dat`) is not settled.

## 3. Appendix: full column lists (`*` = primary key)
Skipped: groupware v1 and default copies, default antispam template.


### config/directorycache.db
```
AccountCacheJournals: record_id*,change_timestamp,domain,alias,operation
DirectoryCache: root_id*,search_path*,dirname,depth,ownsize,owncount,ownmails,childrensize,childrencount,childrenmails,flags
DirectoryCacheJournal: start_timestamp*,full_path,end_timestamp,sleeptime,safetime,totalcount,totaldirs,permiles,last_path,reason,result
DirectoryCacheRoots: root_id*,root_path
DirectoryCacheSchedule: full_path,reason
MetaData: item_key,item_value
```

### config/accounts.db
```
ADSync: AD_UID*,AD_GUID,AD_ADTimeStamp,AD_GWTimeStamp,AD_PreviousEmail,AD_PreviousAliases,AD_PreviousClusterDomain
APIToken: TokHash*,Tok_User_ID,TokExpiration,TokMetaData,TokIsExternal
Aliases: A_Alias*,A_Domain*,A_UserID
Domains: D_ID*,D_Domain,D_IP,D_Set,D_Description,D_DiskQuota,D_OtherAccess,D_Flags,D_AccountNumber,D_DomainType,D_DomainTo,D_PostMaster,D_AdminEmail,D_UnknownUsersForward,D_UnknownUsersForwardTo,D_IM,D_Calendar,D_ChallengeResponse,D_MIAS,D_DisableAllUsers,D_UserMailbox,D_UserMB,D_UserNumber,D_UserMsg,D_InfoToAdmin,D_NumberLimit,D_VolumeLimit,D_Expires,D_ExpiresOn,D_Notify,D_NotifyBefore,D_DeleteExpired,D_Hostname,D_FolderPath,D_VerifyType,D_MingerPassword,D_EditCounter,D_LastChange,D_ABQStatus,D_AntiSpamTresholds,D_GroupMaxMessageSize,D_GroupAccountSize,D_SpamDeleteOlder,D_AutoArchiveCustom_Enable,D_AutoArchiveCustom_DoNotSpam,D_AutoArchiveCustom_RSS,D_AutoArchiveCustom_IMAPArchive,D_AutoArchiveCustom_IMAPArchiveName,D_AutoArchiveCustom_Outgoing,D_AutoArchiveCustom_DeleteOlder,D_AutoArchiveCustom_ForwardArchive,D_FreeBusy_Disabled,D_PlanID,D_Saas_Plan_Account_Limits,D_Server_Language,D_BaseAutoArchivePath,D_WC_DB_Conn,D_Tenant_ID,D_Domain_ID,D_ParentDomain_ID,D_SmartDiscover_JSON
GeneralSync: AD_UID*,AD_GUID,AD_ADTimeStamp,AD_GWTimeStamp,AD_PreviousEmail,AD_PreviousAliases,AD_PreviousClusterDomain
Logins: LO_ID*,LO_Value,LO_Expiration,LO_User_ID,LO_Data
MetaData: item_key,item_value
OauthAuthorizations: OA_ID*,OA_User_ID,OA_Client_ID,OA_Description,OA_Create_date,OA_Scopes
OauthClients: OC_ID*,OC_Client_ID,OC_Name,OC_Description,OC_Redirect_Uri,OC_Secret,OC_Type
OauthRefreshTokens: ORT_ID*,ORT_Value,ORT_Authorization_ID,ORT_Expiration
OauthTokens: OT_ID*,OT_Value,OT_Refresh_ID,OT_Expiration,OT_Scopes
RecentCalls: RC_ID*,RC_RoomID,RC_ConfURL,RC_User_ID,RC_Direction,RC_Timestamp,RC_Participants,RC_Status,RC_Duration
TeamChatPush: TP_UID*,TpType,TpApp*,TpDevice*,TpSound,TpMessagePreview,TpBadge,TpKey,TpCipher,TpImei,TpScope,TpLastUsed
UserAccess: UA_U_ID*,UA_LastSent,UA_LastReceived,UA_LastLogin,UA_LastPOPIMAPLogin,UA_LastIP,UA_LastPOPIMAPIP
Users: U_Type,U_ID*,U_Alias,U_Domain,U_AntiSpamIndex,U_Name,U_Mailbox,U_AccountDisabled,U_AccountValid,U_AccountValidTill,U_AllowRemote,U_ValidityReport,U_ValidityReportDays,U_AuthMode,U_AccountType,U_IMAPMailbox,U_DontShowMessagesSize,U_AVScan,U_AnyPassword,U_ETRN,U_DeleteExpire,U_NULL,U_Password,U_AuthModeValue,U_IASCustom,U_DomainAdmin,U_MailboxPath,U_Admin,U_MaxBox,U_MaxBoxSize,U_RespondOnlyIfToMe,U_Respond,U_ServicesAccess,U_UseRemoteAddress,U_ForwardTo,U_RespondWith,U_MailIn,U_MailOut,U_ValidReport,U_DeleteOlder,U_DeleteOlderDays,U_ForwardOlder,U_ForwardOlderDays,U_ForceFromAddress,U_ForwardOlderTo,U_RemoteAddress,U_NoMailList,U_NumberSendLimit,U_MegabyteSendLimit,U_InboxCountLimit,U_NoPasswordExpiration,G_ServiceAccess,G_HABFolderName,U_ABQStatus,U_IsGuestAccount,U_PlanID,U_POP3_IgnoreOlderThan,U_MaxMailSize,U_AutoArchivePath,G_MaxMessageSize,G_AccountSize,G_LimitAccountSize,U_EnableOutgoingBulkMessages,U_SpamDeleteOlder,G_GroupwareDL,U_DisableYodaIndexing,U_CustomBackup,U_LastPasswordChanged,U_ForceLDAPvCard,U_Created
apisessions: apisess_id*,apisess_is_active,apisess_lastack,apisess_email,apisess_is_persistent,apisess_is_gateway,apisess_is_gateway_auth,apisess_gateway_email,apisess_gateway_hash,apisess_pwd
```

### calendar/groupwarev2.db
```
ChatBinding: CHABI_ID*,CHABIFDR_ID,CHABIFDRGRP_ID,ChaBiOwnID,ChaBiOwnEmail,ChaBiDisplay,ChaBiMetadata
ChatRoster: CHAROSOWN_ID*,ChaRosCHABI_ID*,ChaRosLastEVN_ID,ChaRosTimestamp
Conference: ConfMeetingID*,ConfEventID,ConfLastMod,ConfCreated,ConfCreatedByOWN_ID,ConfOrganizerOWN_ID,ConfSummary,ConfProvider,ConfPassword,ConfLastStart,ConfLastJoined,ConfAutoRecording,ConfAutoLobby,ConfLobbyURL,ConfRecordingsUri,ConfRecordingsApiUri,ConfWebinar,ConfQA,ConfFollowup,ConfLanguage
ContactItem: ITM_ID*,ITMGRP_ID,ITMOWN_ID,ItmLockOWN_ID,ItmModifiedOWN_ID,Itm_EditCounter,Itm_Created,Itm_Modified,Itm_Deleted,ItmFolder,ItmOriginalFolder,ItmShareType,ItmCategory,ItmClass,ItmTitle,ItmFirstName,ItmMiddleName,ItmSurname,ItmSuffix,ItmJobTitle,ItmCompany,ItmClassifyAs,ItmSortString,ItmDescription,ItmDescFormat,ItmOfficeLocation,ItmGender,ItmProfession,ItmDepartment,ItmNickName,ItmBDate,ItmSpouse,ItmAnniversary,ItmInternetFreeBusy,ItmAssistantName,ItmRID,ItmUID,ItmManagerName,ItmLockAppMask,ItmLockHash,ItmLockInfo,Itm_MetaData
ContactLocation: LCT_ID*,LCTITM_ID*,LctType,LctSelected,LctDescription,LctWebPage,LctEmail1,LctEmail2,LctEmail3,LctIM,LctIM2,LctIM3,LctStreet,LctCity,LctState,LctCountry,LctZIP,LctPhnHome1,LctPhnHome2,LctPhnAssistant,LctPhnWork1,LctPhnWork2,LctPhnFaxHome,LctPhnFaxWork,LctPhnCallback,LctPhnCompany,LctPhnCar,LctPhnISDN,LctPhnMobile,LctPhnOther,LctPhnOtherFax,LctPhnPager,LctPhnPrimary,LctPhnRadio,LctPhnTelex,LctPhnHearing
DocumentEditingPermission: DEP_ID*,DEPODE_ID,DEPOWN_ID,DepPermission
DocumentEditingStatus: DES_ID*,DESODE_ID,DESOWN_ID,DesDeviceid,DesStatus,DesMode
Event: EVN_ID*,EVNGRP_ID,EVNOWN_ID,EVNRCR_ID,EvnLockOWN_ID,EvnModifiedOWN_ID,Evn_EditCounter,Evn_Created,Evn_Modified,Evn_Deleted,EvnFolder,EvnOriginalFolder,EvnTitle,EvnNote,EvnDescFormat,EvnLocation,EvnPriority,EvnComplete,EvnCompleted,EvnColor,EvnClass,EvnShareType,EvnTimeFormat,EvnType,EvnStatus,EvnOrganizer,EvnContact,EvnURL,EvnStartDate,EvnStartTime,EvnEndDate,EvnEndTime,EvnRID,EvnUID,EvnExpire,EvnSequence,EvnFlags,EvnMeetingId,EvnLockAppMask,EvnLockHash,EvnLockInfo,EvnLinkID,EvnLinkType,Evn_MetaData,EVNCOMEVNID,EvnDocInvite,EvnDocExpire,EvnDocRights,EvnDocPass
EventChat: (same columns as Event)
EventContact: CNT_ID*,CNTEVN_ID*,CntEmail,CntContactName,CntRole,CntStatus,CntRSVP,CntExpect,CntAgent,CntSentBy,CntModerator
EventException: EXP_ID*,EXPRCR_ID,ExpDate,ExpEvnID
EventGroup: GRP_ID*,GRPOWN_ID,GrpLink,GrpLinkFolder,GrpDailyEvents,GrpDailyEventsEmail,GrpReminderEmail,GrpRemindersDisabled,GrpTitle,GrpGlobal,GrpTChDailyNotify,GrpTChMentionNotify,GrpTChPinNotify,GrpTChUploadNotify,GrpTChAutofollowEmptyThread
EventHoliday: HOLOWN_ID*,HolHolidayID*,HolSelected
EventMyMention: MEN_ID,MENEVN_ID,MENGRP_ID,MEN_FOLDER,MENWHOOWN_ID,MenWhoOwnEmail,MenWhoOwnName,MenLinkType,MENLINK_ID,MenLinkEmail,MenLinkName,MenWhen
EventMyReaction: REAEVN_ID,REAGRP_ID,REA_FOLDER,REAOWN_ID,ReaValue,ReaType,ReaOwnEmail,ReaOwnName
EventOwner: OWN_ID*,OWN_Email,OwnTZID,OwnDateFormat,OwnWeekStart,OwnDayStart,OwnDayEnd,OwnAutoRevisionMode,OwnLastRTMStatus
EventPin: PIN_ID*,PINEVN_ID,PINGRP_ID,PIN_FOLDER,PINOWN_ID,PinOwnEmail,PinOwnName,PinWhen,Pin_MetaData
EventRecurrence: RCR_ID*,RcrTitle,RcrDayRepetition,RcrDayOfWeekNumber,RcrWeekRepetition,RcrWeekOfMonthNumber,RcrMonthRepetition,RcrMonthOfYearNumber,RcrYearRepetition,RcrEndDate,RcrCount,MasterID
EventReference: REFEVN_ID*,REFOWN_ID*
EventReminder: RMN_ID*,RMNEVN_ID*,RmnTitle,RmnDaysBefore,RmnHoursBefore,RmnMinutesBefore,RmnActionType,RmnActionValue,RmnLastAck,RmnTime
FolderRights: FRTFDR_ID*,FRTGRP_ID*,FrtEmail*,FrtRight
Folders: FDR_ID*,FDRGRP_ID*,FDR_PARENT,Fdr_Created,Fdr_Default,FDRCREATOROWN_ID,FdrType,FdrParam,FdrDisplay,FdrDesc,FdrGAL,FdrTZ,FdrHAB,Fdr_LastGlobalPin,Fdr_LastActivity,FdrSubType,Fdr_MetaData
GlobalEventPin: PIN_ID,PINEVN_ID*,PINGRP_ID,PIN_FOLDER,PINOWN_ID,PinOwnEmail,PinOwnName,PinWhen,Pin_MetaData
ItemAttr: ATR_ID*,ATRITM_ID,AtrType,AtrParam
ItemAttrData: DataATR_ID*,DataIndex*,DataValue
MetaData: item_key,item_value
OnlineDocumentEditing: ODE_ID*,ODEEVN_ID,ODEGRP_ID,ODE_FOLDER,ODEOWN_ID,OdeStartTimeStamp,OdeSecurityCode,OdeNewParticipantsMode,OdeDocType,OdeDocStatus,OdeProposedFileName,OdeMetaData,OdeDocKey,OdeAttName,OdeLastTime,OdeLastSize,OdeLastQuickHash
TagLinks: TGL_ID*,TGLTAG_ID,TGLITM_ID
Tags: TAG_ID*,TAGGRP_ID,TagName,TagColor
TeamChatOwnerChannel: TCOCOWN_ID*,TCOCGRP_ID*,TCOCFDR_ID*,TCOCLastTime,TCOCLastId,TCOCRoomSubscribe,TCOCRoomNotify,TCOCRoomAutoFollow,TCOCTooManyUnread,TCOCThreadsImported,TCOCIsRecent,TCOCIsMarkedUnread
TeamChatOwnerThread: TCOTOWN_ID*,TCOTEVN_ID*,TCOTGRP_ID*,TCOTFDR_ID*,TCOTLastId,TCOTLastTime,TCOTFollowed
TeamChatThread: TCTGRP_ID*,TCTFDR_ID*,TCTEVN_ID*,TCTLastID,TCTLastTime,TCTTopic,TCTComCount
TeamchatPlugin: TP_ID*,TpToken,TpEnabled,TpMetaData
TeamchatPluginSubscription: TPS_ID*,TPSTP_ID,TPSFDROWN_ID,TPSFDR_ID,TPSGLOBALCONF_ID,TpsLanguage,TpsMetaData
TeamchatPluginUserConfig: TPU_ID*,TPUTPS_ID,TPUUSERCONF_ID,TPUPermEntity,TpuMetaData
Tickets: TCK_ID*,Tck_Params,Tck_Created,Tck_Accessed
```

### calendar/activesync/db/sync.db
```
d_internals: version
devices: device_id*,user_id,uri,type,model,friendly_name,os,phone_number,outbound_sms,outbox_sync,provision_key,provision,access_level,settings,provision_expire,new_provision,remote_wipe,protocol_version,version_enforcement,timezone,registered,last_sync,synckey
dummy_folders: device_id*,folder_id*,sync_flag,prev_flag
folders: device_id*,folder_id*,parent_id,merak_id,name,type,gw_id,sync_flag,visibility,options,from_filter,uid_validity,mod_sequence,prev_sequence,synckey
items: device_id*,folder_id*,item_id*,client_id,edit_counter,categories_hash,type,internal_date,last_sync,sync_flag,prev_flag,smart_sync
p_internals: version,vacuum
provisions: domain,user,device,provision
push: device_id*,folder_id*,merak_id*,push_id
rules: rule_id*,active,characteristic,query,access_level,description,settings
sms_gateways: user_id*,device_id
```

### spam/antispam.db
```
IPs: ipAddress,ipEmail,ipAuthorized,ipCreationDate,ipCreationTime
MetaData: item_key,item_value
Senders: SndEmail,SndAuthorized,SndCreatedOn,SndCreatedAt,SndFolder,SndOwner,SndDomain,SndSubject,SndIP,SndWord
Tarpit: tarpitIP*,tarpitReason,tarpitExpireDate
dmarc_aggregate_reports: id*,report_id,domain,source_ip,disposition,dkim_result,dkim_domain,dkim_selector,spf_result,spf_domain,header_from
dmarc_reports: id*,node_id,report_date
```

### spam/reports/reports.db
```
admin: id*,email
challenge_metadata: item_key,item_value
quarantine: id*,itm_report_id,itm_subject,itm_sender,itm_recipient,itm_hash,itm_folder,itm_date,itm_time,itm_flags,itm_seen_by_owner,sync_hash
quarantine_admin: quarantine_id*,admin_id*,report_id
report: id*,rep_time,rep_hash
spam: id*,itm_report_id,itm_subject,itm_sender,itm_recipient,itm_hash,itm_folder,itm_date,itm_time,itm_flags,itm_seen_by_owner
spam_admin: spam_id*,admin_id*,report_id
```

### mail/.../cache.db x3
```
MetaData: item_key,item_value
folder: folder_id*,parent_folder_id,sync_in_progress_folder_id,account_id,name,rights,attributes,sync,path,uid_validity,sync_update,unseen,messages,subscription_type
item: item_id*,folder_id,rid,message_id,size,date,header_from,header_to,header_cc,header_bcc,header_sms,subject,priority,flags,unread,body,static_flags,smime_status,has_attachment,color,completed_on,sort_subject,sort_from,sort_to,sort_cc,sort_bcc,sort_sms,msg_file,flag_update,source_folder_id,dummy_id,is_hidden,taglist,item_moved
snoozed_item: snoozed_item_id*,snoozed_account_id,original_date
wm_metadata: item_key,item_value
```
