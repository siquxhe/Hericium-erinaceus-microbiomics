#!/usr/bin/env bash
# Fig 3: subsampled FASTQ download + salmon quant on CORRECT Hericium genome.
# Range-based chunked download (200 MB per sample) to stay within resources.
# Run on server: bash fetch_and_quant.sh
set -e
BASE=/home/wuyanching/biotools/fungal_rnaseq
SALMON=/home/wuyanching/biotools/local/root/usr/bin/salmon
export LD_LIBRARY_PATH=/home/wuyanching/biotools/local/root/usr/lib/x86_64-linux-gnu
cd "$BASE"
mkdir -p raw quant logs

# run_accession|group (from ENA portal API, verified 2026-12-11)
RUNS=(
"SRR7791366|MK"
"SRR7791369|MK"
"SRR7791367|MK"
"SRR7791371|DK"
"SRR7791370|DK"
"SRR7791368|DK"
"SRR7791373|FB"
"SRR7791372|FB"
"SRR7791365|FB"
)
PREFIX=("006" "009" "007" "001" "000" "008" "003" "002" "005")
CHUNK=$((200*1024*1024))   # 200 MB per sample

for i in "${!RUNS[@]}"; do
  ACC="${RUNS[$i]%%|*}"; GRP="${RUNS[$i]##*|}"
  P="${PREFIX[$i]}"
  F1="raw/${ACC}_1.fastq.gz"; F2="raw/${ACC}_2.fastq.gz"
  URL1="https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR779/${P}/${ACC}/${ACC}_1.fastq.gz"
  URL2="https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR779/${P}/${ACC}/${ACC}_2.fastq.gz"
  if [ ! -s "$F1" ]; then
    echo "[$(date +%T)] fetching $ACC ($GRP) R1 first ${CHUNK} bytes"
    curl -sSL -m 300 -r 0-$((CHUNK-1)) "$URL1" -o "$F1" || { echo "FAILED $ACC R1"; continue; }
  fi
  if [ ! -s "$F2" ]; then
    echo "[$(date +%T)] fetching $ACC ($GRP) R2 first ${CHUNK} bytes"
    curl -sSL -m 300 -r 0-$((CHUNK-1)) "$URL2" -o "$F2" || { echo "FAILED $ACC R2"; continue; }
  fi
  # gzip truncation from Range requests is expected; salmon tolerates truncated last record
  if [ ! -s "quant/${ACC}.quant.sf" ]; then
    echo "[$(date +%T)] quantifying $ACC"
    "$SALMON" quant -i genome/salmon_index -l A \
      -1 "$F1" -2 "$F2" --gcBias --seqBias \
      -o "quant/${ACC}" > "logs/${ACC}.log" 2>&1 || echo "QUANT FAILED $ACC (see logs)"
  fi
done
echo "[$(date +%T)] DONE"
