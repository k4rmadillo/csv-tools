# parte un csv en pedazos de N filas (mantiene la cabecera)
import csv, sys

archivo, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 100000
with open(archivo, newline="", encoding="utf-8", errors="ignore") as f:
    r = csv.reader(f)
    cab = next(r)
    parte, out, w = 0, None, None
    for i, row in enumerate(r):
        if i % n == 0:
            if out:
                out.close()
            parte += 1
            out = open(f"{archivo}.{parte:03}.csv", "w", newline="", encoding="utf-8")
            w = csv.writer(out)
            w.writerow(cab)
        w.writerow(row)
    if out:
        out.close()
