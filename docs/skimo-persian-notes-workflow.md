# Workflow: Persian Translations of `skimo.info` Content on `kavehrs.com`

This document operationalizes the standing publishing rules stated by the site owner (Kaveh Rezaei Shiraz, https://www.kavehrs.com) on 2026-12-04 for every Persian translation of `https://skimo.info` content published under `https://www.kavehrs.com/notes/`.

Companion Cursor rule: `.cursor/rules/skimo-persian-notes.mdc`.

> **Changed on 2026-12-27 (owner decision):** new Persian translations are published in the Persian journal of SKIMO (`https://skimo.info/fa/blog/<slug>/`, file `_posts/fa/YYYY-MM-DD-<slug>.md` in `Alpinschool/skimo.info`). Do not add new translations to `_blog/` here. Sections 2 and 7 describe the translations already published on kavehrs.com; for new ones, follow `docs/CONTENT-AUTHORING.md` in the skimo.info repo. The review passes, terminology, orthography, and image rules below apply on both sites. Migration record: `docs/migrations/2026-12-skimo-fa/`.

---

## 1. Publishing Mandate & Scope

1. **1-to-1 Persian coverage:** Every article, guide, and glossary entry published on `https://skimo.info` receives a Persian translation, published on `https://skimo.info/fa/`. Translations published on kavehrs.com up to 2026-12-31 stay there.
2. **Operator & editorial honesty:** The operator is Kaveh Rezaei Shiraz (`https://www.kavehrs.com`). Never invent legal details, certifications, or expert reviewers.
3. **Safety & review flags:** Any `skimo.info` safety content marked `pending_external_review` MUST retain:
   - the Mountain Safety Notice (`هشدار ایمنی کوهستان`) preserving exact warning strength (e.g., `آموزش آلپی دارای گواهی معتبر`, never softened to `آموزش رسمی کوهستان`), and
   - the explicit pending-review status rendered in Persian as **`در انتظار بازبینی متخصص مستقل (خارج از تیم تحریریه)`** — never `متخصص مستقل خارجی` (which reads to Iranian readers as "a foreign / non-Iranian expert").
4. **Repository hygiene:** This `docs/` folder is internal workflow documentation and is excluded from `_site/` via `_config.yml` (`exclude: [..., docs]`). Never expose internal workflow docs or agent notes on live pages.

---

## 2. File, Front Matter, Attribution & Reciprocal `hreflang` Contract

### File path & asset folder

- Note file: `_blog/YYYY-MM-DD-<slug>.md` (zero-padded date, lowercase kebab-case slug).
- Image folder: `assets/blog/YYYY-MM-DD-<slug>/` (keep `.gitkeep` and leave `# image:` commented out until verified images exist).

### Required front matter

```yaml
---
layout: post
title: "عنوان فارسی دقیق و طبیعی"
lang: fa-IR
dir_attr: rtl
description: "توضیح یکتا و دقیق فارسی (حدود ۱۲۰ تا ۱۶۰ کاراکتر) هماهنگ با محتوای کامل یادداشت."
date: YYYY-MM-DD
tags: [Mountaineering, اسکی کوهستان, SkiMo, ایمنی بهمن, آموزش]
translation_of:
  url: "https://skimo.info/blog/<slug>/"
  lang: "en"
  title: "Exact Original English Title"
  site: "skimo.info"
  # Optional: overrides default «مطلب اصلی» in _layouts/post.html (e.g. "واژه‌نامهٔ فنی", "راهنمای آموزشی")
  kind: "مقالهٔ اصلی"
alternates:
  - lang: "fa"
    href: "https://www.kavehrs.com/blog/YYYY-MM-DD-<slug>/"
  - lang: "en"
    href: "https://skimo.info/blog/<slug>/"
  - lang: "de"
    href: "https://skimo.info/de/blog/<de-slug>/"
  - lang: "fr"
    href: "https://skimo.info/fr/blog/<fr-slug>/"
  - lang: "x-default"
    href: "https://skimo.info/blog/<slug>/"
# image: /assets/blog/YYYY-MM-DD-<slug>/cover.jpg
---
```

### How templates enforce canonical, `hreflang`, and attribution

- **Self-referencing canonical:** `jekyll-seo-tag` emits `<link rel="canonical" href="https://www.kavehrs.com/blog/YYYY-MM-DD-<slug>/">`. Never set `canonical_url` pointing to `skimo.info`.
- **Reciprocal `hreflang` (`_layouts/default.html`):** Emits `<link rel="alternate" hreflang="...">` for every entry in `alternates:` (`fa`, `en`, `de`, `fr`, `x-default`). The corresponding `en`/`de`/`fr` pages in `Alpinschool/skimo.info` MUST include the reciprocal `hreflang="fa"` pointing back to `https://www.kavehrs.com/blog/YYYY-MM-DD-<slug>/`.
- **Visible attribution & byline (`_layouts/post.html`):**
  - Renders `<p class="translation-notice">این یادداشت ترجمهٔ فارسیِ ... منتشرشده در skimo.info با عنوان «...» است.</p>` immediately under the date. Do **not** repeat this sentence verbatim in the opening paragraph.
  - Switches the bottom byline from `نویسنده:` to `ترجمه و انتشار: کاوه رضائی‌شیراز`.

---

## 3. Mandatory Six-Pass Review Workflow (Six Different Agents)

Every Persian translation MUST be reviewed by **six independent agents** before publication (or merge to `master`). Each reviewer inspects the draft (and rendered output where relevant) through one dedicated lens and returns concrete, line-anchored findings with exact proposed replacements. **All verified findings must be applied and re-checked before publishing.**

| Pass | Reviewer Lens | Core Responsibilities & Failure Modes to Catch |
|------|---------------|------------------------------------------------|
| **1** | **Natural Iranian Persian Fluency** | Remove English-to-Persian translationese, literal lexical calques, trailing `هنگامی که...` clauses, stacked passive chains, broken subject-verb agreement carried over from English participles, awkward zeugmas, and archaic/bureaucratic verbs (`می‌نمایند`, `خاموش نمایید`, `برمی‌گزینند`, `ارجح است`, `توسط ... تدوین شده‌اند`, `بررسی حضوری`, `قابل رؤیت`). |
| **2** | **Terminology Consistency** | Align with Iranian mountaineering/skiing usage, MSFI (`msfi.ir`), Persian Wikipedia (`ریزش بهمن`), and the canonical 40-term glossary (`_blog/2026-12-04-skimo-technical-glossary.md`). Catch safety-inverting terms (`بادگیر` vs `بادپناه`, `هم‌طناب` vs `همراهان`), GPS-ambiguous `ردیاب`, false friends (`گل‌باد`, `پناهگاه‌دار`, `نواحی تخلیه`), and cross-note drift. |
| **3** | **Accuracy Against the Source** | Audit line-by-line against the `skimo.info` English source (and DE/FR labels where present). Verify every number, slope threshold, frequency, dimension, grading scale (`EAWS`, `SAC`, `Toponeige`), URL, hedge (`helping`, `almost`), safety warning, and `pending_external_review` flag. Catch omissions of safety clauses (e.g., crevasse fall, fracture propagation) and direction inversions. |
| **4** | **Reader Comprehension (Iranian Audience)** | Read as an ordinary Iranian adult hiker (`کوهپیمایی`) or piste skier (`اسکی پیست`) new to SkiMo. Expand foreign acronyms (`EAWS`, `UIAA`, `DAV/ÖAV`) on first mention; add 1-phrase inline glosses for unfamiliar concepts (`terrain traps`, `runout zones`, `serac`, `whiteout`, `depth hoar`, `bracketing`); split dense 100+ word paragraphs; ensure definitions are immediately visual. |
| **5** | **Orthography, Typography & RTL/BiDi** | Verify Persian Academy (*Dastur-e Khatt*) spelling, ZWNJ hygiene, pure Persian `ی`/`ک` and digits, BiDi isolation (`<span dir="ltr" lang="...">`, `<bdi dir="ltr">`, ratios in words), `Vazir` heading font, heading size hierarchy (`h1 > h2 > h3`), Persian `<ol>` & Jalali numerals, right-aligned `<li>`, and live Chrome checks at desktop (`1280×900`) and mobile (`375×812`) for zero horizontal overflow. |
| **6** | **Tone, Style & Final Proofread** | Verify standard educational Persian register; consistent polite 2nd-person plural (`شما` / `-ید`, never casual `تو`); direct 2nd-person safety imperatives (`همیشه ... بررسی کنید`, not passive `همیشه باید ... شود`); accurate front matter `title`/`description`/`translation_of`/`alternates`; no duplicate attribution notice; line-by-line proofread for broken grammar, missing ezafe, tautologies, and missing disambiguating diacritics (`سُرش` / `سُر`). |

### Execution order

1. **Draft** the Persian note from the `skimo.info` source following Sections 2, 4, 5, and 6 below.
2. **Run all six review passes** with six separate agents (they may run in parallel against the draft branch/PR so each reviewer gives an independent, unprimed audit).
3. **Apply critical/high accuracy and terminology fixes first**, then fluency, comprehension, orthography/RTL/BiDi, and tone/proofread edits. Resolve any tension between fluency/comprehension and source accuracy in favor of **preserving exact safety meaning while keeping natural Persian**.
4. **Verify build & rendered RTL layout** (Section 7) before merging.

---

## 4. Iranian Persian Terminology Standards

Distilled from the six-pass audit of the pilot article and 40-term technical glossary. Always check `_blog/2026-12-04-skimo-technical-glossary.md` for existing canonical Persian terms before introducing a new equivalent.

### Critical safety terms — NEVER invert meaning

| English Source | Required Persian Term | Forbidden / Dangerous Rendering | Why |
|---|---|---|---|
| `wind-loading aspects` / leeward wind-loaded slopes | `جبهه‌های بارگذاری‌شده با باد (بادپناه)` · `شیب‌های پشت به باد (بادپناه)` | `بادگیر` | `بادگیر` means *windward* (wind-scoured side), pointing skiers to the opposite side of the ridge. Reserve `بادگیر` strictly for `windward`. |
| `avalanche transceiver / beacon` | `ترنسیور بهمن` (`دستگاه فرستنده–گیرندهٔ بهمن / ترنسیور بهمن`; colloquial `بیکن / زنده‌یاب بهمن` optional) | bare `ردیاب بهمن` alone | In Iran `ردیاب` evokes a GPS tracker, which cannot perform 457 kHz avalanche search. |
| `companion rescue` | `امداد و نجات همراهان` | `امداد و نجات هم‌طناب` | Tourers travel unroped on avalanche slopes; `هم‌طناب` implies being roped up (glacier travel only). |
| `runout zones` | `مناطق توقف بهمن (نواحی تخلیهٔ بهمن)` | bare `نواحی تخلیه` | Standalone `نواحی تخلیه` evokes safe *evacuation zones* (`تخلیهٔ اضطراری`). |
| `sheltered` (wind-protected glades/bench) | `محفوظ از باد` · `بادپناه` · `کم‌باد` | `پناهگاه‌دار` | In mountaineering Persian, `پناهگاه‌دار` means "equipped with a mountain hut." |
| `depth hoar` | `برفک عمقی (بلورهای جامی‌شکل عمقی)` | `یخ‌زدگی عمقی` | `یخ‌زدگی عمقی` suggests hard deep freezing / permafrost / frostbite, not loose sugary weak-layer crystals. |
| `aspect rose` / `compass rose` | `نمودار هشت‌جهتهٔ جهات شیب (گل‌جهت قطب‌نما)` | `گل‌باد` | `گل‌باد` strictly means *wind rose* in meteorology, conflating wind direction with slope aspect. |
| `certified alpine instruction` | `آموزش آلپی دارای گواهی معتبر` | `آموزش رسمی کوهستان` | Drops both `certified` and `alpine`, weakening safety warnings. |
| `pending external expert review` | `در انتظار بازبینی متخصص مستقل (خارج از تیم تحریریه)` | `متخصص مستقل خارجی` | `خارجی` reads as "foreign (non-Iranian)" instead of "external to the editorial team." |

### Standard technical & institutional vocabulary

| English Source | Preferred Persian Term | Notes / Avoid |
|---|---|---|
| `ski mountaineering (SkiMo)` | `اسکی کوهستان` (mention MSFI's `کوهنوردی با اسکی` on first introduction when useful) | Keep `آلپاین` for ski gear/technique (`اسکی آلپاین`, `فیکس آلپاین`, `پیچ‌های آلپاین`) and `آلپی` for mountaineering/terrain/clubs/huts (`کوهنوردی آلپی`, `پناهگاه آلپی`). |
| `ski mountaineer` / `ski mountaineers` | `کوهنورد با اسکی` / `کوهنوردان با اسکی` | Never `اسکی‌کوهنورد` / `اسکی‌کوهنوردان`. Reserve `کوهنوردی با اسکی` for the activity, not the person. |
| `surface hoar` | `برفک سطحی / شبنم یخ‌زدهٔ سطحی` | Do not revert to bare English mid-paragraph after introducing the Persian term. |
| `wind-scoured` | `بادروفته` | Avoid ambiguous `بادخورده`. |
| `dry powder` | `برف پودری خشک` | Avoid bare `پودر خشک`. |
| `slab` / `slab avalanche` | `تختهٔ برف` / `بهمن تخته‌ای` | Avoid bare `اسلب` without Persian equivalent. |
| `névé` | `یخ‌برف (نِوِه / névé)` | Never unvocalized `نوهٔ سفت` (reads as "grandchild") or unaccented `neve`. |
| `whiteout` | `برف‌گیجه / سپیدکوری` | Avoid generic `دید صفر`. |
| `serac` | `برج یخی (سراک)` | Always gloss on first mention in a note. |
| `rope team` | `تیم هم‌طناب / کُرده` | Reserve `هم‌طناب` for roped glacier/alpine travel. |
| `transition` | `تغییر وضعیت` / `ترنزیشن` | Avoid bureaucratic `تبدیل وضعیت` (employment-contract terminology in Iran). |
| `ski depot` | `دیپو اسکی / محل گذاشتن اسکی` | Avoid `انبار اسکی` (evokes an indoor warehouse). |
| `established tracks` (skin tracks) | `مسیرهای برف‌کوبی‌شده (پاکوب‌شده)` | Avoid `کوبیده‌شده` (means machine-groomed ski resort piste). |
| `unmaintained terrain` | `مسیرهای برفیِ نگهداری‌نشده` | Do not equate ungroomed (`نگهداری‌نشده`) with avalanche-uncontrolled (`کنترل‌نشده`) unless the source states both. |
| `boot crampons` / `ski crampons` | `کرامپون کوهنوردی (کفش)` / `کرامپون اسکی` | Distinguish clearly for piste skiers new to mountaineering. |
| `ski patrol` | `پیستورها یا گشت ایمنی پیست` | Familiar Iranian resort term plus clear explanation. |
| `UIAA` | `فدراسیون جهانی کوهنوردی (UIAA)` | Never add `صعودهای ورزشی` (belongs to IFSC / MSFI, not UIAA). |
| `Mountain Safety Desk` | `بخش ایمنی کوهستان` | Never literal `میز ایمنی کوهستان`. |
| `glide` / `to slide` | `سُرش` / `سُر می‌خورد` / `سُر بخورد` | Always mark damma on `س` in `سُرش` (never `سرِش` = *sar-esh*, "its head"). |

### Banned English calques & unnatural coinages

- `تورروها` → `اسکی‌بازان تورینگ` / `کوهنوردان با اسکی`
- `اسکی‌کوهنورد` / `اسکی‌کوهنوردان` → `کوهنورد با اسکی` / `کوهنوردان با اسکی`
- `گام‌درون‌رو` (`step-in`) → `فشاری / خودقفل‌شونده`
- `نقاط خطر منزوی` (`isolated danger spots`) → `نقاط خطر پراکنده / منفرد`
- `مرگ‌ومیرهای تفریحی` (`recreational fatalities`) → `حوادث مرگبار در برنامه‌های تفریحی`
- `فاصلهٔ سخاوتمندانه` (`generous margin`) → `فاصلهٔ ایمن و کافی`
- bare `محصورسازی` (`bracketing`) → `حرکت صلیبی (حصر نقطه‌ای / bracketing)`
- `سخت‌افزار` (for ski gear) → `ابزارهای فنی`
- `خودخدمت` (`self-catering`) → `خودگردان / بدون متصدی`
- `نوار چسب پوست` (`skin glue tape`) → `چسب یدکی پوست اسکی`
- `زمین شدید` (`extreme terrain`) → `زمین فوق‌دشوار / بسیار پرمخاطره`
- `قضاوت کوهنوردی` (`mountaineering judgment`) → `تصمیم‌گیری درست در کوهستان`
- `بولتن بهمن` / `بولتن برف` → `پیش‌بینی خطر بهمن` (owner feedback 2026-12-08; never use بولتن in FA headings)
- `انتظارات بولتن` (`bulletin expectations`) → `آنچه پیش‌بینی خطر بهمن می‌گوید`
- `پاسخ کوتاه و خلاصه` / `کمک‌های اولیهٔ ابتدایی` → `پاسخ کوتاه` / `کمک‌های اولیه` (no tautologies)

---

## 5. Orthography, RTL/BiDi, and Typography Rules

### Persian Unicode & Academy (*Dastur-e Khatt*) orthography

- **Characters:** Pure Persian `ی` (`U+06CC`) and `ک` (`U+06A9`). Zero Arabic `ي` (`U+064A`), `ك` (`U+0643`), `ة` (`U+0629`), Arabic-Indic digits (`٠–٩`), NBSP, or stray BiDi control marks.
- **Digits:** Persian digits (`۰–۹`) in Persian prose, headings, `<ol>` markers (`list-style-type: persian`), and Jalali UI dates (`_includes/jalali-date.html`). Keep ASCII digits only in `datetime=`, URLs, and Latin scale/standard codes (`3.2/E3`, `ISO 9523`, `UIAA 156`, `1.1–5.6`).
- **Punctuation:** Persian `،`, `؛`, `؟`, `« »`, thousands separator `٬` (`۱٬۰۰۰`), and **zero space before `:`** (`یادداشت‌های مرتبط:`). Avoid ASCII hyphens `-` in Persian compounds (`فریراید تورینگ`, `اسکی/پیاده‌روی`) and avoid English `و/یا`.
- **ZWNJ (`U+200C`, نیم‌فاصله):**
  - **Use ZWNJ:** `می‌`/`نمی‌` (`می‌رود`), plural `ها`/`های`, comparatives `تر`/`ترین`, ezafe on silent `ه` (`هٔ`, `U+0647 U+0654`), `به‌روزرسانی` (not `بروزرسانی`), `جست‌وجو` (not `جستجو`), and number compounds (`دونفره`, `سه‌نفره`, `یک‌روزه`, `پنج‌درجه‌ای`).
  - **Use a full space (never ZWNJ or joined):** compound infinitives (`رها شدن`, `قفل کردن`, `قفل شدن`, `گرم شدن`, `مدفون شدن`, `گم شدن`, `جمع کردن`, `دور زدن`) and after `قابل` (`قابل توجه`, `غیرقابل پیش‌بینی`).
  - **Academy hamza:** `خط‌الرأس`, `تأیید`, `مؤثر`, `رؤیت`, `مؤسسهٔ`.
  - **No stray ZWNJ before a space:** never allow `U+200C U+0020` (e.g., `کاوه رضائی‌شیراز`, not `کاوه‌ رضائی‌شیراز`).

### BiDi isolation for Latin, acronyms & ratios

1. **Inline Latin terms:** Wrap every inline English/German/French/Italian phrase, acronym, or grade code in `<span dir="ltr" lang="en">...</span>` (with the matching `lang="de"`, `lang="fr"`, `lang="it"`, or `<span dir="ltr">...</span>` for language-neutral codes and compass directions `N, NE, E, ...`).
2. **Multi-language label rows (e.g., glossary `معادل‌ها:`):** Wrap each `LABEL: term` unit inside `<bdi dir="ltr">`:
   ```html
   - **معادل‌ها:** <bdi dir="ltr"><strong>EN:</strong> <span lang="en">Slab avalanche</span></bdi> · <bdi dir="ltr"><strong>DE:</strong> <span lang="de">Schneebrettlawine</span></bdi> · <bdi dir="ltr"><strong>FR:</strong> <span lang="fr">Avalanche de plaque</span></bdi>
   ```
   Never place bare `**EN:**` / `**DE:**` / `**FR:**` directly inside an RTL list item — UAX #9 causes the trailing colon to jump left (`:EN:`) and scrambles line wrapping.
3. **Reference lists starting with Latin acronyms:** Wrap the leading acronym in `<bdi dir="ltr">EAWS</bdi>`, `<bdi dir="ltr">UIAA</bdi>`, `<bdi dir="ltr">WSL SLF</bdi>`, etc.
4. **Ratios:** Never write Persian digit ratios with `/` (`۶۵/۳۵` visually reverses to `۳۵/۶۵` in RTL). Always write ratios in Persian words (`۶۵ به ۳۵`, `۷۰ به ۳۰`).
5. **Latin letter + Persian suffix:** Never glue them (`Uشکل`). Write `به شکل <span dir="ltr">U</span>` or `<span dir="ltr">U</span>‌شکل`.

### CSS & mobile rendering invariants (`assets/css/main.scss`)

- **Headings:** `html[dir="rtl"] article h1..h6` MUST use `font-family: Vazir, Inter, sans-serif; font-weight: 700;` (never fallback system font mixed with Lato `900`).
- **Heading scale:** Strictly descending `h1 > h2 > h3` on both desktop (`2rem > 1.6rem > 1.35rem`) and mobile (`1.75rem > 1.45rem > 1.25rem`).
- **List alignment:** `html[dir="rtl"] article li` uses `text-align: right` (never `justify`, which stretches mixed-BiDi glossary bullets into wide rivers).
- **Ordered lists:** `html[dir="rtl"] body.site-page article ol { list-style-type: persian; }`.
- **Zero mobile horizontal overflow (`375×812`):** Keep `white-space: nowrap` scoped strictly to header nav links (`nav:not(.related-posts):not(.crumbs) a`), and keep `.related-posts a, .crumbs a { white-space: normal; margin-left: 0; }` plus `overflow-wrap: break-word` on RTL articles/lists.

---

## 6. Image Rights, Licensing & Quality

Every image included in a Persian note MUST satisfy **all** of the following:

1. **Approved rights only:**
   - **Owner's own photo** (Kaveh Rezaei Shiraz, copyright documented), **OR**
   - **Verifiably open license:** `CC0`, Public Domain, `CC BY`, or `CC BY-SA`, with verified license name/URL, creator/author name, source URL, and visible attribution credit (in caption or image metadata).
2. **High visual quality:** Sharp, properly exposed, high resolution (no blurry thumbnails, no watermarks, no broken aspect ratios).
3. **Zero unclear-rights images:** Never use scraped photos, unverified stock images, or images whose copyright/license cannot be independently verified.
4. **Placeholder handling:** Until verified images are ready, keep `assets/blog/YYYY-MM-DD-<slug>/.gitkeep` and leave `# image:` commented out in front matter so Open Graph and cover `<figure>` tags do not point to missing or unverified assets.
5. **Local hosting & dimensions:** When verified images are added, store them under `assets/blog/YYYY-MM-DD-<slug>/`, write descriptive Persian `alt` text, and ensure width/height dimensions are available (`_plugins/image_dimensions.rb` / `.cursor/scripts/stamp-image-dimensions.py`).

---

## 7. Pre-Publish Verification Checklist

Before merging a Persian `skimo.info` note PR against `master`:

- [ ] Note lives at `_blog/YYYY-MM-DD-<slug>.md` with `lang: fa-IR`, `dir_attr: rtl`, unique `title` and `description`, Gregorian `date:`, and YAML `tags:`.
- [ ] `translation_of:` and `alternates:` (`fa`, `en`, `de`, `fr`, `x-default`) are complete and verified against the live `skimo.info` URLs; reciprocal `hreflang="fa"` is queued/added on `skimo.info`.
- [ ] Self-referencing canonical is intact (no `canonical_url` pointing to `skimo.info`).
- [ ] Safety warnings and `pending_external_review` badges match the `skimo.info` source 1-to-1 (when applicable).
- [ ] All **six review passes by six different agents** are completed and every verified finding is applied.
- [ ] Every image (if any) has documented owner copyright or verified open license + credit and high quality; otherwise `# image:` stays commented out.
- [ ] `bundle exec jekyll build` succeeds cleanly; `_drafts/`, `.cursor/`, and `docs/` do **not** appear in `_site/`.
- [ ] Rendered page checked at desktop (`1280×900`) and mobile (`375×812`) with zero horizontal overflow, clean `Vazir` headings, and zero BiDi colon/ratio glitches.
