# Reusable examples

These scripts are newly reconstructed examples, not historical evidence or tested deployment automation. Python 3.11+ is required for hash_plan.py. It reads files and prints a JSON report; redirect to a private file because paths may identify personal media. It excludes JSON and XMP but does not classify other file types. Use only mounted, intended directories.

```bash
python3 scripts/hash_plan.py /path/to/staging /path/to/nas > private-plan.json
bash scripts/verify-backup.sh /path/to/backup.dump /path/to/copy.dump
```

No script deletes or copies originals. Backup verification checks byte equality only, not restorability.
