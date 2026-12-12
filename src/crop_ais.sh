#!/bin/sh
# Extract each World Bank/IMF density GeoTIFF and crop to 5-50N, 100-50W (int32 counts of hourly AIS positions)
set -e
cd "$(dirname "$0")/../data_raw"
for z in shipdensity_global ShipDensity_Leisure ShipDensity_OilGas ShipDensity_Fishing ShipDensity_Passenger shipdensity_commercial; do
  tif=$(unzip -Z1 $z.zip | grep -E '\.tif$')
  base=$(basename $tif .tif)
  [ -f ais/${base}_crop.tif ] && continue
  unzip -oq $z.zip "$tif" -d ais/tmp
  ../.venv/bin/python -c "
import rasterio,sys
from rasterio.windows import from_bounds
src=rasterio.open(sys.argv[1]); w=from_bounds(-100,5,-50,50,src.transform).round_offsets().round_lengths()
a=src.read(1,window=w); p=src.profile; p.update(width=a.shape[1],height=a.shape[0],transform=src.window_transform(w),compress='deflate',tiled=True)
rasterio.open(sys.argv[2],'w',**p).write(a,1); print(sys.argv[1],a.dtype,a.shape,src.nodata)
" ais/tmp/$tif ais/${base}_crop.tif
  rm -f ais/tmp/$tif   # remove the 13 GB temporary extraction
done
echo ALLDONE
