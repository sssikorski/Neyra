#!/usr/bin/env bash
# Full wisedata.sg build, in order. Starts from tools/wisedata-sg/source/index.html when it exists.
set -euo pipefail
cd "$(dirname "$0")/../.."
T=tools/wisedata-sg
for s in build_pages.py office/apply_office.py onwise/apply_onwise.py apply_compliance.py build_views.py \
         build_office.py appstore/build_apps.py apply_currency.py apply_customer_ready.py build_trust.py apply_langswitch.py appstore/apply_appsbtn.py apply_seo.py diagnose/apply_diag.py split_views.py motion/apply_motion.py l10n/l10n.py; do
  [ -f "$T/$s" ] || continue
  echo "== $s"; python3 "$T/$s"
done
