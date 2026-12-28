# Open points

| # | Question | Verdict |
|---|---|---|
| 1 | Who writes `s*.log` / `e*.log` | **CONFIRMED (docs + config):** `s` = SMTP service, `e` = errors (incl. DB). Name pattern `<t><serverID>yyyymmdd-nn.log`: c control/web, e errors, f FTP, g groupware, i IM, m IMAP, p POP3, s SMTP (logs.md). Here serverID/nn are empty. SMTP level 3, and `s`,`e` are the only service files. `e` being written by any daemon is inferred. |
| 2 | Where POP3 / IMAP logs go | **CONFIRMED (docs):** `logs/pYYYYMMDD.log` and `logs/mYYYYMMDD.log`. Absent here: IMAP level is 0, which explains no `m` file. No `p` file although POP3 level is 2: most likely no POP3 session has happened yet, since a file appears only with traffic [inf]. |
| 3 | Why IM does not listen on 5222/5223/5269 | **CONFIRMED in substance:** XMPP listening belongs to the separate **XMPPBridge** component: `xmppbridge/xmppbridge.xml(.example)` has `listen :5222,:5269`, the server manages it (`c_system_services_uselocalxmppbridge`, string "XMPPBridge is disabled."; probably `control`, which rewrote the XML 2 s after it started [inf]), and `xmppbridge.service` is **disabled, inactive**. 5223 is not in its listen list (consistent with "obsolete"). **STILL UNKNOWN:** why it was left disabled although `uselocalxmppbridge=1` (licence or installer choice), and whether enabling it works (not tried). |
| 4 | DB codes `7;3` | **CONFIRMED:** fields 5 and 6 of `db;user;pass;host;5;6`. SQLite `7;3`, MySQL `3;2` (wizard scripts `db_sqlite.sh`, `db_mysql.sh`); WebAdmin dashboard treats field 6 = 3 as SQLite. Reading field 5 as driver and field 6 as SQL syntax is inferred. Codes for MSSQL/Oracle/PostgreSQL unknown. |
| 5 | Log level numbers | **CONFIRMED** (`tool.sh search`): 0 none, 1 debug, 2 summary, 3 debug & summary, 4 extended. |
| 6 | Anti-spam check order | **ANSWERED (docs only):** the official flowchart image gives the order, see "Order of all message checks" in `antispam-antivirus.md`. Not confirmed on a live message. Also known: bypass/whitelists run first and `c_as_alwaysprocessblacklistandwhitelist` forces BL/WL even when AS is bypassed; see antispam-antivirus.md. |
| 7 | Queue directories | **CONFIRMED [obs]** under `mail/`: `_outgoing/` (has `priority_2/`; other `priority_N` appear on demand [inf]), `_incoming/`, `_temp/` (= `c_system_storage_dir_sharedtemppath`), `_imagecache/`. All `icewarp 770`. |
| 8 | Remote console: 80/443 or 32000/32001 | **CONFIRMED (docs + config):** it uses the Web Control port: `c_system_services_control_port=80`, `_sslport=443` here; default 32000 was pre-10. 32000/32001 are extra bindings in `servicebind.dat`, listening but firewalled. Seen live: a console connected to `<ip>:443`. |

## Extra findings
- `xmppbridge`, `yoda`, `yoda-scan`, `mundi` unit files exist and are disabled.
- `config/_webmail/server.xml` holds `dbpass`/SMTP credentials keys and `accounts.db` is mode 644: protect by directory modes only; treat both as secrets.

## How much of IceWarp this skill covers (measured 2026-12-28)
Every official page (1199) and support article (164) was used as a source. Measure: option names in the first column of the official tables that can be found in the references, exact wording. Found does not mean fully explained or tested.
| Area | Found |
|---|---|
| Server administration pages | 100% |
| Other server pages (API, reference) | 100% |
| WebAdmin | 100% |
| Migrators | 88% |
| Support articles | 93% of table labels; the rest is example values, notes and the PHP package table, which `security.md` has in its own form. All 164 articles are indexed in `kb-index.md` |
| WebClient | 100% |
| Outlook Sync | 93%, the rest is table headings and the protocol list, which is covered as a port table |
| Desktop Client | 100% of the shortcuts table, the only table in its pages; its settings and screens were added from the official text, not measured by this number |
| Office editors | 91%, mostly shortcuts and table names; pages on formatting, slides, plugins, drawing, charts and equations were read only for notes and limits |
| All together | 98% (server, WebAdmin, WebClient: 100%) |
Ten kinds of table headings and stray text are not counted, and a few misprinted names are looked up in their right spelling; both lists stand in `coverage.py` of the project.
Settings: all 1816 names, component certain for 1206, inferred for 610, effect tested for 9. No option table to measure: IceWarp Mobile. Never seen running: clustering, TeamChat, WebDocuments, meetings, LDAP, SIP, FTP, SMS, full-text search.

## Documented property names that do not exist on 14.3.0.16
Checked with `tool.sh get system <name>` (all return `not found`): c_accounts_policies_login_revealpasswords, c_accounts_policies_pass_allowadminpass, c_accounts_policies_pass_denyexport, c_as_challenge_processingmode, c_as_general_processingmode, c_as_info_bayesgenuinemessages, c_as_info_bayesspammessages, c_as_info_bayeswords, c_as_spambayesmaxwords, c_as_spammaxtextbyte, c_av_action_scanallparts, c_av_general_processingmode, c_av_kaspersky, c_config_services_pop3_port, c_gw_processingmode, c_im_archive_deleteafter, c_im_archive_enable, c_im_emailtransportnode, c_im_general_accountregistration, c_im_general_anonymous, c_im_general_filetransfer, c_im_general_redirectunknown, c_im_general_serverosreport, c_im_presence_history, c_im_presence_historydelete, c_im_processingmode, c_license_xmlfile, c_mail_etrn_config, c_mail_etrn_count, c_mail_smtp_general_parallelipcconnectionslimit, c_syncml_push_active, c_syncml_push_port, c_system_adv_ext_socksport, c_system_adv_ext_socksserver, c_system_log_services_syncmlpush, c_system_services_sip_awayprefix, c_system_services_sip_disablertpproxy, c_system_services_sip_redialprefix, c_system_services_sip_resetprefix, c_system_services_sip_rtpdumpflags, c_system_services_syncml_accessgroup, c_system_services_syncml_accessmode, c_system_storage_accounts_storagemode, c_system_tools_autoarchive_backup_domains
