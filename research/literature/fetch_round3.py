#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""补抓 round3：走 PMC ?report=xml 通道 + MDPI 补充材料。"""
import subprocess, time
from pathlib import Path

OUT = Path.home()/"biotools"/"fungal_papers"/"pdfs"
OUT.mkdir(parents=True, exist_ok=True)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"

# (name, url, ext)
JOBS = [
 ("Wang2025_NAR_mycovirus", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12167651/?report=xml", ".xml"),
 ("Daskalov2023_iScience",  "https://pmc.ncbi.nlm.nih.gov/articles/PMC10197012/?report=xml", ".xml"),
 ("Tannous2023_mBio_LaeA",  "https://pmc.ncbi.nlm.nih.gov/articles/PMC10294623/?report=xml", ".xml"),
 ("Keigler2026_GutMicrobes","https://pmc.ncbi.nlm.nih.gov/articles/PMC13217915/?report=xml", ".xml"),
 ("Xie2021_supplement",     "https://mdpi-res.com/d_attachment/nutrients/nutrients-13-01008/article_deploy/nutrients-13-01008-s001.zip", ".zip"),
]

for name, url, ext in JOBS:
    dest = OUT/(name+ext)
    if dest.exists() and dest.stat().st_size > 8000:
        print(f"skip {name}"); continue
    cmd = ["curl","-L","-sS","-m","90","-A",UA,"-o",str(dest),url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not dest.exists() or dest.stat().st_size < 8000:
        if dest.exists(): dest.unlink()
        print(f"FAIL {name:28s} rc={r.returncode} {r.stderr.strip()[:70]}")
        continue
    head = dest.open("rb").read(100)
    if ext==".xml" and b"<" not in head:
        dest.unlink(); print(f"FAIL {name:28s} not XML"); continue
    if ext==".zip" and not head.startswith(b"PK"):
        dest.unlink(); print(f"FAIL {name:28s} not ZIP"); continue
    print(f"OK   {name:28s} {dest.stat().st_size//1024} KB")
    time.sleep(0.5)
