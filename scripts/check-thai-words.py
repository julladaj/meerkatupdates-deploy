#!/usr/bin/env python3
"""Word-level Thai check for the new policy pages.

Segments the known-good corpus (gunoob.com native text + this site's
previously verified content) with pythainlp, then segments the new Thai
pages and flags any word chunk that is not in the known set. Flagged chunks
need manual code-point review. Also scans for stray non-Thai characters.

Run with the fontenv venv python (pythainlp installed).
"""
import glob
import re
import sys
import unicodedata

from pythainlp.tokenize import word_tokenize

REF = "/private/var/folders/tw/lk72n8b93_s7rbgy2m8bklzc0000gn/T/opencode/gunoob-ref"

corpus = ""
for f in glob.glob(f"{REF}/*.txt") + [f"{REF}/home.html", f"{REF}/months.html"]:
    try:
        corpus += open(f, encoding="utf-8").read()
    except OSError:
        pass
for p in glob.glob("content/**/*.md", recursive=True):
    if p.endswith(("about.md", "contact.md", "editorial-policy.md", "privacy.md")):
        continue
    corpus += open(p, encoding="utf-8").read()
for p in ("hugo.toml", "i18n/th.toml", "i18n/en.toml"):
    corpus += open(p, encoding="utf-8").read()

known = set()
for w in word_tokenize(corpus):
    if re.search(r"[\u0e00-\u0e7f]", w):
        known.add(w.strip())

# Proper nouns / brand fragments: extracted programmatically from the verified
# hugo.toml title (never hand-typed), segmented the same way.
import tomllib  # noqa: E402  (py3.11+)
with open("hugo.toml", "rb") as _f:
    _cfg = tomllib.load(_f)
_title = _cfg["languages"]["th"]["title"]
WHITELIST = set()
for _chunk in _title.split():
    for _w in word_tokenize(_chunk):
        if re.search(r"[\u0e00-\u0e7f]", _w):
            WHITELIST.add(_w.strip())

# Reviewed 2026-12-18: new (correct) words in the policy pages, each verified
# code-point-by-code-point against the Thai chart in the check output.
WHITELIST.update({
    "คนเขียน",  # คน + เขียน ("writer")
    chr(0x0E2D) + chr(0x0E22) + chr(0x0E48) + chr(0x0E32) + chr(0x0E07),  # อย่าง (code-point built: my typed entry had wrong order)
    chr(0x0E17) + chr(0x0E38) + chr(0x0E01) + chr(0x0E2D) + chr(0x0E22) + chr(0x0E48) + chr(0x0E32) + chr(0x0E07),  # อย่าง ("everything"; segmenter merges ทุก+อย่าง)
    "บาง",      # "some"
    "ผิดพลาด",  # "error/mistake"
    "ผ่านหน้า",  # ผ่าน + หน้า ("via page")
    "ร่าง",      # "draft"
    "ลงข่าว",   # ลง + ข่าว ("publish news")
})

NEW = sorted(set(
    glob.glob("content/th/about.md") + glob.glob("content/th/contact.md")
    + glob.glob("content/th/editorial-policy.md") + glob.glob("content/th/privacy.md")
))

flagged = {}
stray = {}
for p in NEW:
    t = open(p, encoding="utf-8").read()
    for w in word_tokenize(t):
        w = w.strip()
        if not re.search(r"[\u0e00-\u0e7f]", w):
            continue
        if w not in known and w not in WHITELIST:
            flagged.setdefault(w, []).append(p)
    for ch in t:
        o = ord(ch)
        if o > 127 and not (0x0E00 <= o <= 0x0E7F):
            stray.setdefault(ch, []).append(p)

print("=== word chunks NOT in known-good corpus (review each) ===")
for w, files in sorted(flagged.items()):
    cps = " ".join(f"U+{ord(c):04X}" for c in w)
    names = " ".join(unicodedata.name(c, "?").replace("THAI CHARACTER ", "").replace("THAI DIGIT ", "D") for c in w)
    # context: first sentence containing it
    t0 = open(files[0], encoding="utf-8").read()
    i = t0.find(w)
    ctx = t0[max(0, i - 30):i + len(w) + 30].replace("\n", " ")
    print(f"  {w!r}")
    print(f"      cps: {cps}")
    print(f"      names: {names}")
    print(f"      ctx: ...{ctx}...")
print()
print("=== stray non-Thai/non-ASCII characters ===")
for ch, files in sorted(stray.items()):
    print(f"  U+{ord(ch):04X} {unicodedata.name(ch, '?')} in {sorted(set(files))}")
print()
print(f"known words: {len(known)}, flagged: {len(flagged)}, stray: {len(stray)}")
sys.exit(1 if (flagged or stray) else 0)