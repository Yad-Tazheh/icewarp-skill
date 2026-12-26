#!/usr/bin/python3 -I
"""IceWarp external antivirus filter: refuse archives that cannot be scanned.
Exit 10 = refuse (password-protected zip, zip nested too deep, or a non-zip archive under any name), 0 = let it pass.
Usage: iw-archive-check.py <file>   |   iw-archive-check.py --self-test"""
import io, os, sys, syslog, zipfile

REFUSE = 10
MAX_DEPTH = 8                 # the engine missed a test virus 30 levels deep
MAX_INNER = 100 * 1024 ** 2   # bytes unpacked per file, against zip bombs
MAX_ENTRIES = 20000
NOT_ZIP = {b"7z\xbc\xaf\x27\x1c": "7z", b"Rar!\x1a\x07": "rar", b"\xfd7zXZ\x00": "xz", b"MSCF\0\0\0\0": "cab"}
STREAMS = {b"\x1f\x8b\x08": "gzip", b"BZh": "bzip2", b"\x28\xb5\x2f\xfd": "zstd"}  # only outside: Office files hold gzip pictures


def kind(head, table):
    return next((n for magic, n in table.items() if head.startswith(magic)), None)


def check(f, depth, budget):
    """Reason to refuse the open file f, or None."""
    f.seek(0)
    head = f.read(16)
    found = kind(head, NOT_ZIP) or (depth == 0 and kind(head, STREAMS))
    if found:
        return found + " archive"
    if not zipfile.is_zipfile(f):
        return "damaged zip" if head.startswith(b"PK\x03\x04") else None
    if depth >= MAX_DEPTH:
        return "zip nested too deep"
    try:
        z = zipfile.ZipFile(f)
    except (zipfile.BadZipFile, NotImplementedError, ValueError):
        return "damaged zip" if head.startswith(b"PK\x03\x04") else None
    entries = z.infolist()
    if len(entries) > MAX_ENTRIES:
        return "too many files in zip"
    for e in entries:
        f.seek(e.header_offset + 6)  # the local header may differ from the directory
        if (e.flag_bits | (f.read(1) or b"\0")[0]) & 1:
            return "password-protected zip"
        if e.is_dir():
            continue
        try:
            with z.open(e) as inner:
                start = inner.read(16)
                if not (start.startswith(b"PK") or kind(start, NOT_ZIP)):
                    continue
                data = start + inner.read(budget[0])
        except (zipfile.BadZipFile, NotImplementedError, RuntimeError, EOFError, OSError, ValueError):
            return "unreadable file in zip"
        except Exception as x:  # zlib.error and friends
            return "unreadable file in zip (%s)" % type(x).__name__
        budget[0] -= len(data)
        if budget[0] <= 0:
            return "zip unpacks too large"
        why = check(io.BytesIO(data), depth + 1, budget)
        if why:
            return why
    return None


def reason(path):
    with open(path, "rb") as f:
        return check(f, 0, [MAX_INNER])


def self_test():
    def z(data, name="a.txt"):
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as f:
            f.writestr(name, data)
        return b.getvalue()

    def lock(d, local=True, central=True):  # set the "encrypted" bit
        d = bytearray(d)
        if local: d[6] |= 1
        if central: d[d.rindex(b"PK\x01\x02") + 8] |= 1
        return bytes(d)

    def deep(n):
        d = b"x"
        for _ in range(n): d = z(d, "n.zip")
        return d

    sevenz = b"7z\xbc\xaf\x27\x1c" + bytes(40)
    ok = [b"", b"text", z(b"x"), z(z(b"x")), deep(MAX_DEPTH), z(b"\x1f\x8b\x08pic", "word/media/i.emz"), b"%PDF-1.4", b"BZ"]
    bad = [lock(z(b"x")), lock(z(b"x"), local=False), lock(z(b"x"), central=False), z(lock(z(b"x"))), sevenz, z(sevenz, "a.txt"),
           b"Rar!\x1a\x07\x01\x00", b"\x1f\x8b\x08\x00", deep(MAX_DEPTH + 1), z(b"x")[:40]]
    for d in ok: assert check(io.BytesIO(d), 0, [MAX_INNER]) is None, d[:20]
    for d in bad: assert check(io.BytesIO(d), 0, [MAX_INNER]), d[:20]
    print("self-test ok:", len(ok), "pass,", len(bad), "refused")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(self_test())
    syslog.openlog("iw-archive-check", 0, syslog.LOG_MAIL)
    path = " ".join(sys.argv[1:])  # IceWarp splits a sender's file extension at spaces
    try:
        why = reason(path)
    except FileNotFoundError:  # the sender chooses the extension, so this must not be a way around
        why = "file name not usable"
    except Exception as x:  # a bug here must not stop all mail; it is logged instead
        syslog.syslog(syslog.LOG_ERR, "not checked %r: %r" % (path, x))
        why = None
    if why:
        syslog.syslog("refused %r: %s" % (os.path.basename(path), why))
        sys.exit(REFUSE)
