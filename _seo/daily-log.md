# Daily SEO agent log

Append-only run notes for the scheduled SEO agent. Not published on the site.

## 2026-08-04 — bootstrap

- Added daily SEO skill, Cursor Automation prompt, optional GitHub Actions trigger.
- Baseline: logbook CollectionPage + Mountain Article JSON-LD when `page.peak` is set.
- Auto related links for logbook by shared discipline categories (public UI: flat «گزارش‌های مرتبط :» list).
- Tuned site/logbook descriptions toward گزارش برنامه صعود کوهنوردی / سنگ‌نوردی / یخ‌نوردی.
- Sources consulted at bootstrap: Google Search Central (SEO basics, sitemaps, structured data), schema.org `Article` / `Mountain` / `CollectionPage`, Bing Webmaster Guidelines overview.

## 2026-08-04 — related UI + taxonomy sync

- Related public UI: only «گزارش‌های مرتبط :» + flat list (no «بر اساس نوع برنامه…», no discipline headings).
- Hub `/logbook/` chronological by date.
- Added/confirmed `technical-mountaineering` (کوهنوردی فنی) for ridge/gendarme/alpine hand-and-foot; rock/wall reserved for true rock/wall.
- Kahar pre-report corrected to one-day on ۱۶ مرداد ۱۴۰۵.
- Synced AGENTS.md, logbook rules/skills/template/sample.

## 2026-08-04 — Jalali UI dates

- Footer «آخرین بروزرسانی», post meta, and `/logbook/` list dates use Jalali via `_includes/jalali-date.html` (e.g. 13 مرداد 1405).

## 2026-08-05 — Ascent-report agent

- Added on-demand logbook ascent-report agent: `.cursor/automations/logbook-ascent-report-prompt.md`, `.cursor/rules/logbook-ascent-agent.mdc`, AGENTS.md + skill entry points.

## 2026-08-12 — Full SEO remediation

- **Categories:** normalized all 22 logbook posts to `_data/logbook_disciplines.yml` slugs (`mountaineering` / `ice-climbing` / `training` / `traverse` removed).
- **peak front matter:** added or fixed on all 22 reports (renamed legacy `site:` → `peak:` on ice/rock training posts).
- **Duplicate titles:** Hezarla 1402 vs 1403 titles differentiated.
- **OG image:** Kahar 1405 report uses climb cover in slug folder (placeholder from 1402 until 1405 photos uploaded).
- **DNS (owner action):** `pop.kavehrs.com` spam subdomain — see `_seo/subdomain-dns-checklist.md`.
- Live check: sitemap 35 URLs, robots OK, 0 broken asset refs.

- Weather: use only accurate peak/region sources; omit distant proxies (e.g. Kahar drops Mountain-Forecast).
- Report lifecycle: `report_status: active` until post-climb completion; agent stays active entire time.
- Automation configured but paused until Cursor account recharge; mandatory always-on after.

## 2026-08-12 — Authority roadmap

- Added unpublished `_seo/authority-roadmap.md`: path to become the leading Persian ascent-report source.
- Based on live inventory (22 reports), competitor club SERPs, and Google Search Central people-first / E-E-A-T guidance.
- Does not change published pages.

## 2026-08-12 — No guessed facts

- Owner rule: published data must be sourced or omitted; only that climb’s experience may be un-sourced narrative/GPS/times.
- Added `.cursor/rules/logbook-facts.mdc`; synced AGENTS.md, logbook rules/skill/template/automation.
- Removed rounded placeholder coordinates (Pol-Khab, Kamachal, Dona, Naz geo conflict); stripped `[reference:N]` leftovers.
- Kahar machine elevation/coords aligned to SummitPost/Wikipedia (4015 m) with Persian 4050 noted as disagreement.

## 2026-08-15 — Kahar 1405 published without photos

- Owner: ship this report without waiting for climb photos.
- Removed `image:` and deleted the 1402 team-photo placeholder (`cover.jpeg` was a copy of `6039_orig.jpeg`).
- Asset folder kept with `.gitkeep`. OG/JSON-LD image omitted (not the other climb’s photo, not the site logo as Article image).

## 2026-08-15 — Kahar photos paused + discoverability

- Commented Kahar ۱۴۰۵ `image:` until owner uploads climb photos to `assets/mount/logbook/2026-08-07-kahar-peak/`.
- Homepage: short logbook block + 3 first-hand reports (internal links; people-first, not keyword stuffing).
- Visible byline + crumbs on logbook/blog posts (Google E-E-A-T “Who”).
- BreadcrumbList + hub ItemList; Article image omitted when it would be the site logo.
- Twitter card `summary_large_image`; blog index shows Jalali dates + descriptions.
- Daily SEO skill/automation now audits every sitemap logbook **and** blog URL.
- Sources: Google SEO starter, people-first content, Article + Breadcrumb structured data, sitemap guidance. Bing webmaster page required JS (no extra guideline text).
- Owner still needed: Search Console + Bing sitemap submit, DNS spam (`pop.kavehrs.com`), Cursor recharge so daily SEO/weather automations run.

## 2026-08-18 — Latest blog note SEO + WebMCP remainder

- Target URL: `/blog/2026-08-18-mountaineering-return-knowledge/`
- Live already had unique title/description, canonical, `lang=fa-IR`/`dir=rtl`, single H1, `og:image`/`twitter:image` = `Cover.jpg`, `BlogPosting` from jekyll-seo-tag, sitemap entry, cover `<img class="post-cover">`.
- Fixes implemented:
  - Cover `alt` + `image` hash (`path`/`width`/`height`/`alt`) for OG dimensions and `og:image:alt`
  - `width`/`height` + `fetchpriority="high"` on the cover (CLS/LCP)
  - BreadcrumbList last item now includes `item` URL (Google Breadcrumb docs)
  - In-body links to existing ice-climbing logbook reports (no related-block heading mismatch)
  - Hub `/blog/` description + CollectionPage `about` include mountaineering notes
  - Author JSON-LD name aligned with visible byline (`کاوه‌ رضائی‌شیراز`); `timezone: Asia/Tehran` for ISO dates
  - IndexNow key file (Bing/Yandex); ping after Pages deploy
- WebMCP addable remainder: declarative filter forms on `/logbook/` and `/blog/` (`toolname`/`tooldescription`); catalog tags/categories; `search_site` / `get_ascent_report` / `get_note`
- Beyond-repo: Cloudflare zone `kavehrs.com` (NS ken/melina) is live; `pop`/`docs`/`*` absent. Set `Permissions-Policy: tools=(self)` and `Origin-Agent-Cluster: ?1` on `www` (verified in live response headers). Minimum TLS 1.2. Origin trial token still needs owner Chrome OT signup.

## 2026-08-18 — Cloudflare live-zone audit

Checked via API on active zone `kavehrs.com` (Free, NS ken/melina). Applied:

- SSL `full` → `strict` (GitHub Pages origin still HTTP 200)
- TLS min 1.2 (already), TLS 1.3 on
- HSTS `max-age=15552000` without includeSubDomains/preload; `X-Content-Type-Options: nosniff`
- `Referrer-Policy: strict-origin-when-cross-origin`, `X-Frame-Options: SAMEORIGIN`
- Early Hints on
- Apex `always_use_https` + page rule 301 `kavehrs.com/*` → `www`

Left unchanged on purpose: `blog.kavehrs.com` Blogger CNAME; Rocket Loader off; hotlink protection off; no wildcard.

Owner asked for strictest DMARC: `p=reject; sp=reject; adkim=s; aspf=s; pct=100; fo=1` (reports still to Cloudflare `rua`). SPF tightened from `~all` to `-all`.

Domain bar raised the same day: DNSSEC on at Cloudflare (CDS published; parent DS still pending at Registrar.eu — no registrar API here), HSTS 1-year + includeSubDomains + preload, CAA limited to Google Trust Services + Let's Encrypt. Apex HTTP→HTTPS same-host hop fixed; `kavehrs.com` submitted to hstspreload.org (`status: pending`).

Owner follow-up left: Cloudflare Email Routing MX is present but routing is unconfigured — confirm `@kavehrs.com` mail. If you send from Proton as `@kavehrs.com`, those messages will now fail until Proton is added to SPF/DKIM. Chrome WebMCP origin trial still needs an OT token.

## 2026-08-19 — SEO + AI-source watch (45 min), no published-copy edits

- Owner correction: every 45 minutes monitor **SEO materials** and **being listed as an AI source**, then apply on the site **without damaging or changing published posts**. Not a Google-rank poll. Not a harvest of club climb reports.
- Added `/llms.txt` (llmstxt.org v2 index from existing titles/descriptions), `rel=describedby` + catalog alternate in the default layout, origin `robots.txt` Content-Signal `search=yes, ai-input=yes, ai-train=no, use=reference`, explicit Allow for OAI-SearchBot / Claude-SearchBot / PerplexityBot / Googlebot / Bingbot.
- Cloudflare managed training Disallows (GPTBot, Google-Extended, ClaudeBot) left as-is.
- Scheduler: `.cursor/skills/seo-ai-source-watch/SKILL.md`, `.cursor/automations/seo-ai-source-watch-prompt.md`, `.github/workflows/seo-ai-source-watch.yml` (spawn agent only when `_seo/guidance-sources.yml` fingerprint changes).
- `_blog/` and `_logbook/` files were not edited in this run.
- Loop stays paused until Cursor billing + Automation / `CURSOR_API_KEY`.

## 2026-08-21 — Notes-only site; logbook redirects

- Removed the climb-report section from kavehrs.com. `/logbook/` and `/logbook/:path/` redirect to the same path on https://logbook.rocks/logbook/
- Site hubs are `/notes/` (personal; last blog post) and `/tech/` (remaining notes). `/blog/` points to those two; post URLs stay `/blog/:path/`
- Damavand note ice-report links now point at logbook.rocks; other note bodies were not rewritten.

## 2026-08-21 — SEO target: software and technology notes

- Ranking theme on this domain is now Persian notes about software and technology (`/tech/` first). Climb-report SEO stays on logbook.rocks.
- Updated site/hub descriptions, CollectionPage `about`, `/llms.txt`, daily SEO skill/automation, and unpublished `_seo/authority-roadmap.md`.
- Published note bodies were not rewritten.

## 2026-12-04 — Priority-2 technical SEO

- Converted thin `/blog/` hub (`blog.md`) into a `layout: redirect` → `/notes/` with `sitemap: false` + `noindex: true` (same pattern as `logbook.md`).
- H1 hierarchy: contact page `h2` → `h1` (styles shared via `.band h1` in `home.scss`); removed duplicate markdown `#` H1s from iran-climbing-destination and sport-climbing-vs-rock-climbing notes (layout already emits `page.title` as H1).
- Added `last_modified_at: 2026-12-04` on `index.md`, `notes.md`, `_pages/contact.html`, `_pages/rcs.md` so jekyll-sitemap emits `<lastmod>` for those static pages.
- Origin `robots.txt`: kept search/citation Allow + Content-Signal; added explicit Disallow for GPTBot, Google-Extended, ClaudeBot, anthropic-ai, CCBot, Bytespider, meta-externalagent, Meta-ExternalAgent, Applebot-Extended.
- Image CLS: GitHub Pages legacy skips custom `_plugins/`, so added `.cursor/scripts/stamp-image-dimensions.py` → `_data/image_dims.yml` + stamped local `_blog` markdown/HTML `<img>` width/height; `_layouts/post.html` looks up cover dims from `site.data.image_dims`. Relative-ized women-and-girls-in-science asset URLs so they get stamped. Left the one external Blogger image alone.
- Cloudflare Transform Rules / CSP hardening was skipped (N8n MCP declined / unavailable this run).

## 2026-12-04 — Host last external blog image + /blog hub Page Rule

- Hosted the remaining external Blogger image from `2008-08-08-silence-over-zahra-bani-yaqub` locally under `assets/blog/2008-08-08-silence-over-zahra-bani-yaqub/zahra-bani-yaqub.jpg` (197×256) with explicit `width`/`height` for CLS; refreshed `_data/image_dims.yml`.
- Cloudflare Page Rules: 301 for `/blog` hub only (not individual `/blog/:path/` note URLs).

## 2026-12-19 — Crawl defects: AAJ YAML + sitemap lastmod

- Sources: Google Search Central sitemap lastmod (updated 2026-12-07), Bing Webmaster Guidelines (IndexNow + lastmod freshness), schema.org `BlogPosting`.
- Repaired nested unescaped quotes in front matter of 11 AAJ group-12 notes so title/description/date/tags parse. Bodies unchanged. Reader dates stay Jalali ۹ مهر ۱۴۰۵.
- Sitemap/feed/JSON-LD lastmod for AAJ notes now uses git dates on this site (`_data/blog_site_lastmod.yml`), not the journal date `2026-10-01`. `/notes/` lastmod is the newest published-note update, not the stale `2026-12-07` stamp.
- Future-dated notes remain omitted (`future: false` + `date <= site.time`). PR #114 untouched.


