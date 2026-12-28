# G — Security configuration, vulnerabilities, patches (from support KB)

Contents: Vulnerabilities and patches (newest first) | Passwords / LDAP | SSO (Kerberos/AD) setup | TLS protocol versions | Certificates | Anti-spoofing / outbound reputation | Anti-spam settings map | DNS, SPF, DKIM, DMARC, Autodiscover | 2FA | Intrusion Prevention and password policy | Anti-spoofing content filter | Limits | Admin rights (adminperm.dat) | Disable built-in AV (not recommended)

## Vulnerabilities and patches (newest first)

### Dec 2026 critical update (published 2026-12-18)
- Fixes: request validation in TeamChat API, user data handling in WebClient/GroupWare, file name/path validation. Most severe rated critical, remote. Found by external researcher + own audit; no known exploitation. Cloud already patched; Windows and Linux affected.
- Affected: all versions earlier than the fixed builds.

| Line | Fixed build (minimum) |
|---|---|
| EPOS Update 3 | 14.3.0.16 |
| EPOS Update 2 | 14.2.0.17 (download table shows 14.2.0.18) |
| EPOS Update 1 | 14.1.0.23 |
| EPOS / Deep Castle and older | upgrade to at least 14.1.0.23 |

- Temporary mitigation: block public access to path `/teamchatapi/` (firewall/reverse proxy/LB), internal access may stay. Side effects: TeamChat in mobile app, public shared file/document links, external TeamChat integrations may break. Only mitigates the worst issue.
- Downloads: `https://cdnfiles.icewarp.com/server/RedHat/RedHat9/icewarp14/IceWarpServer-14.3.0_RHEL9_x64.tar.gz` (pattern RedHat{7|8|9}, 14.x.0); Windows `.../server/Windows/icewarp14/IceWarpServer-14.3.0_x64.exe`; console `https://cdnfiles.icewarp.com/tools/remoteconfig/remoteconfig-14.3.0.exe`. RHEL7 build exists only up to 14.1.0.
[src: https://support.icewarp.com/hc/en-us/articles/54071249159697-IceWarp-Security-Update-for-EPOS-versions-December-2026]

### Bundled PHP vulnerabilities (changelog 26.11.2026)
- CVEs listed: CVE-2026-129496, -129289, -115560, -126714, -129481, -129291, -127960, -128064, -128090, -129538, -129501, -129506, -15353, -129292; also earlier CVE-2026-109618, -109619.
- Patched PHP packages at `https://webdownload.icewarp.com/cloud/csg/repacks/existing-install/{windows|linux}/`:

| Version | Bundled PHP | Package base |
|---|---|---|
| 14.3.0.x | 8.4.28 | IceWarp-14.3.0.15 (win zip, RHEL8, RHEL9 `_php.tar.gz`) |
| 14.2.0.x | 8.2.36 | IceWarp-14.2.0.17 (RHEL7/8/9) |
| 14.1.0.x | 8.2.36 | IceWarp-14.1.0.23 (RHEL7/8/9) |
| 14.0.0.x | 7.3.33 | IceWarp-14.0.0.18 (RHEL7/8, `_php-7.3.33-SV-22012`) |
| 13.0.3.x | 7.3.33 | IceWarp-13.0.3.13 (RHEL7/8) |

- Built in from 14.3.0.14+ and 14.2.0.17 (but php.ini step below still required).
- Install (in IceWarp dir): 1) `./icewarpd.sh --stop control` (Win `net stop "IceWarpControl"`); 2) `mv php php-bak`; 3) copy patched `php/`; 4) restore `php.ini`, `php.user.ini`; 5) copy `php-bak/tmp/*` to `php/tmp/` (Windows: `temp/`); 6) Linux `chown -R icewarp:icewarp php`; 7) `./icewarpd.sh --restart control`; 8) set `session.upload_progress.enabled = 0` in `php/php.ini` and `php/php.user.ini` (keep even when patched; CVE-2026-115560).
- Older than 13.0.2 (no PHP patch): in both ini files set `session.upload_progress.enabled = 0`, `memory_limit = -1`, `post_max_size = 32M`, `upload_max_filesize = 32M`, `session.serialize_handler = php` (partial only; caps uploads at 32 MB; revert after patching except the first).
[src: https://support.icewarp.com/hc/en-us/articles/52154202993041-Patch-and-mitigation-of-PHP-Vulnerabilities]

### Jun 2026: Sign-up feature credential exposure
- New build checks exposure indicators; if found, enables password policy and expires all passwords; removes malicious executables. Still recommended to reset all passwords.
- Fixed: 14.3.0.7, 14.2.0.15, 14.1.0.21 (older: script or upgrade to 14.1.0.21). All EPOS versions were affected.
- Script (workaround; disables Sign-up, edits settings.xml and filesystem.php; does NOT set password policy or remove malware): `https://github.com/appsec-cz/iw-fix-signup` (`iw-fix-signup.sh` / `.ps1`).
[src: https://support.icewarp.com/hc/en-us/articles/47923902273297-IceWarp-Security-Update-for-EPOS-versions]

### Feb 2026: two medium (WebClient XSS, arbitrary file read)
- Fixed 14.2.0.12, 14.1.0.20.
[src: https://support.icewarp.com/hc/en-us/articles/43185223566609-IceWarp-Security-Update-for-EPOS]

### CVE-2025-14500 (ZDI-25-1072): critical, unauthorised server access, Win+Linux, versions 11.0.0 to latest
- Fixed: 14.2.0.9, 14.1.0.19, 14.0.0.18, 13.0.3.13.
[src: https://support.icewarp.com/hc/en-us/articles/39702252317713-IceWarp-Security-Update]

### 14.2.0.12: two medium; legacy RCP API removed (breaks MailStore)
- Fix: update MailStore to 26.3. Else copy `RPC` folder (RPC.zip) to `<install>/html` (repeat after every upgrade), then in Remote Console WEB > General > [Default] > Access: allow only MailStore IP on RPC folder, and a second rule below with mask `*.*.*.*` denying all others.
[src: https://support.icewarp.com/hc/en-us/articles/43946002374801-IceWarp-compatibility-with-Mailstore]

### CVE-2024-4577 (PHP-CGI on Windows) — windows only
- WebClient uses PHP-FPM so unaffected; custom PHP-CGI apps may be. Fixed in 14.1.0.10. Workaround: Remote Console Web > [Default] > Rewrite, put first: source `[^?]+\?\%[aA][dD].*`, destination `/ [R,L]`, RegEx yes.
[src: https://support.icewarp.com/hc/en-us/articles/25927594426769-Addressing-vulnerability-of-PHP-on-Windows]

### Remote console protocol hardening
- Server 13.0.3.12+ needs console >=13.0.3.12; 14.0.0.17+ needs 14.0.0.17+; 14.1.0.6+ needs 14.1.0.6+.
[src: https://support.icewarp.com/hc/en-us/articles/24107995343377-Security-update-in-the-Remote-Administration-Console]
- API variable `c_system_remoteconsoleprotocol_port`: can deny RCP over HTTPS except on a given port. "Any password" admin feature removed in EPOS. [src: https://support.icewarp.com/hc/en-us/articles/14122661686929-Explore-the-latest-features-in-the-IceWarp-Epos]

## Passwords / LDAP
- LDAP users changing passwords: API var `c_accounts_global_ldap_passchangedisable` = false, restart all services, use `ldaps://` hostname, bind user needs write permission. [src: https://support.icewarp.com/hc/en-us/articles/6499716899217-How-to-change-user-password-on-LDAP]

## SSO (Kerberos/AD) setup
- Prereqs: AD DS, directory sync done at least once (sets user auth to LDAP/Active Directory); only domain-authenticated users; remote users without VPN cannot use SSO.
- AD users (password never expires, enable "This account supports Kerberos AES 256-bit encryption"): `icewarp_http`, `icewarp_imap`, `icewarp_xmpp`, `icewarp_smtp` (web only: http + xmpp).
- Keytab (on DC, principal service/FQDN@AD.DOMAIN UPPERCASE realm; `HTTP` upper case): `ktpass -out HTTP#mail.example.com@EXAMPLE.LOCAL -princ HTTP/mail.example.com@EXAMPLE.LOCAL -mapUser icewarp_http@example.local -mapOp set -pass * -ptype KRB5_NT_PRINCIPAL /crypto all` (article typos: verify syntax with `ktpass /?`). Mistake: delete the AD account and recreate (DC keeps metadata).
- Server: keytabs in `<icewarp>/config/_keytabs/` (`chown -Rv icewarp:icewarp`); domain > Directory Service: "Kerberos/GSSAPI/SSO service name" = `mail.example.com@EXAMPLE.LOCAL`, "Remote account matching" = Match with alias; System > Advanced > Protocol: enable GSSAPI SASL. Valid certs for mail host and autodiscover.<domain>; SRV records; hostname = SPN.
- Client: add webmail to browser trusted sites; test `https://<host>/webmail/sso`. IWDC autodiscover: local DNS zone with A + MX; do NOT create autodiscover.<domain> in local DNS.
- Debug: System > Logging > Debug > Kerberos (extended); `klist`, `klist purge`, `setspn -Q */*`; test as another user `runas /u:user@domain cmd`.
- Windows Server 2019 DC error `gss_accept_sec_context() failed ... Encryption type not permitted` -> enable AES256 on the SSO accounts.
[src: https://support.icewarp.com/hc/en-us/articles/27466639992081-How-to-set-up-SSO-Single-Sign-On-in-IceWarp]

### SSO: checks in order, and traps
1. The host name in the browser, the name in the keytab, the service name in the domain's Directory Service tab and the certificate must all be the same name. The AD domain is in capitals; `HTTP` in capitals, `imap`, `smtp`, `xmpp` in small letters.
2. One AD user per keytab, four in all. HTTP and XMPP are enough for webmail; Outlook Sync and Desktop Client need all four.
3. Files lie in `config/_keytabs/` and belong to the account that runs the services. A keytab works like a password: no copy in mail or tickets, delete it from the domain controller after copying.
4. The user must have been synchronized once, so that sign-in is "LDAP/Active Directory". The AD mail address does not matter; the domain the user is logged in to does.
5. Test from a PC in the domain as a synchronized user. The domain administrator is normally not synchronized, so a test as administrator fails although all is well. On the controller: `runas /u:user@domain cmd`, start the browser from that window so errors stay visible, open `https://<host>/webmail/sso`. Leave the article's `/p:<password>` out: Windows `runas` asks for it itself.
6. After every change on keytabs or names: `klist purge` on the PC, else the old ticket is used.
- Using one keytab for several domains works but lets users of one into the other: avoid it. Several service names on one account are not needed.
[src: https://support.icewarp.com/hc/en-us/articles/27466639992081-How-to-set-up-SSO-Single-Sign-On-in-IceWarp]

## TLS protocol versions
- Default: TLS 1.2+. API console variables `C_System_Adv_Ext_SSLServerMethod` (inbound) and `C_System_Adv_Ext_SSLClientMethod` (outbound): 0 default (=6), 1/2 deprecated (=3), 3 SSL3+, 4 TLS1+, 5 TLS1.1+, 6 TLS1.2+, 7 as 6 but TLS1.3 disabled (needed for HTTP client renegotiation / require client cert). Lowering below 1.2 not recommended.
[src: https://support.icewarp.com/hc/en-us/articles/360008492358-TLS-variables-in-IceWarp]

## Certificates
- System > Certificates (RC) / WebAdmin > Server settings > Certificates. Add: Free Let's Encrypt (host, add `autodiscover.<domain>` hostname), Add existing (one .txt with certificate + private key + CA chain in that order), Request Authority/IceWarp certificate (CSR export).
- PFX is not supported; convert to PEM. The article's `openssl pkcs12 -export ...` does the reverse (it creates a PFX). PFX to PEM is `openssl pkcs12 -in certificate.pfx -out server.pem -nodes` (general OpenSSL use, not from IceWarp; the key in the result is unencrypted, so protect the file).
- Let's Encrypt needs ports 80/443 and correct DNS. Green check = valid, red cross = failed. Debug: Web log level Extended (System > Services > General), retry, Status > Logs > Web, Certification section; https://letsdebug.net ("Let's Debug").
[src: https://support.icewarp.com/hc/en-us/articles/16499781329041-How-to-install-an-SSL-certificate ; https://support.icewarp.com/hc/en-us/articles/16288796581393 ; https://support.icewarp.com/hc/en-us/articles/39146963712657]
- S/MIME in WebClient: upload personal cert (+passphrase) in Settings; recipient public key on contact's Certificate tab (encryption needs both sides); force encrypt/sign in Settings > Mail > Mail compose. Keep expired certs, else old mail unreadable. [src: https://support.icewarp.com/hc/en-us/articles/360018979158 , https://support.icewarp.com/hc/en-us/articles/360018587237]

## Anti-spoofing / outbound reputation
- Mail > Security > General: "Reject if originator's domain is local and not authorized" ("B" button = bypass list). Mail > Security > Advanced: "Reject if SMTP AUTH different from sender" (disables send-on-behalf). Check SPF+DKIM (dkimvalidator.com). New IPs need reputation time.
[src: https://support.icewarp.com/hc/en-us/articles/39321786070289-How-to-troubleshoot-domains-marked-as-Spam]

## Anti-spam settings map
- Anti-Spam > Action: classify score, refuse score (incoming/outgoing), subject tag. Layers each add up to 10. [src: https://support.icewarp.com/hc/en-us/articles/26354511067537]

## DNS, SPF, DKIM, DMARC, Autodiscover
- Records (self-hosted): A `mail` -> IP; MX `@` 10 `mail.example.com.` (hostname, not IP); CNAME `autodiscover` -> mail; TXT SPF `v=spf1 mx ~all` (`-all` once verified, one SPF only); DKIM TXT `<selector>._domainkey`; DMARC `_dmarc` `v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com` (start p=none per best-practice section); PTR from ISP.
- SRV (priority/weight 1/5): `_autodiscover._tcp` 443, `_caldav._tcp` 80, `_caldavs._tcp` 443, `_carddav._tcp` 80, `_carddavs._tcp` 443, `_ischedule._tcp` 80, `_ischedules._tcp` 443, `_xmpp-client._tcp` 5222, `_xmpp-server._tcp` 5269. SIP SRV 5060 tcp/udp, 5061 tls. The >300-user cloud article is wrong on two points: xmpp-server is 5269 (RFC 6120), and an MX must point to a host name, not to an IP. Autodiscover article uses priority 0, weight 5.
- DKIM: enable globally (Domains & Accounts > Global Settings > Domains > Enable DKIM); domain > DKIM tab > Activate, selector, Generate private key, 2048 bits, Save, "Retrieve selector data" -> TXT `v=DKIM1; k=rsa; n=2048; p=...`. WebAdmin: domain > Properties > DKIM > Generate new key. Check `dig TXT <sel>._domainkey.example.com`. The self-hosted article prints System > Domains > {domain} > Security > DKIM; the console forms and the other pages do not have that path, so use the two given here.
- Autodiscover needs CA-issued unexpired cert; clients try `https://autodiscover.<domain>/autodiscover/autodiscover.xml`, then `https://<domain>/...`, then MX hosts (IceWarp clients).
- Cloud custom domain: keep `onice.io` domain; TXT ownership, then autodiscover CNAME, MX, DKIM CNAME, SPF, DMARC (WebClient > Apps > Settings > Domains).
[src: https://support.icewarp.com/hc/en-us/articles/40715602225169 , https://support.icewarp.com/hc/en-us/articles/12956398334353 , https://support.icewarp.com/hc/en-us/articles/9049884944273 , https://support.icewarp.com/hc/en-us/articles/48832468041233 , https://support.icewarp.com/hc/en-us/articles/34467748017169]

## 2FA
- Reset lost 2FA: admin deletes `twofactor.dat` in the user's mail folder. [src: https://support.icewarp.com/hc/en-us/articles/4408527438609]
- Known issue 14.1.0.17: setup "Verification error", fixed 14.2.0.x. [src: https://support.icewarp.com/hc/en-us/articles/32614131987985]

## Intrusion Prevention and password policy
- Mail > Security > Intrusion Prevention: settings, bypass file (B), "Blocked IPs..." > select > Remove.
- Reason codes: C content filter tarpit, I connections/minute, M oversized message, R RSET count, D DNSBL, A tarpit account, P unknown-user count, Y relaying, S spam score, U manual, L failed logins.
- Password policy: Domains & Accounts > Policies > Activate; min length/digits/symbols/alpha/capitals; expiry + notify days; "Custom Notification Message File". Non-compliant accounts: `tool.sh check account *@* passpolicy` [src: https://support.icewarp.com/hc/en-us/articles/115005517887].
[src: https://support.icewarp.com/hc/en-us/articles/25804993865745]

## Anti-spoofing content filter
`NOT Session is trusted AND NOT From: header matches %%Sender_Email%% AND NOT SMTP AUTH -> Reject` (Mail > Rules > Content Filters). Content filter beats antispam B/W list; SRS senders can false-positive (use the article's XML variant). [src: https://support.icewarp.com/hc/en-us/articles/115000725307]
- Charset scoring: Antispam > Miscellaneous > Charset. [src: https://support.icewarp.com/hc/en-us/articles/39145857084945]
- Microsoft blacklisting causes: missing SPF/DKIM, spam from your host, content, recipient blocks. [src: https://support.icewarp.com/hc/en-us/articles/39146739122065]

## Limits
- Precedence user > domain > global (`Mail > General > Delivery > Max message size`); user/domain override needs Domains & Accounts > Global Settings > Domains > "Override global limits". [src: https://support.icewarp.com/hc/en-us/articles/25904728475793]

## Admin rights (adminperm.dat)
- `<install>/mail/<domain>/adminperm.dat` (domain) or `.../<admin>/adminperm.dat` (one admin). XML: `<domainspermissions>` (`domainsset` mask/negate with `*?`; `accountsrelatedpermissions`/`domainrelatedpermissions` items `prop`+`perm` 0 none,1 read,2 full) and `<globalpermissions>` (C_ variables; `V_AllOptions`=0 denies all not listed). Missing file = full rights. Enforced by WebAdmin. [src: https://support.icewarp.com/hc/en-us/articles/115001010048]

## Disable built-in AV (not recommended)
- `tool.sh set system c_av_misc_disableinternal 1`, restart SMTP / `icewarpd.sh --restart`; then use Anti-Virus > External Filters. [src: https://support.icewarp.com/hc/en-us/articles/4803062141457]
