import csv, collections, sys

c = collections.Counter()
with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        url = row.get("url", "")
        dom = url.split("/")[2] if "://" in url else url
        c[dom] += 1

for dom, n in c.most_common(10):
    print(n, dom)
