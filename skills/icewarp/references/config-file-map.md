# Which config file changes which component

Seen = present on the studied 14.3.0.16 server. Component ALL = shared by the daemons; php-fpm = WebClient, ActiveSync, WebDAV. The component is read from the file's purpose unless a test is named. Syntax: `config-files.md`. For a single setting (`c_`, `d_`, `u_`...) use `scripts/find.py <name>`: the component is in brackets.
How: tool = `tool.sh`, WebAdmin or console; ui = WebAdmin or console dialog; hand = edit the file, back it up first; never = do not open or edit.

## Server and network
| File | Component | Changes | How | Seen |
|---|---|---|---|---|
| `DB accounts: Domains` | ALL | all `d_` settings | tool | yes |
| `DB accounts: Users` | ALL | users, groups, mailing lists | tool | yes |
| `config/settings.cfg` | ALL | all `c_` settings | tool | yes |
| `config/path.dat` | ALL | folder locations, host name, cluster role | hand | no |
| `config/bind.dat` | smtp | outgoing IP address | hand | no |
| `config/servicebind.dat` | ALL | address and port per service | hand | yes |
| `config/servertitle.dat` | smtp, pop3 | greeting text (tested) | ui | yes |
| `config/tunnel.dat` | control | TCP/SSL tunnels | ui | no |
| `config/diskspace.dat` | control | low disk alarm | ui | no |
| `config/groups.dat` | ALL | named patterns used in filters | ui | no |
| `config/strings.dat` | ALL | texts of server messages | hand | no |
| `/etc/icewarp/icewarp.conf` | ALL | run user and service environment | hand | yes |
| `scripts/env` | ALL | environment sourced before each daemon | hand | yes |
| `/etc/systemd/system/icewarp-*.service` | ALL | how each service starts and stops | hand | yes |
| `/etc/sudoers.d/icewarp_*` | ALL | service control rights of the IceWarp user | hand | yes |

## Keys, licence, login
| File | Component | Changes | How | Seen |
|---|---|---|---|---|
| `config/license.key` | control | licence, secret | never | yes |
| `config/encryption.key` | ALL | key for stored passwords, secret | never | yes |
| `config/_certstorage/*.pem` | ALL | TLS certificates, secret | ui | yes |
| `config/certnew.dat` | control | certificate list | ui | yes |
| `config/acmekey.dat` | control | Let's Encrypt account key, secret | never | yes |
| `config/dtls.pem` | im | call media certificate, secret | never | yes |
| `config/jitsicert.dat` | control | online meeting certificate, secret | never | yes |
| `config/iplogin.dat` | ALL | from where each user may log in | ui | no |
| `config/twofactorbypass.dat` | ALL | addresses that skip 2FA | ui | no |
| `config/domain.dat` | control | rights of all domain admins | ui | no |
| `mail/<domain>/<user>/domain.dat` | control | rights of one domain admin | ui | not checked |

## Mail
| File | Component | Changes | How | Seen |
|---|---|---|---|---|
| `config/content.xml` | smtp | content filter rules | ui | yes |
| `config/filter.dat` | smtp | accept and reject rules | ui | no |
| `config/avfilters.dat` | smtp, pop3, cal | blocked file extensions (tested) | ui | yes |
| `config/scan.dat` | smtp, pop3 | external scan program (tested; not applied to GroupWare uploads) | ui | yes |
| `config/relay.dat` | smtp | addresses allowed to relay | ui | no |
| `config/redirect.dat` | smtp | recipient rewrite, per-domain relay | ui | no |
| `config/subdomains.dat` | smtp | subdomain to domain | hand | no |
| `config/bypass.dat` | smtp | exceptions from checks | ui | no |
| `config/heloehlo.dat` | smtp | accepted and refused HELO names | ui | no |
| `config/rbl.dat` | smtp | DNS block lists | ui | no |
| `config/domainshield.dat` | smtp | addresses allowed to send as a domain | ui | no |
| `config/policy.txt` | smtp | banner shown on connect | hand | no |
| `config/messages.dat` | smtp | welcome message per domain | ui | no |
| `config/smartattach.dat` | smtp, php-fpm | SmartAttach texts | hand | no |
| `config/topreplydelimiters.dat` | smtp | where a top reply ends; an upgrade overwrites it | hand | yes |
| `config/diskquot.dat` | smtp | domain disk quota | ui | no |
| `config/remote.cfg` | pop3, smtp | IDs already collected from remote accounts | never | no |
| `config/sharedimap.dat` | pop3 | shared IMAP folders | ui | yes |
| `config/<domain>/domainkey.dat` | smtp | DKIM key, secret | ui | yes |
| `config/<domain>/twofactor.dat` | ALL | 2FA data, secret | never | yes |
| `config/<domain>/domain-change.dat` | ALL | domain change marker | never | yes |

## Anti-spam and antivirus
| File | Component | Changes | How | Seen |
|---|---|---|---|---|
| `spam/spam.dat` | smtp | anti-spam engine keys | ui | no |
| `spam/spamqueue.dat` | smtp | folders used for training | ui | yes |
| `spam/rules/*.cf` | smtp | shipped rules; restart SMTP after a change | hand | yes |
| `spam/rules/local.cf` | smtp | own rules; restart SMTP after a change | hand | yes |
| `config/sophos/savdid.conf` | savdid | port, threads, scan time | hand | yes |

## Web and WebClient
| File | Component | Changes | How | Seen |
|---|---|---|---|---|
| `config/webserver.dat` | control, php-fpm | paths, rewrites, PHP worker count | ui | yes |
| `config/proxyfilter.dat` | control | web proxy rules | ui | no |
| `php/php.ini` | php-fpm | memory, upload limit, run time | hand | yes |
| `php/php-fpm.conf` | php-fpm | worker pool | hand | yes |
| `config/_webmail/server.xml` | php-fpm | WebClient database and mail server address | ui | yes |
| `config/_webmail/settings.xml` | php-fpm | WebClient defaults for everyone | ui | no |
| `config/_webmail/<domain>/settings.xml` | php-fpm | WebClient defaults for one domain | ui | no |
| `mail/<user>/~webmail/settings.xml` | php-fpm | one user's WebClient settings | ui | not checked |
| `config/_webmail/spellchecker.xml` | php-fpm | spellchecker | hand | yes |
| `config/_webmail/private.key` | php-fpm | login key, secret | never | yes |

## GroupWare, chat, calls, extra services
| File | Component | Changes | How | Seen |
|---|---|---|---|---|
| `config/<domain>/public-folders.txt` | cal | public folders of the domain | ui | yes |
| `config/roster.dat` | im | prefilled chat contacts | ui | no |
| `config/imhosts.dat` | im | trusted chat servers | ui | no |
| `config/imservices.dat` | im | chat services | ui | no |
| `config/siprules.dat` | im | call rules | ui | yes |
| `config/ldap/etc/slapd.conf` | slapd | LDAP service | hand | yes |
| `xmppbridge/xmppbridge.xml` | xmppbridge | XMPP bridge | hand | yes |
| `yoda/yoda.xml, yoda/yoda-scan.xml` | yoda | full-text search | hand | yes |

About 145 more `.dat` names appear only inside the program files: `config-internals.md` section 5.
