# Sanitized configuration examples

These are illustrative excerpts reconstructed from the deployed design, not complete drop-in files. Replace placeholders, use the official version-compatible Immich Compose release, validate with docker compose config, and review network changes locally with rollback protection. Do not commit .env, SMB credentials or real network details.

- compose-storage.example.yml: merge storage mounts into the official immich-server service; set restart: "no" on all four services if using the illustrated systemd startup policy.
- fstab.example: two SMB mounts, one read-only and one writable.
- immich.service.example: mount-gated startup. Requires working CIFS mounts and Docker.
- netplan.example.yml: documentation-only addresses; do not apply unchanged.
