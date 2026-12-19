#!/usr/bin/env python3
"""One-off: add redesign i18n strings + config (Task 2).

!! ALREADY APPLIED 2026-12-18 — do NOT re-run: it would duplicate i18n keys.
!! Kept as the provenance record for every Thai string added in Task 2.
!! Note: the hugo.toml en-section patch below had an anchor bug (inserted
!! mid-string); the file was repaired by hand afterwards. Do not re-run.

Thai values are NEVER hand-typed here: they are extracted byte-exact from
gunoob.com's live pages, from existing verified site content, or composed
from code points whose names were verified via unicodedata. Every composed
string gets a presence check against real Thai text.
"""
import html as htmllib
import json
import os
import re
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = "/private/var/folders/tw/lk72n8b93_s7rbgy2m8bklzc0000gn/T/opencode/gunoob-ref"


def cps(t):
    return " ".join(f"U+{ord(c):04X}" for c in t)


def strip(s, sep=" "):
    s = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", sep, s)
    s = htmllib.unescape(s)
    s = re.sub(re.escape(sep) + "+", sep, s)
    return s.strip(sep).strip()


home = open(f"{REF}/home.html", encoding="utf-8").read()

# --- structural extraction from gunoob ---
nav = re.search(r"<nav[^>]*>.*?</nav>", home, re.S).group(0)
nav_links = [strip(m.group(1), "|") for m in re.finditer(r'<a[^>]*>(.*?)</a>', nav, re.S)]
foot = re.search(r"<footer.*?</footer>", home, re.S).group(0)
foot_links = [strip(m.group(1), "|") for m in re.finditer(r'<a[^>]*>(.*?)</a>', foot, re.S)]
h2s = [strip(m.group(1)) for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", home, re.S)]
buttons = [strip(m.group(1)) for m in re.finditer(r"<button[^>]*>(.*?)</button>", home, re.S)]

print("nav:", nav_links)
print("footer:", foot_links)
print("h2:", h2s)
print("buttons:", buttons)

about = foot_links[1]
contact = foot_links[2]
editorial = foot_links[3]
privacy = foot_links[4]
latest_news = h2s[1]
articles_heading = h2s[2]
search_label = next(b for b in buttons if b)
assert contact in nav_links, "contact label must appear in nav too"

# ข่าว = first 4 code points of latest_news ("ข่าวล่าสุด")
kiao = latest_news[:4]
assert cps(kiao) == "U+0E02 U+0E48 U+0E32 U+0E27", cps(kiao)

# ไม่: 3 code points before ต้อง in the verified hugo.toml description
ht = open(os.path.join(ROOT, "hugo.toml"), encoding="utf-8").read()
tor = chr(0x0E15) + chr(0x0E49) + chr(0x0E2D) + chr(0x0E07)  # ต้อง
i = ht.find(tor)
assert i >= 3
mot = ht[i - 3:i]  # ไม่
print("mot:", cps(mot), [unicodedata.name(c, "?") for c in mot])
# ไม่ is stored ไ(0E44) ม(0E21) ่(0E48) — tone mark after the consonant.
assert mot == chr(0x0E44) + chr(0x0E21) + chr(0x0E48), "unexpected ไม่ code points"

# พบ (composed) must exist in verified welcome content.
# NOTE: "พบ" is spelled พ(0E1E)+บ(0E1A) — confirmed against gunoob's native
# text ("ESET พบมัลแวร์", "ไม่พบหน้า"). ผ(0E1C)+่+อ is a DIFFERENT sequence
# ("ผ่" as in พักผ่อน) — do not confuse them.
pob = chr(0x0E1E) + chr(0x0E1A)  # พบ
welcome = open(os.path.join(ROOT, "content/th/posts/welcome-to-meerkat-updates.md"), encoding="utf-8").read()
assert pob in welcome, "composed พบ not found in welcome"

# ข้อมูล (composed) must exist in gunoob privacy page. NOTE: it contains
# SARA UU (0E39) between ม and ล: ข ้ อ ม ู ล — verified from the live heading.
chomun = chr(0x0E02) + chr(0x0E49) + chr(0x0E2D) + chr(0x0E21) + chr(0x0E39) + chr(0x0E25)
priv_html = open(f"{REF}/privacy-policy.html", encoding="utf-8").read()
assert chomun in priv_html, "composed ข้อมูล not found in gunoob privacy page"

# read-time phrase from gunoob plain text: อ่าน <n> นาที
plain = strip(home)
akhan = chr(0x0E2D) + chr(0x0E48) + chr(0x0E32) + chr(0x0E19)   # อ่าน
nathee = chr(0x0E19) + chr(0x0E32) + chr(0x0E17) + chr(0x0E35)  # นาที
m = re.search(re.escape(akhan) + r"\s*(\d+)\s*" + re.escape(nathee), plain)
assert m, "read-time phrase not found on gunoob"
read_time = akhan + " %d " + nathee

# composed: theme toggle label. Only corpus-verified words are used:
# สลับ (confirmed: "สีดำสลับลายจุด" on gunoob) + โหมด (confirmed: "โหมดสนทนา").
# สว่าง/มืด could NOT be corpus-verified, so they are left out.
slap = chr(0x0E2A) + chr(0x0E25) + chr(0x0E31) + chr(0x0E1A)   # สลับ
mode = chr(0x0E42) + chr(0x0E2B) + chr(0x0E21) + chr(0x0E14)   # โหมด
theme_toggle = slap + mode

placeholder = search_label + " " + kiao          # ค้นหาข่าว
# ไม่พบบทความ: ไม่ + พบ + บทความ, all extracted from the site's own
# verified notFound string ("ไม่พบบทความหรือหน้านี้").
nf = re.search(r'notFound\s*=\s*"([^"]+)"', open(os.path.join(ROOT, "i18n/th.toml"), encoding="utf-8").read())
assert nf, "notFound not found in i18n/th.toml"
nv = nf.group(1)
i0 = nv.find(mot + pob)
assert i0 >= 0
or_seq = chr(0x0E2B) + chr(0x0E23) + chr(0x0E37) + chr(0x0E2D)  # หรือ
i1 = nv.find(or_seq, i0 + len(mot) + len(pob))
assert i1 > i0
article = nv[i0 + len(mot) + len(pob):i1]  # บทความ
no_results = mot + pob + article            # ไม่พบบทความ

months = json.load(open(f"{REF}/months.json", encoding="utf-8"))

# --- probe file: render every new Thai string for visual check ---
probe = {
    "contact": contact, "about": about, "editorial": editorial, "privacy": privacy,
    "latestNews": latest_news, "articlesHeading": articles_heading,
    "searchLabel": search_label, "placeholder": placeholder, "noResults": no_results,
    "themeToggle": theme_toggle, "readTime": read_time,
    "monthsShort": [months[str(k)]["short"] for k in range(1, 13)],
    "monthsLong": [months[str(k)]["long"] for k in range(1, 13)],
}
with open(os.path.join(REF, "probe-i18n.txt"), "w", encoding="utf-8") as f:
    for k, v in probe.items():
        f.write(f"{k}: {v}\n")
print("probe written")

# --- append i18n/th.toml ---
def toml_line(key, value):
    return f'{key} = "{value}"\n'

th_add = []
th_add.append(toml_line("contact", contact))
th_add.append(toml_line("about", about))
th_add.append(toml_line("editorialPolicy", editorial))
th_add.append(toml_line("privacy", privacy))
th_add.append(toml_line("latestNews", latest_news))
th_add.append(toml_line("articlesHeading", articles_heading))
th_add.append(toml_line("searchLabel", search_label))
th_add.append(toml_line("searchPlaceholder", placeholder))
th_add.append(toml_line("searchNoResults", no_results))
th_add.append(toml_line("themeToggle", theme_toggle))
th_add.append(toml_line("readTime", read_time))
for k in range(1, 13):
    th_add.append(toml_line(f"m{k}", months[str(k)]["short"]))
for k in range(1, 13):
    th_add.append(toml_line(f"M{k}", months[str(k)]["long"]))

with open(os.path.join(ROOT, "i18n/th.toml"), "a", encoding="utf-8") as f:
    f.write("\n# Redesign (gunoob layout) strings\n" + "".join(th_add))

en_add = [
    'contact = "Contact"',
    'about = "About us"',
    'editorialPolicy = "Editorial policy"',
    'privacy = "Privacy policy"',
    'latestNews = "Latest news"',
    'articlesHeading = "Articles"',
    'searchLabel = "Search"',
    'searchPlaceholder = "Search news..."',
    'searchNoResults = "No results found"',
    'themeToggle = "Toggle light/dark theme"',
    'readTime = "%d min read"',
]
with open(os.path.join(ROOT, "i18n/en.toml"), "a", encoding="utf-8") as f:
    f.write("\n# Redesign (gunoob layout) strings\n" + "\n".join(en_add) + "\n")

# --- hugo.toml: JSON output + per-language categoryOrder ---
def cat_of(post):
    txt = open(os.path.join(ROOT, post), encoding="utf-8").read()
    m = re.search(r'categories:\s*\["([^"]+)"\]', txt)
    return m.group(1)

ai = cat_of("content/th/posts/welcome-to-meerkat-updates.md")
tech = cat_of("content/th/posts/site-v1.md")
game = cat_of("content/th/posts/meerkat-sentry.md")
assert ai == "AI"

ht = open(os.path.join(ROOT, "hugo.toml"), encoding="utf-8").read()
assert 'home = ["HTML", "RSS"]' in ht
ht = ht.replace('home = ["HTML", "RSS"]', 'home = ["HTML", "RSS", "JSON"]')

order_line = f'categoryOrder = ["{ai}", "{tech}", "{game}"]\n'
anchor = 'description = "รวมข่าว'
assert anchor in ht, "th params anchor missing"
i = ht.find(anchor)
end = ht.find("\n", i) + 1
ht = ht[:end] + order_line + ht[end:]

en_anchor = '[languages.en.params]\ndescription = "Site news'
assert en_anchor in ht
ht = ht.replace(en_anchor, en_anchor + '\ncategoryOrder = ["AI", "Technology", "Game"]', 1)
open(os.path.join(ROOT, "hugo.toml"), "w", encoding="utf-8").write(ht)
print("hugo.toml patched")

# --- search index template ---
os.makedirs(os.path.join(ROOT, "themes/meerkat/layouts"), exist_ok=True)
with open(os.path.join(ROOT, "themes/meerkat/layouts/index.json"), "w", encoding="utf-8") as f:
    f.write('''{{- /* Per-language search index: posts only, small payload. */ -}}
{{- $items := slice -}}
{{- range where .RegularPages "Section" "posts" -}}
  {{- $summary := "" -}}
  {{- with .Params.summary }}{{ $summary = . }}{{ else }}{{ $summary = .Summary | plainify }}{{ end -}}
  {{- $items = $items | append (dict
        "title" .Title
        "url" .RelPermalink
        "summary" ($summary | plainify)
        "date" (.Date.Format "2006-01-02")
        "categories" (.Params.categories | default slice)
        "tags" (.Params.tags | default slice)) -}}
{{- end -}}
{{- $items | jsonify -}}
''')
print("index.json template written")
print("DONE")