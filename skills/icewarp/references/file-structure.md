# /opt/icewarp file structure (seen on 14.3.0.16, RHEL9 x64 build on Rocky 9.9)

Contents: Top level | config/ (names only for sensitive items) | systemd units (`/etc/systemd/system`, written by the installer) | Scripts | Host integration

Install dir, run user and platform come from `/etc/icewarp/icewarp.conf` (root, 644): `IWS_INSTALL_DIR`, `IWS_LIB_DIR=lib64`, `IWS_PROCESS_USER=icewarp`, `IWS_VERSION`, `IWS_OLDVERSION`, `IWS_DEFAULT_LOCALE`, `IWS_PLATFORM`. Every script sources it.
User `icewarp` (system uid, home /opt/icewarp, shell /sbin/nologin, own group only). Partition `/opt` is separate here. Root dir `icewarp:icewarp 755`.

Mode gotcha: most dirs are `744` (read without x), so other users cannot traverse or stat them; use `sudo`. Files inside can be 644 (`license.key`, `encryption.key`, `accounts.db`), protected only by the parent dir mode. Never `chmod +x` `config/` for others.

## Top level
| Path | Kind | Size | Mode | Purpose |
|---|---|---|---|---|
| `control smtp pop3 im cal` | code | ~20 MB each | 744 | service daemons (cal = groupware) |
| `tool`, `sendmail` | code | ~20 MB | 744 | CLI API tool, sendmail-compatible injector |
| `*.sh` | code | | 744 | wrappers, see below |
| `config/` | config + data + secrets | 70 MB | 744 | settings, accounts DB, keys, certs, LDAP |
| `mail/` | data | 162 MB | 770 | mail store (`mail/_temp/` = shared temp) |
| `archive/` | data | 260 MB | 770 | message archive |
| `backup/` | data | 302 MB | 770 | nightly `YYYY-MM-DD-0200.zip` (~77 MB, 660), `*.db` copies, `account.log`, `antispam.log` |
| `calendar/` | data | 6 MB | 744 | `groupware.db`, `groupwarev2.db`, `activesync/db/sync.db`, `photo_cache/`, `default/` |
| `spam/` | config + data | 2 MB | 744 | `spam.db`, `antispam.db`, `rules/`, `template/{low,medium,high}`, `default/`, `commtouch/`, `divtcha/`, `fonts/` |
| `logs/` | logs | 212 MB | 744 | see logs.md |
| `status/YYYY/` | stats | 324 KB | 770 | daily XML `{s,p,c,m}YYYYMMDD.xml` |
| `temp/` | cache | 89 MB | 770 | AV/AS temp (`temp/sophos/`, `temp/ASLive/`) |
| `var/` | runtime | 40 KB | 744 | PID files, unix sockets `.pipe.*`, `php.socket`, `.mutex.*`, `ctipd.stats` |
| `html/` | code (web) | 257 MB | 744 | `webmail admin activesync autodiscover calendar webdav freebusy ischedule collaboration conference teamchat sms reports rpc install dir _shared` |
| `php/` | code + config | 59 MB | 744 | bundled PHP FPM: `php-fpm.conf`, `php.ini`, `ext/`, `tmp/` (sessions) |
| `scripts/` | code | 220 KB | 744 | admin scripts |
| `lib64/` (`lib/` almost empty) | code | 85 MB | 744 | bundled libraries |
| `ldap/` | code | 5 MB | 744 | bundled OpenLDAP (`bin sbin libexec lib`) |
| `sophos/` | code + data | 424 MB | 744 | savdid + virus data (`vdl/`, `ide/`, 770) |
| `sophos-as/` | code | 32 KB | 744 | Sophos anti-spam stub (unit masked here) |
| `cyren/` | code + config | 13 MB | 744 | `ctasd*`, `ctipd*`, `*.conf` |
| `yoda/` | code | 89 MB | 744 | file analysis libs (`lib`, `magicfiles`); units `yoda` and `yoda-scan` installed, disabled |
| `xmppbridge/` | code | 16 MB | 744 | unit `xmppbridge` installed, disabled |
| `onlyoffice/` | code | 203 MB | 744 | only `docbuilder/`; no document server |
| `install/` | installer files | 229 MB | 744 | |
| `xml/` | code/config | 13 MB | 744 | UI/server translations (`lang/`, `server/` incl. `fa`), templates (`welcome`, `recording_email`) |
| `doc/ examples/ api/` | docs/samples | | 744 | `api/` has C#, Delphi, PHP XML-RPC examples |
| `groupware/holidays/<cc>/` | data | 5 MB | 744 | holiday files |
| `enchant/` | data | 62 MB | 744 | spell dictionaries |
| `modules/` | code | 768 KB | 755 | |
| `telemetry/` | telemetry | 25 MB | 744 | |
| `senderid_white`, `senderid_blue` | data | 0 | 660 | written by Cyren outbound (inferred) |

## config/ (names only for sensitive items)
| File / dir | Mode | Format | Purpose |
|---|---|---|---|
| `settings.cfg` | 660 | IceWarp internal | **main server settings**; edit only through tool.sh or the consoles |
| `webserver.dat` | 644 | XML `<WEB>` | web server: vhosts, aliases, MIME, compression, FCGI/PHP, modules, access, logging |
| `content.xml` | 644 | XML | content filters |
| `servicebind.dat` | 644 | text `Name;;port;;0;` | extra bindings (here: Control 32000, ControlSSL 32001) |
| `siprules.dat` | 660 | text | SIP rules |
| `topreplydelimiters.dat` | 644 | text | reply delimiters |
| `sharedimap.dat` | 660 | text | shared IMAP |
| `certnew.dat`, `jitsicert.dat` | 644/660 | sensitive | certificate material |
| `acmekey.dat` | 660 | sensitive | ACME (Let's Encrypt) account key |
| `dtls.pem` | 660 | sensitive | DTLS cert/key |
| `license.key` | 644 | sensitive | licence |
| `encryption.key` | 644 | sensitive | server encryption key |
| `accounts.db` | 644 | SQLite (inferred from name and connection string) | accounts and domains; stale if the server uses an external database |
| `accounts.migrated` | 644 | empty flag | |
| `directorycache.db` | 640 | SQLite (inferred) | directory cache |
| `pertasks.dat.lock` | 660 | lock | scheduled tasks |
| `setup_dont_ask_sentry_reporting` | 644 root | empty flag | |
| `_certstorage/` | 755 | sensitive | certificates |
| `_acmechallenge/` | 770 | | ACME challenges |
| `_webmail/` | 744 | XML + keys | `server.xml`, `spellchecker.xml`, `images/`, `private.key`, `public.key` (sensitive) |
| `<domain>/` (one per mail domain) | 755 | mixed | `domainkey.dat` (DKIM, sensitive), `twofactor.dat` (sensitive), `public-folders.txt`, `domain-change.dat` |
| `##internalservicedomain.icewarp.com##/` | 770 | | built-in service domain |
| `default/` | 744 | factory copies | `webserver.dat content.xml servicebind.dat siprules.dat topreplydelimiters.dat cert.pem` |
| `ldap/etc/` | 644 | OpenLDAP | `slapd.conf(.default)`, `ldap.conf(.default)`, `schema/`, `DB_CONFIG.example` |
| `ldap/data/` | 600/644 | BerkeleyDB (bdb) | LDAP database |
| `sophos/savdid.conf` | 660 | savdid syntax | AV daemon config |

## systemd units (`/etc/systemd/system`, written by the installer)
All five core units: `Type=forking`, `User=icewarp`, `Restart=on-failure` (30 s), `LimitNOFILE=65535`, `AmbientCapabilities=CAP_NET_BIND_SERVICE`, `ExecStart=/bin/bash -c "source /opt/icewarp/scripts/env && /opt/icewarp/<bin>"`, `ExecStopPost=icewarpd.sh --finalize`, optional env `var/env-<svc>`.

| Unit | Starts | State here |
|---|---|---|
| icewarp-control | `control` (also web server) | enabled, active |
| icewarp-smtp | `smtp` | enabled, active |
| icewarp-pop3 | `pop3` (POP3 + IMAP) | enabled, active |
| icewarp-im | `im` | enabled, active |
| icewarp-cal | `cal` (groupware; icewarpd name `gw`) | enabled, active |
| icewarp-sophos | `sophos/savdid -c config/sophos/savdid.conf`; `Restart=no` | static, active |
| icewarp-ldap | `ldap/libexec/slapd` with `$IWS_LDAP_*` from `config/ldap/etc/env`; **User=root**, `PartOf=icewarp-control` | static, inactive |
| icewarp-sophos-as | | masked |

No units for cyren (`ctasd`, `ctipd`) or php-fpm: they are children/daemons of the control service (inferred: start times seconds after control, PPID 1). Restarting control restarts them (inferred).
`iw-watch.service` on this host is a hardening helper, not part of IceWarp.

## Scripts
| Script | What it does |
|---|---|
| `icewarpd.sh --start\|--stop\|--restart\|--check [control\|smtp\|gw\|pop3\|im\|all]`, `--schedule`, `--finalize` | wrapper over `sudo systemctl`. `--check` takes no `all`, exit 0 running / 255 not. `--schedule` = `systemd-run --on-active=5`. `all` start order control,smtp,gw,pop3,im; stop reverse. `--finalize` stops ldap/sophos when no IceWarp service runs. Appends to `logs/icewarpd/YYYYMMDD.log` |
| `tool.sh` | sources icewarp.conf, `exec tool "$@"` |
| `wizard.sh` -> `scripts/wizard.sh` | interactive menu (`scripts/wizard/menu.lst`): domains/users add/delete, licence, storage setup (MySQL/SQLite), debugging tools (crash dumps, pack debug info). Deletes and recreates `logs/wizard/icewarpserver-wizard-cmd.log` |
| `sendmail.sh` | `exec sendmail "$@"` |
| `upgrade.sh [oldver]` (same as `scripts/setup/upgrade.sh`) | starts server, `tool.sh upgrade <old> 1`, runs `scripts/script.php` if present, sleeps 10, **restarts all**. Not read-only |
| `uninstall.sh` | disables/removes all units, removes `/etc/sudoers.d/icewarp_*`, `/etc/icewarp`, **the install dir**, informs licence server |
| `scripts/env` | exports `LDAPCONF` |
| `scripts/php.sh <file>` | bundled PHP CLI with `php/php.ini` |
| `scripts/phpd.sh [WEBAPPMAXTHREADS= BINDIP= MAXROUNDS= RESTART500=]` | kills and restarts php-fpm (default 15 workers), lock `var/phpd.lock`, stderr `logs/phpstartup.log` |
| `scripts/slapd.sh` | manual slapd start, log `logs/ldap/slapd.log` |
| `scripts/waitgw.sh` | polls `C_GW_IsAvailable` up to 60 s (uses `./tool.sh`) |
| `scripts/sales.sh`, `scripts/setup/liccheck.sh` | run `sales` / `liccheck` binaries |
| `scripts/getlibs.sh <bin> [dir]` | copy ldd libs and tar them (debug) |
| `scripts/inc/functions.sh` | shared helpers, `get_api_variable`/`set_api_variable` |
| `scripts/platform` | supported distro list (RHEL/Rocky/Alma 9 x86_64) |
| `scripts/setup/{RHEL,DEB}-icewarp.init` | SysV templates (unused with systemd) |
| `scripts/wizard/*.sh` | `domain_add/del`, `user_add/del` (tool.sh create/delete), `createtables`, `db_mysql`, `db_sqlite`, `license_operations`, `debugging_tools`, `ssl_gen_cert` (**legacy weak: RSA 1024**, overwrites `config/cert.pem`), `submitconf` (batch-loads `config/system.conf`) |
`wizard/db_*` set `C_System_Storage_Accounts_ODBCConnString`, `C_GW_ConnectionString`, `C_AS_Challenge_ConnectionString`, then `create tables`.
Exit codes `user_add.sh` handles: 4 account exists, 5 password policy.

## Host integration
- **sudoers**: `/etc/sudoers.d/icewarp_{cal,control,icewarpd,im,ldap,mundi,pop3,smtp,sophos,xmppbridge,yoda,yoda-scan}`, all `%icewarp ... NOPASSWD`: `systemctl start|stop|restart|is-active` per unit, delayed restarts, and `systemd-run --on-active=5 /opt/icewarp/icewarpd.sh --start|--stop|--restart <svc>`. (mundi, xmppbridge, yoda, yoda-scan rules exist without units.)
- **cron**: no IceWarp entries (root, icewarp, /etc/cron.*). Scheduling (backup, log deletion, updates) is internal to IceWarp (inferred).
- **timers**: none for IceWarp. **logrotate**: no IceWarp file (also none in rsyslog.d/tmpfiles.d). **limits.d**: nothing for IceWarp; limits come from the units.
- **firewalld** (zone public): ports 22, 25, 80, 110, 143, 443, 465, 587, 993, 995 /tcp; services cockpit (package not installed), dhcpv6-client, ssh; no rich rules; no custom service XML.
- **SELinux** (enforcing): no IceWarp policy module, no custom fcontext or port entries seen. Files are `usr_t` (`var/` is `var_t`), all daemons run unconfined-style as `system_u:system_r:initrc_t:s0`. So SELinux does not confine IceWarp here.
