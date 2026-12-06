# Security controls and residual risks

| Risk | Implemented mitigation | Residual risk |
|---|---|---|
| Original modification | Read-only CIFS and container binds | Writable share credentials have broader rights |
| Missing NAS at boot | systemd mount dependencies, CIFS checks, no implicit bind path creation | Runtime mount failure not monitored |
| Credential disclosure | Root-owned mode-600 credentials file; secrets excluded from repository | Dedicated scoped account recommended |
| Duplicate or corrupt transfers | SHA-256 and ZIP integrity checks | Exact matches only |
| Database loss | Manual dump, readability check and independent copy | Restore not tested |
| IP drift | Static Netplan and router reservation | No high availability |
| Remote exposure | LAN access intended | TLS, firewall exposure and VPN not validated |

Docker restart policies were disabled in favor of mount-gated startup. This trades automatic crash restart for safer boot ordering. Add monitoring and controlled recovery before treating the design as production-grade. No claim of formal compliance or complete disaster recovery is made.
