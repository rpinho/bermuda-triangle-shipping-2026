#!/bin/sh
# Fetch all inputs into data_raw/ (public sources only).
set -e
S="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$S/../data_raw" && cd "$S/../data_raw"
# USCG MISLE extract of 2015-07-06 (USCG page now 404; Internet Archive capture of 2025-05-20)
[ -f MISLE_DATA.zip ] || curl -fsSL -o MISLE_DATA.zip "http://web.archive.org/web/20250520192700id_/https://www.dco.uscg.mil/Portals/9/DCO%20Documents/5p/CG-5PC/INV/docs/MISLE%20DATA.zip?ver=2017-10-30-120914-487"
[ -f MisleReadme.docx ] || curl -fsSL -o MisleReadme.docx "http://web.archive.org/web/20250520192659id_/https://www.dco.uscg.mil/Portals/9/DCO%20Documents/5p/CG-5PC/INV/docs/MisleReadme.docx?ver=2017-10-30-120857-640"
mkdir -p misle && (cd misle && unzip -oq ../MISLE_DATA.zip && unzip -oq MisleVslEvents.zip)
# Natural Earth 10m
mkdir -p ne && cd ne
for f in physical/ne_10m_land cultural/ne_10m_admin_0_countries; do
  b=$(basename $f); [ -f $b.zip ] || curl -fsSL -o $b.zip "https://naciscdn.org/naturalearth/10m/$f.zip"; unzip -oq $b.zip
done
cd ..
# Halpern et al. 2019 shipping 2003-2013 (KNB, CC0), SHA-1 verified
../src/fetch_halpern.sh
# World Bank/IMF density (only for the A1 QA and the exploratory passenger stratum; ~1.2 GB zipped, 13 GB per layer unzipped)
B=https://datacatalogfiles.worldbank.org/ddh-published/0037580/5
if [ "${SKIP_WB:-0}" != 1 ] && ! ls ais/*_crop.tif >/dev/null 2>&1; then
for p in DR0045406/shipdensity_global.zip DR0045401/ShipDensity_Leisure.zip DR0045402/ShipDensity_OilGas.zip DR0045403/ShipDensity_Fishing.zip DR0045404/ShipDensity_Passenger.zip DR0045405/shipdensity_commercial_.zip; do
  f=$(basename $p); [ "$f" = shipdensity_commercial_.zip ] && f=shipdensity_commercial.zip
  [ -f $f ] || curl -fsSL -o $f $B/$p
done
mkdir -p ais && ../src/crop_ais.sh
fi
shasum -a 256 -c ../data_raw_SHA256SUMS
