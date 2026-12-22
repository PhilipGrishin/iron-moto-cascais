# Iron Custom Motors Website: Project State

Last updated: 2026-12-22

This is the only documentation file that owns current inventories, counts,
deployed public identifiers and cache-bust values. Operating rules live in
`AGENTS.md`; page ownership lives in `docs/CONTENT_TYPES.md`; commands live in
`scripts/build/README.md`.

## Status And Evidence

- **Deployed and production-verified, 2026-12-22.** Codex workflow release
  `3a99e228` passed a clean full-history rebuild, independent review and
  [Pages run 50998656311](https://github.com/PhilipGrishin/iron-moto-cascais/actions/runs/50998656311).
  Deployment `8750686560` identified that same revision. All 1,678 public
  files were preserved. The hosted check matched 16 responses, the full
  local comparison matched 301 and a separate normal-URL check matched 12.
  See the [audit and release record](reports/CODEX_WORKFLOW_2026_12_22.md).

- **Confirmed, 2026-12-22.** The owner moved website work to a single Codex
  conversation. Follow [AGENTS.md](../AGENTS.md). Local main was five automatic
  refresh commits behind and was fast-forwarded from `6f4aaef8` to `c1319787`.
  Reviews run `50835565045` checked out that new SHA in the deployment job.
  The parent run's SHA was the previous commit. A fresh comparison against
  `c1319787` matched all 281 HTML files and 20 runtime, discovery and PDF files.
  Last verified production sitemap SHA-256, 2026-12-22:
  `6adfaa8d7f4298a0a8bae5d4f8f552976cd11fb018a87cefa1e3f4fcb9363d4f`.
  These are dated observations. Verify against Git, the deployed artifact
  and the snapshot after each automated refresh.

- S-STAGE1-FIX, **deployed and production-verified**, 2026-11-11. Baseline
  `abd63a24` confirmed; implementation `de166847`, final artifact `12691a8e`,
  Pages run `43070939235`. Discovery summary/order, Stage presentation/localized
  schema, approved link headings, trust spacing and stale brand translations
  are corrected. Full rebuild, release validators, 28 responsive cases,
  20 final phone cases and the exact allowed-scope comparison passed. A clean
  checkout of the final artifact in the full-history clone reproduces with
  empty Git status. All 268 public pages and 26 files matched production;
  eight live responsive cases passed.
  See [delivery record](reports/S_STAGE1_FIX_REPORT.md).

- S-STAGE1 / S-STAGE1-NAV, **deployed and production-verified**, 2026-11-11:
  implementation `c7fbbb5c`, published artifact `4ddabb8b`, Pages run
  `43061911928`. Approved Stage/News content, shared pricing/PDF and DCF updates
  are live in four languages. Stage replaces Authorized Dealer in the eight-item
  header; dealer pages remain footer/contextual-only and indexable. Fresh
  full-history clone Full Safe Rebuild and the release gate passed with empty
  Git status. All 268 public pages and 26 assets matched production, local and
  live responsive checks passed, and both PT Google Rich Results tests passed.
  See [delivery record](reports/S_STAGE1_REPORT.md).
- Historical S-STAGE1-FIX production `sitemap.xml` SHA-256, 2026-11-11:
  `b0fafd3a3150a203b6edf2a62df47eec69a250be1438e1ea75d15b5dd9bf0212`.

- N-DCF, **deployed and production-verified**, 2026-11-01: implementation
  `cadd1a5a`, Pages run `41352957214`. Approved dealership announcement is live
  in four languages and first on every News hub. Gallery is optional; existing
  dealer photos are reused without added media. Previous articles/home pages
  are byte-identical. Clean-clone Full Safe Rebuild, every release validator,
  all public-page/file comparisons, responsive checks and PT Rich Results
  passed (four valid items). See [delivery record](reports/N_DCF_REPORT.md).

- D-DCF, **deployed and production-verified**, 2026-11-01: implementation
  `5d01bd43`, Pages run `41347446338`. Second Authorized Dealer partner and
  approved hub/menu/Upgrades integrations are live in four languages.
  Full Safe Rebuild of the exact commit in a fresh full-history clone left
  empty Git status. All public pages and checked assets matched; responsive
  browser checks and PT Google Rich Results passed (three valid items).
  See [delivery record](reports/D_DCF_REPORT.md).

- F-FUEL-FIX, **deployed and production-verified**, 2026-10-31:
  implementation `17871619`, Pages run `41239283490`; clean-clone Full Safe
  Rebuild and public acceptance passed.
  Owner-approved revision 3 changes the price wording on the four Fuel System
  pages only. Source SHA-256:
  `8d4fbb1bf4d027d72d583d41e2d9a3f83a8227d97b79667fc9f0a037c0f4c6b2`.
  Removal, refitting, synchronisation, kits and parts are quoted separately;
  this page family no longer names an hourly rate. Other published prices are
  unchanged. See the [delivery record](reports/F_FUEL_FIX_REPORT.md).
- F-FUEL, **deployed and production-verified**, 2026-10-31: implementation
  `3d890157`, Pages run `41237540946`. Four approved service pages and the
  three requested link integrations are live. The process video and poster
  are uploaded to the existing media host. Full Safe Rebuild in a clean
  full-history clone left empty Git status. All sitemap pages plus four utility
  pages matched production; media, responsive playback and Google Rich Results
  checks passed. See the [delivery record](reports/F_FUEL_REPORT.md).
- Historical N-DCF production `sitemap.xml` SHA-256, 2026-11-01:
  `abf2e63b9709fa95974da6776c15e2bb1b34ef2192b59c7e6b9c5b7537ff24c8`.

- P-SPANIARD, **deployed and production-verified**, 2026-10-28:
  implementation `a78463f1`, final site artifact `2b017d3a`, Pages runs
  `40775026013` and `40777040962`. The approved project and News delivery are
  registered in all languages with one shared photo set, catalog/hub/menu
  integrations and reciprocal links. All sitemap URLs and checked media/assets
  matched production; the four News schemas were rechecked after the targeted
  author correction. Full Safe Rebuild of the final artifact left the clean
  full-history clone unchanged. Both PT Rich Results tests found four valid
  items with no errors or warnings. See the
  [delivery record](reports/P_SPANIARD_REPORT.md).
- Historical P-SPANIARD production `sitemap.xml` SHA-256, 2026-10-28:
  `66f4cd6367539dd8f111c50fdb87b1454462d46efeceacae10b992b4e310fd99`.

- S-PRICE-VALVES-FROM, **deployed and production-verified** 2026-09-18:
  implementation/artifact `108684b3`, Pages run `35333451302`. Approved
  starting-price notation is consistent across Pricing, Service, six brand
  families and all downloadable pricing PDFs. Amounts are unchanged.
  Full Safe Rebuild passed in a fresh full-history clone with empty Git status;
  both copy-checksum failure tests passed. All sitemap URLs matched production,
  and both requested Google Rich Results tests found a valid Breadcrumb item
  without errors. FAQPage parity was verified separately because Google has
  retired FAQ rich results. See the [task report](reports/S_PRICE_VALVES_FROM_REPORT.md)
  for exact copy, PDF, scope and external-test evidence.
- Maintenance stabilization, **deployed and production-verified** 2026-09-18:
  implementation `67a014f6`, published artifact commit `ace048eb`, Pages run
  `35331757612`. Every review consumer is synchronized; both workflows validate
  before publication and Pages selects an exact commit. Full Safe Rebuild
  passed in a fresh full-history implementation clone with empty Git status.
- Production acceptance: every sitemap URL returned HTTP 200 and matched local
  main content, schema, canonical/hreflang and shared cache keys. Shared assets,
  snapshot and discovery files matched byte-for-byte. Responsive/browser checks
  and the old-domain The First redirect passed. Reviews run `35331761980`
  passed with no changes and correctly skipped deployment.
- [Stabilization evidence](reports/STABILIZATION_2026_09_18.md) records checks
  and limits. The initial audit's failed gates are corrected;
  [the readiness audit](reports/MAINTENANCE_READINESS_2026_09_18.md) remains
  historical evidence. Private intake originals were preserved.
- S-PRICE-VALVES-FROM historical sitemap SHA-256 (2026-09-18):
  `30bba88f734b189177f0d54f9b558e8d0f0f491829b40434d8141fc5ab3a5492`.
- Historical delivery evidence below remains dated evidence, not a claim that
  the current checkout passes every release gate.
- Status: **confirmed** for the deployed site and both Worker services.
- Evidence date: 2026-09-07 (Europe/Lisbon).
- Repository evidence: S-REBUILD-W4b implementation commit `ff7c7e11`,
  S-REBUILD-W4 implementation commits `e72c6827` and
  `34c3cf94`, documentation commit `8db59642`,
  S-REBUILD-W3 implementation commit `49e80dfc` and
  documentation commit `207e0638`,
  S-REBUILD-W2 implementation commit `5074ef71`,
  S-REBUILD-W1 implementation commit `42c51732`,
  A-MEASURE commits `fae3a7ce`, `173d62e1` and
  `a286b68a`, M-REPO commits `88a44503` and `599a0429`, automated
  review-snapshot refresh commit `6f28a412`, N-BBQ implementation commit
  `f4d4dd07` and merged deployment state `93b4f460`, the automated
  review-snapshot refresh commit
  `1e2e9e6c`, F-HASH implementation commit `5c010b49`,
  B-TAPE implementation commit `6c24e8ef`,
  V-UPLOADDATE implementation commit `39e44293`, R9
  implementation commit `800c4c68`, the automated
  review-snapshot refresh commit `7e834826`, B-TUBELESS implementation commit
  `fb4429e9` and schema
  resolution follow-up commit `44e202ee`,
  P-THE-FIRST implementation commit `06e04fff`,
  P-FETISH implementation commit `a0da49fd`, CWAY-VAT
  size follow-up commit `8447160b`, CWAY-VAT
  implementation commit `560e3891`, EXPO-V2
  implementation commit `aa23075c`, NAV+EXPO
  implementation commit `6a2bdff7`, P-COCKTAIL implementation commit
  `e3ef595c`, the earlier C8 implementation commits `ce25a7c2` and `f42fb5d0`,
  and C8-FIX implementation commit `52316a26`.
- Inventory method: import the maintained Python registries, parse
  `sitemap.xml`, and enumerate tracked `*.html` files.
- Cache-bust method: scan asset references in every sitemap HTML file.
- Production evidence: S-REBUILD-W4b GitHub Pages workflow `34163554738`, HTTP
  200 and exact approved eyebrow checks on all four home URLs, byte-identical
  production `assets/main.js` and `sitemap.xml`, and an interactive runtime
  language-switch check through EN, PT, RU, UK and back to EN. S-REBUILD-W4
  GitHub Pages workflow `34156212818`, HTTP
  200 and repository-identical semantic `<main>` checks on all 80 changed
  pages, responsive 390/1440 checks on the requested legacy and Markdown Blog
  posts, byte-identical production sitemap/runtime assets, and clean Google
  Rich Results reports `ytzdF9NkdYzEEnOGOeDxzg` and
  `12zZKdQMzlR8nJzSpDmEIg`; S-REBUILD-W3 GitHub Pages workflow `34102070677`, HTTP
  200 and source-identical semantic `<main>` checks on all 52 commercial pages,
  byte-identical production `sitemap.xml`, `llms.txt` and `assets/main.js`, and
  responsive 390/1440 checks of Portuguese Parts and English Upgrades. Google
  Rich Results results `4IymClRwww4t0XIblH-KhA` and
  `_KC6wtVpYg5Rtd3WR7WZzg` each reported three valid supported items and no
  errors. S-REBUILD-W2 GitHub Pages workflow `34094429593`,
  HTTP 200 checks on all 32 affected Brand/Pricing URLs, byte-identical
  production `sitemap.xml` and `llms.txt`, and responsive browser inspection
  of the Portuguese Honda page. Google Rich Results results
  `edxtmTQwzBGiuqLZrCBsPA` for EN Harley and
  `1RENYeQWSHdJdTHDuVFNTA` for PT Honda each reported one valid Breadcrumb
  item and no errors. Cloudflare's production edge rewrites the public contact
  email for browser-side obfuscation; normalized source comparison found no
  other repository/production HTML difference. S-REBUILD-W1 GitHub Pages
  workflow `34060700603`,
  cache-bypass checks on all eight rebuilt Service/Custom hubs, four Pricing
  pages, four tyre-service pages, `llms.txt` and `sitemap.xml`; responsive
  browser checks at 390 px and 1440 px found zero document overflow and one
  responsive CSS hero candidate. Google Rich Results results
  `ICpuxGmwcmItgg35JinkCg` for EN Service and
  `xR2ntFNq3QrtmJfydF3OeA` for PT Custom each reported three valid items and
  no errors. A-MEASURE GitHub Pages workflows `33665877221` and
  `33666134112`, production HTTP checks on all four noindex thank-you pages,
  all four localized contact forms, the shared JavaScript and `sitemap.xml`,
  and browser checks of all four event types and all four WhatsApp languages.
  The first Pages run exposed a missing root `thank-you` directory in the
  artifact allowlist; commit `a286b68a` corrected it and the second run
  deployed all four utility pages. N-BBQ GitHub Pages workflow `32704971695`,
  cache-bypass checks on all four new News pages, the four News hubs, the
  twelve existing News articles, `llms.txt` and `sitemap.xml`; responsive
  browser checks at 390 px and 1440 px found no document overflow and selected
  the 768 AVIF and 1920 AVIF CSS hero candidates respectively. Google Rich
  Results result `YVVmMMh-Ri99Utdpst9nbA` detected four valid items, including
  valid Article, Breadcrumb and Local business items. F-HASH GitHub Pages
  workflow `32566489805`,
  cache-bypass checks on all 120 pages that contain the lead form and the
  production sitemap; every deployed FormSubmit action uses the activated
  private alias, none exposes an email address, and the complete normalized
  form markup matches the repository. B-TAPE GitHub Pages workflow `31874899365`,
  cache-bypass checks on the four new Blog pages, four Blog hubs, four
  reciprocal tubeless-conversion pages, `llms.txt` and `sitemap.xml`; the
  self-hosted portrait MP4 and poster returned HTTP 200, and browser resource
  inventories at 390 px and 1440 px contained one responsive hero and the
  poster but no MP4 before interaction. V-UPLOADDATE GitHub Pages workflow
  `31781405314`,
  cache-bypass schema checks on all 12 affected Blog pages and the production
  sitemap; R9 GitHub Pages workflow `31390002213`, cache-bypass
  checks on all four home pages, `assets/reviews-curated.json` and
  `sitemap.xml`; B-TUBELESS GitHub Pages workflow `31306394300`,
  cache-bypass checks on the four article pages, four Blog hubs, four pricing
  pages, four tyre-service pages, `llms.txt` and `sitemap.xml`; both media
  endpoints returned HTTP 200 and the production article graphs resolve
  publisher `@id` to the complete `LocalBusiness` entity. Earlier completed
  evidence includes P-THE-FIRST GitHub Pages workflow `30883611614`,
  cache-bypass checks on the four The First pages, all twelve integration
  pages, eight reciprocal Cocktail/Fetish pages, `llms.txt` and `sitemap.xml`;
  P-FETISH GitHub Pages workflow `30852768505`,
  cache-bypass checks on the four Fetish pages, all twelve integration pages,
  reciprocal Cocktail links, `llms.txt` and `sitemap.xml`; CWAY-VAT size
  follow-up workflow `30716569527`,
  CWAY-VAT GitHub Pages workflow `30715488709`,
  cache-bypass checks on all four C-Way pages and the production sitemap,
  EXPO-V2 GitHub Pages workflow `30713880464`,
  cache-bypass checks on all 12 exhibition pages and four project listings,
  byte-identical production project CSS and sitemap, and Google Rich Results
  result `QtK8FJYbOvDZFu-k-TWBng` with four valid items, no errors and no
  warnings. Earlier evidence remains in the task reports and changelog.
- Reproducibility evidence: the documented Full Safe Rebuild, including all
  four PDF outputs and every validator family, passed in a fresh clone of
  S-REBUILD-W4 schema-closure commit `34c3cf94`, leaving empty
  `git status --short`; verified 2026-09-07. The previous documentation recorded
  the following `sitemap.xml` SHA-256 as current:
  `d307cbc83053f44b22875d42362796d91d85c8a582fc9467c462574bf6c8d406`.
  The earlier repository audit baseline was documentation commit `d08a3297`.
  Correction, 2026-09-18: the preceding SHA-256 was stale as a current-state
  claim. Local, upstream and cache-bypassed production `sitemap.xml` at the audit baseline all
  had SHA-256
  `3d5e96e1f0cbf94c2cb44c05d92db04e8acbb6a4b73a873d9841a1a287d7796f`.
  The clean-rebuild evidence above applies to its historical commit only;
  the subsequent stabilization corrects that drift as recorded above.
- A-MEASURE evidence: the owner authorized Cloudflare deployment and completed
  Wrangler OAuth for the Vg account on 2026-09-02. `icm-leads` is deployed with
  its KV binding and private stats secret. Production acceptance exercised all
  four event types through the live client and stored them only under the
  reserved `/**test**/` page; ordinary stats and `tools/leads_report.py`
  excluded them. No-token stats returned 401, both production origins passed
  CORS preflight, and a foreign origin returned 403 without an allow-origin
  header. One owner-confirmed FormSubmit request labeled
  `TEST A-MEASURE — ignore` redirected to `/thank-you/`. `icm-reviews` was
  redeployed from the repository and returned 200 with the correct CORS header
  for both production and the current GitHub Pages preview origin. The static
  production review widget remained operational with its checked-in snapshot
  and nine curated cards.

## Repository And Production

| Item | Current value |
|---|---|
| Production | `https://ironcustommotors.com/` |
| Repository | `https://github.com/PhilipGrishin/iron-moto-cascais` |
| Git remote | `https://github.com/PhilipGrishin/iron-moto-cascais.git` |
| Production branch | `main` |
| Hosting | GitHub Pages, checked-in static output |
| DNS/CDN | Cloudflare |
| Server-side framework | None |
| CMS | None |

Normal pushes to `main` trigger `.github/workflows/pages.yml`. The Reviews job
calls the same workflow with its newly committed revision. GitHub validates
and packages checked-in output. The former claim that the whole repository
root was published was inaccurate. Only the public artifact is uploaded.
The repository was transferred to the owner's `PhilipGrishin` account on
2026-08-24. The owner confirmed that the domain, DNS and GitHub Pages settings
were reconfigured for the new repository and verified in production. The old
repository URL currently redirects, but it is not a supported canonical URL.

## Current Inventory

| Inventory | Current value | Canonical evidence |
|---|---:|---|
| Supported languages | 4 | `build_sitemap.py` `LANGS` |
| English path patterns | 66 | `build_sitemap.py` `PAGES` |
| Indexable sitemap URLs | 264 | parsed `sitemap.xml` `<url>` entries |
| HTML files | 281 | tracked `*.html` inventory |
| Indexable HTML files | 264 | sitemap-to-file resolution |
| Non-indexed HTML files | 17 | `404.html`, 12 localized project redirect stubs and 4 `thank-you` pages |
| Sitemap lastmod tags | 264 | parsed `sitemap.xml` |
| Unique sitemap lastmod values | 70 | parsed sitemap, 2026-11-11; S-STAGE1: 8 new URLs, 24 changed dates, 232 unchanged |
| Registered brand service pages | 7 | `BRAND_ORDER` / `BRAND_CONFIG` |
| Project detail pages | 15 | `PROJECT_TILES` |
| Data-driven project definitions | 15 | `PROJECT_CONFIGS` |
| Blog posts | 9 | `BLOG_POSTS` |
| News articles | 7 | `NEWS_ARTICLES` |
| Approved-source News articles | 4 | `NEWS_ARTICLES[*].sourceBacked` |
| Harley Hub English page patterns | 3 | `harley_hub_data.py` `PAGE_CONFIG` |
| Generated general/utility localized entries | 7 | `build_new_pages.py` / `new_pages_data.py` |
| Stage English page patterns | 1 | `STAGE_PAGES` |
| Authorized Dealer English page patterns | 3 | `build_authorized_dealer.py` |
| Legal English page patterns | 3 | `LEGAL_PAGES` |

Language roots:

- English: `/`
- Portuguese: `/pt/`
- Russian: `/ru/`
- Ukrainian: `/uk/`

The tyre-service family intentionally uses localized slugs. Read them from
`build_sitemap.py` `CUSTOM_LOCALIZED_PATHS`. The earlier `LANG_PATHS` reference
was incorrect (registry inspection, 2026-12-22).

Registry alignment on the evidence date:

| Registry | Entries | Relationship |
|---|---:|---|
| `build_sitemap.py` `PAGES` | 66 | canonical English indexable paths |
| `localize_internal_links.py` `LOCALIZED_PATHS` | 66 | matches `PAGES` after normalization |
| `build_i18n.py` `MAIN_PAGES` | 34 | English sources localized by the generic i18n flow |
| `project_pages_data.py` `PROJECT_CONFIGS` | 15 | project details rendered directly in four languages |

There is no active `EN_PAGES` registry. The canonical English page registry is
`build_sitemap.py` `PAGES`.

## Current Cache-Bust Values

| Assets | Value | Scope |
|---|---|---|
| `assets/main.css`, `assets/main.js` | `20261111a` | every sitemap page |
| `assets/stage.css` | `20261111b` | Stage pages |
| `assets/projects.css` | `20260801a` | project detail pages |
| `assets/projects.js` | `20260710b` | project detail pages |

Different asset families may legally use different values. Each individual
asset must use one value site-wide. Change a value only when that asset changes.

## Current Page Families

### General And Commercial Pages

`/`, `/services/`, `/motorcycle-service/`, `/fuel-system-service/`, `/parts/`,
`/upgrades-tuning/`, `/stage-1/`, `/custom/`, `/pre-purchase-inspection/`,
`/motorcycle-tyre-service/`, `/pricing/`, `/projects/`, `/about/`,
`/community/`, `/contact/`, `/faq/`,
`/english-speaking-motorcycle-workshop/`, `/authorized-dealer/`,
`/blog/`, `/news/`, `/privacy/`, `/cookies/`, and `/terms/`.

The expat workshop page is intentionally footer-only and contextual-link-only;
it is not a top-navigation item.

The Service, Custom, Parts, Upgrades and Fuel System pages are copy-driven four-language
families owned by
`scripts/build/content/service_hub_copy_4lang.md`,
`scripts/build/content/custom_hub_copy_4lang.md`,
`scripts/build/content/parts_hub_copy_4lang.md`,
`scripts/build/content/upgrades_hub_copy_4lang.md`,
`scripts/build/content/fuel_system_copy_4lang.md` and the shared
`build_service_custom_hubs.py` renderer. Their current pages use distinct
search-intent H1s, six source-matched FAQ items, localized lead CTAs and the
`Service`/`FAQPage`/`BreadcrumbList` graph. The Custom hub lists all 15
registered projects in `PROJECT_TILES` order. Parts and Upgrades no longer use
the legacy generic-i18n source path.

The checked Wave 3 and Wave 4 sources jointly own localized descriptions for
22 related targets; Wave 3 also owns the exact shared trust-strip labels. The
homepage uses Wave 4's distinct intent anchors for its four primary service
cards, tyre/PPI cards and Pricing CTA. Every registered Blog post has exactly
three mapped related-service cards and resolves its author/publisher
`#business` reference to one complete `LocalBusiness` entity. The 10 legacy
projects render their four generic related rows from the same registry. The
trust strip is present on 60 commercial pages: Stage, the five copy-driven hubs,
seven brand-service families, tyre service and pre-purchase inspection in four
languages. Its static rating is read from `assets/reviews-snapshot.json`;
`assets/main.js` updates the
`data-icm-rating` hook from the Reviews Worker and its existing 12-hour cache.
The homepage intentionally has no trust strip. Wave 3 also applies the approved
head trims to Contact, Services, pre-purchase inspection and the expat hub.

### Harley Hub

- `/harley/`
- `/harley-tuning/`
- `/harley-custom/`

The existing `/harley-service/` page is the independent service spoke. Blog
feed membership comes from `BLOG_POSTS[*].topics`.

### Brand Service Pages

The current ordered inventory is the brands registered in `BRAND_ORDER`.
These are independent workshop pages, not authorized motorcycle-brand dealer
pages.

All seven brands now use the checked Wave 2 source for localized metadata,
pricing introductions and appended FAQ copy. Their four-language pricing
sections sit between services and known failure patterns and resolve scheduled
maintenance, checklists, valve rows, brand-specific services and universal
workshop prices from `pricing_data.py` through `BRAND_PRICING`. The validator
protects the approved source checksum, monetary subset, title/meta limits,
section placement and visible/schema FAQ parity. The four Pricing HTML pages,
their `OfferCatalog` data and all four downloadable PDFs expose the same new
brand-specific services and Triumph / Royal Enfield valve row.

Valve-clearance amounts are now explicitly starting prices in all pricing
tables, the Service hub, six brand FAQs and BMW/Ducati metadata. The shared
pricing data also supplies all four regenerated PDFs. The approved delivery
and verification are recorded in the S-PRICE-VALVES-FROM report above.

### Authorized Dealer

- `/authorized-dealer/`
- `/authorized-dealer/c-way/`
- `/authorized-dealer/dcf-performance/`

This is a separate official parts/accessories and tuning-technology channel.
DCF-Performance uses checksum-approved Markdown and the generic copy-driven
partner contract; C-Way retains its priced catalog. The hub has two partner
cards. Authorized Dealer has no top-menu group; all twelve localized URLs
remain in sitemap and llms discovery. The approved source hashes live in the build README table.
 The C-Way page currently
contains 6 visible priced configurations and 6 matching `Product`/`Offer`
entities, with no partial duplicate products. Each visible configuration price
repeats the existing VAT-exclusion wording in the page language; the summary
price note and schema tax fields remain unchanged. The page-scoped suffix is
17 px in every language, approximately 31% larger than its original 13 px
release size.

### Projects

- `/projects/inspirium/`
- `/projects/beckman/`
- `/projects/unbreakable/`
- `/projects/quanta-r/`
- `/projects/burly/`
- `/projects/sturmvogel/`
- `/projects/geometric/`
- `/projects/joker/`
- `/projects/hellboy/`
- `/projects/true-religion/`
- `/projects/fighter/`
- `/projects/cocktail/`
- `/projects/fetish/`
- `/projects/the-first/`
- `/projects/spaniard/`

All 15 project details are data-driven and rendered through
`build_project_pages.py`. Fighter, Cocktail, Fetish, The First and Spaniard use approved
Markdown; the 10
migrated projects use the versioned localized source at
`content/projects/legacy_projects_4lang.json`. Generated project HTML contains
no `window.ICM_I18N_PAGE` copy block.

Sturmvogel, Beckman and Hell Boy are confirmed in the permanent workshop
exhibition beside the rider lounge. Their four-language project pages use the
registered responsive exhibition split: photo on the left and text on the
right at desktop widths, then photo above text on mobile. The media uses
dimensioned lazy AVIF/WebP with JPEG fallback and localized approved ALT text.
The Hell Boy listing year is `2025` in every language.

Localized noindex redirects, intentionally excluded from the sitemap:

- `/projects/nezlamniy/` -> `/projects/unbreakable/`
- `/projects/quanta/` -> `/projects/quanta-r/`
- `/proekty/first/` -> `/projects/the-first/` (previously omitted from this list)

The same redirect relationship exists under `/ru/`, `/uk/` and `/pt/`.

### Blog

- `/blog/revtech-110-oil-service-engine-gearbox-drive/`
- `/blog/motorcycle-brake-pad-replacement-cascais/`
- `/blog/front-fork-service-motorcycle-cascais/`
- `/blog/motorcycle-tyre-fitting-specialist-cascais/`
- `/blog/royal-enfield-bear-650-fork-oil-case-study/`
- `/blog/harley-davidson-full-service-done-right/`
- `/blog/royal-enfield-bear-650-scrambler-build/`
- `/blog/tubeless-conversion-spoked-wheels/`
- `/blog/tubeless-sealing-tape-failure/`

### News

- `/news/stage-1-ecu-remap-fixed-price/` (previously omitted from this list)
- `/news/dcf-performance-dealer-portugal/`
- `/news/spaniard-v-rod-2002-rebuild/`
- `/news/workshop-bbq-party-august-2026/`
- `/news/ericeira-kustom-fest-2026/`
- `/news/opens-new-workshop-in-cascais/`
- `/news/lisbon-motorcycle-film-fest-2026-beckman/`

## Current Delivery And Discovery State

- All 168 pages that contain the lead form submit to FormSubmit through the
  activated private action alias. No built HTML exposes the delivery inbox in
  a FormSubmit action, and the SEO validator enforces this contract across all
  built HTML files, including non-sitemap output. The 164 indexable form pages
  redirect to their language-local noindex `thank-you` page; those four utility
  pages contain the same shared modal and remain outside `sitemap.xml`.
  Correction, 2026-10-31: the previous 136/132 counts were stale. A complete
  HTML scan at baseline `acc06dce` found 148 total/144 indexable form pages;
  F-FUEL adds four. Existing 261 HTML files retain identical form markup.
  D-DCF adds four more on 2026-11-01; all 152 preceding form pages retain
  identical form markup, confirmed by the D-DCF scope audit.
  N-DCF adds four on 2026-11-01 and preserves all 156 preceding form pages.
  S-STAGE1 adds eight forms on 2026-11-11 and preserves the previous form
  markup, including utility forms. Scope evidence: the S-STAGE1 delivery report.
  Earlier scope evidence: `docs/reports/N_DCF_SCOPE.json`.
  Evidence: baseline-versus-working-tree BeautifulSoup comparison.
- A-MEASURE's checked-in client sends only four anonymous lead-intent types:
  `whatsapp`, `tel`, `form_submit` and `form_view`. The payload contains the
  query-free path, path-derived language and a sanitized referrer hostname;
  it contains no form values or browser identifiers. The new Worker stores KV
  counters only and does not read or store IP addresses or user-agent strings.
  The production Worker endpoint is deployed. Reserved `/**test**/` events use
  a separate `test:d:` KV prefix and are excluded from normal stats and checkup
  reports. Appending `?icm-leads-test=1` to a production page exercises the
  normal browser event path while assigning the reserved test page.
- The four home pages render 9 curated Google-review cards and the matching
  9 JSON-LD `Review` items from `assets/reviews-curated.json`. Their
  `AggregateRating` remains independently sourced from the Worker snapshot and
  is **confirmed on 2026-12-22** as `4.9` from `37` reviews. The checked-in
  snapshot at `c1319787`, public snapshot and live Worker agreed. The November
  total of 34 is historical. Check the snapshot for the current total.
  Correction, 2026-11-11: the previous current count of 31 was stale; the
  baseline automated refresh `8c760d83` contains 34. Verified from the checked-in
  snapshot; S-STAGE1 does not claim a new Worker or account check.
  Correction, 2026-10-28: the previous current-state claim of 29 was superseded
  by automated refresh `660c65b3` (2026-09-21). Verified by reading that commit
  and `assets/reviews-snapshot.json`; P-SPANIARD does not refresh reviews or
  claim a new live Worker/account check.
  The local checkout was synchronized before stabilization; it no longer has
  the older `5.0` from `26` aggregate.
  All 60 commercial trust strips and their runtime translations now derive
  from the same snapshot. The earlier audit documented stale deployed strips;
  the repaired refresh pipeline prevents independent snapshot publication.
  Historical correction recorded 2026-09-08:
  the previous documentation count of 25 was stale; the checked-in snapshot,
  production snapshot, live Reviews Worker and authenticated Google Business
  Profile each confirmed 26 during the audit. This was a documentation
  correction, not a new review-snapshot deployment. The curated source SHA-256 is
  `aaad7c6c40839b4174653524fcc7749e17714792b033b861e011d57cdf708190`.
- Every sitemap page has canonical, mutual hreflang and Schema.org JSON-LD with
  at least `BreadcrumbList`.
- All 48 `VideoObject` entities across sitemap pages have a non-empty
  `uploadDate`. The SEO validator checks this required field recursively in
  every JSON-LD graph.
- Every sitemap page has an early hero discovery hint.
- CSS-background heroes use matching responsive preload/background candidates
  at the maintained viewport boundaries.
- Blog article `<picture>` heroes use one AVIF preload whose `imagesrcset` and
  `imagesizes` mirror the rendered AVIF source; the hero `<img>` is the only
  `fetchpriority="high"` element on those pages.
- The tubeless-conversion video article keeps the self-hosted MP4 out of the
  initial request graph: its poster is visible immediately and the MP4 source
  is attached only on the first player click. Its visible price, the four
  pricing pages, `OfferCatalog` entries and four generated PDFs all state
  `100 EUR` per wheel.
- Fuel System uses the shared deferred player between sections 04 and 05.
  Its MP4 and poster are served by the existing `icm-media` R2 bucket at
  `https://media.ironcustommotors.com/`. Media hashes and actual publication
  timestamps are recorded in the F-FUEL delivery evidence.
- The sealing-tape failure case uses the same deferred self-hosted media
  contract with a centered portrait `9 / 16` player. The four new pages have
  five localized FAQ items, and the preceding tubeless-conversion article
  links back to the case in every language.
- Existing News heroes retain the responsive CSS-background contract. Spaniard
  reuses project picture variants; DCF News reuses the dealer's portrait variants
  with registered widths. Each uses one aligned AVIF preload and one high-
  priority image. The shared hero validator covers this delivery path.
- Registered News galleries use AVIF/WebP/JPEG candidates with explicit
  dimensions and native lazy loading inside a contained horizontal scroll-snap
  region. The BBQ and Spaniard approved-source articles use this shared
  gallery path; Spaniard reuses its project files and preserves portrait framing.
  DCF News has no gallery, corresponding images or gallery translation keys.
- Project heroes retain responsive `<picture>` delivery. Migrated projects,
  Cocktail, Fetish, The First and Spaniard use AVIF/WebP sources with a JPEG fallback;
  Fighter retains its registered AVIF/WebP media set. Every project page has one responsive AVIF
  preload and exactly one `fetchpriority="high"` hero image.
- Registered project exhibition media is rendered through the common project
  generator from `PROJECT_EXHIBITION_MEDIA`; its picture stays lazy and never
  receives high fetch priority.
- Project detail chrome is pre-rendered from the same `GLOBAL_I18N` source as
  the matching language homepage. Sitemap-wide validation compares cookie,
  booking, WhatsApp, header/mobile and footer chrome strings against that
  same-language baseline.
- The desktop and mobile Projects menus derive from `PROJECT_TILES`, the same
  ordered registry as `/projects/`. Sitemap-wide validation protects all 15
  localized project links on every indexable page.
- `llms.txt` is generated from the English page registry, maintained page-name
  sources, metadata and `docs/BUSINESS_FACTS.md`.
- `robots.txt` advertises both `sitemap.xml` and `llms.txt`.
- `sitemap.xml` uses stable, per-page content dates rather than deployment time.

Open performance caveats and external verification limits are in
`docs/OPEN_TASKS.md`.

## External Services And Public Identifiers

| Service | Current public identifier or endpoint |
|---|---|
| Reviews Worker | `https://icm-reviews.vg-ab6.workers.dev/` |
| Lead Worker | `https://icm-leads.vg-ab6.workers.dev/` |
| Cloudflare Web Analytics | owner-managed edge injection; no repository HTML snippet |
| FormSubmit delivery inbox | `Ironcustom.office@gmail.com` |
| FormSubmit action alias | `https://formsubmit.co/c29ab5a6818b2926388e8978888304a2` |

The Google Places API key is a Cloudflare Worker secret and must never appear
in client files or documentation. Account-only risks and verification limits
live in `docs/OPEN_TASKS.md`; variable names live in `.env.example`.

## Current Build Ownership

The exhaustive script/input/output/validator inventory and every executable
command sequence live in `scripts/build/README.md`. Page-family ownership and
stable implementation rules live in `docs/CONTENT_TYPES.md`.

The full documented rebuild currently requires macOS because
`build_pricing_pdfs.py` uses macOS system Arial paths. This is an open
portability risk, not a cross-platform guarantee.

## Corrections Recorded By The FINAL Audit

- **Previous statement:** `HANDOFF.md` contained stale counts and should be
  treated as a current-state conflict.
  **Correction (2026-07-31):** C1 already converted `HANDOFF.md` into a thin
  historical entry point with no competing inventory. Evidence: file review.
- **Previous statement:** all build scripts were path-portable and Python 3.8+
  was sufficient.
  **Correction (2026-07-31):** source syntax requires Python 3.10+, and the PDF
  generator has macOS-only font paths. Evidence: source inspection and a clean
  environment build audit.
- **Previous statement:** one cache-bust value described the whole site.
  **Correction (2026-07-31):** main and project asset families have independent
  values, recorded above. Evidence: sitemap HTML asset scan.
- **Previous terminology:** `EN_PAGES` was treated as a current registry in a
  prior task report.
  **Correction (2026-07-31):** no such registry exists; `PAGES` is canonical.

## Recovery Answer

For a new session: this repository is the production static marketing site for
Iron Custom Motors. Its current inventory is above. Both Workers and the
cookie-free A-MEASURE client are deployed and production-verified. Other
unresolved performance, portability, CDN and external-account work is in
`docs/OPEN_TASKS.md`. Read the affected family in `docs/CONTENT_TYPES.md`, then
use only `scripts/build/README.md` for commands.
