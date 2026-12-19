#!/usr/bin/env python3
"""Cross-check Thai tokens in the new policy pages against a known-good corpus.

Known-good = gunoob.com's native Thai text (108 KB) + this site's previously
verified content (posts, i18n, hugo.toml). Any Thai token in the new files
that is NOT in the corpus is flagged for manual code-point review.
Also scans for non-Thai/Latin stray characters (Vietnamese, CJK, etc.).
"""
import glob
import re
import sys
import unicodedata

REF = "/private/var/folders/tw/lk72n8b93_s7rbgy2m8bklzc0000gn/T/opencode/gunoob-ref"

corpus = ""
for f in glob.glob(f"{REF}/*.txt") + [f"{REF}/home.html", f"{REF}/months.html"]:
    try:
        corpus += open(f, encoding="utf-8").read()
    except OSError:
        pass
for p in glob.glob("content/**/*.md", recursive=True):
    if p.endswith(("about.md", "contact.md", "editorial-policy.md", "privacy.md")):
        continue  # the files under test
    corpus += open(p, encoding="utf-8").read()
for p in ("hugo.toml", "i18n/th.toml", "i18n/en.toml"):
    corpus += open(p, encoding="utf-8").read()

known = set(re.findall(r"[\u0e00-\u0e7f]+", corpus))

# Whitelist: words we intentionally compose and verify separately (code points
# checked against unicodedata + gunoob corpus in earlier tasks).
WHITELIST = set()

new_files = (glob.glob("content/th/*-*.md") + glob.glob("content/th/about.md")
             + glob.glob("content/th/contact.md") + glob.glob("content/th/privacy.md"))
new_files = sorted(set(new_files))

flagged = {}
stray = {}
for p in new_files:
    t = open(p, encoding="utf-8").read()
    for tok in re.findall(r"[\u0e00-\u0e7f]+", t):
        if tok not in known and tok not in WHITELIST:
            flagged.setdefault(tok, []).append(p)
    # stray non-Thai, non-ASCII characters (should only be Thai + ASCII here)
    for ch in t:
        o = ord(ch)
        if o > 127 and not (0x0E00 <= o <= 0x0E7F):
            stray.setdefault(ch, []).append(p)

print("=== Thai tokens NOT in known-good corpus (review each) ===")
for tok, files in sorted(flagged.items()):
    cps = " ".join(f"U+{ord(c):04X}" for c in tok)
    names = " ".join(unicodedata.name(c, "?").replace("THAI CHARACTER ", "") for c in tok)
    print(f"  {tok!r}  {cps}")
    print(f"      names: {names}")
    print(f"      files: {sorted(set(files))}")
print()
print("=== Stray non-Thai/non-ASCII characters ===")
for ch, files in sorted(stray.items()):
    print(f"  U+{ord(ch):04X} {unicodedata.name(ch, '?')} in {sorted(set(files))}")
print()
print(f"flagged tokens: {len(flagged)}, stray chars: {len(stray)}")
sys.exit(1 if (flagged or stray) else 0)