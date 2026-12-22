#!/usr/bin/env bash
# Validate checked-in output without regenerating or fetching external data.
set -euo pipefail
cd "$(dirname "$0")/../.."

node --check assets/main.js
node --check assets/projects.js
node --check worker/reviews.js
node --check worker/leads/worker.mjs
node --test worker/leads/worker.test.mjs
python3 -m py_compile scripts/build/*.py
python3 scripts/build/validate_seo.py
python3 scripts/build/validate_brand_pages.py
python3 scripts/build/validate_harley_hub.py
python3 scripts/build/validate_news.py
python3 scripts/build/validate_authorized_dealer.py
python3 scripts/build/validate_stage_pages.py
python3 scripts/build/validate_service_custom_hubs.py
python3 scripts/build/validate_w4_routing.py
python3 scripts/build/validate_project_pages.py
git diff --check
git diff --cached --check
