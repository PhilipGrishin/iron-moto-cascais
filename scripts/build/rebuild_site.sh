#!/usr/bin/env bash
# Canonical offline rebuild. The Pages workflow publishes checked-in output.
set -euo pipefail
cd "$(dirname "$0")/../.."

node scripts/build/extract_i18n.js
python3 scripts/build/build_new_pages.py
python3 scripts/build/build_authorized_dealer.py
python3 scripts/build/build_stage_pages.py
python3 scripts/build/build_brand_pages.py
python3 scripts/build/build_legal_pages.py
python3 scripts/build/build_news.py
python3 scripts/build/build_blog.py
python3 scripts/build/build_project_pages.py
python3 scripts/build/build_pre_purchase_inspection.py
python3 scripts/build/build_expat_hub.py
python3 scripts/build/build_harley_hub.py
python3 scripts/build/build_pricing.py
python3 scripts/build/build_pricing_pdfs.py
python3 scripts/build/build_tyre_service.py
python3 scripts/build/build_service_custom_hubs.py
python3 scripts/build/build_i18n.py
python3 scripts/build/nav_patch.py
python3 scripts/build/enhance_money_pages.py
python3 scripts/build/localize_internal_links.py
python3 scripts/build/build_reviews_schema.py --offline
python3 scripts/build/add_image_dims.py
python3 scripts/build/apply_seo_meta.py
python3 scripts/build/build_sitemap.py
python3 scripts/build/build_llms.py
bash scripts/build/verify_site.sh
