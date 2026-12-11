"""从 Gong 2021 补充表 MOESM10-13 的 KEGG 富集表中提取 A#### -> gene symbol 映射。
Genes 列 = "ERG11|1.33;ERG5|1.24;..."  Proteins 列 = "A9236|1.33;A9234|1.24;..."
两者按 | 前的 symbol 顺序一一对应。"""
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

def parse_pair(cell):
    # "ERG11|1.33;ERG5|1.24" -> ["ERG11","ERG5"]
    out = []
    for item in cell.split(";"):
        if "|" in item:
            sym = item.split("|")[0].strip()
            if sym:
                out.append(sym)
    return out

if __name__ == "__main__":
    idmap = {}
    for path in sys.argv[1:]:
        rows = read_rows(path)
        header = None
        for cells in rows:
            if "Genes" in cells and "Proteins" in cells:
                header = {c: i for i, c in enumerate(cells)}
                continue
            if header is None:
                continue
            gi = header.get("Genes"); pi = header.get("Proteins")
            if gi is None or pi is None or gi >= len(cells) or pi >= len(cells):
                continue
            genes = parse_pair(cells[gi]); prots = parse_pair(cells[pi])
            # 校验一一对应（补充表里两者顺序一致）
            if genes and prots and len(genes) == len(prots):
                for sym, pid in zip(genes, prots):
                    if re.fullmatch(r"A\d{4}", pid):
                        idmap.setdefault(pid, set()).add(sym)
            elif genes and prots:
                sys.stderr.write(f"WARN len mismatch in {path}: {len(genes)} vs {len(prots)}\n")
    for pid in sorted(idmap):
        print(f"{pid}\t" + ";".join(sorted(idmap[pid])))
