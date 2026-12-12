#!/bin/sh
# Halpern et al. 2019 shipping raw stressor rasters 2003-2013 (KNB doi:10.5063/F1NZ85ZN, CC0), SHA-1 verified
S="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$S/../data_raw/halpern" && cd "$S/../data_raw/halpern"
fail=0
while read f id size alg sum; do
  if [ -f "$f" ] && [ "$(shasum -a 1 "$f" | cut -d' ' -f1)" = "$sum" ]; then echo "ok $f"; continue; fi
  curl -fsSL -o "$f" "https://knb.ecoinformatics.org/knb/d1/mn/v2/object/$id"
  if [ "$(shasum -a 1 "$f" | cut -d' ' -f1)" = "$sum" ]; then echo "ok $f"; else echo "BAD $f"; fail=1; fi
done < "$S/halpern_manifest.txt"
echo FETCHDONE
exit $fail
