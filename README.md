# Secure Cloud-to-On-Premises Photo Migration and Self-Hosted Immich Deployment

**Home Lab Portfolio | December 2026 | Operational; disaster recovery testing pending**

## Overview
I migrated missing Google Photos media into an existing NAS collection and deployed Immich on a dedicated Ubuntu mini PC. The objectives were to reduce cloud dependency, preserve originals, avoid redundant transfers, and retain the existing mobile backup workflow.

## Results
| Metric | Result |
|---|---:|
| Google Takeout archives | 4 (~165 GiB) |
| Media analyzed | 18,410 |
| Unique media hashes | 18,141 |
| Unique media already on NAS | 16,350 (90.13%) |
| Missing media transferred | 1,791 (~11.38 GiB) |
| Redundant transfers avoided | 16,619 (90.27% of input media) |
| XMP sidecars copied | 533 |
| New NAS files verified | 2,324 |
| Internal storage available after remediation | ~74 GB |
| Manual database backup | 327 MB; two matching copies |

## Architecture
```mermaid
flowchart LR
    G[Google Takeout] --> W[Independent USB staging drive]
    W --> H[SHA-256 comparison and metadata audit]
    H -->|Missing media and XMP| N[NAS originals]
    P[Mobile devices] -->|Existing NAS backup| N
    N -->|Read-only SMB and bind mounts| I[Immich server]
    I -->|Writable dedicated directory| S[NAS generated media and backups]
    I --> D[PostgreSQL on local NVMe]
    I <--> R[Valkey]
    I <--> M[Machine learning]
    S -->|Verified DB backup copy| W
    B[LAN browser or mobile app] --> I
```
The NAS directories are on the same physical device. The host runs Ubuntu Server 24.04 LTS, Docker Compose and Immich 3.4.2 on a Lenovo mini PC.

## Migration methodology
1. Retain original archives on the source computer and independent USB storage; validate ZIP integrity.
2. Extract separately, check path collisions and merge without overwriting. Retain Google JSON sidecars.
3. Audit timestamps using ExifTool. Create non-destructive XMP sidecars for 485 media files missing capture dates using candidate Google JSON timestamps.
4. Compare SHA-256 media hashes against NAS content and select one representative per missing hash. Exact hashing does not detect visually similar or re-encoded media.
5. Transfer 1,791 missing media files and 43 associated XMP files, plus 490 XMP files beside matching existing NAS media. Verify all 2,324 destination files against sources. No original media overwritten or deleted.

## Security and resilience controls
| Control | Implementation |
|---|---|
| Original media protection | Read-only CIFS and container bind mounts |
| Credentials | Root-owned SMB credentials file, mode 600 |
| Data integrity | ZIP tests, SHA-256 comparisons and verified transfers |
| Startup dependencies | systemd requires Docker and NAS mounts; verifies CIFS before startup |
| Missing path protection | Compose bind syntax with create_host_path disabled |
| Network stability | Persistent Netplan configuration and router reservation |
| Database protection | Daily dump configuration, 14-dump retention and manual backup on two devices |

The writable SMB account has broader share access than the container's mapped generated-media directory. Startup checks do not continuously monitor mounts. Container restart policies were disabled to avoid bypassing startup checks; automatic crash recovery remains future work. VLAN isolation and encrypted remote access were not validated.

## Troubleshooting
### Storage exhaustion
Root reached 100% utilization with 35 MB available due to approximately 51 GiB of encoded videos and 19 GiB of thumbnails. I stopped Compose, copied generated storage to NAS, verified the copy using checksum-based rsync dry run, changed the upload location, validated playback and removed the redundant local generated-data copy. PostgreSQL remained local. Approximately 74 GB became available; later inspection showed 72.7 GiB free and 32% utilization.

### DHCP configuration conflict
SSH became unreachable at the expected address after reboot because a second Netplan file enabled DHCP. I reserved the intended address on the router, consolidated static configuration, disabled cloud-init network regeneration, tested with Netplan rollback protection and rebooted. SSH, both CIFS mounts and all four healthy containers returned.

### Metadata discrepancies
An edited photo displayed a date inconsistent with its filename and restored XMP timestamp. ExifTool confirmed no embedded capture date, and the container could access the sidecar. Individual metadata refresh did not resolve the discrepancy. Sidecar discovery queued approximately 58,700 assets, followed by metadata extraction. A later search showed two same-name results with different dates, including the restored date. This is evidence consistent with sidecar recognition for one result, not proof of historical accuracy or complete library-wide application. Originals were not modified to force dates.

## Validation
| Test | Observed result |
|---|---|
| Reboot and SSH | Passed |
| Kernel update | 6.8.0-151-generic confirmed |
| CIFS mounts | Intended read-only and read/write modes confirmed |
| Compose health | Four healthy containers after reboot |
| Web interface | Loaded after reboot; photo/video playback confirmed before reboot |
| Background jobs | Initially idle; sidecar discovery completed; extraction waiting count later zero |
| Manual DB backup | pg_dump custom format, 327 MB |
| Archive readability | pg_restore output to /dev/null, exit 0 |
| Independent backup copy | SHA-256 hashes matched |

## Remaining work
- Restore the database in an isolated environment; archive readability is not a restore test.
- Verify nightly dumps resume; latest scheduled dump observed was seven days old.
- Independently back up all NAS originals and deployment configuration, preferably with an offsite copy. The USB drive currently protects Takeout and a manual DB dump, not the entire NAS.
- Validate complete indexing and historical metadata where authoritative dates exist.
- Add monitoring, scoped NAS credentials, controlled crash recovery and VPN access.
- Verify cloud backup coverage and account storage before deleting cloud media or cancelling the subscription.

## Skills demonstrated
Linux administration, Docker Compose, SMB/CIFS, systemd, Netplan, PostgreSQL backup, SHA-256 integrity verification, metadata auditing, least-privilege design, incident troubleshooting and technical documentation.

## References
- [Immich](https://docs.immich.app/)
- [Docker Compose](https://docs.docker.com/compose/)
- [ExifTool](https://exiftool.org/)
- [PostgreSQL backup](https://www.postgresql.org/docs/14/backup.html)

Public evidence is summarized from the deployment session. Raw logs, private paths, credentials and family media are intentionally excluded.

## Repository navigation
- [Architecture](documentation/architecture.md)
- [Migration methodology](documentation/migration-methodology.md)
- [Security controls](documentation/security-controls.md)
- [Troubleshooting](documentation/troubleshooting.md)
- [Backup validation](documentation/backup-validation.md)
- [Sanitized configuration examples](configurations/README.md)
- [Reusable scripts](scripts/README.md)
- [Evidence inventory](screenshots/README.md)
