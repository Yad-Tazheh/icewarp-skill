# IceWarp APIs: which one, how to call it

Contents: Pick the interface | COM object (Windows, on the server) | PHP API (cross-platform, on the server) | XML-RPC (`/rpc/`) | XML admin API (`/icewarpapi/`), 174 operations | Mail API (`/mailapi/`, JSON), 11 operations | TeamChat API (`/teamchatapi/`), 193 operations | WebClient protocol ("IQ") | GroupWare / SmartDiscover / other | Cloud API (api.icewarp.com), 751 operations | Reference lookup (do not read all pages) | Read a property over HTTP: complete exchange

Src keys: **[D]** = `https://docs.icewarp.com/Content/IceWarp-Server/IceWarp Server API/`; **[KB]** = `sources/repos/icewarp-api-kb/` (guides 01-07, `GAPS.md`); **[probe]** = `KB integrations/rebac-sync/` (observed on a real IceWarp server, 2026-11-25). Example hosts/accounts are placeholders. Property names: `properties.md`. CLI: `tool-sh-recipes.md`.

## Pick the interface
| Need | Use |
|---|---|
| Admin script on the server (Linux or Windows) | `tool.sh` / `tool.exe` |
| Web app / PHP on the server, any OS | PHP API |
| Windows program on the server | COM object |
| Remote admin over HTTPS, no libraries | XML API `/icewarpapi/` (what WebAdmin itself calls) |
| Legacy remote object calls | XML-RPC `/rpc/`, old builds only: gone in 14.3.0.16, see below |
| Act as a chat/GroupWare user on the server | TeamChat API `/teamchatapi/` |
| Folders/uploads in JSON | Mail API `/mailapi/` |
| IceWarp Cloud tenants | Cloud API `https://api.icewarp.com/v1|v2` (not for on-prem/isolated) |
| Read one value by hand | API Console (console or WebAdmin) |

On-server base URLs (Control service): `http://host:32000/...`, `https://host:32001/...` (`C_System_Services_Control_Port` / `_SSLPort`). On 14.3.0.16 the main ports are 80/443; 32000/32001 are extra bindings. [src: KB openapi specs; API Variables/System/System-Services/2942.htm; Connections Manager.htm]

Return convention: COM/PHP/tool: `>=0` OK, `<0` error (`LastErr`, constants in `apiconst.pas`). XML admin writes: `1` success, `0` failure. [src: D Introduction.htm, KB guide 03]

## COM object (Windows, on the server)
Installed and registered automatically. COM strings are Unicode. [src: D Introduction.htm, PHP API.htm]

| ProgID | Main members |
|---|---|
| `IceWarpServer.APIObject` | `GetProperty/SetProperty/Save` (C_ values), `GetDomainCount`, `GetDomainList` (`;`-separated), `GetDomain(i)`, `GetDomainIndex`, `OpenDomain`, `NewDomain`, `DeleteDomain`, `RenameDomain`, `MakePrimaryDomain`, `BackupConfig(file)`, `RestoreConfig(file,pwd)`, `UpdateConfiguration` (tell services to reload after global changes), `ReloadServices` (restarts SMTP+POP3), `Get/SetSchedule`, `GetUserStatistics(Days)(from,to,filter)`, `CreateTables(svc,conn)`, `DropTables(svc)` (0 storage, 1 logs, 2 GroupWare, 3 challenge response), `CheckDBConnection`, `MigrateDatabase(srcDSN,dstDSN,log,idx)`, `ConvertStorage(ToDB)`, `SpamIndexNow(email)`, `TokenHandle`, `Init(path)`/`Done` |
| `...DomainObject` | `Open/New(domain)`, `Get/SetProperty`, `IPAddress` (`;` list), `Save`, `Delete`, `GetAccountCount/List`, `GetAccount(i)`, `OpenAccount/NewAccount(alias or email)`, `DeleteAccount(ID)`, `GetAccountIndexByAlias`, `ApplyTemplate` |
| `...AccountObject` | `Open/New(email)`, `Get/SetProperty`, `Save`, `Delete`, `FindInit(domain)`/`FindInitQuery(domain,sql)`/`FindNext`/`FindDone`, `AuthenticateUser(user,pwd,ip)`, `AuthenticateUserHash(user,hash,ip,method,flags)` (CRAM-MD5, DIGEST-MD5, SHA256, MD5; flags bit0 email login, bit1 migration), `ValidateUser` (expiry/login rights), `CanCreateMailbox(alias,mailbox,pwd,domain)`, `GetUserGroups`, `ValidateData`, `ApplyTemplate`, `EmailAddress`, `Domain` |
| `...RemoteAccountObject` | `New`, `Open(index)`, `Count`, `Get/SetProperty`, `Save`, `Delete`, `DeleteIndex`, `Get/SetSchedule` |
| `...ScheduleObject` | `Count`, `Add`, `Select(i)`, `Delete(i)`, `Get/SetProperty` (`S_*`); persisted by owner's `SetSchedule` + `Save` |
| `...StatisticsObject` | `Poll(svc)` then `GetProperty(st_*)`, `IsRunning`, `Start`, `Stop`, `Reset`, `GetSessions(svc,history)`; svc = SMTP, POP3, IMAP, IM, GW, FTP, Control, SIP, LDAP |
| `...TokenObject` | `URL = "admin:password@host"`, copy `TokenHandle` into other objects for remote calls |
| `...Mailer` | `RemoteHost[:port]` (default localhost:25), `FromAddress`, `AddRecipient/Cc/Bcc`, `Subject`, `BodyText`, `IsHTML`, `AddAttachment`, `UserName/Password`, `SendMail`, `Result`, `Response` |
| `...IMMessage` | `MessageTo/From/Subject/Body`, `SendMessage`, `IsOnline(email)` |
| `...IDP` | archive files: `AddFiles(Ex)`, `RestoreFiles(Ex)`, `ListFiles` |
| `...IceWarpLicense` | obsolete; use `GetProperty("c_license_xml")` |
| `...Groupware` | `Connect(server,ssl)`, `FunctionCall(func,p1..p4)`, `Disconnect`; functions in `<InstallDir>\calendar\doc\api.txt` |
| `...ChallengeResponse` | `FunctionCall(func,p1,p2,p3)` |

APIObject also lists undocumented methods (names only): `AntiVirusUpdate`, `AntispamUpdate`, `SpamCompactDB`, `ConnectNow`, `RemoteAccountNow`, `TaskEventNow`, `ETRNNow`, `FTPSyncNow`, `Quarantine*`, `GL*` (greylist), `ChallengeResponse*`, `Migration_*`, `ProcessUpgradeTasks`, `GetFolderList/GetFileList/DeleteFiles`, `CryptData`, `SyncMLPush`, `SIPReferCall`.

```php
// Windows COM from PHP
$api = new COM("IceWarpServer.APIObject");
$d = $api->NewDomain("example.com"); $d->SetProperty("D_Description","x"); $d->Save();
$a = new COM("IceWarpServer.AccountObject");
$a->New("john@example.com");
$a->SetProperty("u_name","John"); $a->SetProperty("u_password",$pw); $a->SetProperty("u_mailbox","john"); $a->Save();
if ($a->FindInitQuery("example.com","(u_alias like '%jo%') or (u_admin = '1')")) { while ($a->FindNext()) echo $a->GetProperty("u_alias"); $a->FindDone(); }
```
- Do not loop accounts by index (too slow); use Find*. Query uses SQL syntax, numbers quoted, brackets required.
- `Save()` creates on first call, updates afterwards. Nothing is applied before `Save`.
- Do not call `Init`; it runs automatically. If `FindInit` returns False, do not call `FindNext`/`FindDone`. `DeleteDomain` removes all its accounts. [src: API-COM-Object pages; KB guide 05]
- TokenObject: only these are read from the remote server: `U_RulesContentXML, U_ResponderContent, U_MailboxSize, U_MailboxQuota, D_IPAddress, D_RulesContentXML, C_TimeZone, C_AS_Info_*, C_AV_Info_*, C_License`; **any other variable silently returns the local value**.
- IIS + external DB: add InstallDirectory to PATH.
[src: D API COM Object/*, Introduction.htm]

## PHP API (cross-platform, on the server)
- Same methods as COM through `apiobjectcall`; UTF-8 strings. Classes: `IceWarpAPI`, `IceWarpDomain`, `IceWarpAccount` (same pattern). COM `New` = PHP `New_`. `FunctionCall(name, p1, ...)` alternative.
- Includes: `icewarp_sharedlib_path` (end of `php.ini`); files `api/api.php`, `api/domain.php` (others not named in docs).
```php
define('SHAREDLIB_PATH', get_cfg_var('icewarp_sharedlib_path'));
require_once SHAREDLIB_PATH.'api/api.php'; require_once SHAREDLIB_PATH.'api/domain.php';
$api = new IceWarpAPI(); $d = new IceWarpDomain();
if (!$d->Open('example.com')) { $d->New_('example.com'); $d->SetProperty('D_AdminEmail','admin@example.com'); if (!$d->Save()) echo $d->LastErr; }
```
- `php.ini` is overwritten on upgrade; put changes in `php.user.ini` next to it (only the lines you change). [src: D PHP API.htm; Related-Topics/php.user.ini Advantages.htm]

## XML-RPC (`/rpc/`)
- `http://host[:32000]/rpc/`. Method name `<handle>-><Method>`. Create first with handle 0:
```xml
<methodCall><methodName>0->Create</methodName><params><param><value>IceWarpServer.APIObject</value></param></params></methodCall>
<!-- reply = instance id, e.g. 123456 -->
<methodCall><methodName>123456->GetProperty</methodName><params><param><value>c_version</value></param></params></methodCall>
```
- **Gone in current builds:** the folder `html/rpc` is empty on 14.3.0.16, and the Mailstore article says the old RPC API was removed in 14.2.0.12 for security reasons [src: https://support.icewarp.com/hc/en-us/articles/43946002374801]. Use the HTTP API (`/icewarpapi/`) instead. On older builds its login was never documented: firewall the endpoint. [src: D RPC.htm]

## XML admin API (`/icewarpapi/`), 174 operations
No prose docs; spec + [probe] + support article.
- **URL must end with `/`** (`https://host/icewarpapi/`), otherwise 404. [probe]
- `POST`, `Content-Type: application/xml`. The command is inside the body (`commandname`, lower case). (The spec lists `.../icewarpapi/<Command>` paths; the working client posts to the base URL.)
```xml
<?xml version="1.0" encoding="utf-8"?>
<iq sid="">
  <query xmlns="admin:iq:rpc">
    <commandname>authenticate</commandname>
    <commandparams>
      <authtype>0</authtype>
      <email>admin@example.com</email>
      <password>PASSWORD</password>
    </commandparams>
  </query>
</iq>
```
- `authtype` `0` = plain password (use HTTPS only). [probe] Spec also has RSA: `getauthchallenge` returns RSA modulus + timestamp, send `digest` instead; digest = RSA (exponent 0x10001, modulus = `hashid`) of the URL-encoded text `p=<password>&t=<timestamp>`, see `web-internals.md`. Optional `persistentlogin` (1 or 24 days), `totpcode` (2FA).
- Session id: in the reply root `<iq sid="...">`; repeat it in every later request. Fallback seen in client code: non-numeric `<result>` text. `logout` destroys it. `getsessioninfo` returns email, domain, admintype.
- Reply: `<iq sid type="result"><query><result>…</result></query></iq>`. Errors: root `type="error"` (from client code and its tests; no captured live reply); HTTP 4xx/5xx also possible. Writes return `1`/`0` in `<result>`; `0` carries no reason.
- Treat `sid` as a credential.
- Other logins: `getauthtoken`+`authenticatetoken`, `getjwttoken`+`authenticatejwt` (sid in `sid`), `loginjwttoken`/`refreshjwttoken`/`logoutjwttoken`, `authenticatesso`, `authenticatewebclient` (`webclientsessionid`), `impersonatewebclient` (`email`; admin, or domain admin for own domain).

Command groups (spec): session 24, account 26, members/resources 8, domain 13, server 5, rules 14, devices 8, certificates 8, services/statistics 8, spam queues 7, OAuth 31, sign-up 20, license 1, SmartDiscover 1.

| Task | Command (parameters) |
|---|---|
| list domains | `getdomainsinfolist` (`filter{namemask,typemask}`, `offset`, `count`) → items `name, desc, domaintype, accountcount` |
| domain CRUD | `createdomain` (`domainstr`, `domainproperties`), `renamedomain` (`oldname`,`newname`), `deletedomain` (`domainstr`), `getdomainproperties`/`setdomainproperties` |
| list accounts | `getaccountsinfolist` (`domainstr`, `filter{namemask,typemask,servicemask,adminmask,planmask}`, `offset`, `count`) → `email, accounttype, accountstate, admintype, quota`; page until fewer than `count` |
| create account | `createaccount` (`domainstr`, `accountproperties`); **`U_Type` required** [probe]; address = `U_Mailbox@domain`; without it: error `account_type_property_missing` |
| read/write account | `getaccountproperties` (`accountemail`, `accountpropertylist`), `setaccountproperties` (`accountemail`, `propertyvaluelist`) |
| password | `setaccountpassword` (`accountemail, authtype, password|digest, ignorepolicy`), `generateaccountpassword`, `expireaccountpassword` |
| delete accounts | `deleteaccounts` (`domainstr`, `accountlist`, `leavedata`), `deleteallaccounts` (`domainstr`,`filter`: deletes everything matching; run the list with the same filter first) |
| members | `addaccountmembers`/`deleteaccountmembers` (groups, mailing lists) |
| folder ACL | `getaccountfolderlist`, `getaccountfolderpermissions` (`accountemail`,`folderid`), `setaccountfolderpermissions`, `inheritaccountfolderpermissions` |
| server values | `getserverproperties` (`serverpropertylist`), `setserverproperties`, `getallapivariables` |
| discover variables | `getserverapiconsole` / `getdomainapiconsole` / `getaccountapiconsole` (`filter, offset, count, comments`) |
| services | `isservicerunning`, `startservice`, `stopservice`, `restartservice` (`service`; enum values not in spec), `getservicestatistics`, `gettrafficcharts` |
| certificates | `getservercertificatelist`, `addservercertificate` (`ipaddress`, base64 `certificate`), `setdefaultservercertificate`, `exportservercertificate`, `deleteservercertificate` |
| rules | get/add/edit/delete/move/activate ops (exact names: OPS-INDEX), selector `who` = email / domain / "" (server); rule state **0 = active**, 1 = disabled |

Property list shapes:
```xml
<accountpropertylist><item><propname>U_Name</propname></item></accountpropertylist>

<propertyvaluelist><item>
  <apiproperty><propname>U_Name</propname></apiproperty>
  <propertyval><classname>tpropertystring</classname><val>John</val></propertyval>
</item></propertyvaluelist>

<members><classname>tpropertymembers</classname><val>
  <item><classname>tpropertymember</classname><val>john@example.com</val></item>
</val></members>
```
Lists are repeated `<item>`. `propertyval` is polymorphic (`classname`); only `tpropertystring` and `tpropertymembers` are confirmed. Do not copy the sample classnames in the generated reference.

Observed quirks [probe]:
- Group members: read `G_ListFile_Contents` (CRLF list). `G_ListFile` is only a file path.
- Folder ACL letters: reader `lrs`, editor `lrswipkted`, manager `lrswipktexadc` (server adds legacy `d`/`c`). An inheriting folder returns the parent entries plus an empty `@` item.
- Account types seen: user 0, group 7. Flags `U_Admin`, `U_DomainAdmin`, `U_POP3IMAP`, `U_WebMail`, `U_SyncML`, `U_IM` take `"1"/"0"`.
- Changing folder shares emails users unless `C_GW_ACLNotifications=0`.

Learn any WebAdmin action's call: browser dev tools > Network > filter `icewarpapi`, do the action, copy the XML payload, replay (with your own sid). [src: https://support.icewarp.com/hc/en-us/articles/14185280747409-How-to-use-API-in-IceWarp]
[src: KB guide 03, reference/openapi/icewarp-api; probe]

## Mail API (`/mailapi/`, JSON), 11 operations
`POST` `/version`, `/uploads.list|add|delete`, `/groups.list`, `/folders.list|add|delete|rename|move|info`; body field `token` (all but `/version`). Token: see the TeamChat and token commands in `web-internals.md`; not confirmed for this API. Errors `{ok, error, error_details}`, 401/404. [src: KB guide 03]

Servers in the specification: `http://localhost:32000/mailapi`, `https://localhost:32001/mailapi`. Every call is `POST` with a JSON body; all parameters are strings.

| Path | Does | Required | Optional | Reply |
|---|---|---|---|---|
| `/version` | Show version of server | none | none | `version`, `ok` |
| `/uploads.list` | Return the list of uploaded items | `token` | none | `list`, `ok` |
| `/uploads.add` | Upload a new file | `token` | `file`, `content`, `filename`, `filetype` | `item`, `ok` |
| `/uploads.delete` | Delete an uploaded file | `token`, `upload_id` | none | `ok` |
| `/groups.list` | List group roots | `token` | none | `groups`, `ok` |
| `/folders.list` | List folders | `token` | `folder`, `level` | `folders`, `ok` |
| `/folders.add` | Create a new folder | `token`, `folder`, `name` | none | `folder`, `ok` |
| `/folders.delete` | Delete a folder | `token`, `folder` | none | `ok` |
| `/folders.rename` | Rename a folder | `token`, `folder`, `name` | none | `folder`, `ok` |
| `/folders.move` | Move a folder | `token`, `folder`, `parent` | none | `folder`, `ok` |
| `/folders.info` | Get folder information | `token`, `folder` | none | `folder`, `ok` |

- `uploads.add`: send either `file` (multipart/form-data) or `content` (POST variable). `filename` = new name; without `filetype` the type comes from the extension.
- `folders.list`: `folder` = root to list from; `level` = `one` (one level) or `*` (all levels).
- Folder paths use `/`, for example `Group/Test`. `folders.add`: `folder` = the parent, `name` = the new folder. `folders.move`: `parent` = the new parent.
- Upload item (from the example): `id`, `filename`, `mimetype`, `time` (Unix seconds), `size`. `id` is presumably the `upload_id` for `uploads.delete` [inf].
- Not in the specification: the fields of the folder, folder info and group objects (empty placeholders), and how to get the token (examples start with `xoxp-`). Nothing here was tried on a live server.

```json
POST /mailapi/folders.rename
{"token": "TOKEN", "folder": "Group/Test", "name": "NewName"}
```
[src: official OpenAPI specification `mail-api`, version 1.0.0]

## TeamChat API (`/teamchatapi/`), 193 operations
- All `POST`, JSON; token is a **body** field `token`.
- Login `POST .../iwauthentication.login.plain` `{"username":"john@example.com","password":"..."}` → `{authorized, token, host, ok}`; check `/auth.test`; end `/iwauthentication.logout` or `/auth.revoke`. Also `.login.external` (`email`, OTP `code`), `.login.digest`.
- Examples: `/channels.list`, `/channels.create` (`name`), `/chat.postMessage` (`channel`,`text`; `ts` = reply to), `/files.upload` (`channels`, `file` or `content`), `/users.setStatus`, `/conferences.meetNow` (`name`). Verbs repeat for `files.*`, `notes.*`, `tasks.*` (GroupWare folders/items/tags/ACL). Also `/events.get|add|do|delete|reply`, `/password.policy`. Admin users can impersonate with `username`.
- Errors 401/404 `{ok,error,error_details}`; response objects mostly undocumented.
- **Security (Dec 2026)**: several fixes (one critical, remote; TeamChat API, WebClient/GroupWare input, file paths), all earlier builds on Linux and Windows affected. Minimum per line: Update 3 -> 14.3.0.16, Update 2 -> 14.2.0.17 (the download table offers 14.2.0.18), Update 1 and older -> 14.1.0.23. If you cannot update yet, block `/teamchatapi/` from the public internet (partial mitigation only; breaks mobile TeamChat and public file links). [src: https://support.icewarp.com/hc/en-us/articles/54071249159697-IceWarp-Security-Update-for-EPOS-versions-December-2026]
[src: KB guide 04]

## WebClient protocol ("IQ")
No official page describes the WebClient IQ protocol. It was worked out from the shipped code: see `web-internals.md`, section 5 (namespaces, login sequence, errors). To learn one more call, capture it in the browser developer tools.

## GroupWare / SmartDiscover / other
- GroupWare API: COM `IceWarpServer.Groupware` + `<InstallDir>\calendar\doc\api.txt` (not available to us). DAV/ActiveSync are client protocols, not admin APIs.

## Cloud API (api.icewarp.com), 751 operations
- OAuth2 authorization code (`/oauth/authorize`, `/oauth/token`, PKCE S256, scopes `User`/`Admin`, refresh needs `offline_access`, access JWT ≤1 h, only refresh tokens revocable) or `Authorization: Bearer`. Client: `POST /admin/oauth-providers` or `POST /oauth/register`.
- Admin paths `/admin/domain/{domain_id}/...` (accounts, group, mailing_list, resource, static_route, devices, DKIM), `/admin/certificates`, `/admin/services/{service}/{action}`, `/tenant/*`, `/migration/*`. User paths `/me`, `/email`, `/email_folder`, `/folder`, `/file`, `/calendar`, `/event`, `/contact`, `/task`, `/note`, `/team_chat_room`, `/shared`.
- Lists: `page, limit, sort, search_query` → `items, total_count`. Errors `{code, message, sub_code, fields}`; 429 exists, limits unstated; JSON >10 MB → 413. Ids opaque: percent-encode.
- `/login`, `/service/*`, stage hosts are internal. [src: KB guides 01, 02]
- Error enum: the wire value is the misspelt `DEPENDNECY_FAILED`; match it as sent. [src: repos/icewarp-api-kb/guides/02]

## Reference lookup (do not read all pages)
- `KB reference/openapi/OPS-INDEX.md`: one line per operation `| api | method | path | summary | file |` for `cloud-api`, `icewarp-api`, `mail-api`, `teamchat-api`. Grep it, then open only the linked tag file; `schemas.md` for types.
- Schemas are cut after 2-3 levels (8-9 XML API), enums after 25 values; full truth in `KB sources/openapi/*.openapi.json`. Many XML types are empty in the spec (`TAuthType`, `TServiceType`).
- `KB reference/server-docs/` = the docs pages (COM, variables, tool); `guides/`; `GAPS.md` lists contradictions.
- `sources/repos/Icewarp_api_official_kb/` is the same generated reference without guides.
- On a server: `<InstallDir>/api/` (`delphi/apiconst.pas`, `readme.txt`, COM examples). Not shipped in the Windows console install checked here.

## Read a property over HTTP: complete exchange
1. Log in with `authenticate` (plain: `authtype` 0, `email`, `password`) and take `sid` from the attribute of the reply's `<iq>`.
2. `POST https://<host>/icewarpapi/` with `Content-Type: application/xml`:
```xml
<iq sid="SID">
  <query xmlns="admin:iq:rpc">
    <commandname>getserverproperties</commandname>
    <commandparams>
      <serverpropertylist><item><propname>c_version</propname></item></serverpropertylist>
    </commandparams>
  </query>
</iq>
```
3. Reply as the official specification describes it. `classname` tells the type of the value; for a simple value expect the value in an element beside it (the specification prints only a complex example, so look at one real reply before parsing):
```xml
<iq sid="SID" type="result"><query xmlns="admin:iq:rpc"><result>
  <item>
    <apiproperty><propname>c_version</propname></apiproperty>
    <propertyval><classname>...</classname>...</propertyval>
    <propertyright>...</propertyright>
  </item>
</result></query></iq>
```
4. `logout` with the same `sid`. Domain and account variants: `getdomainproperties` / `domainpropertylist`, `getaccountproperties` / `accountpropertylist`; writing uses `set...properties` with `propertyvaluelist`.
The request shapes come from the specification and the shipped code; this exchange was not replayed on the studied server. [src: official OpenAPI specification `icewarp-api`]
