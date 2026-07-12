import csv, sys

vistos = set()
r = csv.reader(open(sys.argv[1], newline="", encoding="utf-8", errors="ignore"))
w = csv.writer(sys.stdout)
for row in r:
    k = tuple(c.strip().lower() for c in row)
    if k in vistos:
        continue
    vistos.add(k)
    w.writerow(row)
