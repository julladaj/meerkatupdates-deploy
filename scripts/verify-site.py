#!/usr/bin/env python3
"""Acceptance checks for the meerkatupdates.com site (the site's test suite).

Layout under test: thehackernews.com-style structure —
header (logo, horizontal category nav, search, RSS) + main column of stacked
article entries (thumbnail, headline, date, category, excerpt) + "Top stories"
sidebar + policy footer. Light and dark themes, dark is the default.

Usage: python3 scripts/verify-site.py
Exit 0 when every check passes, 1 otherwise.

Notes:
- All Thai literals are built from code points so this file itself cannot
  introduce encoding errors (a recurring hazard in this project).
- Checks are quote-tolerant because the production build uses `hugo --minify`,
  which strips attribute quotes (`<html lang=th>`).
"""
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "public")
CSS_SRC = os.path.join(ROOT, "themes/meerkat/assets/css/style.css")
JS_SRC = os.path.join(ROOT, "themes/meerkat/assets/js/app.js")

RESULTS = []


def s(*cps):
    return "".join(chr(c) for c in cps)


# Wrong / right brand strings (code-point verified against Node ICU month data
# + native Thai text: leading vowels (เ แ โ ใ ไ) are stored BEFORE the
# consonant they attach to, e.g. เม as U+0E40 U+0E21).
BAD_MEERKAT = s(0x0E21, 0x0E35, 0x0E35, 0x0E22, 0x0E23, 0x0E4C, 0x0E41, 0x0E04, 0x0E17)   # มีียร์แคท (double SARA II)
BAD_MEERKAT_ORDER = s(0x0E21, 0x0E40, 0x0E35, 0x0E22, 0x0E23, 0x0E4C, 0x0E41, 0x0E04, 0x0E17)  # มเียร์แคท (wrong vowel order)
BAD_UPDATE_S = s(0x0E2D, 0x0E31, 0x0E1B, 0x0E40, 0x0E14, 0x0E15, 0x0E2A, 0x0E4C)          # อัปเดตส์
BAD_UPD_PHO = s(0x0E2D, 0x0E31, 0x0E20, 0x0E40, 0x0E14, 0x0E15)                            # อัภเดต (wrong พ)
GOOD_MEERKAT = s(0x0E40, 0x0E21, 0x0E35, 0x0E22, 0x0E23, 0x0E4C, 0x0E41, 0x0E04, 0x0E17)  # เมียร์แคท (correct)
GOOD_UPDATE = s(0x0E2D, 0x0E31, 0x0E1E, 0x0E40, 0x0E14, 0x0E15)                            # อัพเดต

# "Technology" in Thai. The corrupted form carries a stray อ (U+0E2D) before
# the final ี (U+0E35): เทคโนโลยอี instead of เทคโนโลยี. Seen in the wild
# (hugo.toml categoryOrder + a post's front matter); regression-checked here.
BAD_TECH = s(0x0E40, 0x0E17, 0x0E04, 0x0E42, 0x0E19, 0x0E42, 0x0E25, 0x0E22, 0x0E2D, 0x0E35)
GOOD_TECH = s(0x0E40, 0x0E17, 0x0E04, 0x0E42, 0x0E19, 0x0E42, 0x0E25, 0x0E22, 0x0E35)

# Credit-block link labels (code-point built, same hazard rule as above).
# Letter values cross-verified against check-thai-tokens.py's trusted dump:
# บ=0E1A (BO BAIMAI), ป=0E1B (PO PLA), พ=0E1E (PHO PHAN), ภ=0E20 (PHO SAMPHAO).
TH_IC_SOURCE = s(0x0E17, 0x0E35, 0x0E48, 0x0E21, 0x0E32, 0x0E20, 0x0E32, 0x0E1E)          # ที่มาภาพ
TH_IC_TERMS_LINK = s(0x0E14, 0x0E39, 0x0E40, 0x0E07, 0x0E37, 0x0E48, 0x0E2D, 0x0E19,
                     0x0E44, 0x0E02, 0x0E01, 0x0E32, 0x0E23, 0x0E43, 0x0E0A, 0x0E49,
                     0x0E07, 0x0E32, 0x0E19)                                                # ดูเงื่อนไขการใช้งาน

POLICY_SLUGS = ["about", "contact", "editorial-policy", "privacy"]
FOOTER_LINKS = {"about", "contact", "editorial", "privacy", "rss"}


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    mark = "PASS" if ok else "FAIL"
    line = f"{mark}  {name}"
    if detail and not ok:
        line += f"  [{detail}]"
    print(line)


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def has_attr(html, name, value=None):
    """Quote-tolerant attribute presence check (minified HTML has no quotes)."""
    name = re.escape(name)
    if value is None:
        return re.search(rf"{name}(?=[\s=>/])", html) is not None
    v = re.escape(value)
    return re.search(rf"{name}\s*=\s*[\"']?{v}[\"']?(?=[\s>/])", html) is not None


def front_matter_categories(md_path):
    txt = read(md_path)
    m = re.search(r'categories:\s*\[([^\]]*)\]', txt)
    if not m:
        return []
    return [c.strip().strip('"').strip("'") for c in m.group(1).split(",") if c.strip()]


def wcag_ratio(hex1, hex2):
    def lum(h):
        h = h.lstrip("#")
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

        def f(c):
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

    l1, l2 = lum(hex1), lum(hex2)
    if l1 < l2:
        l1, l2 = l2, l1
    return (l1 + 0.05) / (l2 + 0.05)


def css_vars(css_text, block_re):
    m = block_re.search(css_text)
    if not m:
        return {}
    return dict(re.findall(r"(--[\w-]+):\s*([^;]+);", m.group(1)))


def section_html(html, part):
    """Return the element carrying data-part=<part> with its matching close.

    Depth-counts only the matched tag name, so nested elements of other
    names (or of the same name) are handled correctly.
    """
    m = re.search(rf'<(\w+)[^>]*\sdata-part\s*=\s*["\']?{re.escape(part)}[^>]*>', html)
    if not m:
        return ""
    tag = m.group(1)
    depth = 0
    token_re = re.compile(rf'<(/?){tag}(\s[^>]*)?(/?)>', re.I)
    for tm in token_re.finditer(html, m.start()):
        if tm.group(3) == "/":  # self-closing
            continue
        if tm.group(1) == "":
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                return html[m.start():tm.end()]
    return html[m.start():]


def main():
    if not os.path.isdir(SITE):
        print("FAIL  public/ does not exist — run hugo build first")
        sys.exit(1)

    # Post counts straight from content (future-proof: grows with the newsroom).
    def posts(lang):
        return sorted(p for p in glob.glob(os.path.join(ROOT, f"content/{lang}/posts/*.md"))
                      if not os.path.basename(p).startswith("_"))

    th_posts, en_posts = posts("th"), posts("en")
    n_th, n_en = len(th_posts), len(en_posts)

    # Category names extracted from front matter (never typed by hand),
    # read straight off the anchor posts so new posts cannot shadow them.
    site_v1 = os.path.join(ROOT, "content/th/posts/site-v1.md")
    sentry = os.path.join(ROOT, "content/th/posts/meerkat-sentry.md")
    tech_th = next(iter(front_matter_categories(site_v1)), None)
    game_th = next(iter(front_matter_categories(sentry)), None)

    # ---------- 1. Wrong-Thai scan over all built text files ----------
    bad_hits = []
    text_exts = (".html", ".xml", ".json", ".txt", ".css", ".js", ".svg")
    for path in glob.glob(os.path.join(SITE, "**/*"), recursive=True):
        if not os.path.isfile(path) or not path.endswith(text_exts):
            continue
        t = read(path)
        for bad, label in ((BAD_MEERKAT, "meerkat-name"), (BAD_MEERKAT_ORDER, "meerkat-order"),
                           (BAD_UPDATE_S, "update-s"), (BAD_UPD_PHO, "update-pho"),
                           (BAD_TECH, "tech-word")):
            if bad in t:
                bad_hits.append(f"{os.path.relpath(path, SITE)}:{label}x{t.count(bad)}")
    check("no wrong Thai brand/update/tech strings in public/", not bad_hits, "; ".join(bad_hits[:5]))

    home_th = read(os.path.join(SITE, "index.html"))
    check("correct brand strings present on th home",
          GOOD_MEERKAT in home_th and GOOD_UPDATE in home_th)
    check("correct tech category word on th home", GOOD_TECH in home_th)
    if tech_th:
        check("tech category front matter is the correct word", tech_th == GOOD_TECH, repr(tech_th))

    # ---------- 2. Required pages ----------
    required = ["index.html", "posts/index.html", "categories/index.html", "404.html",
                "robots.txt", "index.xml", "index.json",
                "th/sitemap.xml", "en/sitemap.xml", "sitemap.xml"]
    for slug in POLICY_SLUGS:
        required += [f"{slug}/index.html", f"en/{slug}/index.html"]
    missing = [r for r in required if not os.path.isfile(os.path.join(SITE, r))]
    check("required pages exist (policy pages, 404, sitemaps, robots, RSS, search index)",
          not missing, ", ".join(missing))

    en_home = read(os.path.join(SITE, "en/index.html"))
    check("en home exists and is English", has_attr(en_home, "lang", "en"))
    check("th home is Thai", has_attr(home_th, "lang", "th"))

    cat_dir = os.path.join(SITE, "categories")
    en_cat_dir = os.path.join(SITE, "en/categories")
    cat_dirs = [d for d in os.listdir(cat_dir) if os.path.isdir(os.path.join(cat_dir, d))] if os.path.isdir(cat_dir) else []
    en_cat_dirs = [d for d in os.listdir(en_cat_dir) if os.path.isdir(os.path.join(en_cat_dir, d))] if os.path.isdir(en_cat_dir) else []
    check("3 th category pages + 3 en category pages",
          len(cat_dirs) == 3 and len(en_cat_dirs) == 3,
          f"th={len(cat_dirs)} en={len(en_cat_dirs)}")

    # ---------- 3. Home structure (thehackernews.com layout) ----------
    check("home has an h1", "<h1" in home_th)
    check("header search box present", has_attr(home_th, "data-part", "search"))
    check("theme toggle present", has_attr(home_th, "data-part", "theme-toggle"))
    check("header RSS link present", 'href="/index.xml"' in home_th or "href=/index.xml" in home_th)
    check("footer present", has_attr(home_th, "data-part", "footer"))

    footer_m = re.search(r"<footer.*?</footer>", home_th, re.S)
    footer_html = footer_m.group(0) if footer_m else ""
    footer_kinds = set(re.findall(r'data-footer-link\s*=\s*["\']?([\w-]+)', footer_html))
    check("footer has about/contact/editorial/privacy/rss links",
          FOOTER_LINKS.issubset(footer_kinds), f"found={sorted(footer_kinds)}")

    # Main: bento grid of the latest min(5, posts) (one big tile + small
    # tiles), then a 3-column grid for the remainder. Tiles are thumbnail +
    # title ONLY (user decision). The old stacked feed and Top-stories
    # sidebar are retired: the bento supersedes the rail.
    def tiles_in(html):
        return re.findall(r'<article[^>]*\sdata-part\s*=\s*["\']?tile[^>]*>.*?</article>', html or "", re.S)

    def tile_url(t):
        m = re.search(r'data-post-url\s*=\s*["\']?([^"\'\s>]+)', t)
        return m.group(1) if m else ""

    # Expected split, straight from front-matter dates (never hand-typed).
    def post_date(p):
        with open(p, encoding="utf-8") as f:
            m = re.search(r'^date:\s*["\']?([0-9T:+\-Z ]+)', f.read(), re.M)
        return m.group(1).strip() if m else ""

    ordered = sorted(th_posts, key=post_date, reverse=True)
    all_urls = sorted(f"/posts/{os.path.basename(p)[:-3]}/" for p in th_posts)
    date_of = {f"/posts/{os.path.basename(p)[:-3]}/": post_date(p) for p in th_posts}

    bento = section_html(home_th, "bento")
    grid3 = section_html(home_th, "grid3")
    tiles_b, tiles_g = tiles_in(bento), tiles_in(grid3)

    check("bento section holds the latest min(5, posts)",
          len(tiles_b) == min(5, n_th), f"{len(tiles_b)} vs {min(5, n_th)}")
    check("bento has exactly one big tile, rendered first",
          bool(tiles_b) and has_attr(tiles_b[0], "data-tile", "big")
          and sum(1 for t in tiles_b if has_attr(t, "data-tile", "big")) == 1)
    check("3-col grid holds the remaining posts",
          len(tiles_g) == max(0, n_th - 5), f"{len(tiles_g)} vs {max(0, n_th - 5)}")
    # Timestamp ties (many posts share one timestamp) break differently in
    # Hugo and here, so validate order-independently: every bento post is at
    # least as new as every grid post, and together they cover all posts
    # exactly once.
    b_urls = [tile_url(t) for t in tiles_b]
    g_urls = [tile_url(t) for t in tiles_g]
    check("bento tiles are the newest posts, grid the older ones, each exactly once",
          sorted(b_urls + g_urls) == all_urls
          and len(b_urls + g_urls) == len(set(b_urls + g_urls))
          and all(date_of[u] >= date_of[v] for u in b_urls for v in g_urls),
          f"bento={b_urls}")

    def part_pos(name):
        m = re.search(rf'data-part\s*=\s*["\']?{name}', home_th)
        return m.start() if m else -1

    check("bento precedes the 3-col grid",
          part_pos("bento") >= 0 and (not tiles_g or part_pos("grid3") > part_pos("bento")))
    check("tiles carry thumbnail + title only (no date, badge or excerpt)",
          bool(tiles_b + tiles_g) and all(
              "<img" in t and "<h3" in t and "<time" not in t
              and has_attr(t, "data-part", "badge") is False
              and has_attr(t, "data-part", "excerpt") is False
              for t in tiles_b + tiles_g))
    check("home sections carry h2 headings",
          bool(bento) and "<h2" in bento and (not grid3 or "<h2" in grid3))
    check("old stacked feed and sidebar retired from home",
          has_attr(home_th, "data-part", "feed") is False
          and has_attr(home_th, "data-part", "sidebar") is False)
    check("CSS styles bento, grid3 and tiles",
          all(sel in read(CSS_SRC) for sel in (".bento-grid", ".grid3", ".tile")))
    check("en home uses the bento layout too", has_attr(en_home, "data-part", "bento"))

    # Nav order: AI, then tech, then game (by category term URL).
    nav_m = re.search(r'<nav[^>]*\sclass\s*=\s*["\']?[^"\'>]*site-nav[^>]*>(.*?)</nav>', home_th, re.S)
    nav_html = nav_m.group(1) if nav_m else ""
    nav_hrefs = [unquote(h) for h in re.findall(r'href\s*=\s*["\']?([^"\'\s>]*?/categories/[^"\'\s>]*)', nav_html)]
    if tech_th and game_th:
        ai_pos = next((i for i, h in enumerate(nav_hrefs) if h.rstrip("/").endswith("/ai")), -1)
        tech_pos = next((i for i, h in enumerate(nav_hrefs) if tech_th in h), -1)
        game_pos = next((i for i, h in enumerate(nav_hrefs) if game_th in h), -1)
        check("nav lists categories in order AI, tech, game",
              0 <= ai_pos < tech_pos < game_pos, f"hrefs={nav_hrefs}")
    check("nav includes home and contact links",
          re.search(r'href\s*=\s*["\']?/(?:index\.html)?["\']?(?=[\s>/])', nav_html) is not None
          and "/contact/" in nav_html,
          nav_html[:160])

    # ---------- 4. Search index ----------
    def load_index(lang_path):
        try:
            with open(os.path.join(SITE, lang_path), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            return f"ERR:{e}"

    idx_th = load_index("index.json")
    idx_en = load_index("en/index.json")
    check("th search index valid JSON", isinstance(idx_th, list), str(idx_th)[:80])
    check("en search index valid JSON", isinstance(idx_en, list), str(idx_en)[:80])
    if isinstance(idx_th, list) and isinstance(idx_en, list):
        check("th index has exactly the th posts", len(idx_th) == n_th, f"{len(idx_th)} vs {n_th}")
        check("en index has exactly the en posts", len(idx_en) == n_en, f"{len(idx_en)} vs {n_en}")
        policy_urls = {f"/{p}/" for p in POLICY_SLUGS} | {f"/en/{p}/" for p in POLICY_SLUGS}
        leaked = [it.get("url") for it in idx_th + idx_en if it.get("url") in policy_urls]
        check("no policy pages in search index", not leaked, str(leaked))
        cross = [it.get("url") for it in idx_th if str(it.get("url", "")).startswith("/en/")]
        cross += [it.get("url") for it in idx_en if not str(it.get("url", "")).startswith("/en/")]
        check("no cross-language leakage in indexes", not cross, str(cross))
        fields_ok = all({"title", "url", "summary", "date", "categories"} <= set(it) for it in idx_th + idx_en)
        check("index items have title/url/summary/date/categories", fields_ok)

    # ---------- 5. RSS ----------
    def item_count(xml_path):
        return read(xml_path).count("<item>")

    check("th home RSS items == th posts", item_count(os.path.join(SITE, "index.xml")) == n_th,
          f"{item_count(os.path.join(SITE, 'index.xml'))} vs {n_th}")
    check("en home RSS items == en posts", item_count(os.path.join(SITE, "en/index.xml")) == n_en,
          f"{item_count(os.path.join(SITE, 'en/index.xml'))} vs {n_en}")
    check("posts section RSS exists", os.path.isfile(os.path.join(SITE, "posts/index.xml")))
    cat_rss_ok = len(cat_dirs) == 3 and all(
        os.path.isfile(os.path.join(SITE, "categories", d, "index.xml")) for d in cat_dirs)
    check("per-category RSS exists (th)", cat_rss_ok)

    # ---------- 6. SEO preserved ----------
    sm_th = read(os.path.join(SITE, "th/sitemap.xml"))
    sm_en = read(os.path.join(SITE, "en/sitemap.xml"))
    check("sitemaps list th + en posts",
          "/posts/site-v1/" in sm_th and "/en/posts/site-v1/" in sm_en)
    check("hreflang th/en/x-default on th home",
          all(has_attr(home_th, "hreflang", x) for x in ("th", "en", "x-default")))
    check("hreflang on en home",
          all(has_attr(en_home, "hreflang", x) for x in ("th", "en", "x-default")))

    def jsonld_types(html):
        out = []
        for m in re.finditer(r'<script[^>]*\stype\s*=\s*["\']?application/ld\+json[^>]*>(.*?)</script>', html, re.S):
            try:
                d = json.loads(m.group(1))
                out.append(d.get("@type"))
            except json.JSONDecodeError:
                out.append("INVALID")
        return out

    check("home has WebSite JSON-LD", "WebSite" in jsonld_types(home_th), str(jsonld_types(home_th)))
    sentry_html = read(os.path.join(SITE, "posts/meerkat-sentry/index.html"))
    check("article has NewsArticle JSON-LD",
          "NewsArticle" in jsonld_types(sentry_html), str(jsonld_types(sentry_html)))

    # ---------- 6b. Image credit block (gunoob-style caption under the hero) ----------
    check("usage-terms pages exist (th + en)",
          os.path.isfile(os.path.join(SITE, "usage-terms/index.html"))
          and os.path.isfile(os.path.join(SITE, "en/usage-terms/index.html")))

    def credit_parts(html):
        out = {}
        for part in ("ic-desc", "ic-credit", "ic-terms", "ic-made"):
            m = re.search(rf'data-part\s*=\s*["\']?{part}[^>]*>(.*?)</span>', html, re.S)
            out[part] = (m.group(1).strip() if m else "")
        m = re.search(r'data-part\s*=\s*["\']?ic-terms-link[^>]*\shref\s*=\s*["\']?([^"\'\s>]+)', html)
        out["terms_href"] = m.group(1) if m else ""
        m = re.search(r'data-part\s*=\s*["\']?ic-source[^>]*\shref\s*=\s*["\']?([^"\'\s>]+)', html)
        out["source_href"] = m.group(1) if m else ""
        return out

    all_ok, detail = True, []
    for lang, prefix in (("th", ""), ("en", "en/")):
        for p in posts(lang):
            slug = os.path.basename(p)[:-3]
            page = read(os.path.join(SITE, f"{prefix}posts/{slug}/index.html"))
            cp = credit_parts(page)
            missing = [k for k in ("ic-desc", "ic-credit", "ic-terms", "ic-made") if not cp[k]]
            want_terms = f"/{prefix}usage-terms/"
            if missing or cp["terms_href"] != want_terms or not cp["source_href"]:
                all_ok = False
                detail.append(f"{prefix}{slug}: missing={missing} terms={cp['terms_href']!r}")
    check("every article has a complete image-credit block (desc/credit/terms/made + links)",
          all_ok, "; ".join(detail[:4]))

    check("th credit block uses Thai source/terms labels",
          TH_IC_SOURCE in sentry_html and TH_IC_TERMS_LINK in sentry_html)
    en_sentry = read(os.path.join(SITE, "en/posts/meerkat-sentry/index.html"))
    check("en credit block uses English source/terms labels",
          "Image source" in en_sentry and "Usage terms" in en_sentry)
    check("credit block on articles only, not on home",
          has_attr(home_th, "data-part", "image-credit") is False)
    check("CSS styles the credit caption", ".image-credit" in read(CSS_SRC))

    # ---------- 6c. No zero dates leak into machine-readable metadata ----------
    # Undated pages (policies, usage-terms) must not emit Hugo's 0001-01-01
    # zero date in og meta, JSON-LD or anywhere else in the built output.
    zero_hits = []
    for dirpath, _dirnames, filenames in os.walk(SITE):
        for fn in filenames:
            if fn.endswith((".html", ".xml", ".json")):
                p = os.path.join(dirpath, fn)
                if "0001-01-01" in read(p):
                    zero_hits.append(os.path.relpath(p, SITE))
    check("no page emits 0001-01-01 zero dates", not zero_hits, "; ".join(sorted(zero_hits)[:8]))

    # ---------- 6d. Contact email: the decided address, no placeholder ----------
    decided = "devilpooh@gmail.com"
    stale = [p for p in glob.glob(os.path.join(ROOT, "content/**/*.md"), recursive=True)
             if "hello@meerkatupdates.com" in read(p)]
    contact_ok = all(decided in read(os.path.join(SITE, f"{prefix}contact/index.html"))
                     for prefix in ("", "en/"))
    check("contact pages carry the decided email as a mailto link",
          not stale and contact_ok and decided in read(os.path.join(SITE, "contact/index.html")),
          f"stale={stale[:4]}")

    # ---------- 7. Images: big tile eager (LCP), other tiles lazy ----------
    home_main = (bento or "") + (grid3 or "")
    imgs = re.findall(r"<img[^>]*>", home_main)
    lazy = sum(1 for i in imgs if has_attr(i, "loading", "lazy"))
    check("tile images lazy-loaded except the big one",
          bool(imgs) and lazy >= max(0, len(imgs) - 1), f"lazy={lazy}/{len(imgs)}")
    big_imgs = re.findall(r"<img[^>]*>", tiles_b[0]) if tiles_b else []
    check("big tile image eager + fetchpriority high",
          any(has_attr(i, "fetchpriority", "high") and has_attr(i, "loading", "eager") for i in big_imgs),
          str(big_imgs)[:120])
    all_imgs = re.findall(r"<img[^>]*>", home_th + sentry_html)
    check("every img has alt", all(has_attr(i, "alt") for i in all_imgs))

    # ---------- 8. Font ----------
    font_files = glob.glob(os.path.join(SITE, "fonts/*.woff2"))
    check("subsetted woff2 fonts shipped", len(font_files) >= 2, str(font_files))
    css_files = glob.glob(os.path.join(SITE, "css/*.css"))
    css_built = read(css_files[0]) if css_files else ""
    check("CSS declares Noto Sans Thai with font-display swap",
          "noto" in css_built.lower() and "swap" in css_built
          and ("U+E01-E5B" in css_built or "U+0E01-0E5B" in css_built)
          and "??" not in css_built)  # minifier corruption sentinel (Hugo 0.172 bug)
    check("CSS references the font files",
          bool(font_files) and all(os.path.basename(f) in css_built for f in font_files))
    check("font preload in head", has_attr(home_th, "rel", "preload") and ".woff2" in home_th)

    # ---------- 9. JS ----------
    js_built = glob.glob(os.path.join(SITE, "js/*.js"))
    check("app.js shipped", bool(js_built))
    if js_built:
        size = os.path.getsize(js_built[0])
        check("app.js within 6KB budget", size <= 6144, f"{size} bytes")
    if os.path.isfile(JS_SRC):
        r = subprocess.run(["node", "--check", JS_SRC], capture_output=True, text=True)
        check("app.js passes node --check", r.returncode == 0, r.stderr[:200])
    else:
        check("app.js source exists", False, JS_SRC)

    ext = re.findall(r'<script[^>]+\bsrc\s*=\s*["\']?https?:', home_th + sentry_html)
    ext += re.findall(r'<link[^>]+\bhref\s*=\s*["\']?https?:[^"\'>]*["\']?[^>]*\brel\s*=\s*["\']?stylesheet', home_th)
    check("no external scripts/stylesheets", not ext, str(ext))

    # ---------- 10. Theme bootstrap: dark is the default ----------
    # Run the real inline <head> script from the built page under node with
    # stubbed browser globals; it must land on "dark" when no choice saved.
    boot = re.search(r"<script>(.*?)</script>", home_th, re.S)
    if not boot:
        check("theme bootstrap script present in head", False)
    else:
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(boot.group(1))
            boot_path = f.name
        node_src = r"""
const fs = require("fs");
const [,, file, stored, osDark] = process.argv;
const script = fs.readFileSync(file, "utf8");
const attrs = {};
global.window = { matchMedia: () => ({ matches: osDark === "1" }) };
global.matchMedia = global.window.matchMedia;
global.localStorage = { getItem: (k) => (stored === "__none__" ? null : stored) };
global.document = { documentElement: {
  setAttribute: (k, v) => { attrs[k] = v; },
  getAttribute: (k) => attrs[k],
} };
eval(script);
console.log(attrs["data-theme"] || "NONE");
"""
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(node_src)
            runner_path = f.name
        cases = [
            ("default is dark with no saved choice (OS light)", "__none__", "0", "dark"),
            ("default is dark with no saved choice (OS dark)", "__none__", "1", "dark"),
            ("saved light wins over default", "light", "0", "light"),
            ("saved dark wins over default", "dark", "1", "dark"),
        ]
        for name, stored, osdark, want in cases:
            r = subprocess.run(["node", runner_path, boot_path, stored, osdark],
                               capture_output=True, text=True)
            got = r.stdout.strip()
            check(f"theme bootstrap: {name}", got == want, f"got={got or r.stderr[:120]!r} want={want}")
        os.unlink(boot_path)
        os.unlink(runner_path)

    # ---------- 11. Contrast (parsed from CSS source, single source of truth) ----------
    css_src = read(CSS_SRC)
    root_vars = css_vars(css_src, re.compile(r":root\s*\{(.*?)\}", re.S))
    dark_vars = css_vars(css_src, re.compile(r'\[data-theme=["\']?dark["\']?\]\s*\{(.*?)\}', re.S))
    check("CSS has :root and [data-theme=dark] token blocks",
          bool(root_vars) and bool(dark_vars),
          f"root={bool(root_vars)} dark={bool(dark_vars)}")
    if root_vars and dark_vars:
        pairs = []
        for theme, v in (("light", root_vars), ("dark", dark_vars)):
            for a, b in (("text", "bg"), ("text", "surface"), ("muted", "bg"),
                         ("muted", "surface"), ("accent", "bg"), ("accent", "surface")):
                pairs.append((f"{theme}:{a}/on/{b}", v.get("--" + a), v.get("--" + b)))
            for n in (1, 2, 3):
                pairs.append((f"{theme}:badge{n}", v.get(f"--badge{n}-fg"), v.get(f"--badge{n}-bg")))
        missing_vars = sorted({n for n, a, b in pairs if not a or not b})
        bad_pairs = [(n, round(wcag_ratio(a, b), 2)) for n, a, b in pairs
                     if a and b and wcag_ratio(a, b) < 4.5]
        check("all contrast pairs resolve to colors", not missing_vars, str(missing_vars))
        check("all contrast pairs >= 4.5:1 (WCAG AA)", not bad_pairs, str(bad_pairs))

    # ---------- 12. A11y basics ----------
    check("skip link + main landmark",
          has_attr(home_th, "href", "#main") and has_attr(home_th, "id", "main"))
    check("search input has combobox semantics",
          has_attr(home_th, "role", "combobox")
          and has_attr(home_th, "aria-controls", "search-results")
          and has_attr(home_th, "id", "search-results"))
    check("nav has aria-label", nav_m is not None and has_attr(nav_m.group(0), "aria-label"))

    # ---------- summary ----------
    passed = sum(1 for _, ok in RESULTS if ok)
    failed = len(RESULTS) - passed
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()