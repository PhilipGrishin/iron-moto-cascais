# Content Types And Implementation Ownership

This file owns repeatable page-family workflows and stable implementation
patterns. It intentionally contains no build command blocks and no current
inventory counts. Use `docs/PROJECT_STATE.md` for current quantities and
`scripts/build/README.md` for executable commands.

## Editorial work from a chat request

Codex owns the website brief, research, original copy, translations, visuals,
technical SEO and QA. Use the goal and audience to choose between improving
an existing page and creating one. Check related search intent, existing
internal paths, the useful next action and how customers reach the page.

- Use the owner's current request, [business facts](BUSINESS_FACTS.md),
  maintained price registry, project records and attributable primary sources.
  Verify changing or specialized claims before use. Record source and date
  for material new claims. Omit unsupported claims or resolve the missing
  decision with the owner. Never infer availability from an old plan.
- Write for riders in natural English, European Portuguese, Russian and
  Ukrainian. Review each version independently for meaning, local terminology,
  tax and price qualifiers, model names, dates, links, CTA and schema parity.
  Keep approved verbatim material exact. Preserve existing source checksums
  until the task authorizes a revision. For new Codex-authored material, save
  the publishable source in the usual family format and label authorship
  honestly. A checksum records integrity, not a separate owner sign-off.
- Prefer relevant original workshop media and registered variants. Prepare
  original illustrations when appropriate. Keep documentary photos, factual
  before/after evidence, partner marks and customer work authentic. Record
  provenance, check usage rights, privacy, cropping, compression, dimensions,
  localized ALT and responsive loading. Use the established media host for
  video. Keep private originals and research notes outside public output.
- For UI changes test Safari on desktop and phone layouts in affected
  languages. Check the first screen, long text and numbers, touch targets,
  sticky controls, menu, switcher, contact paths and media as relevant.
  Avoid live submissions. Inspect the result visually, including after release.

## Rules For Every Indexable Family

- Preserve every language registered in `build_sitemap.py` `LANGS`.
- Prefer maintained source data and shared renderers over manual generated-HTML
  edits.
- Register new paths in `build_sitemap.py` `PAGES`,
  `localize_internal_links.py` `LOCALIZED_PATHS`, the appropriate i18n source
  registry and the family sources. `pages_artifact.py` derives page paths
  from the registries. Check packaging for new kinds of static files.
- Keep canonical, mutual hreflang, localized internal links and JSON-LD aligned.
- Every indexable page must include at least `BreadcrumbList`.
- Use absolute local asset paths and explicit image dimensions.
- Use real content dates with timezone for sitemap and structured data. Never
  replace unchanged page dates with build or deploy time.
- Keep visible FAQ content and `FAQPage` entities identical through source data.
- CSS-background hero preloads and rendered backgrounds must select the same
  responsive resource. Shared behavior belongs in `hero_images.py` and
  `apply_seo_meta.py`.
- Shared article CTAs use the existing article button classes; shared service
  card grids use the established service-grid patterns. Do not introduce
  page-specific duplicates for the same component.
- Generated inline CSS uses the typography variables from `assets/main.css`,
  not hardcoded font-family names.
- Run the family workflow named in `scripts/build/README.md`, then the broad
  verification workflow, before delivery.

## Brand Service Pages

Source and registry:

- `scripts/build/brand_pages_data.py`: `BRAND_ORDER`, `BRAND_CONFIG`,
  `BRAND_HEAD`, `PAGE_I18N` and `BRAND_PRICING`.
- `scripts/build/content/brand_pages_w2_copy_4lang.md`: owner-approved Wave 2
  metadata, pricing-section introductions and FAQ copy. The checked parser in
  `brand_pages_w2_content.py` rejects an unexpected source checksum.
- `scripts/build/pricing_data.py`: canonical service groups, checklists, valve
  rows, brand-specific cards and universal workshop prices rendered on every
  brand page.
- `assets/main.js`: navigation labels when a new label key is required.
- Hero sources under `photos/`; variants under `photos/optimized/`.

Renderer and protection:

- `build_brand_pages.py` renders the English sources.
- `build_new_pages.py` consumes the brand registry for shared hubs.
- `site_chrome.py` consumes the registry for desktop/mobile navigation and the
  footer.
- `validate_brand_pages.py` protects registry wiring, generated variants,
  hero assets, schema families, deployment and reciprocal links.

Stable rules:

- Use independent-workshop wording for every brand registered in
  `BRAND_ORDER`.
- Keep reciprocal “Other brands” links and related workshop-path cards within
  the current language.
- Keep the homepage brand strip synchronized with `BRAND_ORDER`.
- Preserve approved model names, technical claims, prices and contact facts.
- Build the visible pricing section only through `BRAND_PRICING` references to
  stable IDs in `pricing_data.py`; never duplicate its monetary values in the
  renderer or add a page-only price.
- Owner-approved FAQ and legacy service-card copy can contain formatted euro
  amounts because that exact prose is checksum-controlled. The brand validator
  requires every such amount, as well as every rendered section amount, to be
  a subset of the canonical pricing registry.
- A text or hero refresh changes source data, not just generated HTML.

Correction, 2026-11-11 (S-STAGE1-FIX): retaining unused related translations
also retained stale DCF claims. Brand renderers now refresh every related
description from the current registry in every language, including unused keys.
The broad validator rejects any built related-description value that differs
from that registry. Visible brand content remains unchanged.

Commands: `scripts/build/README.md`, **Brand page workflow**.

## General Hubs And Service Pages

Ownership:

- General hubs: `new_pages_data.py` + `build_new_pages.py`.
- Copy-driven commercial hubs:
  `content/service_hub_copy_4lang.md` and
  `content/custom_hub_copy_4lang.md`,
  `content/parts_hub_copy_4lang.md` and
  `content/upgrades_hub_copy_4lang.md`,
  `content/fuel_system_copy_4lang.md` +
  `build_service_custom_hubs.py`; exact family checks live in
  `validate_service_custom_hubs.py`.
- Pre-purchase inspection:
  `content/pre_purchase_inspection_copy_4lang.md` +
  `build_pre_purchase_inspection.py`.
- Tyre service: `content/tyre_service_copy_4lang.md` +
  `build_tyre_service.py`; media refresh is owned by
  `optimize_tyre_service_images.py` and its checksum manifest.
- English-speaking expat hub: `content/expat_hub_copy_4lang.md` +
  `build_expat_hub.py`.
- Shared related-path descriptions and trust-strip labels:
  `content/w3_anchors_heads_strip.md` + `w3_shared_data.py`, extended by
  `content/w4_routing_copy_4lang.md` + `w4_shared_data.py` for the Projects
  and Contact targets.
- Shared commercial related-card compatibility path:
  `enhance_money_pages.py`.
- Shared trust strip: `trust_strip.py`; `assets/main.js` refreshes its rating
  from the Reviews Worker while the checked-in snapshot remains the no-JS and
  network-failure fallback.

Stable copy-driven commercial hub rules:

- Service, Custom, Parts, Upgrades and Fuel System use the same parser and renderer and are
  rendered directly in all four languages. They are not outputs of the generic
  `build_i18n.py` flow.
- The approved copy owns each hub's local-area and related-path sections.
  `enhance_money_pages.py` must not add either generic block to these pages.
- Published price anchors must already exist in `pricing_data.py`; no new price
  may be introduced only in hub copy. Custom-build prices are not published.
- Project links come from all `PROJECT_CONFIGS` entries with
  `integrations.custom`, in `PROJECT_TILES` order and with same-language URLs.
- Related and other-brand card descriptions come from the checked shared
  registry and are selected by target path, never from a generic filler key.
  The combined registry includes the approved Fuel System descriptions from
  `content/fuel_system_integrations_4lang.md`. The original Wave 3 and Wave 4
  inputs remain SHA-256-pinned; the supplemental integration source is not pinned.
- The trust strip sits directly after the hero on the copy-driven commercial
  hubs, registered brand-service pages, tyre-service family and pre-purchase
  inspection family. Its build-time rating comes from
  `assets/reviews-snapshot.json`, uses the language's decimal separator, and
  carries `data-icm-rating` for the existing 12-hour Reviews Worker refresh.
  Do not hard-code a rating or review count in the component.
- The confirmed custom-build policy is maintained in
  [BUSINESS_FACTS.md](BUSINESS_FACTS.md#custom-build-policy); do not duplicate
  it as a second documentation source.

Fuel System is a standalone service page registered in the same `HUBS` family.
It has eight numbered sections; the shared related/FAQ contracts remain five
and six items. Its incoming links belong only in the Services footer column,
Service section 01 item 8 and the web Pricing carburettor subgroup note.
Do not infer a header menu item, home card or general Services card from its
registration. Optional subgroup `link_note` data is HTML-only; PDFs ignore it.

Optional hub header fields `Video title` and `Video description` are parsed
without changing older copy. A hub `video` config supplies `content_url`,
`poster`, `upload_date`, `duration`, `width` and `height`. When configured, one
native player follows section 04, before section 05, and one localized
`VideoObject` joins the schema graph. With no video config, neither is emitted.
Verify both public media URLs before enabling the config. Dimensions and
ISO duration come from the actual published file; upload time records the real
media publication. Do not infer video `inLanguage` from page language.

`native_video.py` shares the existing Blog player markup and activation script
with commercial pages. The MP4 remains in `data-src` until deliberate playback;
`preload="none"`, a poster and real aspect ratio prevent initial video transfer
and layout movement. Native video/poster files stay on the existing media host,
not in Git. A change to the shared helper requires old Blog output comparison.

Schema normally follows `Service` + `FAQPage` + `BreadcrumbList`; collection
hubs use the established collection pattern. Use the actual source family as
the authority rather than applying this shorthand blindly.

The expat hub routes to existing commercial pages, remains footer-only and
contextual-link-only, and must not become a header-navigation item without an
explicit owner decision.

Commands: `scripts/build/README.md`, **General hub and service workflow** and
**Expat hub workflow**.

## Harley Hub Family

Ownership:

- Approved multilingual copy:
  `content/harley_hub_phase1_4lang.md`.
- Supplemental UI, media and project summaries: `harley_hub_data.py`.
- Renderer: `build_harley_hub.py`.
- Focused validator: `validate_harley_hub.py`.
- Hero sources: `photos/harley/`.

Stable rules:

- The hub routes riders among service, tuning, custom work and parts; it does
  not replace the independent service spoke.
- Feed membership comes from a blog post's maintained `topics` metadata.
- Portfolio cards reuse existing project assets and fact-based project copy.
- Preserve the validator-owned typography, spacing and dark hero treatment.
- Hub schema uses a collection/web-page pattern; service spokes include
  `Service`; visible FAQs mirror `FAQPage`; all include breadcrumbs.
- Do not add `Product` or `Offer` without approved numeric pricing.

Commands: `scripts/build/README.md`, **Harley Hub workflow**.

## Authorized Dealer Family

Ownership:

- `authorized_dealer_data.py` owns the hub, C-Way catalog, partner cards and
  `COPY_DEALER_PAGES` (DCF-Performance is the first copy-driven tuning partner).
- `build_authorized_dealer.py` renders the hub and maintained direct partner
  subpages.
- `site_chrome.py` owns shared navigation and footer placement.

This family is an official parts/accessories and tuning-technology channel and must stay separate
from independent motorcycle-brand service pages.

For C-Way and future priced partner catalogs:

- Every visible product position has one complete `Product` with an `Offer`.
- Never emit a second partial `Product` for the same item inside a service or
  catalog graph. Cross-references use the canonical product `@id`.
- Visible names, prices, currency, availability and schema must remain aligned.
- Product media stays local and responsive.

Approved partner copy uses `dealer_copy.py`: four language blocks, required
header fields and eleven ordered labelled sections (intro, changes, offer,
process, why, honest, bikes, numbers, faq, cta, links). The parser checks the
approved SHA before parsing, exact section/card counts and localized slugs.
`build_authorized_dealer.py` renders this reusable contract directly in every
language; C-Way's catalog data/render path is preserved. Shared partner CSS
serves both paths. New hub descriptions use registry-derived page i18n keys.
`validate_authorized_dealer.py` checks complete copy, FAQ/schema parity, media,
links, hub integration and partner links. Stage validation protects the new shared menu including utilities.

Partner service schemas use Service + Brand + FAQPage + BreadcrumbList and an
ImageObject, with one resolving LocalBusiness provider; do not invent Offers
for work priced only by written estimate. C-Way retains Product/Offer entities.
Images use registered dimensions, a single aligned responsive AVIF preload and
AVIF/WebP/JPEG sources. Import via `import_dealer_images.py`; keep source/output
hashes and actual weights in its manifest. Never infer hero images when a task
requires an owner-supplied photo. Authorized Dealer is footer/contextual-only by the owner decision of 2026-11-11.
Do not restore its desktop or mobile header group without an explicit owner
decision. Utility menus use the complete shared registry; utility forms stay
untouched. The DCF source now describes a fixed-price service whose Offers live
on the Stage page; its own dealer Service graph remains unpriced.

Current partner inventory belongs only in `docs/PROJECT_STATE.md`.

Commands: `scripts/build/README.md`, **Authorized Dealer workflow**.

## Blog

Ownership:

- `blog_data.py` `BLOG_POSTS`: slugs, topics, dates, metadata, localized copy,
  media and schema inputs.
- Long approved copy may live under `scripts/build/content/` and be parsed by
  `blog_data.py`.
- `build_blog.py`: hub and article rendering; `native_video.py` owns shared
  native-player markup and deferred activation.
- `build_i18n.py`, `build_sitemap.py` and `localize_internal_links.py` derive
  Blog article membership from `BLOG_POSTS`; a new registered post must not
  require a second hand-maintained slug list.

Stable rules:

- Preserve the reviewed copy and maintained internal links.
- Hero is the LCP resource: responsive local AVIF/WebP, explicit dimensions,
  eager/high-priority discovery and no lazy loading.
- The article hero preload is one AVIF link with `imagesrcset` and
  `imagesizes` matching the first AVIF `<source>`. Keep `fetchpriority="high"`
  only on the hero `<img>` so preload and paint resolve through one candidate
  selection contract.
- Other article images are lazy unless their position requires otherwise.
- Native video uses the supplied source/poster and matching `VideoObject`; do
  not substitute an iframe when self-hosted media is required.
- When a self-hosted video is declared deferred, keep the MP4 URL in
  `data-src` with `preload="none"` and attach it only on the first deliberate
  player activation. The poster and dimensioned aspect-ratio wrapper must
  render before that activation without downloading the MP4.
- Portrait native video uses the common centered `9 / 16` wrapper, constrained
  to 420 px at desktop widths and to the article column on mobile. Do not apply
  the landscape width/aspect override unless the registered video is actually
  landscape.
- `BlogPosting`, `VideoObject` when present, `FAQPage` when present and
  `BreadcrumbList` must match visible content and real dates.
- Every `VideoObject` must have a non-empty `uploadDate` using the real video
  or article publication time in full ISO-8601 form with timezone.
  `validate_seo.py` enforces this contract across every sitemap page.
- Blog author and publisher references use the canonical `#business` ID, and
  every generated article carries the complete `LocalBusiness` node that
  resolves it. The maintained business name and logo belong on that entity;
  `validate_w4_routing.py` protects the resolution contract for the current
  Blog inventory.
- Every registered post must have exactly three known related-service targets
  in the checksum-backed Wave 4 mapping. `blog_data.py` applies that mapping
  after all literal and Markdown-backed posts are loaded and fails the build
  on missing, extra or unknown entries. `build_blog.py` renders the localized
  registry cards immediately after FAQ and immediately before the article CTA.
  `validate_w4_routing.py` protects mapping coverage, order, copy, localized
  links, placement and `dateModified` on all four language variants.

Commands: `scripts/build/README.md`, **Blog workflow**.

## News

Ownership:

- `news_data.py` `NEWS_ARTICLES`.
- `build_news.py` renders the hub and articles.

News articles normally use responsive CSS-background heroes. An article with
`projectMedia` reuses its project's existing AVIF/WebP/JPEG variants through
`responsive_images.py`, with one responsive AVIF preload matching its picture
and one high-priority hero image. Keep preload and rendered candidates aligned
through `hero_images.py` and `apply_seo_meta.py`. Other stable rules mirror
Blog for responsive local media, real dates, localized links and
schema-to-visible-content alignment. `NewsArticle` is used for event and
workshop news. Event names used in machine indexes should be concise;
marketing subtitles belong in descriptions.

Approved multilingual delivery files belong under `scripts/build/content/`
and are parsed by the registered article data rather than copied into generated
HTML by hand. When a delivery includes a gallery, register its source order,
dimensions and localized ALT pattern in `NEWS_ARTICLES`; the common renderer
owns the responsive AVIF/WebP/JPEG `<picture>` markup and the contained
horizontal scroll-snap layout. Project-backed galleries preserve the full
photo within each slide, including portrait photos, and read each image's real
dimensions. Import ordinary News sources with `import_news_images.py`; for
`projectMedia`, use `import_project_images.py` once and reuse the files.

Approved Markdown deliveries are byte-checksum pinned. The shared parser
accepts explicit `[LINK: path — label]` tokens and standard same-language
Markdown links, and requires one H1, one lead and four sections. A gallery slot
is optional; when present it must follow section two. Without a slot, omit
all gallery configuration and copy keys: no gallery block, images or i18n keys
are rendered. The ordinary News importer also accepts a hero-only delivery.
`validate_news.py` protects complete parsed copy, in-copy links, optional gallery
contracts and publication-sorted hub cards in every language. Publication labels for new
deliveries derive from their registered timestamp. `relatedSlugs` pins an
article's editorial selection; preserve existing selections when a new story
must not change older content or dates. Unpinned selections include all other
registered articles. New project-backed News uses an author `@id` reference to
its complete business entity without adding a second `url` to that entity.
An explicit article `author` is authoritative: the News writer does not retain
removed author properties through downstream-head enrichment.

An article can reuse an existing responsive picture with `imageBase` and
`heroWidths`; `projectMedia` retains its existing default width set. The common
renderer uses those widths for the hero, aligned AVIF preload and hub card,
and reads actual image dimensions. The hero container accepts portrait media
through its existing centered `object-fit:cover` behavior, so another crop or
media import is unnecessary when approved existing variants are sufficient.
Current article/source-backed counts belong in `docs/PROJECT_STATE.md`.

Commands: `scripts/build/README.md`, **News workflow**.

## Projects

Ownership:

- `project_pages_data.py` is the complete project and redirect registry.
- Fighter, Cocktail, Fetish, The First and Spaniard use approved Markdown under
  `content/projects/`; the 10 migrated project pages use
  `content/projects/legacy_projects_4lang.json`, which preserves their reviewed
  localized main content and media structure.
- `build_project_pages.py` renders every indexable project variant and all registered
  localized noindex redirects directly. Project details are not outputs of the
  generic `build_i18n.py` flow.
- `import_project_images.py` owns newly approved data-driven project media.
- `optimize_project_exhibition_images.py` owns responsive media for optional
  registered exhibition split sections.
- `validate_project_pages.py` protects every registered project and redirect.
- Portfolio cards and project names: `new_pages_data.py` `PROJECT_TILES`.
- Desktop and mobile project navigation: `site_chrome.py`, derived from
  `PROJECT_TILES` in the same order as the portfolio listing.

Stable rules:

- New projects use the registered data-driven Markdown flow. Extend
  `MARKDOWN_PROJECT_CONFIGS`; do not add a project-specific renderer or build
  script. Listing and shared navigation membership come from `PROJECT_TILES`;
  sitemap and localized-path membership derive from `PROJECT_CONFIGS`.
- A project with `integrations.custom` is added to the four `/custom/` pages by
  `build_service_custom_hubs.py`; do not patch those generated pages manually. Harley
  portfolio copy and order remain explicit in `harley_hub_data.py` because not
  every project is a Harley project. `validate_project_pages.py` enforces the
  declared Custom and Harley integrations.
- Contextual project-to-project relationships belong in
  `reciprocal_projects`. The project validator requires same-language links in
  both directions without duplicating visible copy in generated HTML. The
  Markdown renderer appends a named link only when the approved body/closing
  does not already link to the target. Register both directions and update the
  affected modified dates and visible-text pins. Approved Markdown can declare
  `source_sha256`; a mismatch stops the build before rendering.
- The four generic related rows on the 10 legacy projects are rewritten at
  render time from the combined related-description registry. Their
  frozen `main_html` remains unchanged; only `visible_text_sha256` pins move
  when the registry produces new visible copy. Markdown-backed
  projects do not receive legacy related rows.
- Generated project HTML must not contain `window.ICM_I18N_PAGE`; localized
  project copy belongs in the registered source data.
- Because project details bypass `build_i18n.py`, `build_project_pages.py` must
  apply `site_chrome.py` `GLOBAL_I18N` for the selected language before it
  writes shared chrome. `validate_seo.py` compares translated chrome text on
  every indexable page with the same-language homepage baseline.
- Hero media is responsive and eager, with a responsive AVIF preload matching
  its `<picture>` source. New registered media uses AVIF/WebP with JPEG fallback
  when `jpeg_fallback` is enabled. Only the hero image uses
  `fetchpriority="high"`; gallery media remains dimensioned and lazy.
- Optional exhibition split sections are marked in maintained project source
  with `data-project-exhibition="true"` and configured once in
  `PROJECT_EXHIBITION_MEDIA`. The common project renderer supplies the
  localized responsive AVIF/WebP/JPEG picture; generated HTML is never edited
  per language. Exhibition media is dimensioned and lazy and never competes
  with the hero for high priority.
- Listing card names, tags and project detail claims must not contradict each
  other.
- Adding a project to `PROJECT_TILES` must add it to both project menus without
  a second inventory edit. `validate_seo.py --check-project-navigation`
  protects exact registry membership, localized URLs and order on every
  sitemap page.
- A detail-only project content change updates only that project's localized
  sitemap dates. The `/projects/` listing date changes only when its visible
  listing content changes; shared chrome changes never move `lastmod`.
- Every project uses the same Article/WebPage/ImageObject/LocalBusiness and
  localized BreadcrumbList graph. Article publisher and author use an `@id`
  reference to the complete LocalBusiness entity with maintained name and
  logo. Dates are full ISO-8601 values with timezone.
- The old `nezlamniy` and `quanta` project paths and legacy `proekty/first`
  path are localized noindex redirects in all four languages and stay out of
  the sitemap. `REDIRECT_CONFIGS.source_path` optionally overrides the default
  `projects/<slug>` source; the destination must be an existing project.
  GitHub Pages serves static redirect stubs (meta refresh, JavaScript and a
  fallback link), not HTTP 301 rules. Add aliases only for matching content.
- No `Product`/`Offer` is emitted without approved commerce data.

Commands: `scripts/build/README.md`, **Project workflow**.

## Stage Family

Ownership: `stage_pages_data.py` registry, `stage_copy.py` parser,
`build_stage_pages.py` renderer, `assets/stage.css` and
`validate_stage_pages.py`. Approved source files remain byte-identical under
`content/`; SHA-256 and the thirteen-section contract are checked before parsing.
Pages render directly in all four languages. A new approved source plus one
registry record drives navigation/footer membership, sitemap, hreflang,
localization, discovery names and deployment directories. The group parent
links to the first registered page; there is no separate Stage overview URL.

Visible amounts, metadata and Service Offers resolve through `pricing_data.py`;
source copy is required to agree with those amounts. Pricing HTML, OfferCatalog
and generated service PDFs use the same rows. Additional options carry no
numeric Offer. The client catalogues are immutable supplied PDFs, separate from
generated service price lists. Media reuse is shared with News through
`imageBase`/`heroWidths`; use the existing image encoder and retain provenance.

The hero is followed by the shared snapshot-backed commercial trust strip.
FAQPage mirrors the eight visible questions. Service has exactly the registered
fixed-price Offers, a resolving business provider, Brand and hero ImageObject.
Stage styling is confined to its family; it does not change shared chrome.
`Service.name` comes from each language's approved `Schema name` header field.
Catalogue separators between separate fact/figure/price lines are notation,
not visible copy; parity retains every word and all other punctuation.

The S-STAGE1-NAV owner addendum overrides Part A1 of the preserved integration
source: Stage replaces Authorized Dealer after Harley Hub. Footer order is
Fuel System, Stage 1, Authorized Dealer. Do not publish or link unlaunched pages.
Commands and source checksums: `scripts/build/README.md`, **Stage Workflow**.

## Pricing

Ownership:

- `pricing_data.py`: page and PDF data.
- `build_pricing.py`: localized HTML.
- `build_pricing_pdfs.py`: downloadable PDFs.

Edit the shared data first and regenerate both representations. Keep visible
prices, `OfferCatalog` and linked PDFs aligned. The current PDF portability
limit is documented in `docs/OPEN_TASKS.md`.

Additional fixed services in a pricing section belong in the section's
`additional_services` data. The HTML renderer, `OfferCatalog` builder and PDF
renderer consume that same list so a published price cannot exist in only one
representation.

Scheduled-maintenance brand groups and their `id` fields, valve-table rows and
`brand_specific_cards` are also public pricing interfaces. Brand service pages
refer to those records through `BRAND_PRICING`; preserve IDs when editing copy
or display order, and regenerate both pricing outputs and brand pages after a
price change.

Valve-clearance table cells express starting prices with a trailing `+` on
each amount; ranges retain their bounds and place `+` after the upper bound.
Prose uses the localized starting-price wording (`from`, `desde`, `от`, `від`).
The pricing-table note explains the convention and written-estimate process.
Brand tables inherit the same cells; the approved hub, brand FAQ and metadata
sources must stay aligned. This convention does not change scheduled-service
groups or brand-specific full-service cards.

Commands: `scripts/build/README.md`, **Pricing workflow**.

## Shared Navigation And I18N

Ownership:

- Labels: `assets/main.js` `I18N`.
- Extracted build snapshot: `scripts/build/i18n.json`, produced by
  `extract_i18n.js`.
- Canonical chrome: `site_chrome.py`.
- Sitemap-wide application: `nav_patch.py`.
- Generic localized output: `build_i18n.py`.
- Same-language link rewriting: `localize_internal_links.py`.

The primary menu has Services, Brands, Harley Hub, Stage, Projects, About,
Pricing and Contact, in that order. Authorized Dealer is reached through the
footer and in-content links; its pages remain indexable.

Do not hand-maintain separate desktop and mobile menu inventories. Shared
rendering must preserve parent-link behavior, dropdown/accordion children,
language locality and footer parity.

Lead-form placeholders use `form.vehiclePlaceholder` and
`form.messagePlaceholder` in the same global dictionary. `site_chrome.py`
applies them to copied modals; generic i18n and runtime language application
recognize `data-i18n-placeholder`. Homepage counter targets are rendered as
static text before optional animation.

Commands: `scripts/build/README.md`, **Shared chrome and translation workflow**.

## AI Discovery Index

Ownership:

- `build_llms.py` reads `build_sitemap.py` `PAGES`, maintained content
  registries, short names from existing navigation/content sources, published
  metadata and `docs/BUSINESS_FACTS.md`.
- `llms.txt` is generated output and must not be hand-edited.

Every English sitemap URL must appear once in the generated index. Link names
are stable human page names, not marketing H1 text. Business facts remain
machine-readable and source-backed. The discovery introduction is selected by
the homepage path, never by registry position. The homepage leads the sitemap,
and Stage follows Upgrades in the Services discovery group.

Commands: `scripts/build/README.md`, **Discovery index workflow**.

## Reviews

Rating text spans share one inline formatting context inside the trust-strip
flex item, preserving the normal space after the number.

Ownership:

- Live aggregate snapshot: `assets/reviews-snapshot.json`.
- Editorial visible cards: `assets/reviews-curated.json`, including
  `displayCount`.
- Renderer/schema updater: `build_reviews_schema.py`, with `--offline` for
  reproducible snapshot-only rendering.
- Commercial snapshot consumers: `trust_strip.py` updates rating hooks and
  inline runtime translations during the same refresh. All consumers and
  changed sitemap dates are validated and committed together.
- Runtime source: public Cloudflare Worker configured in `assets/main.js`.
- Worker implementation and cache behavior: `worker/reviews.js` and
  `worker/README.md`.

`AggregateRating` uses the live rating/count snapshot. Visible cards and
JSON-LD `Review` items come from the curated file and match one-for-one. Never
derive aggregate `reviewCount` from the visible-card count. Do not expose the
Google Places key client-side.

Commands: `scripts/build/README.md`, **Reviews workflow**.

## Anonymous Lead Measurement

Ownership:

- Browser transport, delegated WhatsApp/telephone tracking and localized
  WhatsApp page attribution: `assets/main.js`.
- Lead Worker and KV data model: `worker/leads/`.
- FormSubmit language-local success destinations: the shared modal source in
  `index.html`, normalization in `site_chrome.py` / `build_i18n.py`, and the
  generated `thank-you` entry in `new_pages_data.py` / `build_new_pages.py`.
- Private checkup report: `tools/leads_report.py`; local JSON output under
  `data/leads/` is intentionally gitignored.

The four event types are `whatsapp`, `tel`, `form_submit` and `form_view`.
Payloads contain only event type, query-free path, path-derived language and a
sanitized referrer source. KV retains daily counters, not raw events. Thank-you
pages are `noindex` utility output and must never enter the sitemap or discovery
index. Cloudflare Web Analytics is owner-managed through edge injection and is
not added to repository HTML.

Synthetic acceptance events must use the reserved `/**test**/` page. The
Worker stores them below a separate `test:d:` KV prefix. Normal `/stats`
responses and `tools/leads_report.py` exclude that prefix; use
`includeTests=1` only for explicit acceptance inspection.

Commands: `scripts/build/README.md`, **Lead Measurement Workflow**.

## Media Optimization

Binary optimization is intentionally outside the canonical full rebuild to
avoid codec-version churn. Run a media tool only after its source image changes
and review the binary diff deliberately.

- General/brand/legacy hero variants: `optimize_hero_images.py`.
- Tyre-service variants: `optimize_tyre_service_images.py`.
- Data-driven project import: `import_project_images.py`.
- Registered project exhibition media: `optimize_project_exhibition_images.py`.
- HTML dimensions: `add_image_dims.py` after generated markup changes.

## Task Completion

Codex uses `docs/TASK_BRIEF_TEMPLATE.md` internally for substantial tasks. At completion:

- update `docs/PROJECT_STATE.md` only if current state changed;
- update `docs/OPEN_TASKS.md` for new or resolved risks;
- add chronology to `docs/CODEX_CHANGELOG.md` for meaningful implementation;
- run the exact family and broad commands from `scripts/build/README.md`;
- commit, push and verify production unless the owner explicitly limits
  delivery.
