# CyberWatch — implementation status

## Implemented in 0.1.0
- Linux-only, read-only host snapshot.
- Bounded process-name sample from `/proc`.
- Listening TCP port inventory from `/proc/net`.
- SHA-256 hashing for a user-specified file.
- JSON output, CLI, unit test, and CI workflow.

## Limitations
This is not an EDR, antivirus, or continuous monitor. It does not yet map sockets to owning processes, inspect DNS traffic, assess firewall rules, monitor file changes, inspect startup services, or maintain alert history. The process sample is bounded and may omit inaccessible entries.

## Next milestones
1. Add stable process/socket correlation and UDP inventory validation.
2. Add user-controlled file-integrity baselines and drift alerts.
3. Add startup-service and firewall posture checks with platform-specific tests.
4. Add event history, alert rules, and a local-first security timeline.
5. Add Windows/macOS collectors, then React/TypeScript web and Tauri desktop interfaces.

## Safety
The current commands are read-only. Future response actions must be opt-in, auditable, and reversible.