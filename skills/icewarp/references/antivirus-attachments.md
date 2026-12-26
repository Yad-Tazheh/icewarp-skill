# Playbook: antivirus and attachment policy (field tested on 14.3.0.16, Linux)

Use it to: allow only some archive types, block file extensions, handle password-protected archives, make sure large mails are scanned, or prove that the antivirus works. Everything here was done and tested on a live server unless marked otherwise. Reference for each option: `antispam-antivirus.md` section 13.

## Facts that decide the plan
- Extension rules look at the **file name only**. A `.7z` renamed to `.txt` was delivered. Case does not matter (`A.7Z` is blocked).
- With the archive flags on, the rule also looks inside zip files (a `.rar` inside a `.zip` is blocked).
- Mail and GroupWare uploads (WebDAV, WebDocuments) have **separate switches**. Turn on both.
- `c_av_maxfile` is in kB and counts the **whole message**. It was 1024 on the studied server, so an infected mail above about 1 MB arrived unscanned. Base64 adds about a third: use at least 1.4 x the largest attachment.
- Scanning happens **after** the server answered `250` to the sender. A blocked mail is dropped later, and only the SMTP log says why.
- **Password-protected zip: the built-in option does not work on this build, the external filter does, for mail only.** `c_av_misc_rejectpassprotected 1` had no effect for mail or uploads (ZipCrypto and AES), also after an SMTP restart; the content filter condition "Message contains a password protected file" had none either. The cause is on the IceWarp side: Sophos answers `FAIL 0212` and `TFT TYPE PK%20ZIP%20archive%20[encrypted]` on 127.0.0.1:4010, and the mail is still delivered. Use step 5 below. Test the option again on every new build.
- Without step 5, these were also delivered: a `.7z` renamed to `.txt`, and a test virus in a zip nested 30 levels deep (10 levels was caught). Step 5 closes both for mail and IMAP. **Still open:** a raw test virus embedded as an object in a Word file. Password-protected Office files and PDFs are not refused by step 5 either.
- Never add `.tmp` to the list: every mail is then treated as infected.

## Steps
1. **Agree the policy** with the owner: which archive types stay allowed (commonly only `zip`), who may be affected, maximum mail size.
2. **Record the old state** (never overwrite an older backup):
```bash
O=$(stat -c %U /opt/icewarp/config/settings.cfg); T="sudo -u $O /opt/icewarp/tool.sh"
D=/root/av-backup-$(date +%F-%H%M%S); sudo mkdir -m 700 $D
sudo cp -p /opt/icewarp/config/settings.cfg $D/
sudo test -f /opt/icewarp/config/avfilters.dat && sudo cp -p /opt/icewarp/config/avfilters.dat $D/
for k in c_av_maxfile c_av_misc_rejectpassprotected c_av_filters_blockfiles c_av_filters_blockfilesinarchives c_av_action_mailenabled c_av_action_mailimapenabled c_av_action_gwenabled c_av_action_gwextensions c_av_action_gwextensionsinarchives c_av_action_infotoadmin; do $T get system $k </dev/null; done | sudo tee $D/old-values.txt
```
3. **Write the extension list.** `config/avfilters.dat` holds one extension per line, with the dot, without `*`, no newline after the last one. `.7z` in the file is `*.7z` in the console. If the file already has rules, merge them: this overwrites it. Rules with a scope, "Archived in" or "Not Block" use a format not studied here: make those in the console.
```bash
L=".7z .rar .tar .gz .tgz .bz2 .tbz .tbz2 .xz .txz .zst .tzst .lz .lzma .z .cab .arj .ace .lzh .lha .zipx .alz .egg .cpio .uue .iso .img .vhd .vhdx .wim .dmg"
printf '%s' "$(printf '%s\n' $L)" | sudo -u $O tee /opt/icewarp/config/avfilters.dat >/dev/null
```
   This list blocks archives and disk images except `zip`. Extend it with executables and scripts only if the owner wants that too.
4. **Turn the switches on** (`$O` must be the IceWarp owner, never root):
```bash
for kv in "c_av_filters_blockfiles 1" "c_av_filters_blockfilesinarchives 1" "c_av_action_gwenabled 1" "c_av_action_gwextensions 1" "c_av_action_gwextensionsinarchives 1" "c_av_action_mailimapenabled 1" "c_av_action_infotoadmin 1" "c_av_maxfile 25600"; do $T set system $kv </dev/null; $T get system ${kv% *} </dev/null; done
```
   On the studied server the four extension switches were set in the console and the list was picked up without a restart. After `tool.sh`, trust the test in step 6, not `get`.
   Console way: Anti-Virus > Extension Filters > Add; Anti-Virus > Action > "Apply extension filters" and "... to archives", for Mail **and** GroupWare; then Apply. Pressing Enter in the Add dialog before the name field has focus creates an **empty rule**: fix or delete it before Apply.
5. **Refuse what cannot be scanned** with the external filter `scripts/iw-archive-check.py` (Python standard library only). It looks at the content, not the name, and refuses: password-protected zip at any level, zip nested more than 8 levels, damaged zip, and 7z, rar, xz, cab, gzip, bzip2, zstd under any name.
```bash
sudo install -o root -g root -m 755 iw-archive-check.py /usr/local/libexec/iw-archive-check.py   # root owns it, IceWarp only runs it
sudo -u $O /usr/local/libexec/iw-archive-check.py --self-test
```
   Console: Anti-Virus > External Filters > Add: Application `/usr/local/libexec/iw-archive-check.py`, Type Executable, Parameters `%s`, Use return value `10`. Then Action > "Apply external filters" for Mail and GroupWare, Apply. This writes `config/scan.dat` and sets `c_av_misc_disableexternalav 0`, `c_av_action_gwexternal 1`.
   - `%s` must stand alone: with `%s%s` the program got that text literally. IceWarp starts the program directly (no shell), as its own user, once per attachment, with a temp name that keeps the **sender's extension**, split at spaces. The script handles that.
   - Changing `scan.dat` by hand was not picked up; Apply in the console was, at once, for mail and IMAP APPEND.
   - **GroupWare uploads are NOT covered.** `icewarp-cal` scans uploads (WebDAV tested) with Sophos and applies the extension rules, but never started the external filter, although `c_av_action_gwexternal` was 1 and the service was restarted. So a password-protected zip or a renamed 7z can still be uploaded to Files. Tell the owner.
   - Ways to close the upload gap, none tested: a small relay in front of Sophos (`c_av_sophos_server_port` points to it) that turns an `[encrypted]` answer into a `VIRUS` line, which IceWarp does obey; adding `.zip` to the extension list (this also blocks zip in mail); a vendor ticket. A relay sits in the path of every scan: find out first what IceWarp does when it is down.
   - Refusals are in the journal: `journalctl -t iw-archive-check`. IceWarp logs them as `Unknown Virus` in `logs/antivirus/`. If the script itself fails on a file, it lets the file pass and logs `not checked`.
   - Checked on about 1000 ordinary files (Office, PDF, zip, jar, pictures): no false alarm.
6. **Test** with the script below, clean files first. Then a normal mail in both directions.
7. **Tell the owner** what is still open (see the facts above), and refresh any file-integrity baseline (AIDE) for `config/`.

## Test script
`scripts/av-test.py` sends mails from a **dedicated test mailbox to itself**, tries WebDAV uploads and saves mails over IMAP. It prints one line per case, removes its own mails and uploads, and never touches others. Copy it to the server and run it there:
```bash
sudo python3 av-test.py --user test@example.com --password-file /root/test.pass            # clean files only
sudo python3 av-test.py --user test@example.com --password-file /root/test.pass --eicar    # plus the harmless EICAR test file
```
- Exit code: 0 all as expected, 1 at least one BAD line, 2 the queue did not empty, so "blocked" is not proven.
- It expects the policy "only zip, no password". On 14.3.0.16 without step 5, the `locked`, `7z named txt` and `zip 30 deep` lines are BAD. With step 5, only `upload locked zip` and `upload 7z named t` stay BAD.
- `--eicar` sends virus alerts to the administrator if they are on. Use only EICAR, never real malware.
- The password file stays on the server, mode 600. Never put the password on the command line.

Reading results without the script:
- Log line in the SMTP log: `Antivirus - blocked file type "*.rar", a.rar (b.zip)` followed by `not delivered. Reasons:[AntiVirus], Action:REJECT`.
- A blocked upload answers HTTP 403; a good one 201.
- **Wait until `/opt/icewarp/mail/_incoming` is empty** before calling a mail blocked. Some mails waited up to 50 seconds there and looked blocked at first.
- Blocked uploads leave a copy in `/opt/icewarp/temp/GW/`. Look before deleting. Copies of test mails also stay in the archive if archiving is on.

## State after all steps (14.3.0.16, tested)
| File | Mail | Save over IMAP | Upload to Files (WebDAV) |
|---|---|---|---|
| Clean zip | arrives | saved | accepted |
| 7z, rar and other listed extensions | refused | refused (7z tested) | refused |
| Listed type inside a zip | refused | not tested | refused |
| Password-protected zip | refused | refused | **accepted** |
| 7z under another name | refused | refused | **accepted** |
| Password-protected zip inside a zip, zip 30 levels deep | refused | not tested | not tested |

## Undo
Remove the entry under External Filters in the console and untick "Apply external filters" twice. Set each value back from `old-values.txt` with `tool.sh set`, restore `avfilters.dat` from the backup (or delete it if there was none), then run the test again. Do not copy back the whole `settings.cfg`: it would also undo later changes.
