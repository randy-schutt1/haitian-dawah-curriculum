"""Turn Vokabilè Islamik Ayisyen (xlsx) into the Lexicographer's seed list: reference/vokabile-seed.tsv.

Usage: python3 scripts/seed-glossary.py "<path to Vokabilè_Islamik_Ayisyen.xlsx>"
Reads the three phase sheets (Faz 1–3). Columns out: phase, category, arabic, transliteration, kreyol, explanation.
The du'a sheet is left out: it holds supplications, not vocabulary. Rerun after the spreadsheet changes.
"""
import csv
import os
import sys

import openpyxl


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    wb = openpyxl.load_workbook(sys.argv[1], read_only=True)
    out = os.path.join(os.path.dirname(__file__), "..", "reference", "vokabile-seed.tsv")
    rows = []
    for ws in wb.worksheets:
        if not ws.title.startswith("Faz"):
            continue
        phase, category = ws.title, ""
        for r in list(ws.iter_rows(values_only=True))[3:]:
            cells = [(str(c).strip() if c is not None else "") for c in (list(r) + [None] * 4)[:4]]
            if cells[0] and not any(cells[1:]):
                category = cells[0]  # a section heading row
                continue
            if cells[2]:
                rows.append([phase, category, *[c.replace("\t", " ").replace("\n", " ") for c in cells]])
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["phase", "category", "arabic", "transliteration", "kreyol", "explanation"])
        w.writerows(rows)
    os.replace(tmp, out)
    print(f"{len(rows)} entries → {os.path.normpath(out)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
