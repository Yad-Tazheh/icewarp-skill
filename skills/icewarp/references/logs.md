# Logs (seen on 14.3.0.16)

Base dir: `c_system_storage_dir_logpath` = `/opt/icewarp/logs/` (dir `icewarp 744`, most files `660`). Read with `sudo`. Log contents hold addresses and message metadata.

## Directories and files
| Path | Name | Writer | Basis |
|---|---|---|---|
| `logs/` | `sYYYYMMDD.log` | server/service log, SMTP traffic | prefix observed; writer inferred |
| `logs/` | `eYYYYMMDD.log` | errors | inferred |
| `logs/` | `gwv2migrate.log` | groupware DB v2 migration | name |
| `logs/` | `phperror.log` (created on demand) | PHP (`php.ini error_log`) | config |
| `logs/` | `phpstartup.log` | stderr of php-fpm start (`phpd.sh`) | script |
| `logs/php-fpm/` | `php-fpm.log`, `phpslow.log` (>120 s) | php-fpm, level `warning` | config |
| `logs/sql/` | `YYYYMMDD.log` | SQL log (`c_system_sqllogtype=1`); **grows fast: ~12 MB/day idle, 119 MB in one day** | observed |
| `logs/antivirus/` | `YYYYMMDD.log`; `sophos/` subdir | AV updates/engine | inferred from path |
| `logs/maintenance/` | `YYYYMMDD.log` | maintenance / log cleanup | name |
| `logs/setup/` | `icewarp-install.log`, `icewarp-install-error.log` (root) | installer | observed |
| `logs/wizard/` | `icewarpserver-wizard-cmd.log` | wizard.sh (recreated each run) | script |
| `logs/icewarpd/` (on demand) | `YYYYMMDD.log` | `icewarpd.sh` start/stop, with process tree | script |
| `logs/ldap/` (on demand) | `slapd.log` | `scripts/slapd.sh` | script |
| `logs/xmppbridge/` | empty | xmppbridge | |
| `backup/` | `account.log`, `antispam.log` | backup | observed |
File prefixes (`<prefix>YYYYMMDD.log`): `c` control/web, `e` errors including database, `f` FTP, `g` GroupWare, `i` IM, `m` IMAP, `p` POP3, `s` SMTP. A file appears only when that service has a log level above 0 and has traffic. Web access logs are set in `config/webserver.dat` (`LOGGING*`, `DELETELOGS`).
systemd output: `journalctl -u icewarp-smtp` (etc.).

## Line formats (invented examples, same shape)
```
s/e:          SYSTEM     [1A2B] 12:34:56 Example message text
e header:     Version/x  [2026] 12:34:56 Example startup line
sql:          SYSTEM     [00007f0a1b2c3d4e] 12:34:56 DB (00000001)->sql_query Executing ... = 'some_value'
antivirus:    SYSTEM     [0001] 12:34:56 INFO: Update check finished...
maintenance:  SYSTEM     [1234AB] 12:34:56 Old logs deleted
wizard:       2026-01-01 12:34:56.123456789: Command output:
migrate:      12:34:56 Table converted
```
First column = source/peer (IP or keyword), bracket = thread/session id, then time only (date is in the file name).

## Log settings (system properties; values here)
| Property | Value |
|---|---|
| `c_system_log_services_smtp` / `pop3` / `av` | 3 / 2 / 2 |
| `c_system_log_services_{imap,im,gw,control,ftp,ldap,as,sip,sms,syncpush,socks,teamchat,webdocuments,activesync,wcs,meeting,syncml,webdav}` | 0 |
| `c_system_log_{api,dns,mailqueue,performance}` | 0 |
| `c_accounts_global_accounts_maintenancelog` / `authlog` | 2 / 0 |
| `c_system_sqllogtype` | 1 |
| `c_system_log_maxlogsize` | 512000; the property text says bytes, 0 = unlimited |
| `c_system_logging_general_deleteolder` | 7 (days, inferred; rotation is internal) |
| `c_system_logging_general_appendfiles` / `archive` / `archiveto` | 1 / 0 / empty |
| `c_system_logging_general_logrotation` / `logcache` / `logtimeformat` | 0 / 0 / 0 |
| `c_system_logging_general_enableodbclog` / `systemlogfunction` | 0 / 0 |
| `c_system_logging_syslog_active` / `server` / `facility` / `format` | 0 / empty / 7 / 0 |
Level meaning (from `tool.sh search`): 0 none, 1 debug, 2 summary, 3 debug and summary, 4 extended. The numbers are not a simple "more detail" scale: 2 (summary) logs less than 1 (debug).

## Rotation
No logrotate, cron or timer for IceWarp. Daily file per date; IceWarp deletes old ones itself per `deleteolder`. `sql/` files of 4+ days back were still present (within 7).
To read: `sudo -u icewarp tail -n 50 /opt/icewarp/logs/s$(date +%Y%m%d).log`; `du -sh /opt/icewarp/logs/*`.
