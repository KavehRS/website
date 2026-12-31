# Agent instructions — kavehrs.com

Jekyll personal site (GitHub Pages): https://www.kavehrs.com  
Repo: `KavehRS/website` · default branch: `master`

## Install / verify

```bash
bundle install
bundle exec jekyll build
```

Build must succeed before opening or merging a PR. Drafts under `_drafts/`, `.cursor/`, and internal `docs/` must never appear in `_site/`.

## Collections

| Path | Purpose |
|------|---------|
| `_blog/` | Published personal notes **and** climb reports, listed together on `/notes/`. URLs stay `/blog/:path/` |
| `_logbook/` | Legacy redirects only (`layout: redirect` → `/blog/<same-slug>/`). Do not put report bodies here |
| `_drafts/` | Unpublished templates/samples only |
| `_projects/` | Not published (`output: false`, `noindex`) |

Climb / ascent reports live in **`_blog/`** and appear on **`/notes/`** alongside other notes. `/logbook/:path/` redirects to `/blog/:path/`. The hub `/logbook/` redirects to `/notes/`. Do **not** recreate a separate گزارش صعود archive page or nav item. News and journal articles stay on **https://logbook.rocks**. Do not recreate `/tech/` and do not republish `_drafts/`.

## Site areas

| Area | Page | Source |
|------|------|--------|
| Personal identity | `/` (`/#about`) | `_includes/home-page.html` |
| Knowledge and reference | `/knowledge/` | `knowledge.md` |
| Personal perspectives | `/perspectives/` | `perspectives.md` |
| Projects | `/projects/` | `_data/projects.yml` |

- `/knowledge/` and `/perspectives/` are guides to notes that stay in `_blog/`. `/notes/` remains the complete, independent list; do not merge, rename, or replace it.
- `_includes/note-topic.html` picks the topic of a note from its tags and `translation_of`; topic names live in `_data/topics.yml`. Notes need no extra front matter.
- Navigation, footer page links, and the 404 page read `_data/navigation.yml`.
- Independent sites (SKIMO, ClimbingSchool.ir, Logbook.rocks, Sport-Climbing.ir) appear only as external links from `_data/projects.yml`. Never present them as sections of this site.

## Factual accuracy (required)

Published pages must not contain **guessed or unsourced** numbers or species lists. Omit the field if there is no named source.

The **only** exception is the experience of **that** climb (clock times, rests, GPS of that day, weather as felt, who was on the team). Do not copy “typical” hours, rounded lat/lon, or tourism-blog flora into a report.

If elevations/coordinates disagree across named sources, publish the disagreement — do not hide it behind «حدود». Details: `.cursor/rules/logbook-facts.mdc`.

## Climb-report weather (required)

Every ascent report weather section (in `_blog/`) uses **only accurate sources** for that peak and region:

1. **Open-Meteo** — peak coordinates + elevation (+ trailhead when useful); usually always
2. **[Mountain-Forecast](https://www.mountain-forecast.com/)** — **only** when the peak has its own forecast page (no distant proxy)
3. **[Meteoblue](https://www.meteoblue.com/)** — peak coordinates + summit elevation when reliable

**Omit** any source without accurate peak/region data. Number only sources actually used. Gear and challenges derive from those sources only.

Refresh schedule (Asia/Tehran): **04:00, 10:00, 16:00, 22:00** for `report_status: active` reports from creation until **22:00 the night before** program start. See `.cursor/rules/logbook-weather-schedule.mdc`.

If a forecast change is **noticeable**, add/update `## چالش‌های برنامه` with before→after details (sources, time, impact) — see thresholds in `.cursor/rules/logbook-reports.mdc`.

## Report lifecycle

- Agent stays **active** from report creation until `report_status: completed` or user confirms the post-climb report is finished.
- New reports: `report_status: active`. When done: `report_status: completed`.

## Automation billing (owner)

**GitHub Actions account billing lock (2026-12-06):** scheduled triggers were **commented out** in `.github/workflows/search-pings.yml`, `daily-seo-agent.yml`, `logbook-weather-agent.yml`, and `seo-ai-source-watch.yml` so locked runners stop spawning red scheduled failures. Owner does not want paid Actions setup. `workflow_dispatch` remains. Live search pings temporarily come from `Alpinschool/skimo.info` Actions; daily publishing comes from the coordinator timer. See `docs/search-pings.md` for re-enable steps.

Separately, Cursor-side agents (weather / SEO / AI-source) stay **configured but paused** until the site owner recharges their Cursor account and enables:

- Cursor Automation(s) from `.cursor/automations/`, **and/or**
- GitHub secret `CURSOR_API_KEY` for `.github/workflows/logbook-weather-agent.yml` and `.github/workflows/seo-ai-source-watch.yml` (after GitHub billing unlock + uncommenting `schedule:`)

Until then: all rules still apply when the user or a manual agent run triggers work.

**After GitHub billing unlock + Cursor recharge: restore cron blocks and enable schedulers — mandatory always-on; do not wait for user prompts for weather refresh.**

## Climb reports (this site)

Ascent reports are ordinary blog posts in `_blog/YYYY-MM-DD-<slug>.md` (same shape as other notes), listed on `/notes/`. Keep a matching redirect stub in `_logbook/YYYY-MM-DD-<slug>.md` → `/blog/<slug>/`. Climb images stay under `assets/mount/logbook/<exact-url-slug>/`.

When asked for a `گزارش صعود` / climb report: write the full report in `_blog/` and keep/update the `_logbook/` redirect stub. News/articles remain on logbook.rocks. Do not recreate a separate `/logbook/` hub page.

## Blog post agent

When asked for a `پست جدید وبلاگ` / یادداشت شخصی / update to `_blog/`:

1. Follow `.cursor/skills/blog-post/SKILL.md`.
2. Obey `.cursor/rules/blog-posts.mdc`.
3. Use `_drafts/blog-post-template.md` (structure only — never publish placeholders).
4. File: `_blog/YYYY-MM-DD-<slug>.md` with zero-padded date, `lang: fa-IR`, YAML `tags` array, and a unique description. Do not require `note_kind`; `_config.yml` defaults blog posts to `personal`.
5. Images for new notes: `assets/blog/<exact-url-slug>/`; comment `image:` out until files exist.
6. Related UI stays `یادداشت‌های مرتبط :` + flat list, matched by shared tags or categories. The only notes hub is `/notes/`. `/blog/` points there. Do not recreate `/tech/` or a separate climb-report hub.
7. Homepage `/` lists the newest non-redirect `site.blog` notes (including climb reports); do not hardcode teasers in `index.md`.
8. For a Cursor Automation, paste `.cursor/automations/blog-post-prompt.md` at https://cursor.com/automations/new
9. Open a PR on `cursor/<descriptive-name>-33ce`, verify `bundle exec jekyll build`.

## `skimo.info` Persian notes

Standing publishing rules (owner decision, 2026-12-04):

1. Every article, guide, and glossary entry published on `https://skimo.info` gets a Persian translation in the Persian journal of SKIMO: `_posts/fa/` in `Alpinschool/skimo.info`, URL `https://skimo.info/fa/blog/<slug>/`. **Do not add new translations to `_blog/` here** (owner decision, 2026-12-27; record in `docs/migrations/2026-12-skimo-fa/`). Translations already published here stay at their URLs.
2. Obey `.cursor/rules/skimo-persian-notes.mdc` and follow `docs/skimo-persian-notes-workflow.md` end-to-end.
3. Before publishing any Persian translation, run **six review passes by six different agents** (fluency, terminology, source accuracy, reader comprehension, orthography/RTL/BiDi, tone/final proofread) and apply all verified findings.
4. On the translations already published here, preserve self-referencing canonical, reciprocal `hreflang` (`fa` ↔ `en`/`de`/`fr` + `x-default` via `alternates:`), visible `skimo.info` attribution (`translation_of:`), and `pending external expert review` / Mountain Safety Notices on safety content.
5. Follow the terminology and RTL/BiDi standards (e.g., `ترنسیور بهمن`, `بادپناه` for leeward wind-loaded slopes — never invert safety directions — ZWNJ, `<span dir="ltr" lang="...">` / `<bdi dir="ltr">`, `Vazir` headings, zero mobile overflow).
6. Images must be the owner's own photos (copyright documented) or openly licensed (`CC0`, Public Domain, `CC BY`, `CC BY-SA`) with verified license/credit and high quality; keep `# image:` commented out until verified assets exist.

## Instagram agent

When asked to convert Instagram posts into blog notes (`پست‌های اینستاگرام را به بلاگ تبدیل کن` / import `imkavehrs` / `/instagram`):

1. Act as the Instagram agent: `.cursor/agents/instagram.md` and `.cursor/rules/instagram-agent.mdc`.
2. Follow **all** related skills, in order:
   - `.cursor/skills/instagram-to-blog/SKILL.md` (conversion, sources, parser, ledger)
   - `.cursor/skills/blog-post/SKILL.md` (`_blog/` file shape, assets, related UI)
3. Obey `.cursor/rules/instagram-to-blog.mdc` and `.cursor/rules/blog-posts.mdc`.
4. Use `_drafts/instagram-blog-post-template.md` (structure only).
5. Source **only** an official Instagram export in `_drafts/instagram-export/` (2026 path: Meta Account or Accounts Center → Export your information → JSON) or captions/photos/URLs the owner attached. Instagram’s public site is login-walled — do not invent posts. See `_drafts/instagram-export/README.md`.
6. Parse with `.cursor/scripts/parse-instagram-export.py`. Write `_blog/YYYY-MM-DD-<slug>.md` (zero-padded date). Images in `assets/blog/<exact-url-slug>/`. Track ids in `_data/instagram_imports.yml`.
7. Rewrite captions as the author (من). No hashtag dumps, no guessed geo. Link an existing climb note on `/blog/` (or via `/notes/`) instead of cloning it.
8. For a Cursor Automation, paste `.cursor/automations/instagram-to-blog-prompt.md` at https://cursor.com/automations/new
9. Open a PR on `cursor/<descriptive-name>-33ce`, verify `bundle exec jekyll build`.

Related scheduled agents (mandatory after GitHub + Cursor billing recharge; **GitHub cron commented out 2026-12-06** — see Automation billing above):

- Weather refresh for **active climb reports** published as `_blog/` notes (redirect stubs remain in `_logbook/`) — workflow `workflow_dispatch` only until cron restored
- Daily SEO: `.cursor/automations/daily-seo-prompt.md` + `.github/workflows/daily-seo-agent.yml` (schedule off; coordinator timer covers daily publishing for now)
- SEO + AI-source watch (every 45 minutes; technical crawl signals only, never rewrite published posts): `.cursor/automations/seo-ai-source-watch-prompt.md` + `.github/workflows/seo-ai-source-watch.yml` (schedule off)
- Search-engine pings (hourly WebSub feed + IndexNow; :30 article rotation): `.github/workflows/search-pings.yml` — schedule off; **live pings temporarily from skimo.info Actions**. See `docs/search-pings.md`. Google has no general URL-ping API (feed WebSub only); Bing/others use IndexNow with the public key at `/c8e4f0a1b2d39567e8f1a0c4b7d6e529.txt`.


## Daily SEO agent

When running the scheduled SEO automation (or when asked to audit SEO):

1. Follow `.cursor/skills/daily-seo-audit/SKILL.md` end-to-end.
2. Obey `.cursor/rules/seo-daily-agent.mdc`.
3. Prefer high-confidence technical SEO and discoverability fixes over speculative copy rewrites.
4. Audit every published `/notes/` and `/blog/` URL (unique title/description, canonical, structured data). Treat climb reports as ordinary notes. Do not recreate a separate `/logbook/` hub or `/tech/`, and do not republish `_drafts/`.
5. Climb reports live in `_blog/` on this site; news/articles stay on logbook.rocks.
6. Open a PR on `cursor/<descriptive-name>-33ce`, verify `bundle exec jekyll build`, then merge to `master` when changes are safe and verified.

## Target ranking theme

Published notes (including climb reports) rank via `/notes/` and `/blog/:path/`. Do not recreate `/tech/`, a separate گزارش صعود hub, or require `note_kind`, and do not republish `_drafts/`.

Climb reports: this site (`_blog/` → `/notes/`). News/articles: https://logbook.rocks

## Do not

- Commit secrets, API keys, or credentials
- Publish `_drafts/`
- Invent climb facts, weather, team members, coordinates, elevations, or flora/fauna
- Invent Instagram captions, dates, or photos when converting `imkavehrs` into `_blog/`
- Publish rounded placeholder lat/lon or «حدود» in place of a missing source
- Keyword-stuff software terms into personal notes
- Recreate `/tech/` or a یادداشت‌های فنی section
- Recreate a separate `/logbook/` archive hub or nav item for climb reports
- Require `note_kind` on published notes
- Weaken uniqueness of note prose for SEO

## Cursor Cloud specific instructions

Static Jekyll 4 site (Ruby 3.2). Standard commands live in `## Install / verify` above.

- Gems install into `./vendor/bundle` (gitignored via a local `bundle config path`). The startup update script runs `bundle install`, so gems are ready — no need to reinstall unless `Gemfile`/`Gemfile.lock` changed.
- Run the dev server with `bundle exec jekyll serve --host 0.0.0.0 --port 4000 --livereload`. It auto-regenerates on file changes; there is no separate lint step for this site — `bundle exec jekyll build` succeeding is the check.
- The Sass `@import` / `lighten()` deprecation warnings during build/serve are expected and harmless; the build still finishes with exit code 0.
- Adding/removing content files is picked up by the running server via auto-regeneration; editing `_config.yml` requires restarting the server.
