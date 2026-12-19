#!/bin/sh
# Download aggregated US land border crossing counts from the BTS Socrata API into archive/raw/ (not committed):
# monthly totals by border and measure, and yearly totals by port and measure (inbound crossings only).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API=https://data.bts.gov/resource/keg4-3bc2.csv
curl -sSf -A "$UA" -G "$API" --data-urlencode '$select=date,border,measure,sum(value::number) as total,count(value) as ports' \
  --data-urlencode '$group=date,border,measure' --data-urlencode '$order=date,border,measure' --data-urlencode '$limit=50000' -o archive/raw/monthly.csv
curl -sSf -A "$UA" -G "$API" --data-urlencode '$select=date_extract_y(date) as year,port_code,port_name,state,border,measure,sum(value::number) as total,count(value) as months' \
  --data-urlencode '$group=year,port_code,port_name,state,border,measure' --data-urlencode '$order=year,port_code,measure' --data-urlencode '$limit=100000' -o archive/raw/ports-yearly.csv
curl -sSf -A "$UA" -G "$API" --data-urlencode '$select=count(*) as rows,max(date) as latest' -o archive/raw/meta.csv
