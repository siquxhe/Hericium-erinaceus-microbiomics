"""Lightweight XLSX reader: zipfile + ElementTree (no openpyxl needed)."""
import sys, zipfile, re
from xml.etree import ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

def read_xlsx(path, max_rows=6):
    z = zipfile.ZipFile(path)
    # shared strings
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in root.findall(f"{NS}si"):
            shared.append("".join(t.text or "" for t in si.iter(f"{NS}t")))
    root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    rows = []
    for row in root.iter(f"{NS}row"):
        cells = []
        for c in row.findall(f"{NS}c"):
            v = c.find(f"{NS}v")
            val = "" if v is None else (v.text or "")
            if c.get("t") == "s" and val:
                val = shared[int(val)]
            elif c.get("t") == "inlineStr":
                val = "".join(t.text or "" for t in c.iter(f"{NS}t"))
            cells.append(val)
        rows.append(cells)
        if len(rows) >= max_rows:
            break
    return rows

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print("=" * 70)
        print(p)
        try:
            for i, r in enumerate(read_xlsx(p)):
                print(f"  r{i}:", " | ".join(r[:12]))
        except Exception as e:
            print("  ERR", e)
