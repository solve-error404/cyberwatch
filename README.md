# CyberWatch

[![Tests](https://github.com/solve-error404/cyberwatch/actions/workflows/tests.yml/badge.svg)](https://github.com/solve-error404/cyberwatch/actions/workflows/tests.yml)

**Personal Security Command Center**  
Building security. Solving problems.  
Created by **Error_404** — GitHub: **solve-error404**.

CyberWatch is a read-only Linux security posture snapshot utility. It samples process names from `/proc`, lists listening TCP ports from Linux procfs, and can calculate a SHA-256 digest for a file. It does not change system settings or terminate processes.

## Current release: 0.1.0 MVP

Implemented: Linux platform guard, bounded process snapshot, listening TCP port inventory, file SHA-256 utility, JSON output, CLI, test, and CI workflow.

Not yet implemented: continuous monitoring, DNS telemetry, process-to-socket ownership mapping, file-integrity baselines, startup-service analysis, firewall auditing, alerting, event history, web dashboard, or desktop application.

## Kali Linux setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
pytest -q
```

## Run

```bash
cyberwatch
cyberwatch --output system-snapshot.json
cyberwatch --hash /etc/hosts
```

Some process details may be unavailable due to permissions or procfs settings. The output is a point-in-time snapshot, not a complete endpoint-detection system.

## Ownership

Copyright (c) 2026 Error_404 (solve-error404). **All Rights Reserved.** No license is granted to use, copy, modify, distribute, sublicense, or create derivative works from this software without prior written permission. See `LICENSE`.

**Building security. Solving problems.**
