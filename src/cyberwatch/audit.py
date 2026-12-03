"""Read-only Linux posture snapshot; no changes are made to the host."""
import hashlib, os, platform, socket
from pathlib import Path

def process_snapshot(limit=80):
    rows = []
    proc = Path("/proc")
    if not proc.is_dir(): return rows
    for item in proc.iterdir():
        if item.name.isdigit():
            try:
                comm = (item / "comm").read_text(errors="replace").strip()
                rows.append({"pid": int(item.name), "name": comm})
            except (OSError, PermissionError): pass
        if len(rows) >= limit: break
    return rows

def listening_ports():
    results = []
    for table in ("tcp", "tcp6", "udp", "udp6"):
        path = Path("/proc/net") / table
        try: lines = path.read_text().splitlines()[1:]
        except OSError: continue
        for line in lines:
            fields = line.split()
            if len(fields) > 3 and fields[3] == "0A":
                try: port = int(fields[1].rsplit(":", 1)[1], 16)
                except ValueError: continue
                results.append({"protocol_table": table, "port": port})
    return results

def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""): digest.update(chunk)
    return digest.hexdigest()

def snapshot():
    if platform.system() != "Linux":
        raise RuntimeError("This MVP currently supports Linux only")
    return {"hostname": socket.gethostname(), "platform": platform.platform(),
            "processes_sample": process_snapshot(), "listening_ports": listening_ports(),
            "limitations": ["Read-only local snapshot; not an EDR or malware scanner.",
                            "Process list is capped and may omit inaccessible details.",
                            "Socket ownership/PID correlation is not implemented."]}
