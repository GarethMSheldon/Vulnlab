#!/usr/bin/env python3
"""
Generic entry point used by `make reproduce`.
Delegates to the CVE-specific exploit script.
"""

import argparse
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cve", required=True, help="CVE identifier, e.g. CVE-2023-EXAMPLE")
    args = parser.parse_args()

    cve_dir = Path("cves") / args.cve
    exploit = cve_dir / "exploit" / "reproduce.py"

    if not exploit.exists():
        print(f"[-] No exploit script found at {exploit}")
        sys.exit(1)

    print(f"[*] Running reproduction for {args.cve}")
    result = subprocess.run([sys.executable, str(exploit)], check=False)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
