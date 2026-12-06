# Troubleshooting case studies

## Root filesystem exhaustion
Observed 100% utilization and 35 MB free. Disk usage investigation identified ~51 GiB encoded video and ~19 GiB thumbnails. Stopped Compose, copied generated storage to NAS, checked with checksum-based rsync dry run, redirected UPLOAD_LOCATION and validated playback before removing the redundant local generated data. PostgreSQL stayed local. Later root usage: 32%, 72.7 GiB free.

## DHCP conflict after reboot
Expected SSH address became unreachable. Local interface inspection showed an unexpected DHCP address alongside a static secondary address. A later Netplan file enabled DHCP. Reserved intended address on router, consolidated static configuration, disabled cloud-init network regeneration, used netplan try with rollback and rebooted. SSH, CIFS and four healthy containers returned.

## XMP dates
A sample edited photo had no embedded capture date. Sidecar held a 2014 candidate date while UI showed 2025. Container access was verified; individual refresh did not resolve it. Sidecar discovery queued ~58,700 assets and triggered extraction. Later two same-name results showed different dates including the restored date. Historical accuracy and complete application remain unverified; neither original was deleted.
