# Build And Validation Commands

This is the only documentation file that owns build and validator commands.
Page-family ownership lives in `docs/CONTENT_TYPES.md`; current inventories and
cache-bust values live in `docs/PROJECT_STATE.md`.

Run commands from the repository root. Scripts resolve `SITE_ROOT` from their
location, but the pricing PDF generator also depends on macOS system fonts.

## Environment

Requirements:

- Python 3.10 or newer. The source uses PEP 604 union syntax.
- Node.js 22 or newer for `extract_i18n.js` and JavaScript syntax checks.
- Python packages from `requirements.txt`.
- macOS Arial files under `/System/Library/Fonts/Supplemental/` for
  `build_pricing_pdfs.py` and therefore for the complete rebuild.

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
test -f '/System/Library/Fonts/Supplemental/Arial.ttf'
test -f '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
test -f '/System/Library/Fonts/Supplemental/Arial Italic.ttf'
```

If PDF output is intentionally outside the task, the HTML generators do not
need those font files. Do not call an HTML-only run a “full rebuild.” The open
cross-platform PDF risk is tracked in `docs/OPEN_TASKS.md`.

## Script Ownership Inventory

Every executable or importable source file at the top level of `scripts/build/`
is listed below. “Broad SEO” means `validate_seo.py`; it does not imply exact
copy or business-semantic validation.

### Page And Artifact Generators

| Script | Maintained input | Direct output | Focused protection |
|---|---|---|---|
| `build_new_pages.py` | `new_pages_data.py`, existing chrome | English general hub pages | broad SEO |
| `build_stage_pages.py` | `stage_pages_data.py`, checksum-approved Stage Markdown | all four Stage variants | `validate_stage_pages.py` |
| `build_authorized_dealer.py` | `authorized_dealer_data.py`, approved partner Markdown, existing chrome | localized Authorized Dealer family | `validate_authorized_dealer.py` and broad SEO |
| `build_brand_pages.py` | `brand_pages_data.py`, checked Wave 2 copy, `pricing_data.py` | English registered brand pages | `validate_brand_pages.py` |
| `build_legal_pages.py` | `legal_pages_data.py`, service chrome | localized legal pages | broad SEO; no legal-copy validator |
| `build_news.py` | `news_data.py` | English news hub/articles | broad SEO, responsive hero checks and `validate_news.py` |
| `build_blog.py` | `blog_data.py`, approved content files, Wave 4 routing source | English blog hub/articles | broad SEO, focused picture-hero mode and `validate_w4_routing.py` |
| `build_project_pages.py` | `project_pages_data.py`, approved project Markdown and localized project data | all localized project pages and noindex legacy redirects | `validate_project_pages.py` |
| `build_service_custom_hubs.py` | approved Service, Custom, Parts, Upgrades and Fuel System Markdown | five localized copy-driven hub families | `validate_service_custom_hubs.py` |
| `build_pre_purchase_inspection.py` | approved inspection Markdown | localized inspection pages | broad SEO; no exact-copy validator |
| `build_expat_hub.py` | approved expat Markdown | localized expat hub | broad SEO; no exact-copy validator |
| `build_harley_hub.py` | approved Harley Markdown, `harley_hub_data.py` | localized Harley family | `validate_harley_hub.py` |
| `build_pricing.py` | `pricing_data.py`, `i18n.json`, service chrome | localized pricing HTML | broad SEO plus Wave 1 metadata/price-parity checks in `validate_service_custom_hubs.py` |
| `build_pricing_pdfs.py` | `pricing_data.py`, macOS Arial fonts | localized pricing PDFs | internal PDF assertions only |
| `build_tyre_service.py` | approved tyre-service Markdown | localized tyre-service pages | broad SEO; no exact-copy validator |
| `build_i18n.py` | English sources, `page_meta.py`, `i18n.json` | generic localized page variants | broad SEO and family validators |
| `build_sitemap.py` | `PAGES`, language maps, article dates, Git history | `sitemap.xml` | broad SEO checks URL/file alignment, not date semantics |
| `build_llms.py` | sitemap/content registries, metadata, I18N labels, `BUSINESS_FACTS.md` | `llms.txt` | internal generator assertions and broad SEO coverage |
| `build_reviews_schema.py` | Reviews Worker (or `--offline` snapshot), curated reviews | snapshot, home review HTML/JSON-LD and all commercial rating hooks/inline translations | broad SEO review parity and commercial-hub validator |

### Post-Processors And Media Tools

| Script | Maintained input | Direct output | Focused protection |
|---|---|---|---|
| `nav_patch.py` | `site_chrome.py`, sitemap registry | navigation/footer on sitemap HTML; canonical desktop/mobile menus and managed footer columns on noindex thank-you pages | broad SEO chrome parity |
| `enhance_money_pages.py` | compatibility page map, checked Wave 3 related-description registry | related/local blocks in pages still owned by the compatibility path; current page map is empty | broad SEO and commercial-hub checks |
| `localize_internal_links.py` | `LOCALIZED_PATHS` | same-language links in localized HTML | broad SEO locality |
| `add_image_dims.py` | local image files | width/height on HTML images | broad SEO asset checks |
| `apply_seo_meta.py` | sitemap HTML, `seo_meta.py`, `hero_images.py` | robots/LCP/preload normalization and canonical-byte restoration when the final DOM matches tracked output | broad SEO and focused hero modes |
| `extract_i18n.js` | `assets/main.js` `I18N` plus registry-derived Stage labels | `i18n.json` | consumers and broad SEO pre-render checks |
| `optimize_hero_images.py` | a registered brand slug or local source image | responsive hero variants | family asset checks where implemented |
| `optimize_tyre_service_images.py` | tyre media sources and checksum manifest | tyre responsive variants and manifest | source checksum/idempotence logic |
| `import_dealer_images.py` | registered dealer/Stage hero and approved supplied image | registered non-upscaled AVIF/WebP/JPEG and media hash manifest | partner media validator |
| `import_project_images.py` | registered project config and source directory | responsive project hero/gallery media | project validator |
| `import_news_images.py` | registered standalone News media delivery | responsive News hero/gallery media | News and broad SEO validators |
| `optimize_project_exhibition_images.py` | registered exhibition media config and one approved source image | responsive exhibition AVIF/WebP/JPEG variants | project validator |

Binary media tools are intentionally outside the full rebuild. Codec versions
can change encoded bytes without a source change; run them only when approved
source media changes and review the binary diff.

### Data And Shared Modules

| Module | Owner / consumers |
|---|---|
| `authorized_dealer_data.py` | Authorized Dealer hub, priced catalogs and `COPY_DEALER_PAGES` registry |
| `stage_pages_data.py` | Stage registry, media, navigation/footer labels and discovery names |
| `stage_copy.py` | checksum-checked Stage copy and supplemental integration tables |
| `dealer_copy.py` | checksum validation and labelled multilingual partner-copy parser |
| `blog_data.py` | blog registry, localized article content and media/schema inputs |
| `brand_pages_data.py` | brand registry, metadata and localized page content |
| `brand_pages_w2_content.py` | checksum validation and parsing for the approved Wave 2 brand copy |
| `harley_hub_data.py` | Harley UI, media, feed and portfolio data |
| `legal_pages_data.py` | legal copy and update label |
| `new_pages_data.py` | general hubs and project listing registry |
| `news_data.py` | news registry and localized article content |
| `page_meta.py` | generic localized page metadata |
| `pricing_data.py` | shared HTML/PDF pricing data |
| `project_pages_data.py` | complete project/redirect registry, localized legacy data and Markdown parser |
| `build_output.py` | semantic/idempotent file writers |
| `hero_images.py` | hero discovery, responsive rendering and alignment helpers |
| `native_video.py` | native player markup and deferred activation shared by Blog and commercial hubs |
| `responsive_images.py` | dimensioned project pictures reused by project, News and Harley portfolio renderers |
| `seo_meta.py` | shared SEO meta constants/helpers |
| `site_chrome.py` | canonical desktop/mobile navigation and footer renderer |
| `trust_strip.py` | shared commercial trust strip and snapshot-derived localized rating fallback |
| `w3_shared_data.py` | checksum-checked Wave 3 related descriptions, head trims and trust labels |
| `w4_shared_data.py` | checksum-checked Wave 4 home anchors, registry additions, Blog routing and orphan-post anchors |

Content Markdown and JSON files under `scripts/build/content/` and
`scripts/build/*.json` are data, not standalone executables. Their owning
module is named above or in `docs/CONTENT_TYPES.md`.

### Validators

| Script | What it protects | Important exclusions |
|---|---|---|
| `rebuild_site.sh` | ordered offline generators and the release gate, stopping on failure | media import and live refresh |
| `pages_artifact.py` | registered public paths, tracked files, artifact membership and bytes | live HTTP and semantic correctness |
| `verify_production.py` | selected HTTP responses against an exact clean revision | browser interaction, removed URLs and third-party media |
| `verify_site.sh` | shared local/CI entry point for the checks below, JS syntax and Leads Worker tests | no build or external request |
| `validate_seo.py` | snapshot/visible/structured review parity, static counters and localized form placeholders; all built HTML FormSubmit-action privacy and localized `_next` redirects; noindex thank-you exclusion; cookie-free lead runtime; sitemap files; title/meta; canonical/hreflang; JSON parsing and breadcrumbs; localized JSON-LD URLs; local assets; cache-bust presence/consistency; LCP discovery; CSS hero alignment; Blog picture preload/source alignment and viewport/DPR candidate selection; navigation/footer structure; project-menu registry membership, localized URLs and order; same-language chrome-text parity; localized links; English `llms.txt` coverage; changelog commit references | Rich Results UI; schema recommended fields; global visible FAQ parity; Product/Offer semantics; real lastmod meaning; visual rendering; external services; measured performance |
| `validate_brand_pages.py` | brand registry and assets; checked Wave 2 source; generated variants; pricing-registry amount subset; pricing section placement/group/checklist; title/meta bounds; visible/schema FAQ parity; schema type presence; sitemap/deploy wiring; homepage and reciprocal links; forbidden brand claims | global RRT warnings; browser interaction/performance |
| `validate_harley_hub.py` | exact maintained copy; visual tokens; hero media; schema families; language-local links; feed/portfolio and required integrations | live browser behavior; external RRT; performance benefit |
| `validate_service_custom_hubs.py` | exact four-language copy-driven hub output; Wave 3 source checksums; optional deferred video/schema/placement; carburettor note; pricing anchors; WhatsApp/form CTAs; trust-strip inventory and labels; related-description registry use; retired filler/key absence; approved head trims and price-head parity | external Rich Results UI; measured network performance |
| `validate_project_pages.py` | every registered project: exact source copy; media; schema graph/dates/references; cache-bust; redirects; listing/sitemap and optional Custom/Harley integration | browser rendering; external RRT |
| `validate_authorized_dealer.py` | exact approved partner copy, section/card counts, metadata, FAQ/Service/image schema, responsive hero selection, media/EXIF, local links, hub card/intro and footer discovery and partner integration | live browser network behavior; external Rich Results |
| `validate_stage_pages.py` | exact Stage copy/order, prices/Offers, FAQ, links, catalogue/media hashes and all managed desktop/mobile/footer menus | external browser/Rich Results |
| `validate_news.py` | approved Markdown News copy/order, metadata, gallery ALTs/placement, dates, shared project hero and explicit related selections | legacy article copy; live browser/network behavior; external RRT |
| `validate_w4_routing.py` | Wave 4 source checksum; homepage intent anchors; 22-target registry; complete 9-post related mapping; localized card order/copy/placement; orphan anchors; legacy project rows; Blog dates | visual overflow; external Rich Results UI |

Scripts or data families without a dedicated validator rely on broad SEO plus
manual/source review. This is a known coverage boundary, not proof of failure.

## Full Safe Rebuild

Use this on macOS after structural source changes or as the reproducibility
gate. It renders reviews from the committed snapshot without a network request
and excludes binary media optimization.

```bash
bash scripts/build/rebuild_site.sh
```

Run `git status --short` afterward. A clean clone at the current commit must
remain clean after this sequence. If it does not, inspect the generated diff;
do not discard it blindly.

## Broad Verification

```bash
bash scripts/build/verify_site.sh
```

`verify_site.sh` is the common read-only release gate for local work, Pages and
Reviews workflows. It runs all site validator families, every registered
project validator, JavaScript syntax checks and the existing Leads Worker Node
tests. It does not regenerate the site or make network requests. CI checks out
full Git history so real changelog references and content dates are available.
The static website uses validators; the Leads Worker has a separate test suite.

Pages validates and publishes the triggering commit (or the exact commit
passed by the Reviews workflow). The obsolete `deploy.sh` is a non-mutating
notice and exits with status 1; it must never initialize or replace Git history.

The SEO check compares sitemap membership, alternate targets in HTML and XML,
the localization registry, same-site links across languages and linked files.
The project validator accepts one slug or checks the entire registry by default.
Review the changed URLs and semantic dates against the baseline. A previously
incorrect date can survive a reproducible build.

## Public Preview And Release

Start with the project reading order. Check pending deployments, the current
branch and local changes before synchronizing. Fast-forward only a clean,
behind-only main. Record the synchronized baseline before editing.

```bash
git fetch origin main
git status --short --branch
gh run list --branch main --limit 5
baseline="$(git rev-parse origin/main)"
```

Stage new public inputs by explicit path after review. Preview only a new
public copy outside the checkout. The packager reads working files at tracked
paths, including newly staged paths. Refresh the copy after changes.

```bash
preview_parent="$(mktemp -d)"
python3 scripts/build/pages_artifact.py "$preview_parent/site"
python3 -m http.server 8080 --bind 127.0.0.1 --directory "$preview_parent/site"
```

Use Safari at `http://127.0.0.1:8080/` and stop the server after testing.
Never serve the repository root. Packaging includes registered pages,
redirects, utility pages, public root files, recognized assets and pricing PDFs.
For a new file type or public location, check the selection and test its
presence in the output. Use `--check-only` to recheck an existing copy.

Run the relevant checks above. Review the complete diff, new paths, protected
output and visual evidence. Resolve independent review findings as described in
[AGENTS.md](../../AGENTS.md). Stage only the intended files. Run
`git diff --cached --check`, inspect the staged diff and commit. For changes
requiring clean reproduction, keep the original virtual environment active and
use a fresh full-history checkout. Stop on any failure or unexpected output.

```bash
candidate="$(git rev-parse HEAD)"
git diff --check "$baseline" "$candidate"
tmp="$(mktemp -d)"
git clone --quiet --local --no-hardlinks . "$tmp/checkout"
(
  set -e
  cd "$tmp/checkout"
  test "$(git rev-parse HEAD)" = "$candidate"
  bash scripts/build/rebuild_site.sh
  git status --short
  test -z "$(git status --porcelain)"
  python3 scripts/build/pages_artifact.py "$tmp/site"
)
```

Fetch again. Before pushing require the reviewed HEAD on main, unchanged
upstream and no unintended changes. If upstream moved, reconcile and repeat
affected checks. Never force-push. Identify the run for this exact revision,
then set `run_id` to its database ID.

```bash
(
  set -e
  git fetch origin main
  test "$(git branch --show-current)" = main
  test "$(git rev-parse HEAD)" = "$candidate"
  test "$(git rev-parse origin/main)" = "$baseline"
  test -z "$(git status --porcelain)"
  git push origin "${candidate}:refs/heads/main"
)
git ls-remote origin refs/heads/main
gh run list --workflow pages.yml --commit "$candidate" --json databaseId,headSha,status,conclusion,url
```

```bash
gh run watch "$run_id" --exit-status
python3 scripts/build/verify_production.py --sha "$candidate" --base "$baseline"
```

Pages verifies the checkout and artifact before uploading. A new run does
not cancel an active deployment. Immediately before deploying, Pages checks
that the requested SHA is still the tip of remote main. This is a point-in-time
check. Confirm the latest release if another push races it. Its live check
uses `--smoke` for all homepages, discovery and runtime files plus changed
public files since the push base (otherwise the published commit's parent).
For Reviews inspect the nested deployment and verified artifact SHA. The
parent run may name the preceding commit. No-change Reviews runs skip Pages.

Run the full live comparison above from the clean deployed revision. It adds
all HTML and PDFs, bypasses caches, requires HTTP 200 without redirects and
compares bytes after undoing only observed Cloudflare email substitutions.
`--all-files` adds all packaged media. CNAME is deployment configuration.
Check removed or moved URLs, external resources, the normal cached URLs and
changed visitor flows separately. A failed live check can follow a successful
deployment. Check the actual site, latest main, logs and caching before retrying
or preparing a scoped corrective release. Do not replay a superseded revision.

Record the artifact SHA, run, checks, critique and limitations in the canonical
project records. A follow-up commit containing only documentation of that
release may use `[skip ci]`. Verify the remote commit and documentation diff
and recheck the deployed artifact from its checkout. Never skip CI for
publication changes or documentation consumed by generators.

## Shared Chrome And Translation Workflow

After changing `assets/main.js` I18N or shared chrome:

```bash
node scripts/build/extract_i18n.js
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_seo.py
```

The lead-form modal is currently retained in checked-in HTML and copied by
page-family generators rather than rendered from a standalone form template.
Its FormSubmit `action` must use an activated private alias and must never
contain the recipient email address. `validate_seo.py` checks this rule across
all built HTML, including files outside the sitemap. `site_chrome.py` assigns
the absolute language-local `_next` URL when the modal is copied; generic
localization repeats that normalization in `build_i18n.py`.

If `assets/main.css` or `assets/main.js` changed, read the current main-asset
stamp from `docs/PROJECT_STATE.md`, choose the next date-letter value, update
the HTML references and every applicable generator constant, then run the broad
validator. Different asset families may keep independent stamps.

## Lead Measurement Workflow

Ownership:

- Worker/API/KV contract: `worker/leads/worker.mjs` and
  `worker/leads/wrangler.toml`;
- browser events and WhatsApp page attribution: `assets/main.js`;
- FormSubmit redirect destinations: `new_pages_data.py`,
  `build_new_pages.py`, `site_chrome.py` and `build_i18n.py`;
- private checkup report: `tools/leads_report.py`.

The Worker stores counters only. It never reads or stores IP addresses,
user-agent strings, form values or raw events. Its accepted `ref` field is
sanitized by the browser and discarded by the Worker. Worker deployment
changes Cloudflare account state and therefore requires owner approval.
Acceptance events use the reserved `/**test**/` page and separate `test:d:` KV
prefix. `/stats` and `tools/leads_report.py` exclude those counters by default;
`includeTests=1` is for explicit acceptance inspection only. To exercise the
real production UI without polluting operational totals, append
`?icm-leads-test=1` to the page URL; the browser payload then uses the reserved
test page while still following the normal delegated event path.

Local verification:

```bash
node --test worker/leads/worker.test.mjs
python3 tools/leads_report.py --help
python3 scripts/build/validate_seo.py
```

After the owner has provisioned the Worker secret, place the report credentials
in gitignored `.secrets/leads.env` as documented in `worker/leads/README.md`,
then run:

```bash
python3 tools/leads_report.py
```

The report writes `data/leads/<date>_leads.json` locally and prints the 7/28-day
type totals, top pages and language breakdown. Those JSON snapshots are
gitignored operational data.

## General Hub And Service Workflow

Approved hub source SHA-256 values are enforced by `EXPECTED_SOURCE_SHA256` in
`build_service_custom_hubs.py`:

| Source | SHA-256 |
|---|---|
| `service_hub_copy_4lang.md` | `95c584b5770659c04a90e462e2f120938caafb7a19c3030a21ac95fbd08b21bb` |
| `custom_hub_copy_4lang.md` | `10790be1dab936791dd01b47bcfa9c3f1c73e12cc495275d2195a025a14f4292` |
| `parts_hub_copy_4lang.md` | `86687081e07eb74377e9d15aa0c81aca3a2beec138dfc7677ebb4ace5272538e` |
| `upgrades_hub_copy_4lang.md` | `bc92baf500066b095fb2dae6c58d014572f1eb8fde0297fa5e7d6c25895fe727` |
| `fuel_system_copy_4lang.md` | `8d4fbb1bf4d027d72d583d41e2d9a3f83a8227d97b79667fc9f0a037c0f4c6b2` |

Fuel System uses the existing service hero when no approved separate image is
supplied. Optional video/poster assets are uploaded to the existing media host
outside Git, then checked for HTTP 200 before enabling the hub's `video` config.
Probe the published file for actual dimensions/duration and record its upload
time. The page-family generator remains the same; no extra build command is
required. Media preparation and source/output hashes belong in the task report.


After changing a maintained general hub, inspection or tyre-service source:

```bash
node scripts/build/extract_i18n.js
python3 scripts/build/build_new_pages.py
python3 scripts/build/build_pre_purchase_inspection.py
python3 scripts/build/build_tyre_service.py
python3 scripts/build/build_service_custom_hubs.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/enhance_money_pages.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/add_image_dims.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_service_custom_hubs.py
python3 scripts/build/validate_seo.py
```

Run only the owned generator(s) when a narrower task explicitly requires
unchanged sibling output, but retain every downstream shared step.

## Expat Hub Workflow

```bash
node scripts/build/extract_i18n.js
python3 scripts/build/build_new_pages.py
python3 scripts/build/build_pre_purchase_inspection.py
python3 scripts/build/build_expat_hub.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/enhance_money_pages.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/add_image_dims.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_seo.py
```

If the expat hero source changed, run this before the page sequence:

```bash
python3 scripts/build/optimize_hero_images.py photos/services/english-speaking-motorcycle-workshop-main.jpg
```

## Brand Page Workflow

Set `SLUG` to an entry in `BRAND_CONFIG`. A new brand also requires approved
localized source data, a nav label when needed, registry membership and hero
media. Public directories follow the sitemap registry automatically.

Wave 2 metadata and FAQ copy are read from
`content/brand_pages_w2_copy_4lang.md`; its parser enforces the approved
SHA-256. `BRAND_PRICING` maps each page to stable group, valve-row and
brand-card IDs in `pricing_data.py`. When those canonical records change,
build Pricing first (including PDFs on macOS), then build the brand family so
the pages cannot retain an earlier price.

```bash
SLUG=harley-service
node scripts/build/extract_i18n.js
python3 scripts/build/build_pricing.py
python3 scripts/build/build_pricing_pdfs.py
python3 scripts/build/optimize_hero_images.py "$SLUG"
python3 scripts/build/build_brand_pages.py
python3 scripts/build/build_new_pages.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/enhance_money_pages.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_brand_pages.py "$SLUG"
python3 scripts/build/validate_seo.py
```

Skip the optimizer when the hero source did not change.

## Harley Hub Workflow

```bash
node scripts/build/extract_i18n.js
python3 scripts/build/build_brand_pages.py
python3 scripts/build/build_blog.py
python3 scripts/build/build_harley_hub.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_harley_hub.py
python3 scripts/build/validate_brand_pages.py harley-service
python3 scripts/build/validate_seo.py
```

If a Harley hero source changed, run the optimizer for that exact source path
before the page sequence.

## Authorized Dealer Workflow

The hub and priced C-Way catalog remain in `authorized_dealer_data.py`.
Copy-driven partners register in `COPY_DEALER_PAGES` and use `dealer_copy.py` plus
the same generator. New page copy is rendered directly in all four languages;
new hub-card description keys also survive the hub's generic i18n pass.

| Approved partner source | SHA-256 |
|---|---|
| `content/dcf_dealer_copy_4lang.md` | `4ca8c646e5045bd1a9aee4702c446b693160462762183ed77a55625c6f08082b` |

Import an owner-approved image once; use the supplied source path:

```bash
python3 scripts/build/import_dealer_images.py dcf-performance /path/to/dcf_HERO.jpg
```

The shared project encoder writes registered widths in AVIF/WebP/JPEG under
`photos/authorized-dealer/` and a source/output hash manifest. Portrait ratio is
preserved, orientation normalized, EXIF removed. Media import is intentionally
outside Full Safe Rebuild; the source image must be supplied again to re-encode.
The hero AVIF preload and picture share identical `srcset`/`sizes`; the hub uses
768 px. Never copy the older C-Way viewport-only preloads for a new picture.

The supplied Markdown has four intentional trailing spaces in WhatsApp fields.
A path-specific `.gitattributes` whitespace rule preserves its exact approved
bytes; it does not exempt other files. Runtime values trim surrounding spaces.


```bash
node scripts/build/extract_i18n.js
python3 scripts/build/build_authorized_dealer.py
python3 scripts/build/build_new_pages.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_authorized_dealer.py
python3 scripts/build/validate_seo.py
```

If the hub hero changed:

```bash
python3 scripts/build/optimize_hero_images.py photos/authorized-dealer-main-1600.jpg
```

## Blog Workflow

```bash
python3 scripts/build/build_blog.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_seo.py
python3 scripts/build/validate_w4_routing.py
```

New media must be processed and registered in `blog_data.py` before this
sequence. Binary image preparation is an explicit source-media task.

Every `BLOG_POSTS` entry must also appear exactly once in the related-services
mapping parsed from `content/w4_routing_copy_4lang.md`, with exactly three
known registry targets. Missing coverage is a build error. The common renderer
places those cards after FAQ and before the CTA; do not patch generated Blog
HTML. Wave 4 also applies the approved `modifiedISO` after both literal and
Markdown-backed post loaders have populated `BLOG_POSTS`. The same post-load
step makes every article's author and publisher `#business` reference resolve
to a complete `LocalBusiness` node; `validate_w4_routing.py` guards that schema
contract as well as the visible routing block.

## News Workflow

| Approved News source | SHA-256 |
|---|---|
| `content/workshop_bbq_party_news_4lang.md` | `e6f7f3745c53b704832aad44e1a2bebbd1f9dc6c71f749360fb5df9cf6e76a16` |
| `content/spaniard_news_4lang.md` | `49aa8aeb58990720fbd3daf26014bcc6c579642f81bc15055d4959dad6053714` |
| `content/dcf_dealer_news_4lang.md` | `1421651ee33ec8eb1f0664ca470235ec1b185ce44568bd4ef237ae8d174c5f94` |

The common parser permits no gallery slot. When omitted, register no gallery
fields; the generated article has no gallery copy keys, block or images.
Ordinary media imports may contain a hero alone. To reuse existing media,
register `imageBase` and `heroWidths`; DCF News reuses its dealer variants with
no import command and no new binary assets. Gallery-bearing articles retain
the required placement after section two.

For a registered article with supplied hero and gallery sources, import the
media first. The importer reads filenames, order and dimensions from
`NEWS_ARTICLES`, creates the maintained responsive AVIF/WebP/JPEG candidates,
and never edits generated HTML directly:

```bash
python3 scripts/build/import_news_images.py \
  workshop-bbq-party-august-2026 \
  "/absolute/path/to/source-media"
```

For an article with `projectMedia`, import the project once instead; the News
renderer reuses those files and reads their dimensions. For example:

```bash
python3 scripts/build/import_project_images.py spaniard "/absolute/path/to/source-media"
```

Then run the canonical generated-page sequence:

```bash
python3 scripts/build/build_news.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_seo.py
```

New article content, media and `NEWS_ARTICLES` data must exist before this
sequence. Source-backed multilingual copy belongs in
`scripts/build/content/`; preserve the supplied file byte-for-byte and parse
placeholders into maintained renderer elements.

After the sequence, run `python3 scripts/build/validate_news.py` for complete
approved-source copy, gallery and related-card checks.

## Project Workflow

For a project registered in `PROJECT_CONFIGS` (the generator always refreshes
the complete registered project family and localized redirect set):

```bash
SLUG=<project-slug>
python3 scripts/build/build_project_pages.py
python3 scripts/build/build_new_pages.py
python3 scripts/build/build_harley_hub.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_project_pages.py "$SLUG"
python3 scripts/build/validate_w4_routing.py
python3 scripts/build/validate_seo.py
```

For new approved source photos, import media before rendering:

```bash
SLUG=<project-slug>
SOURCE_DIR='/absolute/path/to/approved/project/photos'
python3 scripts/build/import_project_images.py "$SLUG" "$SOURCE_DIR"
```

The importer always writes AVIF and WebP variants. It also writes JPEG
fallbacks when the project config enables `jpeg_fallback`. Binary media remains
outside the Full Safe Rebuild and must be reviewed and committed with the
approved source-media task.

For an optional exhibition split registered in `PROJECT_EXHIBITION_MEDIA`,
optimize its one approved source photo before rendering:

```bash
SLUG=<registered-project-slug>
SOURCE_IMAGE='/absolute/path/to/approved/exhibition-photo.jpg'
python3 scripts/build/optimize_project_exhibition_images.py "$SLUG" "$SOURCE_IMAGE"
```

The exhibition optimizer always writes the registered responsive widths in
AVIF, WebP and JPEG. Like other binary media tools, it stays outside the Full
Safe Rebuild to avoid codec-version churn.

Migrated project hero optimization uses the explicit source path accepted by
`optimize_hero_images.py`. Do not run all binary optimizers during an idle
rebuild.

The 10 legacy projects keep frozen localized `main_html`. Their four generic
related rows (`/projects/`, `/custom/`, `/community/`, `/contact/`) are replaced
at render time from the combined Wave 3 + Wave 4 description registry; update
the 40 `visible_text_sha256` pins after an approved registry-copy change.

## Stage Workflow

`stage_pages_data.py` is the only page registry. Each entry supplies its approved
source/checksum, price IDs, image widths, navigation/footer labels and a discovery
name. `stage_copy.py` checks the complete four-language, thirteen-section contract
before rendering, including the localized `Schema name` field. Catalogue-only
separators are removed only where their parts become separate visual lines;
copy parity checks compare those exact parts. `pricing_data.resolve_stage_prices` rejects a currency amount
that differs from the shared pricing IDs, then emits the registered value.
Stage pages render directly; do not add them to generic `MAIN_PAGES`.

| Approved input | SHA-256 |
|---|---|
| `content/stage1_copy_4lang.md` | `c24a158577037c7d3604772950aac573d47dff9307f88a256dd47b56a869fda6` |
| `content/stage1_integrations_4lang.md` | `96ca56e284774ac80837f72ab7fb854f951760844351c8e25cf31312df07f5a8` |
| `content/stage1_news_4lang.md` | `1e1e728c0be79fd34f3513d7561473cea025d28a4d79dee48d7e4bf4006ea9c8` |

For a changed approved hero only:

```bash
python3 scripts/build/import_dealer_images.py --family stage stage-1 \
  "/absolute/path/to/stage1-hero_source.jpg"
```

The existing encoder rejects upscaling, validates a registered source checksum
and records output dimensions, sizes and SHA-256. Binary imports are outside
Full Safe Rebuild. Copy approved catalogues byte-identically; the four existing
service price lists remain generated by `build_pricing_pdfs.py`.

Run **Full Safe Rebuild** including its release gate. It includes
Stage and all affected news/pricing/dealer/contextual generators. Verify header
widths 1200/1280/1366/1440/1536/1920 in every language and Stage at 360/768/1280.
Stage labels are added to `i18n.json` by the extractor from the registry; the
runtime group label stays in `assets/main.js`. The registry also supplies
sitemap paths, localized-link paths, llms names and Pages artifact directories.

## Pricing Workflow

This workflow requires the macOS fonts listed under **Environment**.

```bash
python3 scripts/build/build_pricing.py
python3 scripts/build/build_pricing_pdfs.py
python3 scripts/build/nav_patch.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_seo.py
```

## Discovery Index Workflow

Do not hand-edit `llms.txt`.

```bash
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
python3 scripts/build/validate_seo.py
```

## Reviews Workflow

This calls the public Reviews Worker and requires outbound network access.

```bash
python3 scripts/build/build_reviews_schema.py
python3 scripts/build/build_sitemap.py
bash scripts/build/verify_site.sh
```

Expected source ownership:

- aggregate rating/count: Worker response saved to
  `assets/reviews-snapshot.json`;
- visible cards and JSON-LD reviews: `assets/reviews-curated.json` according to
  `displayCount`;
- all commercial rating hooks and their inline translations: `trust_strip.py`
  refreshes them from the same snapshot without regenerating unrelated copy.

Use `--offline` to reproduce the rendering from the existing snapshot. A live
refresh ignores timestamp-only Worker changes, rejects invalid aggregate
values, rebuilds sitemap content dates, and validates before committing. The
scheduled workflow stages the snapshot, changed HTML and sitemap together; it
passes the resulting commit to Pages. Never publish a snapshot independently
of its visible and structured consumers.

An unchanged Worker response and curated source should leave tracked output
unchanged. The scheduled automation is defined in
`.github/workflows/reviews-refresh.yml`. It pushes only changed tracked review
output. Its `committed` job output conditionally calls the reusable Pages
workflow only after a commit was pushed. A no-change refresh skips that job,
creates no Pages run and cannot interrupt an in-progress deployment.

## Focused CSS Hero Validation

```bash
python3 scripts/build/validate_seo.py --check-css-hero-preloads
```

## Focused Blog Picture Hero Validation

```bash
python3 scripts/build/validate_seo.py --check-picture-hero-preloads
```

This mode requires one responsive AVIF preload per Blog article hero, exact
`imagesrcset`/`imagesizes` parity with the rendered AVIF source, one
`fetchpriority="high"` element, no high-priority lazy image, and matching
candidate selection at 390px/DPR3, 390px/DPR2, 768px/DPR2, 1280px/DPR1 and
1440px/DPR1.

## Focused Project Navigation Validation

```bash
python3 scripts/build/validate_seo.py --check-project-navigation
```

This mode requires every project in `new_pages_data.py` `PROJECT_TILES` to
appear in that exact order in both the desktop and mobile project menus on
every sitemap page, with the URL localized to the page language.

## Dates And Cache-Bust

`build_sitemap.py` uses explicit article dates and semantic Git history. It
must not stamp unchanged pages with build time. Structured-data publication
and modification dates follow the same rule.

Asset references use `?v=YYYYMMDDx`. Current values live only in
`docs/PROJECT_STATE.md`. A changed asset requires a new value everywhere that
asset is referenced; an unchanged asset retains its value.
