# CyberWatch v0.1.0 — Initial MVP

## Overview

CyberWatch 0.1.0 is the first documented MVP of a read-only Linux security posture snapshot utility. It collects a bounded, point-in-time view of selected local system information and does not modify system settings or terminate processes.

## Included

- Linux platform guard.
- Bounded process-name snapshot from `/proc`.
- Listening TCP port inventory from Linux procfs.
- SHA-256 file hashing utility.
- JSON output and command-line interface.
- Automated test coverage and GitHub Actions CI.

## Important limitations

- Process details may be unavailable because of permissions or procfs configuration.
- The output is a point-in-time snapshot, not continuous monitoring or a complete endpoint-detection system.
- Process-to-socket ownership mapping, DNS telemetry, file-integrity baselines, startup-service analysis, firewall auditing, alerting, event history, and graphical interfaces are not included in this MVP.

## Install and run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
pytest -q
cyberwatch
cyberwatch --output system-snapshot.json
cyberwatch --hash /etc/hosts
```

Run with appropriate local permissions. Review the output as a limited snapshot, not as proof that a system is secure.

## Ownership

Copyright (c) 2026 Error_404 (solve-error404). All Rights Reserved. No license is granted. See the repository LICENSE file.
