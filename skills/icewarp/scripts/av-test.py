#!/usr/bin/env python3
"""Test the IceWarp attachment policy "only zip, no password". Run on the mail server.
Sends from a dedicated test mailbox to itself; removes only what this run created."""
import argparse, base64, ctypes, imaplib, io, os, smtplib, ssl, sys, time, urllib.error, urllib.parse, urllib.request, uuid, zipfile
from email.message import EmailMessage

a = argparse.ArgumentParser(description=__doc__)
a.add_argument("--user", required=True)
a.add_argument("--password-file", required=True)
a.add_argument("--eicar", action="store_true", help="also send the harmless EICAR test file")
a.add_argument("--wait", type=int, default=90, help="seconds to wait for the queue")
a.add_argument("--home", default="/opt/icewarp")
o = a.parse_args()
user, pw = o.user, open(o.password_file).read().strip()
tag = "avtest-" + uuid.uuid4().hex[:8]
clean = b"clean text file\n" * 40
queue = os.path.join(o.home, "mail/_incoming")
os.listdir(queue)  # fail now, not after sending


def zipped(data, name):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as f:
        f.writestr(name, data)
    return b.getvalue()


def archive(data, fmt, encryption=None):
    """7z and password zip through libarchive: Python cannot write them itself."""
    L, P = ctypes.CDLL("libarchive.so.13"), ctypes.c_void_p
    L.archive_write_new.restype = L.archive_entry_new.restype = P
    L.archive_write_data.restype = ctypes.c_ssize_t
    def ok(rc):
        if rc: raise RuntimeError("libarchive error %s for %s %s" % (rc, fmt, encryption))
    w, buf, used = P(L.archive_write_new()), ctypes.create_string_buffer(1 << 20), ctypes.c_size_t(0)
    ok(getattr(L, "archive_write_set_format_" + fmt)(w))
    if encryption:
        ok(L.archive_write_set_options(w, b"zip:encryption=" + encryption))
        ok(L.archive_write_set_passphrase(w, b"1234"))
    L.archive_write_set_bytes_in_last_block(w, 1)
    ok(L.archive_write_open_memory(w, buf, ctypes.c_size_t(len(buf)), ctypes.byref(used)))
    e = P(L.archive_entry_new())
    L.archive_entry_set_pathname(e, b"test.txt")
    L.archive_entry_set_size(e, ctypes.c_int64(len(data)))
    L.archive_entry_set_filetype(e, 0o100000)
    L.archive_entry_set_perm(e, 0o644)
    ok(L.archive_write_header(w, e))
    L.archive_write_data(w, data, ctypes.c_size_t(len(data)))
    ok(L.archive_write_close(w))
    return buf.raw[:used.value]


sevenz, locked = archive(clean, "7zip"), archive(clean, "zip", b"zipcrypt")
deep = clean
for _ in range(30):
    deep = zipped(deep, "n.zip")
# (case, content, file name, must it arrive?)
cases = [
    ("clean zip", zipped(clean, "a.txt"), "ok.zip", True),
    ("clean text", clean, "ok.txt", True),
    ("zip in zip", zipped(zipped(clean, "a.txt"), "in.zip"), "out.zip", True),
    ("7z", sevenz, "a.7z", False),
    ("rar name", clean, "a.rar", False),
    ("tar.gz name", clean, "a.tar.gz", False),
    ("iso name", clean, "a.iso", False),
    ("rar inside zip", zipped(clean, "a.rar"), "b.zip", False),
    ("locked zip", locked, "k.zip", False),
    ("locked zip AES", archive(clean, "zip", b"aes256"), "k2.zip", False),
    ("locked in zip", zipped(locked, "k.zip"), "k3.zip", False),
    ("7z named txt", sevenz, "note.txt", False),
    ("zip 30 deep", deep, "deep.zip", False),
    ("odd file name", clean, "a b;'$(x)&.t;x", True),
    ("space in ending", clean, "a.txt  old copy", True),
    ("locked, space", locked, "k.zip  old copy", False),
]
if o.eicar:  # written in pieces so that this file is not flagged itself
    eicar = b"X5O!P%@AP[4\\PZX54(P^)7CC)7}$" + b"EICAR-STANDARD-" + b"ANTIVIRUS-TEST-FILE!" + b"$H+H*"
    cases += [
        ("EICAR", eicar, "e.txt", False),
        ("EICAR in zip", zipped(eicar, "e.txt"), "e.zip", False),
        ("EICAR, 2 MB mail", zipped(eicar, "e.txt"), "big.zip", False),
    ]

ctx = ssl._create_unverified_context()  # localhost only: the certificate carries the public name
refused, bad = {}, 0


def show(good, case, name, result):
    global bad
    bad += not good
    print("%-4s %-17s %-10s %s" % ("good" if good else "BAD", case, name, result))


with smtplib.SMTP("127.0.0.1", 587, timeout=60) as s:
    s.starttls(context=ctx)
    s.login(user, pw)
    for n, (case, data, name, _) in enumerate(cases):
        m = EmailMessage()
        m["From"], m["To"], m["Subject"] = user, user, "%s-%02d" % (tag, n)
        m.set_content("attachment policy test")
        if "2 MB" in case:
            m.add_attachment(os.urandom(1500000), maintype="application", subtype="octet-stream", filename="filler.bin")
        m.add_attachment(data, maintype="application", subtype="octet-stream", filename=name)
        try:
            s.send_message(m)
        except (smtplib.SMTPDataError, smtplib.SMTPRecipientsRefused) as e:
            refused[n] = str(e)[:70]

auth = "Basic " + base64.b64encode((user + ":" + pw).encode()).decode()


def dav(method, name, data=None):
    url = "https://127.0.0.1/webdav/%s/Documents/%s-%s" % (urllib.parse.quote(user), tag, name)
    r = urllib.request.Request(url, data=data, method=method, headers={"Authorization": auth, "Content-Type": "application/octet-stream"})
    try:
        return urllib.request.urlopen(r, context=ctx, timeout=30).status
    except urllib.error.HTTPError as e:
        return e.code


for case, data, name, arrive in cases:
    if case in ("clean zip", "7z", "rar inside zip", "locked zip", "7z named txt", "EICAR"):
        code = dav("PUT", name, data)
        if code < 300:
            dav("DELETE", name)
        show(code in (200, 201, 204) if arrive else code == 403, "upload " + case[:10], name, "HTTP %s" % code)

end = time.time() + o.wait
time.sleep(5)
while time.time() < end and os.listdir(queue):
    time.sleep(3)
time.sleep(3)
left = os.listdir(queue)

box = imaplib.IMAP4_SSL("127.0.0.1", 993, ssl_context=ctx)
box.login(user, pw)
for case, data, name, arrive in cases:  # saving a mail straight into a folder (IMAP APPEND)
    if case in ("clean zip", "7z", "locked zip", "7z named txt", "EICAR"):
        m = EmailMessage()
        m["From"], m["To"], m["Subject"] = user, user, tag + "-append"
        m.set_content("attachment policy test")
        m.add_attachment(data, maintype="application", subtype="octet-stream", filename=name)
        try:
            typ = box.append("INBOX", None, None, m.as_bytes().replace(b"\n", b"\r\n"))[0]
        except imaplib.IMAP4.error as e:
            typ = "refused"
        show((typ == "OK") == arrive, "append " + case[:10], name, typ)
arrived = set()
for folder in ("INBOX", "Spam"):
    if box.select(folder)[0] != "OK":
        continue
    for i in box.search(None, "SUBJECT", '"%s"' % tag)[1][0].split():
        head = box.fetch(i, "(BODY.PEEK[HEADER.FIELDS (SUBJECT)])")[1][0][1].decode()
        if tag + "-" not in head:
            continue
        if tag + "-append" not in head:
            arrived.add(int(head.split(tag + "-")[1][:2]))
        box.store(i, "+FLAGS", "\\Deleted")
    box.expunge()
box.logout()

for n, (case, _, name, arrive) in enumerate(cases):
    show((n in arrived) == arrive, case, name, "arrived" if n in arrived else "refused: " + refused[n] if n in refused else "blocked")
if left:
    print("queue not empty (%d entries): 'blocked' is not proven, run again with a longer --wait" % len(left))
sys.exit(2 if left else 1 if bad else 0)
