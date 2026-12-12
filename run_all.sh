#!/bin/sh
# Full reproduction. Heavy steps run at nice 15; peak memory ~10 GB.
set -e
cd "$(dirname "$0")"
[ -x .venv/bin/python ] || { uv venv -p 3.12 .venv && VIRTUAL_ENV=.venv uv pip install -r requirements.txt; }
src/fetch.sh
P="nice -n 15 .venv/bin/python -W ignore"
$P src/geometry.py
$P src/build.py
$P src/wb_qa.py
$P src/analyze.py controls
$P src/analyze.py main
$P src/explore_strata.py
$P src/a3_checks.py
$P src/figures.py
