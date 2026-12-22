#!/bin/sh
# Check the BOK and rebuild everything generated from it. Needs Python 3 with PyYAML (pip install pyyaml).
set -e
cd "$(dirname "$0")/.."
python3 tools/check_rules.py | tail -2
python3 tools/check_factions.py | tail -1
python3 tools/build_data.py | tail -1
python3 tools/render_guide.py
python3 tools/plan_status.py | tail -1
