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
        each = [h for h in ([l for l in rows if t.lower() in l.lower()] for t in terms) if h]
        hits = min(each, key=len, default=[])
        hits = hits if len(hits) <= 40 else []
    hits.sort(key=lambda l: (l.split("  ")[0].lower() != terms[0].lower(), not l.startswith(("c_", "d_", "u_"))))
    return hits[:limit], len(hits)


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
    found, nf = search(terms, o.n)
    if found:
        print(f"SECTIONS ({len(found)} of {nf}; read only the given lines)")
        for _, name, a, b, head, line, text in found:
            print(f"  references/{name} lines {a}-{b}  {head[:90]}\n      {line}: {cut(text, terms)}")
    if not props and not found:
        print("nothing found; try one shorter word")
        return 1


if __name__ == "__main__":
    sys.exit(main())
