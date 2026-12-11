#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract CDS features from NCBI GenBank gbff -> GTF for salmon decoy-aware indexing.
Pure Python stdlib (no BioPython needed). Parses FEATURES table location strings.
"""
import gzip, re, sys
from pathlib import Path

GBFF = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("genome/genomic.gbff.gz")
OUT  = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("genome/genes.gtf")

def parse_location(loc):
    """Handle join(...) and complement(...) with < > fuzzy bounds. Return (seqid, segments[(start,end,strand)])."""
    loc = loc.strip()
    strand = "-" if loc.startswith("complement(") else "+"
    inner = re.sub(r"^(complement|join)\(", "", loc)
    inner = inner.rstrip(")")
    # split join parts at top level
    parts = re.split(r",(?![^()]*\))", inner) if "join(" in loc else [inner]
    segs = []
    for p in parts:
        p = p.strip().strip("()")
        nums = re.findall(r"[<>]?(\d+)\.\.[<>]?(\d+)", p)
        if not nums:
            nums = re.findall(r"[<>]?(\d+)", p)
            if nums: segs.append((int(nums[0]), int(nums[0]), strand))
        else:
            segs.append((int(nums[0][0]), int(nums[0][1]), strand))
    return segs

seqid = None
in_features = False
current_gene = None
n_genes = n_cds = 0
out_lines = []

with gzip.open(GBFF, "rt", encoding="utf-8", errors="replace") as f:
    for line in f:
        if line.startswith("LOCUS       "):
            seqid = line.split()[1]
            continue
        if line.startswith("FEATURES             Location/Qualifiers"):
            in_features = True
            continue
        if not in_features:
            continue
        if line.startswith("ORIGIN") or line.startswith("//"):
            in_features = False
            continue
        # new feature: 5-space indent + key + location
        m = re.match(r"^ {5}(\S+)\s+(.+)$", line.rstrip("\n"))
        if m:
            key, loc = m.group(1), m.group(2)
            if key == "gene":
                current_gene = {"id": f"gene{n_genes+1}", "name": f"gene{n_genes+1}", "loc": loc}
                n_genes += 1
            elif key == "CDS" and seqid:
                segs = parse_location(loc)
                gid = current_gene["id"] if current_gene else f"gene{n_cds+1}"
                gname = current_gene["name"] if current_gene else f"gene{n_cds+1}"
                tid = f"{gid}.T1"
                n_cds += 1
                for i,(s,e,st) in enumerate(segs, 1):
                    attrs = f'gene_id "{gid}"; transcript_id "{tid}"; gene_name "{gname}";'
                    out_lines.append(f"{seqid}\tNCBI\tCDS\t{s}\t{e}\t.\t{st}\t0\t{attrs}\n")
                current_gene = None

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("".join(out_lines), encoding="utf-8")
print(f"Wrote {OUT}: {n_cds} CDS loci, {len(out_lines)} exons, {n_genes} gene features")
