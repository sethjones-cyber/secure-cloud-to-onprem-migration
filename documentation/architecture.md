# Architecture and data flows

Ubuntu Server 24.04 LTS on a Lenovo mini PC hosts Immich 3.4.2, machine learning, PostgreSQL and Valkey through Docker Compose. PostgreSQL resides on local NVMe. Existing mobile backup continues directly to the NAS.

| Flow | Access |
|---|---|
| NAS originals to Immich | SMB 3.1.1, read-only host and container mounts |
| Immich generated data to NAS | Dedicated writable directory |
| Browser/mobile to Immich | LAN HTTP, TCP 2283 |
| Database dump to independent USB | Manual verified copy |

See the root README for the Mermaid diagram. The two NAS mounts refer to the same physical share, not independent backup devices. No VLAN isolation, TLS or remote VPN access was validated. Public examples use documentation-only addresses and generic paths.
