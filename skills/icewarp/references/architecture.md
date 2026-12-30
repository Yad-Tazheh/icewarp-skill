# Architecture of one single-server IceWarp (seen on 14.3.0.16)

Contents: Processes | PHP / web | Internal channels (unix sockets in `var/`, observed with `ss -xp`) | Listeners | Components | External flows | Databases | Feature daemons | Not on this server

## Processes
| Process | Parent | User | Unit / started by | Threads / RSS |
|---|---|---|---|---|
| `/opt/icewarp/control` | 1 | icewarp | icewarp-control | 128 / 134 MB |
| `/opt/icewarp/smtp` | 1 | icewarp | icewarp-smtp | 46 / 79 MB |
| `/opt/icewarp/pop3` | 1 | icewarp | icewarp-pop3 | 78 / 212 MB |
| `/opt/icewarp/cal` | 1 | icewarp | icewarp-cal | 28 / 76 MB |
| `/opt/icewarp/im` | 1 | icewarp | icewarp-im | 16 / 63 MB |
| `sophos/savdid -c config/sophos/savdid.conf` | 1 | icewarp | icewarp-sophos | 31 / 478 MB |
| `php-fpm: master (php/php-fpm.conf)` + 15 `pool www` | 1 | icewarp | `scripts/phpd.sh` (inferred from control) | ~55-60 MB each |
| `./ctasd.bin -l /opt/icewarp -c cyren/ctasd.conf --pid var/ctasd.pid` (watchdog + worker) | 1 | icewarp | started by IceWarp (inferred) | |
| `./ctasd.bin ... -c cyren/ctasd-out.conf` (watchdog + worker) | 1 | icewarp | same | |
| `./ctipd.bin ... -c cyren/ctipd.conf` | 1 | icewarp | same | |

## PHP / web
The web server is built into `control` (80/443). PHP goes over FastCGI to unix socket `var/php.socket` served by the bundled php-fpm (edge control->socket inferred). One pool `www`: `pm=static`, `max_children=${PHP_FCGI_THREADPOOL}` (15; `webserver.dat` FCGI_THREADPOOL=15), `max_requests` from MAXROUNDS, `pm.max_rss=512M`, slowlog 120 s, `security.limit_extensions=.php .html .wml`. php.ini: `memory_limit=1024M`, upload/post 1024M, `max_execution_time=1920`, `disable_functions` blocks exec family, `session.save_path` set twice (last: `php/tmp/`), extensions imap, iw, mailparse, template, tnef.
PHP talks back to the server over `var/.pipe.IceWarpControl` and `var/.pipe.IceWarpCalendar` (observed).

## Internal channels (unix sockets in `var/`, observed with `ss -xp`)
| Socket | Owner | Observed clients |
|---|---|---|
| `.pipe.IceWarpControl` | control | php-fpm, smtp, control |
| `.pipe.mtcpipeIceWarpControl` | control | smtp, pop3, cal |
| `.pipe.IceWarpCalendar` | cal | php-fpm, pop3, control |
| `.pipe.IceWarpPOP3` | pop3 | smtp, control |
| `.pipe.IceWarpIM` | im | pop3, control |
| `.pipe.IceWarpSMTP` | smtp | control |
| `php.socket` | php-fpm | none at the time |
| `ctipd.stats` (dgram) | ctipd | |
No local TCP connections between processes were open at sampling time.

## Listeners
| Port | Bind | Proto | Process | Firewall open | Needed for |
|---|---|---|---|---|---|
| 22 | 0.0.0.0, [::] | tcp | sshd | yes | administration |
| 25 | 0.0.0.0 | tcp | smtp | yes | server-to-server mail |
| 465 | 0.0.0.0 | tcp | smtp | yes | SMTPS submission |
| 587 | 0.0.0.0 | tcp | smtp | yes | submission |
| 110 / 995 | 0.0.0.0 | tcp | pop3 | yes | POP3 / POP3S |
| 143 / 993 | 0.0.0.0 | tcp | pop3 | yes | IMAP / IMAPS |
| 80 / 443 | 0.0.0.0 | tcp | control | yes | webmail, WebAdmin, ActiveSync, WebDAV, autodiscover |
| 32000 / 32001 | 0.0.0.0 | tcp | control | no | admin / remote console HTTP / HTTPS (`servicebind.dat`) |
| 32002 | 0.0.0.0 | udp | control | no | push server (`c_pushserver_port`) |
| 42147 (random) | 0.0.0.0 | udp | control | no | random client socket, a different number after each restart; not a service port |
| 8080 | 0.0.0.0 | tcp | ctipd | no | Cyren IP reputation, local HTTP |
| 8088 | 0.0.0.0 | tcp | ctasd (ctasd.conf) | no | Cyren anti-spam, inbound |
| 8089 | 0.0.0.0 | tcp | ctasd (ctasd-out.conf) | no | Cyren outbound spam |
| 4010 | 127.0.0.1 | tcp | savdid (SSSP) | no | antivirus (`c_av_sophos_server_port`) |
| 34695 (random) | 127.0.0.1 | tcp | im | no | internal, only on 127.0.0.1, a different number after each restart |
| 323 | 127.0.0.1, ::1 | udp | chronyd | no | time |

IceWarp listens on IPv4 only here (only sshd on IPv6). The IM daemon runs but does **not** listen on 5222/5223/5269 although those ports are configured: XMPP belongs to the separate `xmppbridge` service, installed but disabled here (see `verified-answers.md`). Not listening either: GW 5229, LDAP 389/636, FTP 21/990, SIP 5060/5061, SOCKS 1080, minger 4069/4070.

## Components
`==>`/solid = observed, dotted = inferred.
```mermaid
flowchart LR
  control["control: web 80/443, admin 32000/1"]
  smtp; pop3["pop3 (POP3+IMAP)"]; cal["cal (groupware)"]; im
  php["php-fpm x15"]; av["savdid :4010"]
  ctasd["ctasd :8088 / :8089"]; ctipd["ctipd :8080"]
  acc[("config/accounts.db + directorycache.db")]
  gw[("calendar/groupwarev2.db")]
  asdb[("spam/*.db")]
  mail[("mail/")]
  control -.FastCGI php.socket.-> php
  php -->|.pipe.IceWarpControl| control
  php -->|.pipe.IceWarpCalendar| cal
  smtp -->|mtcpipe| control
  pop3 -->|mtcpipe| control
  smtp -->|.pipe.IceWarpPOP3| pop3
  pop3 -->|.pipe.IceWarpCalendar| cal
  pop3 -->|.pipe.IceWarpIM| im
  control -->|.pipe.IceWarpIM| im
  smtp -.scan.-> av
  smtp -.HTTP.-> ctasd
  smtp -.HTTP.-> ctipd
  control -->|open file| acc
  smtp --> acc
  pop3 --> acc
  im --> acc
  cal --> acc
  php --> acc
  cal -->|open file| gw
  smtp -->|open file| asdb
  control --> asdb
  smtp -.-> mail
  pop3 -.-> mail
```

### The same server with an external database
Observed after the move to MySQL/MariaDB: 16 connections to port 3306 at one moment (cal 5, pop3 4, control 3, im 2, smtp 2). The PHP edge is inferred. Mail files stay on local disk.
```mermaid
flowchart LR
  subgraph ICE["IceWarp host"]
    control; smtp; pop3; im; cal; php["php-fpm"]
    mail[("mail/ on local disk")]
  end
  subgraph DBH["Database host"]
    db[("MariaDB / MySQL :3306<br/>accounts, dircache, groupware, antispam, ActiveSync")]
  end
  control --> db
  smtp --> db
  pop3 --> db
  im --> db
  cal --> db
  php -.-> db
  smtp -.-> mail
  pop3 -.-> mail
```

## External flows
```mermaid
flowchart LR
  mta[Other MTAs] -->|25| smtp
  mua[Mail clients] -->|465 587| smtp
  mua -->|110 995 143 993| pop3
  web[Browsers / mobile / DAV] -->|80 443| control
  adm[Admin] -->|443 web admin| control
  adm -->|22 SSH| sshd
  adm -.32000/32001 blocked by firewalld.-x control
  smtp -.25 outbound.-> mta
  ctasd -.HTTPS/HTTP to Cyren.-> cyren[Cyren datacenter]
  ctipd -.-> cyren
  control -.ACME, licence, updates, telemetry.-> ext[Internet]
```
Observed inbound at sampling: 443 (several), 587, 22.

## Databases
**Corrected:** this table shows the server while it still used SQLite files. The same server was then moved to an external MySQL/MariaDB (`;3;2` at the end of the strings), so never assume the engine: read it as described in `databases.md`. With an external database the daemons and PHP hold connections to port 3306 of the database host, and the old SQLite files stay behind as stale copies.

| Data | Setting | Value shape |
|---|---|---|
| accounts | `c_system_storage_accounts_odbcconnstring` | `path.db;user;pass;host;7;3` (6 fields; `7;3` = SQLite, `3;2` = MySQL/MariaDB) |
| groupware | `c_gw_connectionstring` | same shape |
| anti-spam challenge | `c_as_challenge_connectionstring` | same shape |
| directory cache | `c_accounts_global_accounts_directorycacheconnectionstring` | same shape |
| ActiveSync | `c_activesync_dbconnection` | `sqlite:/opt/icewarp/calendar/activesync/db/sync.db` |
No database server runs on the IceWarp host itself (only the MariaDB client connector library).

## Feature daemons
- AV: Sophos via savdid on localhost (`threadcount 30`, scan time 15 s, virus data `sophos/vdl`, `sophos/ide`). No ClamAV.
- AS: built-in engine inside the IceWarp processes (`c_as_general_enable=1`); **Cyren daemons are running** and `c_as_live_enable=1`. Later on the same server the value was 0 and neither `ctasd` nor `ctipd` ran, nor listened: they follow this setting. Sophos anti-spam unit masked.
- Groupware: `cal` + `groupwarev2.db`. ActiveSync on (`c_activesync_active=1`), WebDAV on.
- LDAP: bundled slapd, `c_system_services_ldap_enable=0`, unit inactive. GW LDAP off.
- IM daemon running; TeamChat flag off; meetings off (`c_meeting_provider=jitsi`, not installed).

## Not on this server
Docker/containers, OnlyOffice document server (`c_webdocuments_enabled=0`), HA/clustering/load balancer, separate web server (nginx/httpd), redis, TURN, XMPP bridge, yoda, yoda-scan and mundi (units are installed but disabled), FTP, SOCKS, SIP (disabled), SMS (disabled).

