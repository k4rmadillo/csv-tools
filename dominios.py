# k4rm — contar dominios en un dump csv
import csv, collections, sys

c = collections.Counter()
with open(sys.argv[1], newline="", encoding="utf-8", errors="ignore") as f:
    for row in csv.DictReader(f):
        url = row.get("url", "")
        dom = url.split("/")[2] if "://" in url else url
        c[dom.lower()] += 1

for dom, n in c.most_common(25):
    print(f"{n:6}  {dom}")
