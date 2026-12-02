#!/bin/bash
# One run of the cohort through the SRA's copy on public cloud storage: fetch the run's file, check it, dump its reads
# and keep every read that holds an exact 31-mer of the seeds, as analysis/obelisk_fetch_count.py does for the archive's
# FASTQ files. Run in the Linux environment: bash tools/sra_filter.sh RUN SEEDS OUTFILE WORKDIR EXPECTED_SPOTS URL SIZE MD5
# Needs curl, grep and the SRA toolkit in ~/.local/sratoolkit (built by `python init.py --sra`).
# URL, SIZE and MD5 are those the SRA's location service gives for the free copy of the run (analysis/obelisk_fetch_count.py asks it).
# The file is fetched with resumption, its size and MD5 are compared with the service's, `vdb-validate` checks the checksums inside it, the spots
# the file declares must be the number the archive gives for the run (EXPECTED_SPOTS), and the records dumped must be that number or twice it
# (two reads to a spot). Exit 0 only if all hold.
set -u
RUN="$1"; SEEDS="$2"; OUT="$3"; WORK="$4"; EXPECTED="$5"; URL="$6"; SIZE="$7"; MD5="$8"
TOOLS="$HOME/.local/sratoolkit/bin"
FILE="$WORK/$RUN.sra"
mkdir -p "$WORK"
for attempt in 1 2 3 4 5 6; do
  curl -sS -L --retry 10 --retry-delay 5 -C - -A "recurrent-abiogenesis-sra-fetch/1.0" -o "$FILE" "$URL" && [ "$(stat -c %s "$FILE")" = "$SIZE" ] && break
  sleep 10
done
[ "$(stat -c %s "$FILE")" = "$SIZE" ] || { echo "$RUN: size differs after six attempts" >&2; rm -f "$FILE"; exit 3; }
[ "$(md5sum "$FILE" | cut -d" " -f1)" = "$MD5" ] || { echo "$RUN: MD5 differs from the location service's" >&2; rm -f "$FILE"; exit 3; }
"$TOOLS/vdb-validate" "$FILE" > "$WORK/$RUN.validate" 2>&1 || { echo "$RUN: vdb-validate failed" >&2; rm -f "$FILE"; exit 4; }
grep -q "is consistent" "$WORK/$RUN.validate" || { echo "$RUN: vdb-validate did not say consistent" >&2; rm -f "$FILE"; exit 4; }
SPOTS=$("$TOOLS/sra-stat" --quick "$FILE" 2>/dev/null | head -1 | sed 's/^[^|]*||//' | cut -d: -f1)
[ "$SPOTS" = "$EXPECTED" ] || { echo "$RUN: the file declares $SPOTS spots, the archive $EXPECTED" >&2; rm -f "$FILE"; exit 6; }
"$TOOLS/fastq-dump" -Z --split-spot --defline-seq '@$ac.$si/$ri' --defline-qual '+' "$FILE" 2>"$WORK/$RUN.dump.err" \
  | tee >(awk 'NR%4==1{n++} END{print n+0 > "'"$WORK/$RUN.records"'"}') \
  | grep -B1 -F -f "$SEEDS" > "$OUT.part"
RC=("${PIPESTATUS[@]}")
[ "${RC[0]}" = "0" ] && { [ "${RC[2]}" = "0" ] || [ "${RC[2]}" = "1" ]; } || { echo "$RUN: dump exit ${RC[*]}" >&2; rm -f "$OUT.part"; exit 5; }
sleep 1
REC=$(cat "$WORK/$RUN.records")
{ [ "$REC" = "$EXPECTED" ] || [ "$REC" = "$((EXPECTED * 2))" ]; } || { echo "$RUN: $REC records dumped for $EXPECTED spots" >&2; rm -f "$OUT.part"; exit 7; }
echo "$RUN spots=$SPOTS records_dumped=$REC" > "$WORK/$RUN.counts"
mv "$OUT.part" "$OUT"
rm -f "$FILE"
exit 0
