# tool.sh reference (tool v4.0, server 14.3.0.16, seen on a live server)

`/opt/icewarp/tool.sh` = `exec /opt/icewarp/tool "$@"`. Run as the owner: `sudo -u icewarp /opt/icewarp/tool.sh ...` (never as root; exit 7 = cannot switch user). It talks to the server API locally.

## Syntax
`tool [options] <command> <object> <parameters>`

| Command | Use | Writes? |
|---|---|---|
| `get <object> <vars>` | show values | no |
| `display <object> <vars>` | same as get for system, supports wildcards (not listed in help) | no |
| `list certificate ca\|server [<id>]` | list certificates; a specific id also dumps data (sensitive) | no |
| `check account <mask> passpolicy` | accounts failing password policy | no |
| `search <pattern>` | property catalogue: Name, Type, Access (`r/o`), Description | no |
| `export <object> <vars> > file` | CSV/XML; `u_backup`/`d_backup` = base64 whole object | stdout only; `export backup <zip>` / `export groupware` write files |
| `help [topic]`, `--tutorial`, `-v` | help | no |
| `set` / `modify <object>` | change values | **yes** |
| `create` / `delete <object>` | objects (domain, account, remoteaccount, database, backup, certificate, tables) | **yes** |
| `import <object> <file> <vars>`, `import backup <zip> [password]` | | **yes** |
| `migrate database <svc> <from> <to>` | | **yes** |
| `upgrade <oldver>`, `merge <settings-file>`, `log ...`, `manageconfig ...` | | **yes / may** |
| `file batch [file]` | run commands from file or stdin | depends |

Objects: `system`, `domain <d>`, `account <mask e.g. *@example.com>`, `remoteaccount`, `service <svc>`, `userstatistics <from> <to> <filter>`, `database <service> <connstring>`, `backup <file>`, `certificate server|ca`, `settings`, `defaultsettings`.
Database services: accounts, logs, groupware, antispam, dircache, webclient, eas, reports. `create database` also switches the server to it.

Options: `-m/--template=`, `-r/--remote=user:pass@host:32001` (https default; also env `IWS_TOOL_REMOTE` with `-r=`; password on the command line is visible in `ps`), `-p/--path=`, `-f/--filter="u_comment like '%x%'"` (account variables only, not domain), `-q`, `-o` (output to file, for Unicode export), `-h`, `-v`.

`manageconfig` ServiceType: 0 smtp, 1 pop3/imap, 2 control, 3 im, 4 groupware. `manageconfig crypt/encrypt "word"`.
`certificate create server <cert_file> [<ip>|default]`.
`help <topic>` topics: tutorial remote filter certificate file codes import export manageconfig search upgrade check get delete set create. Other names just print the general help.

## Exit codes
0 success; 1 API init error; 2 parameters; 3 API failure; 4 user exists; 5 password policy; 6 env vars not set; 7 cannot switch to process user; 8 invalid property name; 9 domain save error; 10 service management error (also returned by `get service` for an unknown st_ name); 11 backup; 12 restore; 13 storage management; 50+N API errors; 127 generic API error.

## Output format
`name: value`, one per line. Multi-line values continue on following lines without prefix. Strip the name with `sed 's/^[^:]*: //'` (what the shipped scripts do). Unknown name: `Property <x> not found`, rc 8; valid names in the same call are still printed. Do not rely on rc after a pipe.

## display/get wildcard behaviour (observed)
- `display system` with no names: prints nothing (one empty line), rc 0.
- `display system '*'` or `'c_*'`: all 1118 system properties.
- `'c_gw*'`, `'c_*_port'`, `'*port'` work. `get system 'c_gw*'` behaves the same.
- The first output line is the pattern itself with an empty value (`c_gw*: `); skip it.
- **Wildcard matching is case-sensitive** (lowercase): `'C_GW*'` returns nothing, rc 0. Exact names are case-insensitive (`C_GW_IsAvailable` works).
- No match gives rc 0, not an error.
- A bare word without `*` (`gw`) = property not found, rc 8.
- Quote patterns, or the shell expands them.

## Property counts and how to list them
| Object | Prefix | Count | List |
|---|---|---|---|
| system | `c_` | 1118 (display); `search 'c_*'` ~1149 lines incl. header | `display system '*'` |
| domain | `d_` | 202 | `search 'd_*'` |
| account | `u_` | 229 | `search 'u_*'` |
| remote account | `ra_` | 28 | `search 'ra_*'` |
| service statistics | `st_` | 46 | `search 'st_*'` |
`search '*'` (~1950 lines) also shows enum constants (`e_`, `a_`, `m_`, `n_`, `v_`, `g_`, `l_`, `s_`, `t_`, `r_`, `gw_`, `device_`, `member`, `statistics` and others). `search` matching also includes some other-prefix rows, so filter on the first column. Full name list: property-catalog.txt.

## Services
Names accepted by `get service`: `smtp pop3 imap im gw control` (`calendar` answers with "unrecognized service", time 0, runningtime -1). imap and pop3 report the same process.
`st_*`: `st_time st_runningtime` (seconds up) `st_serverin st_serverout st_clientin st_clientout st_server st_client st_serverpeak st_clientpeak st_serverconns st_peakworkingsetsize st_pagefileusage st_workingsetsize`, `st_smtp_message{in,out,failed}`, `st_smtp_failed{gl,virus,cf,staticfilter,filter,rbl,tarpit,spam,spamquarantine,spamrefused,sa,ctbulk,ctspam}`, `st_smtp_{pop3,imap}*`, `st_sip_*`. There is no `st_running`, `st_port` or `st_connections`; for up/down use `systemctl is-active` or `icewarpd.sh --check smtp`.

## Read-only one-liners that were run
```bash
T="sudo -u icewarp /opt/icewarp/tool.sh"
$T -v                                    # Version: 4.0
$T get system c_version c_date           # c_version: 14.3.0.16
$T get system c_system_storage_dir_logpath
$T display system 'c_*_port'
$T display system 'c_system_services_*'
$T display system 'c_system_storage_accounts_*'
$T display system 'c_system_tools_backup*'
$T get system c_system_tools_watchdog_smtp c_system_tools_watchdog_control
$T search 'u_*'
$T get service smtp st_runningtime st_serverin st_serverout
$T get domain '*' d_type                 # one line per domain (names are printed)
$T help codes
```
Not run here (from help; would read account data): `get account "*@example.com" u_name u_admin`, `export account "*@example.com" u_backup`, `check account "*@*" passpolicy`, `get userstatistics 2026/01/01 2026/01/31 "*"`.
`display system` prints licence, keys and passwords-related fields in clear: mask before sharing output.

## Well-known names used by shipped scripts
`c_version c_niceversion c_configpath c_installpath c_gw_isavailable c_system_storage_dir_logpath c_system_storage_accounts_odbcconnstring c_gw_connectionstring c_as_challenge_connectionstring c_license c_license_xml c_reference c_onlinelicense c_obtaintriallicense c_accounts_policies_pass_{enable,useralias,minlength,digits,nonalphanum,alpha,upperalpha}`; variables `d_description d_adminemail u_name u_password u_admin`.
