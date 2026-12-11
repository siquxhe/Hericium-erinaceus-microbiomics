#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""探测各 DOI 的开放 PDF 直链（Unpaywall），只输出 URL 不下载。"""
import json, subprocess, sys, time

DOIS = [
 "10.3390/nu13031008",            # Xie 2021 Nutrients
 "10.3390/foods13111649",         # Liu 2024 Foods
 "10.1038/s41598-017-10376-0",    # Chen 2017 Sci Rep
 "10.3389/fmicb.2019.03129",      # Gong 2020
 "10.1016/j.micres.2026.128690",  # Microbiol Res 2026
 "10.1371/journal.ppat.1006578",  # Uehling 2017
 "10.1371/journal.ppat.1007184",  # Kunzler 2018
 "10.1038/s41467-019-11377-5",    # Nat Commun 2019
 "10.1128/mbio.00769-23",         # Tannous 2023
 "10.1021/acs.orglett.9b00984",   # Ma 2019
 "10.1016/j.apsb.2021.03.028",    # Yang 2021
 "10.1080/19490976.2026.2677948", # Keigler 2026
 "10.1093/nar/gkaf478",           # Wang 2025 NAR
 "10.1186/s40168-026-02341-9",    # 对照：库里那篇
]

for doi in DOIS:
    url = f"https://api.unpaywall.org/v2/{doi}?email=libagent@localhost"
    r = subprocess.run(["curl","-sS","-m","25",url], capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
        if "error" in d:
            print(f"{doi:38s} ERR {d['error'][:60]}"); continue
        best = d.get("best_oa_location") or {}
        pdf = best.get("url_for_pdf")
        land = best.get("url")
        print(f"{doi:38s} oa={d.get('is_oa')} pdf={pdf or 'NONE'} land={land or ''}")
    except Exception as e:
        print(f"{doi:38s} PARSE_FAIL {r.stdout[:80]}")
    time.sleep(0.35)
