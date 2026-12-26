# IceWarp 14.3 configuration internals

Labels: paths, keys and property help are **observed / from file**; purposes of files are **inferred from names** unless marked.

## 1. Where things live
| Area | Default | Override | Notes |
|---|---|---|---|
| Server settings (`c_*`) | built into binaries | `config/settings.cfg` (edit via tool.sh / console only) | env `IW_DB_*` beats it for DB strings; effective value = `*_real` property |
| Web server | `config/default/webserver.dat` (factory copy) | `config/webserver.dat` | same pattern: `content.xml`, `servicebind.dat`, `siprules.dat`, `topreplydelimiters.dat`, `cert.pem` |
| PHP | - | `php/php.ini`, `php/php-fpm.conf` | upgrades may overwrite [inf] |
| Anti-spam | `spam/default/`, `spam/template/{low,medium,high}` | `spam/`, `spam/rules/` | |
| Groupware DB | `calendar/default/` | `calendar/` | |
| WebClient global | `html/webmail/server/inc/templates/globalsettings.tpl` (copied if missing) | `config/_webmail/server.xml` | |
| Spellchecker | `.../templates/spellchecker.tpl` | `config/_webmail/spellchecker.xml` | |
| UI texts | `xml/lang/`, `xml/server/<lang>/` (ar bg cn cs de dk el en es fa fi fr he hi hr hu it jp kr nl pl pt ro ru se); WebClient/WebAdmin: `html/*/client/languages/<lang>/data.xml` | - | |
| Mail templates | `xml/templates/` | - | |
| Scripts / hooks | `scripts/` | - | `scripts/env` sourced before each daemon |

`property levels`: `d_*` domain and `u_*` account properties; some have `*_real` read-only twins "resolved via parent chain" (e.g. `d_smartdiscover_xmpp_real`). The full precedence of server/domain/user for daemon properties is not visible outside the binary: STILL UNKNOWN as a general rule; check the specific property's help (`tool.sh search <name>`).

## 2. WebClient settings precedence [file: `webmail/server/inc/storage/storage.php`, `webmailiqprivate.php`]
Three XML files with the same resource names:
1. server: `config/_webmail/settings.xml` (absent here = built-in behaviour)
2. domain: `config/_webmail/<domain>/settings.xml`
3. user: `<user mailbox>/~webmail/settings.xml` (created from `config/_webmail/default.settings.xml` if that exists, `%%ACCOUNT_ID%%` replaced). Also `cookies.xml`, `accounts.xml`, per-user `cache.db`.

Merge (`Storage::mergeResource`/`mergeItem`, per key): the user's value is used; a missing value is filled from domain, then server default. Attributes on the upper level restrict it: `domainadminaccess` (domain admin) and `useraccess` (user). With access `view` the upper value **replaces** the lower one (unless the lower value carries an `admin` attribute) and the UI shows it read-only; `none` removes the key for that level; anything else = full. A "slave domain" (account property `u_slavedomain`) level sits between domain and user. Public defaults are written through `webmail:iq:public` set (admin rights 1 = server, 2 = domain).
`restrictions.disable_gw_types` = letters of modules to hide (M mail, C contacts, E events, T tasks, N notes, J journal, Q/B/W/F/S/P others [inf]); `disable_virtual`, `disable_otheraccounts`.

## 3. `config/_webmail/server.xml` (`<global_settings><item>`)
Keys present here: `dbconn dbuser dbpass dbsyntax smtpserver smtpport imapserver imapport smtp_auth xmppserver xmppport logging_type logs fulltext sso_only`. Also read by the code if added [file: `server/inc/user.php`]: `alwayshttps`, `smtp_user`, `smtp_pass`, `collate`, `mime_encode` (`base64`), `smime_cipher`, `upload_limit`, `disable_delay` (failed-login delay), `primary_domain_autofill`, `mandatory_contact_fields`, `reset_sync`, `alfresco_integration` + `alfresco*`.
Defaults if empty: IMAP `127.0.0.1:143`, SMTP `127.0.0.1:25`, `dbconn=sqlite:%WMUSERPATH%cache.db`; `;`-separated host/port lists = first primary, rest secondary. `c_webmail_logs` sets WebClient log level (>2 = debug).

## 4. Per mail domain `config/<domain>/`
`domain-change.dat`, `domainkey.dat` (DKIM, secret), `public-folders.txt`, `twofactor.dat` (secret). Domain settings themselves are in the accounts DB (`Domains`).

## 5. `.dat` names referenced by the binaries and not in config-files.md
A name in a binary proves only that it is referenced; **all purposes below are inferred from the name**, format and location unknown unless stated. Binaries are one codebase, so the names appear in all of them.
| Area | Files |
|---|---|
| SMTP bypass / limits | `smtpauthbypass smtpbouncebackbypass smtpwaitbypass submissionbypass vrfybypass rejectlocalbypass srsbypass rdnsbypass heloehlobypass mxbypass externalbypass smtplimitsexceptions smtpoutgoinglimitsexceptions smtpsenderlimitsexceptions limits popsmtp headerconvert etrn` |
| Anti-spam / AV / filters | `spamadmin spambypass spamdate rblbypass iprepbypass ipclbypass staticbypass staticfilters greylist tarpit tarpitbypass cfbypass dabypass gabypass milterbypass uabypass virusbypass avdbinfo avfilters symcsapi scan challenge content aslive_test_engines aslive_test_compare_path` |
| Auth / security | `acl adminperm authmodevalue login passchg passexpirationmessage resetpwd signup secure policy useraccess wasessions clientid clientidbypass ldapbypass twofactor twofactorguest acmekey cert certnew jitsicert blackholedirs externaldirs fileopdirs subdirs` |
| Mailbox / IMAP / POP | `flags flagsext tempflagsext index imapindex imapbinary imapexpunged imapplesess popmailbox quota size migrateuidl foldermapping sharedimap sharingimapfolders sharingimapusers subscribed tags rssmapping` |
| Migration / sync | `migrate migrated postmigrationqueue domrenamed renamed adsyncrec syncad osyncprovisions archivedomains remoteservers provisioned` |
| IM / SIP / SMS | `imemail immonitor teamchatpush5 tcplugins sipgateways sipgateways2 sippush siprefer siprulesex sipsecbypass sms smsgateway smsout smsrules smsstat smsusers` |
| Server internals | `active activationkeys autoclean autocleanprogress autodiscover calendar change clusters customyoda info interval license metadata mla name norespond respond responder personality pertasks plan proxy proxyusr ftp ftpserver taskschedule template THUMBNAIL unknown userstat weather webserver wrapper xorcounters` |
Seen on disk here [obs] (names only):
| Location | Files |
|---|---|
| `config/` | `acmekey certnew jitsicert sharedimap siprules webserver` (`siprules`, `webserver` also in `config/default/`) |
| `config/<domain>/` | `domainkey` (`twofactor.dat` also listed there, apparently not a plain file) |
| under `mail/` (mailbox folders) | `acl flags flagsext imapexpunged imapindex license limits metadata subscribed userstat` |
| `spam/` / `sophos/` | `spamdate` / `avdbinfo` |
| `html/*/language*`, `groupware/holidays/<cc>/` | `name.dat` (language display name), `info.dat` (holidays) |
The rest did not exist on this server: location unknown.

## 6. Properties worth knowing for diagnosis [file: `tool.sh search` help]
- `c_system_collect_logs` = minutes to collect all logs at maximum level, then pack them into one archive; 0 finalizes now; negative collects existing logs. (A write: ask first.)
- Log level enums 0 none, 1 debug, 2 summary, 3 debug+summary, 4 extended (all `c_system_log_services_*`, `c_system_log_api`, `_mailqueue`, `c_system_adv_ext_pipes_logging` = inter-process pipe logging). Some (`c_system_adsynclogtype`, `c_system_kerberoslogtype`) stop at 3. `c_as_spamreportsloglevel` differs: 0, 2 summary, 3 debug, 4 extended.
- `c_system_log_maxlogsize` = max single log size in **bytes**, 0 = unlimited.
- `c_system_log_performance` = log actions longer than N seconds; `_level` 0..10, `_callstack_threshold`.
- `c_system_services_uselocalxmppbridge` = "Use and manage the local XMPPBridge service" (1 here).
