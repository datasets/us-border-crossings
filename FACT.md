# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
P=('Personal Vehicle Passengers','Bus Passengers','Train Passengers','Pedestrians')
m=list(csv.DictReader(open('data/border-crossings-monthly.csv'))); y=collections.defaultdict(float); t=collections.defaultdict(float)
for x in m:
    if x['measure'] in P: y[(x['month'][:4], x['border'])]+=float(x['value'])
    if x['measure']=='Trucks': t[(x['month'][:4], x['border'])]+=float(x['value'])
print({k: round(v/1e6,1) for k,v in y.items() if k[0] in ('1996','2024','2025')}, {k: round(v/1e6,2) for k,v in t.items() if k[0] in ('1996','2025')})
p=list(csv.DictReader(open('data/border-crossings-ports-yearly.csv'))); s=collections.defaultdict(float)
for x in p:
    if x['year']=='2025' and x['measure'] in P and x['value']: s[x['port_name']]+=float(x['value'])
print(max(s.items(), key=lambda t: t[1]), len({x['port_code'] for x in p}))
PY
```

Expected: people from Canada 105.7m (1996), 46.4m (2024), 36.6m (2025, -21%); from Mexico 182.9m (2024), 182.8m (2025). Trucks 2025: Mexico 7.59m, Canada 5.27m; Mexico 1996 3.25m. San Ysidro 33.0m (2025). Pedestrians from Mexico in November 2025 (6.88m) look double-counted at source, so the text says about 180m for 2025 and more than 32m for San Ysidro. 118 ports.
