# Meerkat Updates

Static news site built with [Hugo](https://gohugo.io/): **Thai is the primary language** (served from `/`), with **English under `/en/`**. No database, no runtime to maintain — just files that nginx (or Caddy) serves, plus one ~3 KB deferred JS bundle for search and the light/dark toggle.

Status: scaffolded, built and previewed locally. The deploy script has **not** been run on any server yet (no VM access yet).

## Features

- **Multilingual**: ไทย at `/`, English at `/en/`, with `hreflang` + `x-default`, a language switcher, and translated-article links at the bottom of each post.
- **RSS everywhere it matters**: per language (`/index.xml`, `/en/index.xml`), per section (`/posts/index.xml`), per category (`/categories/<name>/index.xml`, `/en/categories/<name>/index.xml`), and per tag.
- **Sitemap + robots**: `sitemap.xml` is a sitemap index pointing at per-language sitemaps that include hreflang alternates; `static/robots.txt` points at it.
- **Structured data**: `NewsArticle` schema.org JSON-LD on every article, `WebSite` JSON-LD on the home page, plus OpenGraph and Twitter cards (with `og:image` from the article image).
- **Clean URLs**: no `.html` extensions, canonical links on every page.
- **thehackernews.com-style layout**: header (logo, horizontal nav: home + 3 categories + contact, search, RSS, theme toggle, language switch), a main column of vertically stacked article entries (thumbnail, headline, date + category badge + read-time, short excerpt) instead of card grids, a numbered "Top stories" sidebar ( newest 5), and a footer with about / contact / editorial policy / privacy / RSS + copyright.
- **Working site search**: a per-language JSON index (`/index.json`, `/en/index.json`) plus ~3 KB of vanilla JS — instant results, keyboard accessible (combobox + listbox), no third-party service.
- **Light/dark toggle**: dark is the default (saved choice wins via `localStorage`, no flash of wrong theme thanks to the inline head script); the toggle switches to the light theme.
- **Image pipeline**: put a PNG/JPG in `assets/images/`, reference it in front matter (`images: ["images/name.png"]`); Hugo converts it to **WebP** and emits a responsive **`srcset`** (480/800/1200w, q80) with `width`/`height` attributes, so there is no layout shift. Entry thumbnails lazy-load; the first entry's image stays eager with `fetchpriority=high`.
- **Fast by construction**: one small stylesheet, subsetted **Noto Sans Thai** webfont (variable weight, Thai + Latin chunks, ~57 KB total, `font-display: swap`, preloaded), one small deferred JS bundle, minified and fingerprinted assets for immutable caching. Good Core Web Vitals out of the box.
- **Accessibility**: skip link, landmarks, labelled navs, visible focus outlines, WCAG AA contrast in both themes, `prefers-reduced-motion` support.

## Requirements

- **Hugo extended** (developed on v0.172.3). The *extended* build is required for the WebP/srcset image pipeline.
- For deployment: an Ubuntu 22.04/24.04 VM; the script installs nginx itself.

## Local development

```sh
hugo server            # preview at http://localhost:1313 with live reload
hugo --gc --minify     # production build into public/
```

## File layout

```
meerkatupdates/
├── hugo.toml              # config: languages, taxonomies, outputs (RSS), sitemap
├── archetypes/default.md  # front matter template for `hugo new`
├── i18n/                  # UI strings: th.toml (primary), en.toml
├── content/
│   ├── th/                # Thai content (contentDir of "th")
│   │   ├── _index.md      # home page intro
│   │   └── posts/         # articles; same filename in content/en/ = translation pair
│   └── en/                # English content (served under /en/)
├── assets/
│   ├── css/style.css      # the whole theme's styling (minified + fingerprinted at build)
│   └── images/            # source images; Hugo turns them into WebP srcsets
├── static/                # copied as-is: robots.txt, favicon.svg
├── themes/meerkat/        # custom lightweight theme
│   ├── layouts/           # baseof, home (feed + sidebar), single, list, 404 + partials (head, JSON-LD, entries, images)
│   └── assets/css/
├── scripts/make-placeholder-images.py  # dev-only: regenerates the placeholder art
├── deploy/
│   ├── deploy.sh          # Ubuntu + nginx deploy script (see below)
│   └── Caddyfile          # optional Caddy alternative with automatic TLS
└── public/                # build output (generated, git-ignored)
```

## URL map

| What          | Thai             | English                    |
|---------------|------------------|----------------------------|
| Home          | `/`              | `/en/`                      |
| All articles  | `/posts/`        | `/en/posts/`                |
| Article       | `/posts/<slug>/` | `/en/posts/<slug>/`         |
| Categories    | `/categories/<name>/` | `/en/categories/<name>/` |
| About / contact / editorial policy / privacy | `/about/`, `/contact/`, `/editorial-policy/`, `/privacy/` | same under `/en/` |
| Search index  | `/index.json`    | `/en/index.json`            |
| Home RSS      | `/index.xml`     | `/en/index.xml`             |
| Category RSS  | `/categories/<name>/index.xml` | `/en/categories/<name>/index.xml` |

Note: Thai category slugs are URL-encoded (e.g. `/categories/%E0%B8%AA%E0%B8%B1%E0%B8%95%E0%B8%A7%E0%B9%8C/`); they work, but ASCII slugs can be added later if preferred.

## Adding content

1. Thai post: create `content/th/posts/my-post.md`. English post: create `content/en/posts/my-post.md` **with the same filename** Hugo pairs them automatically (translation links appear in the header and at the bottom of the article).
2. Front matter: `title`, `date`, `categories`, `tags`, `description` (shown as the entry excerpt and used in feeds), `summary` (used in feeds and the search index), and optionally `images: ["images/name.png"]` (the file lives in `assets/images/`).
3. Preview with `hugo server -D`, then build with `hugo --gc --minify`.

`hugo new` targets the default (Thai) content directory; for English posts create the file manually or copy the Thai one and translate.

## Deploy to the Ubuntu VM

Prerequisites:

- DNS `A`/`AAAA` records for `meerkatupdates.com` and `www.meerkatupdates.com` pointing at the VM (required for Let's Encrypt).
- The site directory on the VM (git clone or copy), and sudo access.

Deploy with nginx + TLS:

```sh
sudo DOMAIN=meerkatupdates.com EMAIL=you@example.com ./deploy/deploy.sh
```

Or HTTP only (no certificate):

```sh
sudo ./deploy/deploy.sh --no-tls
```

What the script does (idempotent, safe to re-run):

1. `apt` installs nginx + rsync (+ certbot when TLS is on).
2. Installs Hugo extended (pinned version, default 0.172.3) to `/usr/local/bin` if missing.
3. Builds the site: `hugo --gc --minify`.
4. `rsync --delete` of `public/` into `/var/www/meerkatupdates`.
5. Writes `/etc/nginx/sites-available/meerkatupdates` (enables it, removes the default site):
   - **HTTP/2** via the `listen` flag (compatible with the nginx on Ubuntu 22.04/24.04),
   - **gzip** for html/css/js/xml/rss/json/svg,
   - **caching**: fingerprinted CSS/images `1y, immutable`; feeds/sitemap `1h`; clean-URL serving via `try_files $uri $uri/ =404`.
6. With TLS: obtains a Let's Encrypt certificate over webroot, rewrites the config with HTTPS + HTTP→HTTPS redirect, and installs a renewal hook that reloads nginx. Certbot's timer renews automatically.
7. If `ufw` is active, allows `Nginx Full`.

Verify after deploying:

```sh
curl -I http://localhost/               # 200, or 301 to https with TLS
curl -I https://meerkatupdates.com/     # 200 + HTTP/2
```

Notes:

- **Brotli**: Ubuntu's nginx package ships without the brotli module, so the site uses gzip (universally supported, close enough for text assets). Options for brotli: build nginx with `ngx_brotli`, or use Caddy below with the `caddy-brotli` plugin.
- **HSTS** is included but commented out; enable it once HTTPS is confirmed working for every URL.
- **Firewall**: if ufw is active the script opens `Nginx Full`; otherwise open ports 80/443 yourself.

### Caddy alternative

Caddy gives you automatic TLS, HTTP/2 + HTTP/3, and zstd/gzip compression with almost no configuration. Install steps and the ready-to-use config are in [`deploy/Caddyfile`](deploy/Caddyfile). Short version:

```sh
sudo ./deploy/deploy.sh --no-tls                  # build + sync files only
sudo cp deploy/Caddyfile /etc/caddy/Caddyfile     # adjust domains if needed
sudo systemctl reload caddy
```

## Coexisting with OpenBot on the same VM

- The site is pure static files. nginx idles at roughly 10 MB RAM and near-zero CPU.
- Hugo builds take well under a second and peak around 100–200 MB RAM; nothing Hugo-related runs at request time.
- No database and no background processes beyond nginx (plus certbot's renewal timer when TLS is on).
- On a 4 vCPU / 8 GB / 500 GB VM this leaves ample room for OpenBot.

## Follow-ups (not done yet)

- ASCII slugs or i18n labels for Thai category/tag terms
- Real photos to replace the generated placeholder art
- A real mailbox behind `hello@meerkatupdates.com` (the contact page currently lists it as a placeholder)
- Automatic `og:image` for articles without an image