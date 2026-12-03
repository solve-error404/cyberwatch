import argparse, json
from .audit import snapshot, sha256_file

def main():
    parser = argparse.ArgumentParser(description="Read-only local Linux security snapshot")
    parser.add_argument("--hash", dest="file_path", help="Calculate SHA-256 of a file")
    parser.add_argument("--output", help="Write JSON snapshot to this path")
    args = parser.parse_args()
    report = {"sha256": sha256_file(args.file_path)} if args.file_path else snapshot()
    rendered = json.dumps(report, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle: handle.write(rendered + "\n")
    print(rendered)

if __name__ == "__main__": main()
