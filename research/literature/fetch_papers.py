#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""在服务器上批量抓取关键论文 PDF（只读公网，不写文献库）。
用法: python3 fetch_papers.py <输出目录>
逐条尝试多个开放渠道，失败如实记录，不伪造文件。"""
import os, sys, re, time, json, subprocess
from pathlib import Path

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "下载" / "fungal_papers"
OUT.mkdir(parents=True, exist_ok=True)

# 短名 -> [(url, 描述)]，按顺序尝试；PMC 优先（最稳）
SOURCES = {
 "Xie2021_Nutrients": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC8004025/pdf/nutrients-13-01008.pdf","PMC")],
 "Liu2024_Foods_17strains": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC11172171/pdf/foods-13-01649.pdf","PMC")],
 "Chen2017_SciRep_genome": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC5579188/pdf/s41598-017-10376-0.pdf","PMC")],
 "Gong2020_FrontMicrobiol": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC7005679/pdf/fmicb-10-03129.pdf","PMC")],
 "Shen2015_FBBB_erinacine": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC5611583/pdf/1475-2859-14-145.pdf","PMC")],
 "Tissue2025_Hericium": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC11969743/pdf/","PMC-dir")],
 "Uehling2017_PLoS_fungal_immune": [("https://journals.plos.org/plospathogens/article/file?id=10.1371/journal.ppat.1006578&type=printable","PLOS")],
 "Daskalov2023_iScience_immune": [("https://www.sciencedirect.com/science/article/pii/S2589004223010308/pdfft","Elsevier-OA")],
 "Kunzler2018_PLoS_fungal_defense": [("https://journals.plos.org/plospathogens/article/file?id=10.1371/journal.ppat.1007184&type=printable","PLOS")],
 "Wang2025_NAR_mycovirus_methyl": [("https://academic.oup.com/nar/article-pdf/53/11/gkaf478/","OUP")],
 "NatComm2019_aurofusarin_predator": [("https://www.nature.com/articles/s41467-019-11377-5.pdf","Nature")],
 "Tannous2023_mBio_LaeA_community": [("https://journals.asm.org/doi/pdf/10.1128/mbio.00769-23","ASM")],
 "Ma2019_OrgLett_fumihopaside": [("https://pubs.acs.org/doi/pdf/10.1021/acs.orglett.9b00984","ACS")],
 "Premnath2018_BMC_mutacin": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC5870221/pdf/12866-018-1284-2.pdf","PMC")],
 "Yang2021_ActaPharmSinB_yeast": [("https://www.sciencedirect.com/science/article/pii/S2211383521001428/pdfft","Elsevier-OA")],
 "Hericenone_scoping_review": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC13420232/pdf/","PMC-dir")],
 "Keigler2026_GutMicrobes": [("https://www.tandfonline.com/doi/pdf/10.1080/19490976.2026.2677948","Taylor")],
 "Gonzalez2026_JTranslSci_RCT": [("https://www.oatext.com/pdf/JTS-11-490.pdf","OAText")],
 "EdibleFungi_gut_review": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC10358859/pdf/","PMC-dir")],
 "MV2026_preprint": [("https://www.researchsquare.com/article/rs-8698276/latest.pdf","ResearchSquare")],
 "Khatib2025_Metabolomics_MassIVE": [("https://pmc.ncbi.nlm.nih.gov/articles/PMC12031845/pdf/","PMC-dir")],
 "CRISPR_edible_fungi_review": [("https://mdpi-res.com/d_attachment/jof/jof-11-00310/article_deploy/jof-11-00310.pdf","MDPI")],
}

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
results = []

def try_fetch(name, url, dest):
    cmd = ["curl","-L","-sS","-m","45","-A",UA,"-o",str(dest),url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return False, f"curl rc={r.returncode}: {r.stderr.strip()[:120]}"
    if not dest.exists() or dest.stat().st_size < 8000:
        return False, f"too small ({dest.stat().st_size if dest.exists() else 0} B)"
    head = dest.open("rb").read(5)
    if not head.startswith(b"%PDF"):
        return False, f"not PDF (head={head!r})"
    return True, f"{dest.stat().st_size} B"

for name, urls in SOURCES.items():
    dest = OUT / f"{name}.pdf"
    if dest.exists() and dest.stat().st_size > 8000:
        results.append((name,"skip","already exists")); continue
    ok, msg = False, "no attempt"
    for url, label in urls:
        ok, msg = try_fetch(name, url, dest)
        if ok:
            results.append((name,"OK",f"{label} · {msg}")); break
    if not ok:
        if dest.exists(): dest.unlink()
        results.append((name,"FAIL",msg[:160]))
    time.sleep(0.4)

(OUT / "fetch_report.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
for n,s,m in results: print(f"{s:6s} {n:38s} {m}")
print(f"\nSaved {sum(1 for _,s,_ in results if s=='OK')}/{len(results)} PDFs to {OUT}")
