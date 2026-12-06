# Backup and recovery validation

Observed daily dump schedule: 02:00, retention 14. Latest scheduled dump at inspection was seven days old; future execution must be checked.

Manual custom-format PostgreSQL dump (327 MB) was created on NAS, read through pg_restore to /dev/null (exit 0), copied to an independent USB drive and compared with SHA-256 (identical). Four original Takeout ZIPs were also confirmed present on USB after reboot.

## Recovery test plan (not executed)
1. Prepare an isolated compatible Immich/PostgreSQL environment with required extensions.
2. Copy a verified dump and configuration; never target the live database.
3. Restore into an empty test database with compatible roles and extensions.
4. Validate schema, asset counts, representative metadata and application access with test storage.
5. Record elapsed time, failures and recovery objectives.

Archive readability is not proof of restorability. USB contains Takeout and a manual database dump, not a complete independent NAS backup. Preserve cloud copies until backup coverage and account storage are verified.
