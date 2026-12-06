#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 2 ]]; then
  echo "Usage: $0 ORIGINAL COPY" >&2
  exit 2
fi
[[ -s "$1" && -s "$2" ]] || { echo "Missing or empty backup" >&2; exit 2; }
a=$(sha256sum < "$1")
b=$(sha256sum < "$2")
if [[ "$a" == "$b" ]]; then
  echo "SHA-256 match: $a"
else
  echo "SHA-256 mismatch" >&2
  exit 1
fi
