# Web service (Control): sites, access, rewrite, PHP/FastCGI, proxy

Runs inside the Control service (80/443, 32000/32001; ports in System > Services). Several statements are old (ISAPI, Flash uploader, PHP ISAPI dll).

## 1. Sites (Web Service > General)

Buttons: Add, Edit, Copy, Delete, "Edit File" (raw site definitions; careful), Start/Stop (local console only).

| Web Site tab | Meaning |
|---|---|
| Active; Host | `;` separated, masks `*.example.com` |
| Home directory; IP Address | site root; optional IP binding |
| Use Default Settings / Use Custom Settings | (not for Default site). Default rewrites are inherited even with custom |
| Enable W3C logging | custom settings only; path with yyyy mm dd (directory -> `yyyymmdd.log`); delete older than N days (0 = never) |

Other tabs:
| Tab | Settings |
|---|---|
| Documents | default documents in order (e.g. index.html, index.wml, index.php); if none: listing if allowed else not found |
| Options | Read (GET/HEAD), Scripts, Directory content listing (also set a default vhost), Write (PUT), Executables, WebDAV, Keep open HTTP connections, Maximum connections (excess gets 503) |
| Directory Aliases | Alias + Path (see section 3) |
| Error Responses | error code, Source File (full path) / URL (local relative) / Default |
| HTTP Header | Expiration None / Immediate / After minutes; custom header name+value |
| MIME | extension -> type; Compress = gzip |
| Scripting | extension -> application: ISAPI dll, CGI `(cgi)path`, FastCGI `host:port` |
| Access, Rewrite | below |

Dependency: WebDAV must be running with a correct URL for SmartAttach and document editing, so do not disable it blindly. [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/WebDAV.htm]

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/General.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Web Site.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Documents.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Options.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Error Responses.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/HTTP Header.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/MIME.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Scripting.htm]

## 2. Access tab

- Rules are ordered; **first match wins**. No rule = everyone allowed. To restrict: Grant specific first, then Deny all.
- Fields: URI (folders must end in `/*`), IP (blank = all), Not (negate IP), Grant/Deny, Basic HTTP auth, Kerberos/SSO auth, user check "independent" (Username/Password fields) or "against system accounts", Username (local user in `[brackets]`), Password, Kerberos service + keytab, User condition, "User is domain administrator" / "User is administrator" (never both: locks everyone out).
- Deny-one/allow-others only works with IPs, not usernames.
- Example use: protect `/reports/challengelist.html*` with IP `NOT 127.0.0.1` Deny (see antispam-antivirus.md).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Access.htm]

## 3. Rewrite and aliases

- Rewrite tab: Source, Destination, RegEx checkbox, order arrows.
- Non-RegEx: always an HTTP redirect (visible). `/data/ -> /otherdata/` drops the remainder; use wildcards `/data/* -> /otherdata/*` to keep it; host `example.com* -> www.example.com*` (host required in destination; only for default vhost); protocol `http://www.example.com* -> https://www.example.com*`; `*/.* -> /` hides dot directories.
- RegEx: mod_rewrite syntax, internal rewrite unless `[R]`; `$1..$n`. Flags after a space in `[]`: R redirect, L last (**default if no flags**), F 403, C chain (failed rule skips following C rules), RP reverse proxy, `V=VAR` match a server variable, `[]` continue processing. Destination `-` = no replacement.
  - `^/data/(.*) -> http://server/$1 [R]`
  - `^/comprar -> /purchase [R]`
  - vhost condition: `^(www\.example\.com)?$ - [V=HTTP_HOST,C]`
  - V variables: HTTP_HOST, HTTP_REFERER, HTTP_USER_AGENT, THE_REQUEST, REMOTE_IP, CERT_SUBJECT/ISSUER/FLAGS, CERT_SERVER_SUBJECT/ISSUER/FLAGS.
- Reverse proxy, as printed on the page: source `$/proxy/.*^` (misprint: `^` starts and `$` ends a regex, and `$1` in the destination needs a group; write `^/proxy/(.*)$`; not tested), destination `http://server/uri/$1 [L,P,RP=/proxy/=http://server/uri/\]` (RP rewrites links in the returned HTML).
- **Gotcha:** a blanket HTTP->HTTPS rewrite can break WebClient file upload; disable Flash uploader / "HTTP Flash Upload in SSL Session" (legacy).
- Directory Aliases: no pattern matching; only the leading part of the URI is replaced. Absolute (`/data/ -> /www/mydata/`) or relative (no leading `/` in destination: `/mail/ -> webmail/`).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Rewrite.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Directory Aliases.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Re-Write Tutorial/Non-RegEx Rewrites.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Re-Write Tutorial/Re-Write Tutorial.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Re-Write Tutorial/RegEx Rewrites.htm]

## 4. PHP / FastCGI

- FastCGI is default since v10 (dropdown in Web Service settings switches modes; finer edits in `<install>/config/webserver.dat`). Seen on 14.3.0.16: `.php` and `.html` use `(fastcgi)var/php.socket;scripts/phpd.sh`. The Scripting page still calls ISAPI the default (older text).
- `webserver.dat` extension module:

| Platform | `<MODULE>` for `.php` |
|---|---|
| Linux | `(fastcgi)var/php.socket;scripts/phpd.sh` |
| Windows | `(fastcgi);php\php.exe` |
| ISAPI (legacy) | `php\php.dll` |

- Options (`<WEB><OPTIONS>`):

| Tag | Meaning / sample value |
|---|---|
| FCGI_INITSERVERS | instances at start (8) |
| FCGI_MAXSERVERS | max (0) |
| FCGI_MAXROUNDS | requests before IceWarp kills an instance (10000) |
| FCGI_BINDIP | must be set, `127.0.0.1` |
| FCGI_CHECKRUNNING | check instance before send (0; slower) |
| FCGI_ENVIRONMENT | `PHP_FCGI_MAX_REQUESTS=20000` |

- Timeout: default 1800000 ms; per module `<MODULES_TIMEOUT><MODULE TITLE="[activesync]" TIMEOUT="1800000"/></MODULES_TIMEOUT>`, or third field of unnamed module `(fastcgi)var/phpsocket;scripts/phpd.sh;TIMEOUT` (on 14.3.0.16 the socket is `var/php.socket`; seen in `config/webserver.dat`: `[activesync]` 1800000, and globally `<FCGI_TIMEOUT>150000`). ActiveSync heartbeat above 30 min needs a longer timeout. PHP sees `$_SERVER["FCGI_TIMEOUT"]`.
- Thread pooling: per module `<MODULES_THREADPOOL><MODULE TITLE="[activesync]" THREADPOOL="0"/><MODULE TITLE="[wcs]" THREADPOOL="0"/></MODULES_THREADPOOL>` (0 = unlimited). Start with 10 threads (the global tag is `<FCGI_THREADPOOL>`, 15 on 14.3.0.16, inside `<WEB><OPTIONS>`; there `[activesync]` has THREADPOOL -1); restart services.
- **Diagnose webmail hangs:** Control log (debug) `Thread pools: Statistics` / `Global: Inside=0, Free=10, Waiting=0`. Inside = max means slots exhausted: find the cause before raising. Big mailing lists can exhaust them: cap "Maximum number of messages to send out in one minute" on group/list Options (e.g. 40).
- PHP errors: `<install>/logs/phperror.log`. `php.ini` is overwritten by upgrades: customize `php.user.ini` (e.g. uncomment `php_pdo_mysql` for MySQL WebClient storage; windows DLL name).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/PHP Problems and Workarounds/Using FastCGI.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Scripting.htm]

## 5. Built-in forward proxy (Web Service > Proxy)

- General: Active, Parent proxy, Logging (Standard / W3C extended; one file / per day; path; delete older than).
- Security: "Require user authentication" is on by default (define `user:password` in Users or nobody gets in; turning it off makes an open proxy), Proxy Filter (IP/host grant-deny), Proxy Tunnel Filter (local connections).
- Listens on the Web/Control port (docs: default 32000). Keep disabled unless needed.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/Proxy/Proxy - General.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/Proxy/Proxy - Security.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/Proxy/Proxy.htm]
