#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第二轮抓取：使用 Unpaywall 直链与出版商真实 OA URL。"""
import os, subprocess, time, json
from pathlib import Path

OUT = Path.home() / "biotools" / "fungal_papers" / "pdfs"
OUT.mkdir(parents=True, exist_ok=True)

SOURCES = {
 # 已成功的不动
 "Xie2021_Nutrients":   "https://www.mdpi.com/2072-6643/13/3/1008/pdf?version=1616307628",
 "Liu2024_Foods":       "https://www.mdpi.com/2304-8158/13/11/1649/pdf?version=1716562387",
 "Chen2017_SciRep":     "https://www.nature.com/articles/s41598-017-10376-0.pdf",
 "Gong2020_FrontMicro": "https://www.frontiersin.org/articles/10.3389/fmicb.2019.03129/pdf",
 "Wang2025_NAR":        "https://academic.oup.com/nar/article-pdf/53/11/gkaf478/63484892/gkaf478.pdf",
 "NatComm2019_aurofusarin": "https://www.nature.com/articles/s41467-019-11377-5.pdf",
 # 通过 DOI landing 尝试
 "Tannous2023_mBio":    "https://journals.asm.org/doi/epdf/10.1128/mbio.00769-23",
 "Yang2021_ActaPharm":  "https://www.sciencedirect.com/science/article/pii/S2211383521001428/pdfft?isDTMRedir=true&download=true",
 "Keigler2026_GutMicrobes": "https://www.tandfonline.com/doi/epdf/10.1080/19490976.2026.2677948?needAccess=true",
 # Europe PMC XML 作为文本 Fallback（非 PDF，用 .xml 扩展名）
}

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
res = []
def fetch(name, url, ext=".pdf"):
    dest = OUT / (name + ext)
    if dest.exists() and dest.stat().st_size > 8000: return "skip", "exists"
    r = subprocess.run(["curl","-L","-sS","-m","90","-A",UA,
                        "-H","Accept: application/pdf,*/*", "-o",str(dest),url],
                       capture_output=True, text=True)
    if r.returncode!=0:
        if dest.exists(): dest.unlink()
        return "FAIL", f"curl {r.returncode} {r.stderr.strip()[:80]}"
    if not dest.exists() or dest.stat().st_size < 8000:
        if dest.exists(): dest.unlink()
        return "FAIL", "too small"
    head = dest.open("rb").read(5)
    if ext==".pdf" and not head.startswith(b"%PDF"):
        if dest.exists(): dest.unlink()
        return "FAIL", f"not PDF {head!r}"
    return "OK", f"{dest.stat().st_size} B"

for n,u in SOURCES.items():
    s,m = fetch(n,u); res.append((n,s,m)); print(f"{s:5s} {n:28s} {m}"); time.sleep(0.5)

# Fallback: 对抓取失败的 PMC 条目，抓 fullTextXML（ Europe PMC 的 API 在服务器不通，
# 但 PMC 文章页可访问，试 ?report=xml ）
for name, pmcid in [("Shen2015_FBBB","PMC5611583"),("Tissue2025","PMC11969743"),
                    ("Premnath2018_BMC","PMC5870221"),("Hericenone_review","PMC13420232"),
                    ("EdibleFungi_gut_review","PMC10358859"),("Khatib2025","PMC12031845")]:
    dest = OUT / f"{name}.xml"
    if dest.exists() and dest.stat().st_size>8000: continue
    url=f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/?report=xml"
    r=subprocess.run(["curl","-L","-sS","-m","40","-A",UA,"-o",str(dest),url],capture_output=True,text=True)
    ok = dest.exists() and dest.stat().st_size>8000 and b"<" in dest.open("rb").read(100)
    if not ok:
        if dest.exists(): dest.unlink()
        print(f"FAIL {name:28s} XML fallback")
    else:
        print(f"OK   {name:28s} XML {dest.stat().st_size} B")

(OUT/"fetch_report_round2.json").write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding="utf-8")
print("done")
