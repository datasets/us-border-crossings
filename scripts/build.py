"""Build data/*.csv from the BTS border crossing aggregates in archive/raw/ (run scripts/fetch.sh first).
    python3 scripts/build.py        (standard library only)

  data/border-crossings-monthly.csv       inbound crossings into the US by month, border (Canada, Mexico) and measure
                                           (people: personal vehicle, bus and train passengers, pedestrians; vehicles:
                                           personal vehicles, buses, trucks, trains), with the number of ports reporting
  data/border-crossings-ports-yearly.csv  the same by port and calendar year (the latest year is partial)
Stops if the aggregates do not add up to the same total, or a key repeats.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"


def fail(msg):
    raise SystemExit(f"build: {msg}")


def num(v):
    if v == "":  # a port-month group whose values were all blank in the source
        return ""
    f = float(v)
    return str(int(f)) if f == int(f) else v


m = list(csv.DictReader(open(RAW / "monthly.csv", encoding="utf-8")))
p = list(csv.DictReader(open(RAW / "ports-yearly.csv", encoding="utf-8")))
if abs(sum(float(x["value"] or 0) for x in m) - sum(float(x["value"] or 0) for x in p)) > 0.5:
    fail("monthly and port totals differ")
mo, seen = [], set()
for x in m:
    k = (x["date"][:7], x["border"], x["measure"])
    if k in seen:
        fail(f"repeated {k}")
    seen.add(k)
    mo.append({"month": x["date"][:7], "border": x["border"], "measure": x["measure"], "value": num(x["value"]), "ports_reporting": x["ports"]})
with open(ROOT / "data" / "border-crossings-monthly.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(mo[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(mo)
po, seen = [], set()
for x in p:
    k = (x["year"], x["port_code"], x["measure"])
    if k in seen:
        fail(f"repeated {k}")
    seen.add(k)
    po.append({"year": x["year"], "port_code": x["port_code"], "port_name": x["port_name"], "state": x["state"], "border": x["border"],
               "measure": x["measure"], "value": num(x["value"]), "months_reported": x["months"]})
with open(ROOT / "data" / "border-crossings-ports-yearly.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(po[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(po)
print(f"monthly: {len(mo)} rows to {mo[-1]['month']}; ports yearly: {len(po)} rows, {len({x['port_code'] for x in po})} ports")
