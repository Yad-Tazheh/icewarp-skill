# IceWarp 14.3.0.16 web apps (`/opt/icewarp/html/`)

Contents: 1. How a web request is served | 2. Apps | 3. PHP <-> core | 4. Admin RPC (`/icewarpapi/`, namespace `admin:iq:rpc`) | 5. WebClient IQ protocol (`webmail/server/webmail.php`) | 6. TeamChat REST (`/teamchatapi/`)

Labels: **[obs]** seen live, **[file]** read from a readable shipped file, **[inf]** inferred. No request was sent to any endpoint: shapes below come from code and have not been replayed.

## 1. How a web request is served
1. `control` is the web server (80/443, plus 32000/32001). Config `config/webserver.dat` (XML). [obs]
2. `.php`, `.html`, `.wml` go to FastCGI `(fastcgi)var/php.socket;scripts/phpd.sh` (the second part is the script control runs to (re)start PHP). `index.html` files are PHP. [file: webserver.dat]
3. URL modules in webserver.dat: `/webdav/`, `/webfolders/`, `/microsoft-server-activesync` (same FastCGI string + `;1800000`, probably a timeout in ms [inf]), `/autodiscover/` -> PHP; `/oauth/` -> native module `modules/liboauthmodule.so`. [file]
4. `/icewarpapi/` and `/teamchatapi/` have **no** directory under html/ and no webserver.dat entry; both paths are strings in the daemon binary. So `control` answers them itself, natively. [inf, strong]
5. Rewrites of note: `/` -> `/webmail/`; `.well-known/ischedule` -> `/webdav/`; `*/server/download.php/ticket/...` -> `download.php?class=ticket`. Access rules exist for `/reports/challengelist.html*` and `/_shared/libs/HTMLPurifier/*`. [file]

## 2. Apps
| Dir | What it is | Code |
|---|---|---|
| `webmail` | WebClient. JS single-page app (`client/`, `client/inc/*.js`, `server/webmail.php` backend), plus `basic/` (old HTML client), `pda/` (mobile), `sso/`, `calendar/`, `request/` | readable PHP (267) + JS |
| `admin` | WebAdmin. JS app (`bundle.js`, `client/`, `templates/`); PHP only for entry and `server/login.class.php`; talks XML to `/icewarpapi/` | readable |
| `_shared` | framework used by the PHP apps: `system.php`, `api/*.php` (object wrappers), `application/` (MVC), `tools/`, `vendor/` (composer). Path set by php.ini `icewarp_sharedlib_path` | readable |
| `activesync` | EAS server, entry `index.html`, logic in `inc/`. Auth: encoded, not analysed | **ionCube encoded** (13 of 15 PHP files; only `dtd.php` and the entry are plain). Not analysed |
| `webdav` | WebDAV/CalDAV/CardDAV (`inc/webdav.php`, `caldav.php`, `datastore.php`, `resource/`). Auth: HTTP Basic/Digest checked with `AuthenticateUserHash` (method, challenge, remote_ip, `X-ClientID` as client_id), SSO with `AuthenticateUserSSO`, then groupware `Login()` | readable |
| `autodiscover` | `index.html` (autodiscover, publishes TeamChat API URL), `xml.php`, `newapi.php`. Auth: Basic (`AuthenticateUserHash`, then admin RPC `authenticate`) or Negotiate (`AuthenticateUserSSO`, RPC `authenticatesso`); 401 otherwise | readable |
| `calendar`, `freebusy`, `ischedule` | internet calendar / free-busy / iSchedule. `calendar/auth.php` asks HTTP Basic (realm "Internet Calendar"). `freebusy` and `ischedule` create a groupware API object; `ischedule` calls `Login()`; what protects them from anonymous use was not traced | readable |
| `reports` | spam/quarantine reports (`challengelist.html`, `download.php`, `inc/`). Auth: links carry hashes (`rep_hash`, `itm_hash`) from the reports DB [inf: no login form seen]; access rule in webserver.dat | readable |
| `dir` | directory listing page; no login code seen in it (access control not traced) | readable |
| `sms` | SMS gateway delivery/receive hooks (one `.html` per provider), called by the provider; no authentication code seen | readable |
| `webmail/sso` | Kerberos/NTLM single sign-on: replies `WWW-Authenticate: Negotiate`, verifies with `AuthenticateUserSSO` | readable |
| `conference`, `collaboration` | static JS front-ends (Jitsi-style conference, document viewer with pdf.js) | JS |
| `teamchat` | only a `file_not_found` page: TeamChat is served natively, UI is inside webmail | - |
| `install` | client install pages | static + 1 PHP |
| `rpc` | **empty** | - |

ionCube loader `php/ext/ioncube_loader_lin_8.4.so` is loaded by php.ini; among html apps only `activesync` uses encoded files. [obs]

## 3. PHP <-> core
PHP does not read `settings.cfg`; server properties come through the `iw` extension (WebClient does read its own XML in `config/_webmail/` directly). The extension (`php/ext/iw.so`), which talks to the daemons over the unix pipes in `var/` (php-fpm -> `.pipe.IceWarpControl`, `.pipe.IceWarpCalendar` [obs]).
Extension functions of interest [file: names inside iw.so]:
| Function | Use |
|---|---|
| `icewarp_apiobjectcall[_persistent]` | object API (`IceWarpServer.APIObject`, `.DomainObject`, `.AccountObject`; same methods as COM) |
| `icewarp_apitunnel($xml, $remoteIp)` | run one admin XML RPC request in-process (no HTTP) |
| `icewarp_calendarfunctioncall`, `icewarp_challengeresponsefunctioncall` | groupware / challenge-response |
| `icewarp_dbconnectiontopdoconnection` (and reverse) | converts the `a;b;c;d;x;y` DB string to PDO |
| `icewarp_get_folder_list`, `icewarp_get_message_path`, `icewarp_file_*`, `icewarp_getlock` | mail store access and locking |
Wrappers: `_shared/api/api.php` (`IceWarpAPI::instance`), `createobject('api'|'account'|'domain'|'remoteaccount'|'schedule'|'statistics'|'gwapi')` in `webmail/server/inc/require.php`. Shipped examples: `/opt/icewarp/api/php/`. The API identity string logged is `ip/WebClient[/email]`.

## 4. Admin RPC (`/icewarpapi/`, namespace `admin:iq:rpc`)
Request shape [file: `_shared/api/apitunnel.php`, `client/vendor/icewarpapi/`]:
```xml
<iq sid="SID" uid="1" format="text/xml">
  <query xmlns="admin:iq:rpc">
    <commandname>getserverproperties</commandname>
    <commandparams>
      <serverpropertylist><item><propname>c_webmail_url</propname></item></serverpropertylist>
    </commandparams>
  </query>
</iq>
```
Reply `<iq type="result" sid="..."><query><result>..</result></query></iq>`; `<result>0</result>` = refused; `type="error"` carries `<error uid="code">`; error `session_invalid` = log in again.

### Authentication (the part the docs lack) [file: `admin/server/login.class.php`]
| Command | commandparams | Notes |
|---|---|---|
| `authenticate` | `authtype=0`, `email`, `password`, `persistentlogin` 0/1 | plain password (use HTTPS) |
| `getauthchallenge` | `authtype=1` | returns `hashid` (RSA modulus, hex) and `timestamp` |
| `authenticate` | `authtype=1`, `email`, `digest`, `persistentlogin` | digest = RSA(exponent 0x10001) of the URL-encoded string `p=<password>&t=<timestamp>` |
| `authenticatewebclient` | `webclientsessionid` | turns a WebClient session id into an admin session (SSO from webmail; admin URL `?from=..&sid=..`) |
| `authenticategateway` | `hash` (+ `sid` on `<iq>`) | e-mail gateway login link |
| `sendgatewayauthentication` | `email` | sends that link |
| `getauthtoken` | `email,password,digest,authtype,persistentlogin` | token variant |
| `authenticateteamchatapi` | - (inside a session) | returns a TeamChat API token |
| `MakeJWTTokenLogin` | `clientident` | returns `accesstoken` / `refreshtoken`; WebClient sends the access token as `Authorization: Bearer` to the external dashboard middleware (e.g. avatar lookup) |
| `logout` | - | destroys session |
The sid comes back as an attribute of the reply `<iq>`; send it on every later request. WebAdmin keeps it in cookie `waid` (`<sid>&<remember>`). Other commands seen: `getadminresources`, `getwebmailresources`, `getserverproperties`, `isguestdomain`, `getlicensemanagementsecret`.

## 5. WebClient IQ protocol (`webmail/server/webmail.php`)
No official documentation exists. [file: `server/inc/xmlrequest.php`, `client/inc/wm_generic.js`, `wm_auth.js`]
- `POST /webmail/server/webmail.php`, body = one XML document.
- Root `<iq>`: `type` = `get` (default) or `set`; `sid` (must match `wm-...`, `wm-perm...`, `wmtr-...` shape); `uid` = caller's request id, echoed; `format` = `xml` (default) or `json`.
- One or more `<query xmlns="webmail:iq:NAME">` children; each is handled by class `WebmailIq<Name>` (`inc/webmailiq<name>.php`), reply templates in `inc/templates/`.
- A request without sid is allowed only for namespaces `auth`, `accounts` (signup), `public`, `freebusy`, `private`.
- Errors: `<iq type="error">` with an id that the JS maps to `ERR_<id>` (e.g. `xmlrequest_invalid_sid`, `login_invalid`, `account_disabled`, `auth_two_factor_required`, `login_expired`).

| Namespace `webmail:iq:` | Child elements / actions (from the class) |
|---|---|
| `auth` | login/logout, `method`, `username`, `digest`, `hashid`, `session` |
| `accounts` | get, edit, signup, invite, subscribe/unsubscribe(_folder), sync, refresh, setup/confirm/reset_two_factor, license, set_custombackup |
| `folders` | get, set, add, edit, moveall, copyall, empty, add_member, remove_member, makeowner, notify_limit, autofollow |
| `items` | add, edit, delete, move, copy, accept, decline, tentative, snooze, dismiss, redirect, resend, recover, whitelist, blacklist, lock, subscribe, document_invite, document_link, importattachment, recording |
| `message` | get, set (compose/save) |
| `private` / `public` | `<resources><NAME/>...</resources>`: user settings / domain+server defaults (see K-config-internals) |
| `tools` | timezone, delivery_report, cancel_delivery, distrib, weather, ticket, quota, signature, telemetry |
| `freebusy`, `spellchecker` (suggest, add), `import` (groupware, csv, ldif, sif, vcard, vcalendar, status), `upload` | |

### Login sequence
```xml
<!-- 1. get key -->
<iq type="get"><query xmlns="webmail:iq:auth">
  <username>user@example.com</username><method>rsa</method></query></iq>
<!-- reply: <hashid>HEX-RSA-MODULUS</hashid><timestamp>T</timestamp> -->
<!-- 2. log in -->
<iq type="set"><query xmlns="webmail:iq:auth">
  <username>user@example.com</username>
  <digest>RSA_HEX("p=...&amp;t=T")</digest><method>RSA</method></query></iq>
<!-- reply root: <iq type="result" sid="wm-..." dlsess="..."> -->
<!-- 3. use -->
<iq type="get" sid="wm-..."><query xmlns="webmail:iq:accounts"/></iq>
<!-- 4. logout: type="set" auth query with the sid and no credentials -->
```
- Timestamp older than 300 s -> `login_expired`. Key pair: `config/_webmail/{private,public}.key` (never read).
- `method=plain` (anything unknown falls back to plain): digest element holds the password.
- `method` values: rsa, rsaip (re-bind session after IP change), plain, sid, externalsid, sip, websocket, meeting, troubleshootingsession, deletetroubleshooting. With `<session>` and no username = resume an existing session.
- 2FA users: password-only auth is refused except through `server/webmail.php`.
- Optional: `language`, `auto_login`, `disable_ip_check`, `ip`, `device_id`, `cookie`.
- The session is checked against the client IP unless disabled. PHP sessions live in `php/tmp/`. `webmail.php` holds the session lock for the whole request, so calls of one session serialize.
- On login the PHP code calls the account API `AuthenticateUserHash`, requires `u_webmailsupport` (`wm_disabled`), checks `validateRemoteIP`, then logs in to groupware.
- Downloads use `server/download.php?dlsess=..&class=attachment&fullpath=..` (`dlsess` = encrypted sid).
- `server/setredirectcookie.php?wa_sid=..` turns a WebAdmin session into the `waid` cookie (redirect_uri restricted to `icewarp.com/`).
- Troubleshooting sessions (`wmtr-...`) let support log in without the password; created by the user with a validity, revocable.

### Listing folders, listing items, reading one item
Generic shapes built from `client/inc/wm_folders.js`, `wm_items.js`, `server/inc/webmailiqfolders.php`, `webmailiqitems.php`; not replayed. `account uid` = the account id from `webmail:iq:accounts` (the address), folder uid as returned by the folder list (e.g. `INBOX`).
```xml
<!-- folders of an account; optional <folder uid=".."/> or <search> inside account -->
<iq type="get" sid="wm-..."><query xmlns="webmail:iq:folders">
  <account uid="user@example.com"/></query></iq>
<!-- reply: <account uid mbox_quota mbox_usage><folder uid="INBOX"><name/>...<type/></folder>... -->

<!-- items of a folder; paging/filter live in item/filter -->
<iq type="get" sid="wm-..."><query xmlns="webmail:iq:items">
  <account uid="user@example.com"><folder uid="INBOX">
    <item><filter><offset>0</offset><limit>50</limit><search>text</search></filter></item>
  </folder></account></query></iq>
<!-- reply: <folder uid count recent offset rights><item uid="123">...</item>... -->

<!-- one item -->
<iq type="get" sid="wm-..."><query xmlns="webmail:iq:items">
  <account uid="user@example.com"><folder uid="INBOX">
    <item uid="123"/></folder></account></query></iq>
```
Other filter elements the server reads: `sort`, `interval`, `fulltext`, `timezone`, `startswith`, `include_ids`, `exclude_ids`, `reset_unread`, `lasttime`, `meeting`, `sql` (and `item/tags`). Attachments of an item: `item atid="..."`.

## 6. TeamChat REST (`/teamchatapi/`)
[file: `webmail/client/inc/team_chat_api.js`, `javascript.js`]
- `POST https://host/teamchatapi/<area>.<method>`, `application/x-www-form-urlencoded` (GET with query string also used). Slack-like.
- Auth parameters in the form: `token` = TeamChat token, `atoken` = same or token from URL. TeamChat token comes from `authenticateteamchatapi` (admin RPC) or the WebClient login reply `teamchat_token`; the server issues it with 3600 s lifetime. HTTP 401 = refresh the token and retry.
- Replies JSON. Booleans are sent as 0/1.
- Methods used by the client: `channels.{create,clone,list,join,leave,exit,invite,kick,rename,delete,setAdmin,setLastSeenId,setAutoFollow,setIsRecent,setNotificationsSettings,historyNoComments}`, `groups.{create,clone}`, `chat.{postMessage,update,delete,createLink,postCodeBlock,updateCodeblock}`, `files.{list,upload,uploadMail,download,thumbnail,avatar,exists,createEmpty,edit,stopedit,invite.info}`, `pins.{add,list,remove}`, `reactions.{add,remove}`, `users.{list,identity,getPresence,setStatus}`, `search.users`, `rtm.{connect,notify}`, `http.download?token=&url=` (proxy), `shortUrl.links`, `iwauthentication.logout`.
