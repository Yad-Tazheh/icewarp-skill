#!/usr/bin/env python3
"""Find the right place in references/ without reading whole files.

  python scripts/find.py greylisting whitelist     best sections, with the line range to read
  python scripts/find.py c_av_maxfile              the setting, the component it changes, where it is explained
  python scripts/find.py -n 12 imap search         more sections

Reads only this skill's own files. Python 3.7+, standard library.
"""
import argparse, math, pathlib, re, sys

REFS = pathlib.Path(__file__).resolve().parent.parent / "references"
# Label lists, old versions and article titles rank below real explanations.
PART = 40  # lines
WEIGHT = {"properties.md": .6, "legacy-manual.md": .5, "related-topics.md": .6, "kb-index.md": .6, "console-map.md": .6, "webadmin-map.md": .7}


# Everyday words -> the words the references use. All words of a key must be in the question; the longest key wins.
SAME = {tuple(k.split()): v for k, v in (l.split(" = ") for l in """
mail late = greylisting delay
email late = greylisting delay
emails late = greylisting delay
arrive late = greylisting delay
take hours = greylisting delay
mail hours = greylisting delay
mail stuck = outgoing queue
messages stuck = outgoing queue
mail waiting = outgoing queue
good junk = false positive
junk mail = spam whitelist
marked spam = false positive
real spam = false positive
too spam = spam score
out office = autoresponder
vacation = autoresponder
away message = autoresponder
phone sync = activesync
phone mail = activesync
iphone = activesync
android = activesync
mailbox full = mailbox quota
no space = disk space
not secure = certificate
padlock = certificate
webmail slow = webclient slow
webmail long = webclient slow
guessing = login policy attempts
wrong password = login policy attempts
locked = login policy block
hacker = intrusion prevention
fake = SPF DMARC
pretends = SPF DMARC
as us = SPF DMARC
logo = login logo
two step = 2-step authentication
sms code = 2-step authentication
won't start = service not start
crashing = watchdog
crash = watchdog
new server = server migration
new machine = server migration
new hardware = server migration
only internal = local domain only
team address = mailing list members
group address = group email delivery
logged in = login log
send another = send from another address
limit sending = daily send limit
mass mailing = daily send limit
outlook password = outlook keeps asking password
banned = blacklisted RBL
""".strip().split("\n"))}


def product_words(terms):
    """The question in the references' own words, or None."""
    low = {t.lower() for t in terms}
    keys = [k for k in SAME if low.issuperset(k)]
    return SAME[max(keys, key=len)].split() if keys else None


def sections(path):
    """(first line, last line, heading path, text) for each heading of a file."""
    lines = path.read_text("utf8").split("\n")
    starts, fence = [], False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and re.match(r"#{1,4} ", line):
            starts.append(i)
    if not starts or starts[0]:
        starts.insert(0, 0)
    trail = {}
    for a, b in zip(starts, starts[1:] + [len(lines)]):
        level = len(lines[a]) - len(lines[a].lstrip("#"))
        trail = {k: v for k, v in trail.items() if k < level}
        trail[level] = lines[a].lstrip("# ").strip()
        head = " > ".join(v for k, v in sorted(trail.items()) if k > 1) or trail[level]
        for c in range(a, b, PART):  # long sections in parts, so there is never much to read
            yield c + 1, min(b, c + PART), head, lines[c:min(b, c + PART)]


def search(terms, limit):
    pats = [re.compile(re.escape(t), re.I) for t in terms]
    found = []
    for path in sorted(REFS.glob("*.md")):
        for a, b, head, body in sections(path):
            text = "\n".join(l for l in body if not l.startswith("Contents:"))
            counts = [len(p.findall(text)) for p in pats]
            if any(counts):
                found.append((path.name, a, b, head, body, counts))
    seen = [sum(1 for f in found if f[5][i]) for i in range(len(pats))]
    total = len(found) or 1
    scored = []
    for name, a, b, head, body, counts in found:
        score = 0
        for i, p in enumerate(pats):
            if counts[i]:
                rare = 1 + math.log(total / seen[i])
                score += rare * (3 + math.log(counts[i]) + (4 if p.search(head) else 0) + (1 if p.search(name) else 0))
        score *= (sum(map(bool, counts)) / len(pats)) ** 2 * WEIGHT.get(name, 1)
        best = max(range(len(body)), key=lambda i: (not body[i].startswith("Contents:"), sum(bool(p.search(body[i])) for p in pats)))
        scored.append((score, name, a, b, head, a + best, body[best].strip()))
    scored.sort(key=lambda s: (-s[0], s[1], s[2]))
    return scored[:limit], len(scored)


def settings(terms, limit):
    rows = [l for l in (REFS / "property-catalog.txt").read_text("utf8").split("\n") if l and not l.startswith("#")]
    hits = [l for l in rows if all(t.lower() in l.lower() for t in terms)]
    if not hits:  # wording differs ("deny", not "disable"): try the rarest word alone
        each = [h for h in ([l for l in rows if re.search(r"(?<![a-z])" + re.escape(t), l, re.I)] for t in terms) if h]
        hits = min(each, key=len, default=[])
        hits = hits if len(hits) <= 40 else []
    hits.sort(key=lambda l: (l.split("  ")[0].lower() != terms[0].lower(), not l.startswith(("c_", "d_", "u_"))))
    return hits[:limit], len(hits)


WARN = re.compile(r"CONFLICT|UNCLEAR|NOT in 14|data loss|DANGER|SAFETY|never|do not|only works|warning|recommended|delete", re.I)


def cautions(names, limit=4):
    """Lines of the references that name one of these settings and hold a warning."""
    pat = re.compile(r"(?<![\w*])(" + "|".join(map(re.escape, names)) + r")(?![\w*])", re.I)
    found = []
    for path in sorted(REFS.glob("*.md")):
        for i, line in enumerate(path.read_text("utf8").split("\n"), 1):
            m = pat.search(line)
            w = m and next((w for w in WARN.finditer(line) if abs(w.start() - m.start()) < 300), None)
            if w: found.append(f"  references/{path.name}:{i}: {cut(line, [m[0]], 260)}")
    return found[:limit]


def cut(text, terms, width=170):
    """The part of a long line around the first term."""
    at = min((m.start() for t in terms for m in [re.search(re.escape(t), text, re.I)] if m), default=0)
    a = max(0, at - 50)
    return ("..." if a else "") + text[a:a + width] + ("..." if len(text) > a + width else "")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Search the IceWarp references.")
    ap.add_argument("terms", nargs="+", help="words that must be near each other; fewer is better")
    ap.add_argument("-n", type=int, default=6, help="sections to show (default 6)")
    o = ap.parse_args()
    terms = [t for a in o.terms for t in a.split()]
    props, np = settings(terms, 8)
    if props:
        print(f"SETTINGS ({len(props)} of {np}; the component is in brackets, ? = inferred)")
        for l in props:
            print("  " + (l if len(l) < 230 else l[:200] + "... " + l[l.rfind("["):]))
        names = [l.split("  ")[0].split(" ")[0] for l in props]
        if np <= 3 and all("_" in n for n in names):
            notes = cautions(names)
            if notes: print("CAUTIONS about these settings", *notes, sep="\n")
    for name in [t for t in terms if re.fullmatch(r"(?:c|d|u|g|m|ra|st)_\w{4,}", t, re.I)]:
        if not settings([name], 1)[1]: print(f"NO SETTING contains {name} in the 14.3.0.16 list (1816 names): it does not exist there under this name.")
    found, nf = search(terms, o.n)
    other = product_words(terms)
    if other:  # half from the product's words first, then the user's own words
        first = search(other, (o.n + 1) // 2)[0]
        seen = {s[1:4] for s in first}
        found = (first + [s for s in found if s[1:4] not in seen])[:o.n]
        print(f"ALSO SEARCHED: {' '.join(other)}")
        terms = terms + other
    if found:
        print(f"SECTIONS ({len(found)} of {nf}; read only the given lines)")
        for _, name, a, b, head, line, text in found:
            print(f"  references/{name} lines {a}-{b}  {head[:90]}\n      {line}: {cut(text, terms)}")
    if not props and not found:
        print("nothing found; try one shorter word")
        return 1


if __name__ == "__main__":
    sys.exit(main())
