# IceWarp 14.3.0.16 core daemons (Linux), from readable facts and live state. Nothing decompiled.

## 1. Binaries
- `control smtp pop3 im cal sendmail tool`: stripped x86-64 ELF, ~21 MB each, **Free Pascal 3.2.2** (build string dated 2026/12/07). Different files (different hashes) but their embedded strings are practically identical: one shared codebase compiled into seven programs. So a string (option, table, path) found in one binary says nothing about **which** daemon uses it. [obs]
- Linked libs, same for all seven (`readelf -d`): glib, OpenSSL 3, zlib, pcre2, libxml2, uchardet, redlock (Redis-style locks: `c_system_services_imap_redlock_*`), OpenLDAP lber/ldap_r, **libmariadb**, **libsqlite3**, rabbitmq, libarchive, gd, libsrtp, libcap. RUNPATH `$ORIGIN/lib64:$ORIGIN/ldap/lib`. `ldd` as icewarp: ssl, crypto, sqlite come from `lib64/`, lber/ldap_r from `ldap/lib/`, but **`libmariadb.so.3` comes from the OS** (`/lib64`, package `mariadb-connector-c`): an OS update or removal affects the MySQL connection. SQLite is bundled; no DB server. [obs]
- Helpers (`readelf -d`): `ctasd.bin`/`ctipd.bin` need only libstdc++, libbz2 and libc-family libs; `savdid` needs `libsavi.so.3` (RPATH `/usr/local/lib`), pthread, libc. [obs]
- PHP helpers in `lib64/`: `libapi.so`, `libphpapi.so`; also `libAPNClient.so`, `libicekrb.so` (Kerberos), tcmalloc. PHP extensions: `iw imap mailparse template tnef` + opcache, ionCube; redis/igbinary/msgpack shipped but not enabled in php.ini. [obs]

## 2. Processes, threads, open files (snapshot)
| Process | Threads | Files held open (besides sockets/pipes) |
|---|---|---|
| control | ~125 | `var/control.pid`; mutexes CertManagement, DirectoryCache, DbLockAccounts, **DbLockWebClient**; `config/accounts.db`, `config/directorycache.db`, `spam/antispam.db`; a few mail files |
| smtp | ~45 | pid; CertManagement, DirectoryCache, DbLockAccounts |
| pop3 | ~77 | same three mutexes |
| cal | ~25 | same + `calendar/groupwarev2.db` |
| im | ~14 | same three |
| ctasd.bin (2x watchdog+worker) | 1 + 9/10 | ~260 files under `temp/ASLive/` each (engine data) |
- Mutex files: `var/.mutex.Global\IceWarp<Name>Mutex` (backslash is part of the name).
- Thread names are just the process name: threads cannot be told apart from outside.
- **No daemon keeps a log file open**: logs are opened, appended, closed. You cannot find a log writer with `lsof`.
- SQLite handles above date from before the DB migration (K-databases §0).

## 3. Who starts and watches whom
- systemd starts `control smtp pop3 cal im` (and savdid): `Type=forking`, `Restart=on-failure`, `RestartSec=30`, `StartLimitBurst=10`, `TimeoutSec=10` (control unit read), `ExecStopPost=icewarpd.sh --finalize`, env from `/etc/icewarp/icewarp.conf` and optional `var/env-<svc>` (absent here: the place for per-service env such as `IW_DB_*` [inf]).
- `control` starts PHP through `scripts/phpd.sh` (the string sits in webserver.dat next to the socket) and Cyren `ctasd`/`ctipd` [inf]; `ctasd` has its own watchdog parent.
- Internal watchdog: `c_system_tools_watchdog_{control,smtp,pop3,im,gw}=1`; `_int=0`; `c_system_tools_watchdog_check_protocols=0` (+ `_check_iplist`). Daemons may restart each other with `sudo systemctl` / `sudo /usr/bin/systemd-run --on-active=5 icewarpd.sh ...` (command strings in the binary, matching the sudoers rules). **So a service you `systemctl stop` could be restarted by the watchdog** [inf; not tested].
- Start-type properties `c_system_services_{control,smtp,pop3,im,gw}_startup` = 0 here.

## 4. Start / stop (`icewarpd.sh`, unit files) [file]
- `--start|--stop|--restart <svc>` = `sudo systemctl` on `icewarp-<svc>` (`gw` -> `icewarp-cal`), each logged with date, user and `pstree` to `logs/icewarpd/YYYYMMDD.log` (useful to find **who** restarted a service).
- `all`: stop order im, pop3, gw, smtp, control. Result check is `systemctl is-active` (prints OK/ERROR).
- `--schedule` defers 5 s via `systemd-run`.
- Before using the API the script calls `tool.sh get system C_System_Storage_Dir_LogPath`, so a broken tool/API also breaks its logging.

## 5. php-fpm (`php/php-fpm.conf`, started by `scripts/phpd.sh`)
`listen=var/php.socket` (mode srw-rw----), pool `www` user icewarp, `pm=static`, `max_children=$PHP_FCGI_THREADPOOL` (default 15; phpd.sh args `WEBAPPMAXTHREADS= BINDIP= MAXROUNDS= RESTART500=`; values in webserver.dat `FCGI_THREADPOOL`, `FCGI_MAXROUNDS`), `pm.max_500`, `pm.max_rss=512M`, `request_slowlog_timeout=120`, pid `var/phpd.pid`, log level warning. `chdir` prefix = `scripts/`. phpd.sh kills the old master (TERM, 1 s, KILL), removes the socket, uses a lock file (`var/phpd.lock`, stale after 20 s): running it again as icewarp should restart PHP alone (**not tested**; without arguments it uses its own defaults, not the `webserver.dat` values, and it needs the IceWarp environment variables).
Capacity: 15 workers; WebClient calls of one session serialize (session lock); ActiveSync long polls occupy workers [inf].

## 6. Request path
browser -> `control` (TLS, rewrites, static files) -> FastCGI `var/php.socket` -> php-fpm worker -> `html/<app>` -> `iw.so` -> unix pipes `.pipe.IceWarpControl` / `.pipe.IceWarpCalendar` / DB. `/icewarpapi/`, `/teamchatapi/` answered inside `control` [inf]; `/oauth/` by `modules/liboauthmodule.so`.

## 7. Other units on disk (correction to S-file-structure)
`/etc/systemd/system/` also has `xmppbridge.service`, `yoda.service`, `yoda-scan.service`, `mundi.service`. `xmppbridge` is disabled and inactive (checked); the others were not checked. xmppbridge: `User=icewarp`, `-config=xmppbridge/xmppbridge.xml`, `Restart=on-failure` 120 s, optional `/etc/sysconfig/xmppbridge`.
