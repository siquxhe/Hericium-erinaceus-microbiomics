"""从 Gong 2021 KEGG 补充表提取 A#### 蛋白相对丰度比值（HEB/HEA 或 HEC/HEA）。"""
import sys, zipfile, re
from xml.etree import ElementTree as ET
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

def read_rows(path):
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        root = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in root.findall(f"{NS}si"):
            shared.append("".join(t.text or "" for t in si.iter(f"{NS}t")))
    root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    for row in root.iter(f"{NS}row"):
        cells = []
        for c in row.findall(f"{NS}c"):
            v = c.find(f"{NS}v")
            val = "" if v is None else (v.text or "")
            if c.get("t") == "s" and val:
                val = shared[int(val)]
            cells.append(val)
        yield cells

def parse(cell):
    out = []
    for item in cell.split(";"):
        if "|" in item:
            p = item.split("|")
            if len(p) == 2:
                try:
                    out.append((p[0].strip(), float(p[1])))
                except ValueError:
                    pass
    return out

if __name__ == "__main__":
    print("#gene_id\tsymbol\tratio\tgroup")
    seen = {}
    for path in sys.argv[1:]:
        group = "HEB" if "MOESM10" in path or "MOESM11" in path else "HEC"
        rows = read_rows(path)
        header = None
        for cells in rows:
            if "Genes" in cells and "Proteins" in cells:
                header = {c: i for i, c in enumerate(cells)}
                continue
            if header is None: continue
            gi, pi = header.get("Genes"), header.get("Proteins")
            if gi is None or pi is None or gi >= len(cells) or pi >= len(cells): continue
            genes = parse(cells[gi]); prots = parse(cells[pi])
            if len(genes) != len(prots): continue
            for (sym, _), (pid, ratio) in zip(genes, prots):
                if re.fullmatch(r"A\d{4}", pid) and ratio > 0:
                    key = (pid, group)
                    if key not in seen:
                        seen[key] = (sym, ratio)
    for (pid, group), (sym, ratio) in sorted(seen.items()):
        print(f"{pid}\t{sym}\t{ratio:.4f}\t{group}")
