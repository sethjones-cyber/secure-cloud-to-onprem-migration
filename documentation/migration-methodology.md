# Migration methodology

Four Google Takeout ZIP archives (~165 GiB) were integrity tested, extracted separately, checked for relative-path collisions and merged without overwriting. Original archives and JSON metadata were retained.

ExifTool audits covered 18,410 media files. 17,925 had existing dates; 485 lacked dates and were assigned candidate timestamps from Google JSON. Matching included edited filenames and alternate suffixes. XMP sidecars preserved original media bytes. Candidate dates are not independently authenticated.

SHA-256 comparison identified 18,141 unique source hashes, 16,350 already present on the NAS and 1,791 missing. One representative per missing hash was copied (~11.38 GiB). 43 associated XMP files and 490 sidecars for existing NAS paths were copied, for 2,324 verified new files. Existing originals were not overwritten or removed. Exact hashing does not detect perceptual duplicates. Album membership and all Google-specific metadata were not migrated.

The scripts in this repository are reconstructed, read-only planning and verification examples, not the exact historical scripts. Review paths and reports before any transfer.
