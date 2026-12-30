---
name: icewarp
description: Complete working knowledge of IceWarp Server (Epos, 14.x, Linux and Windows) - architecture, daemons, file structure, ports, databases, tool.sh and its 1100+ properties, APIs, WebAdmin, WebClient/webmail, the Windows Remote Console, mail flow, anti-spam, antivirus and attachment/archive blocking, GroupWare, TeamChat, clients, migration, install, upgrade, hardening and troubleshooting. Use it for ANY task that touches an IceWarp server or product, even when it is only hinted at - /opt/icewarp, tool.sh, icewarp-smtp/control/pop3/im/cal services, settings.cfg, c_/d_/u_ properties, a webmail or WebAdmin problem on an IceWarp host, scripting or auditing IceWarp settings, reading its logs, SELinux/CIS/firewall work on a mail server that runs IceWarp, or a mail server migration to or from it.
---

# IceWarp

Built from the official documentation (all 1199 pages; of the Office editor pages, those on formatting, slides, plugins, drawing, charts and equations only skimmed for limits), the 164 support articles (15 are only listed in the index), the product site, the manual shipped with 14.3.0.16, and a read-only study of a live 14.3.0.16 server on Rocky Linux 9. The web and console UIs were sampled live; the two label maps come from the program files. The details are in `references/`; this page tells you which file to open and what must not go wrong.

## Mental model

IceWarp is one product made of a few native daemons that share one install directory (Linux: `/opt/icewarp`, called InstallDirectory in the docs).

| Unit | Does | Ports |
|---|---|---|
| `icewarp-control` | built-in web server (webmail, WebAdmin, ActiveSync, WebDAV, API), licence, scheduler, watchdog; runs PHP through a bundled php-fpm | 80, 443, 32000/32001 |
| `icewarp-smtp` | receives, filters, queues, delivers mail | 25, 465, 587 |
| `icewarp-pop3` | POP3 **and** IMAP | 110, 995, 143, 993 |
| `icewarp-cal` | GroupWare: calendar, contacts, files, TeamChat data | internal socket |
| `icewarp-im` | instant messaging, presence, SIP and conferences when enabled | SIP 5060/5061; XMPP 5222/5269 only through the separate `xmppbridge` service |
| `icewarp-sophos` | antivirus | 127.0.0.1:4010 |

The daemons talk over unix sockets in `/opt/icewarp/var`. Settings live in `config/`, mail in `mail/<domain>/<user>/`, accounts and GroupWare in SQLite files or an external MariaDB/MySQL (check which one is live first: old SQLite files stay on disk after a migration, see `databases.md`). The Windows Remote Console, WebAdmin, `tool.sh` and the APIs are four front ends to the same property set (`c_` system, `d_` domain, `u_` account, `ra_` remote account, `st_` statistics), so anything found in one can usually be done in another.

## Rules that prevent damage

1. **Run `tool.sh` and any IceWarp PHP as the IceWarp owner, never as root:** `sudo -u icewarp /opt/icewarp/tool.sh ...`. A save done as root leaves `config/settings.cfg` owned by root and the daemons then fail. Find the owner with `stat -c %U /opt/icewarp/config/settings.cfg`; if it already happened, `chown` it back and restart the services.
2. **Read before you write.** `get` the current value, record it, `set`, then `get` again. An unknown name returns `Property <x> not found` (rc 8); a wildcard with no match returns nothing with rc 0, so silence is not proof of absence. Look names up with `tool.sh search`.
3. **Treat a live mail server as production.** Snapshot or back up (`config/`, databases, `mail/`) before upgrades, database migrations, directory sync changes or bulk `set`/`delete`/`import`. An Epos upgrade has no supported downgrade. Ask the owner before restarting services.
4. **Mask output.** `display system '*'` prints licence data, passwords and keys in clear text. Never paste it unfiltered, and never open `license.key`, `encryption.key` or private keys.
5. **Known data-loss traps:** directory sync with a wrong filter or an LF line ending in `<VCARDMAP>` lines of `syncad.dat` can delete accounts (set `c_system_adsyncmaxdeletethreshold`); `import` overwrites existing objects without asking; losing a migrator's `*.mig` journal duplicates or overwrites data; answering Yes at Outlook Sync's first synchronisation removes the local data.
6. **Do not copy KB advice blindly.** Some articles say to disable SELinux or firewalld, or to open any-to-any rules. IceWarp runs with SELinux enforcing and firewalld on; see `ssh-ops-hardening.md`.

## Which reference to open

The references are about 1 MB together, so never read a file from the top. Work in this order:

1. Run `scripts/find.py <one to three words>` of this skill folder. Windows x64: with the bundled `runtime/win-x64/python.exe` (nothing to install). Linux and macOS: with `python3`. Use the product's words, not the user's ("mail arrives late" = `greylisting delay`, "team address" = `mailing list members`); the script knows the most common everyday words. It lists matching settings with the component each one changes, and the best sections with their line range.
2. Read only that line range (offset and limit).
3. Nothing useful: try one shorter word, then pick the file from the table. If Python is missing or blocked: `grep -n -i '<term>' references/*.md | cut -c1-200`.

The user wants to see it: open `assets/icewarp-internals.html` (how the components connect), `assets/icewarp-components-flowchart.html` (flowcharts: all components, the path of a mail, and one chart per service; English version: `assets/icewarp-components-flowchart.en.html`) or `assets/icewarp-config-map.html` (each setting and its component) in a browser. Without `.en` they are in Persian. Do not read these files yourself.

| Task | File |
|---|---|
| How the pieces fit, processes, sockets, ports, network diagrams | `architecture.md` |
| Inside the daemons, start/stop order, PHP path | `core-daemons.md` |
| Where a file lives, owners, units, cron, sudoers | `file-structure.md` |
| Which component a config file changes, and how to edit it | `config-file-map.md` |
| Syntax of `*.dat` and other config files | `config-files.md` |
| Defaults, overrides, precedence, WebClient settings XML | `config-internals.md` |
| Tables and schema of each database | `databases.md` |
| Command line: verified behaviour on a live server | `tool-sh.md` |
| Command line: recipes, export/import, filters, remote | `tool-sh-recipes.md` |
| Does a property exist, its type, one-line meaning and the component it changes (authority, live list) | `property-catalog.txt` (through `scripts/find.py`) |
| Longer explanation of a property, defaults from the docs | `properties.md` |
| COM/PHP API, XML admin API with a full example, REST/OpenAPI, choosing an API | `api.md` |
| Login methods of `/icewarpapi/`, WebClient IQ protocol, `/teamchatapi/`, web app structure | `web-internals.md` |
| Domains, users, groups, lists, policies, directory sync, 2FA | `domains-accounts.md` |
| SMTP, routing, delivery, rules, archive, end-to-end mail flow | `mail-service.md` |
| Services, storage, database, cluster, certificates, backup, tools | `system.md` |
| A label quoted from the console or the docs, exact wording | `option-names.md` |
| Anti-spam, antivirus, quarantine, greylisting | `antispam-antivirus.md` |
| **Playbook:** block file extensions or archive types, password-protected archives, mails too big to be scanned, test the antivirus (uses `scripts/av-test.py` and the filter `scripts/iw-archive-check.py`) | `antivirus-attachments.md` |
| GroupWare, ActiveSync, WebDAV, WebDocuments | `groupware.md` |
| Built-in web server, PHP, rewrite, proxy | `web-service.md` |
| IM/XMPP, VoIP/SIP, SMS, FTP | `im-voip-sms-ftp.md` |
| Queues, statistics, log files, log levels | `status-logs.md`, `logs.md` |
| What WebAdmin, WebClient and the console look like today | `ui-live.md` |
| WebAdmin pages, roles, admin rights | `webadmin.md` |
| Find the WebAdmin screen and the properties behind a label | `webadmin-map.md` (grep the label) |
| WebClient features and user options | `webclient.md` |
| Office editors (documents, spreadsheets, presentations): user complaints, online or desktop, macros, shortcuts | `office.md` |
| Force or lock WebClient settings for domains and users, and what overrides what | `webadmin.md` section 5, `config-internals.md` section 2 |
| Windows Remote Console: use and connection | `console.md` |
| **Operate the open console:** read its live accessibility tree with click positions (`scripts/console-tree.ps1`), working loop, traps | `console-ui.md` |
| Find the console dialog/tab that holds an option | `console-map.md` (grep the label) |
| Desktop Client, Mobile, Outlook Sync, FileSync | `clients.md` |
| Migrating from Kerio, Exchange, M365, other servers | `migration.md` |
| Install, upgrade, move, HA, performance | `install-upgrade-ops.md` |
| TLS, SSO, SPF/DKIM/DMARC, vulnerabilities and fixed versions | `security.md` |
| SSH work, SELinux, firewall, CIS hardening, field lessons | `ssh-ops-hardening.md` |
| An error message or a symptom | `troubleshooting.md`, then `kb-index.md` for the article |
| Editions, licensing, requirements, sizing, releases | `product.md` |
| V9-V12 topics missing from the current docs | `legacy-manual.md`, `related-topics.md` |
| Points checked on the live server, and what is still unknown | `verified-answers.md` |

## Answer with evidence

- Say for each key claim where it comes from: tested on 14.3.0.16, documentation only, or unclear.
- Give names, paths, ports, menus and defaults only as you read them in these files. Read the lines before you answer; a search hit alone is not an answer.
- `find.py` prints `CAUTIONS` next to a setting: pass on the ones that matter for the task.
- `NO SETTING contains ...`, or nothing after two or three different searches: say that it was not found, and how to check on the server (`tool.sh search <word>`). Never fill the gap with a likely name.
- The question rests on something false (a setting that does not exist, a downgrade over a newer version): say that first.

## How to trust what you read

- `seen on 14.3.0.16`, `observed` or `CONFIRMED` = checked on a real server. This outranks the docs.
- `[src: url]` = from the official pages only. Defaults and Windows paths there can be older than your server: confirm with `tool.sh get` or `ls`.
- `Not documented` = the official pages say nothing; do not guess.
- `CONFLICT` / `UNCLEAR` = the official sources disagree or are incomplete. Check on the target server and say so in your answer.
- `legacy` = V9-V12 era.
- HA, clustering, load balancing and container parts (Docker OnlyOffice, conferencing) were not on the studied server, so they are docs only.
- When the installed version is newer than 14.3.0.16, check the release notes on support.icewarp.com first.

## Usual way of working

1. Identify: `sudo -u icewarp /opt/icewarp/tool.sh get system c_version c_installpath`, `systemctl list-units 'icewarp*'`, `ss -lntup`.
2. Reproduce the symptom from outside and from the server, then open the log of the daemon that owns it (`logs.md`).
3. Map the UI option to its property (`webadmin-map.md` or `console-map.md`, then `property-catalog.txt`).
4. Change one thing, as the owner, with the old value noted; verify through a real test (send, receive, log in), not only `get`.
5. Report what changed, how to undo it, and which facts came from docs only.
