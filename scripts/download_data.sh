#!/usr/bin/env bash
# Download the video games part of Amazon Reviews 2023 into data/raw/. About 1 GB, or a few MB with --ratings-only.
# It doesn't come with a license. Use it for studying and don't upload the files anywhere, not even to a private repository.
#
#   bash scripts/download_data.sh --ratings-only    # enough for weeks 1 and 2
#   bash scripts/download_data.sh                   # everything
set -euo pipefail
cd "$(dirname "$0")/.."

BASE="https://mcauleylab.ucsd.edu/public_datasets/data/amazon_2023"
mkdir -p data/raw

fetch() {  # fetch <path on the server> <local name>. Continues a broken download and keeps a finished one.
  if [ -f "data/raw/$2" ]; then echo "data/raw/$2 is already there"; return; fi
  curl -fL --retry 3 -C - "$BASE/$1" -o "data/raw/$2.part"
  gzip -t "data/raw/$2.part" || { echo "$2 is damaged. Delete data/raw/$2.part and try again." >&2; exit 1; }
  mv "data/raw/$2.part" "data/raw/$2"
}

fetch benchmark/5core/rating_only/Video_Games.csv.gz ratings_5core.csv.gz
if [ "${1:-}" != "--ratings-only" ]; then
  fetch raw/meta_categories/meta_Video_Games.jsonl.gz meta_Video_Games.jsonl.gz
  fetch raw/review_categories/Video_Games.jsonl.gz Video_Games.jsonl.gz
fi
ls -lh data/raw
