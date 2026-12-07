#!/usr/bin/env python3
"""
Build the patched version, run it, and execute remediation tests.
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path


def run(cmd, check=True):
    print(f"[+] {cmd}")
    return subprocess.run(cmd, shell=True, check=check)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cve", required=True)
    args = parser.parse_args()

    cve_dir = Path("cves") / args.cve
    if not cve_dir.exists():
        print(f"[-] CVE directory not found: {cve_dir}")
        sys.exit(1)

    # Stop any existing lab
    run(f"docker compose -f {cve_dir}/docker-compose.yml down -v", check=False)

    # Temporarily swap to patched app for this test
    # (In a real workflow you would have a separate Dockerfile.patch or build arg)
    print("[*] Note: For full automation, extend Dockerfile with a build target for 'patch'.")
    print("[*] For now, manually verify by copying patch/app.py over vulnerable/app.py and rebuilding.")
    print("[*] Running remediation tests against current lab (ensure patched version is running)...")

    # Run the remediation tests
    test_file = cve_dir / "tests" / "test_remediation.py"
    if test_file.exists():
        result = subprocess.run(
            [sys.executable, "-m", "pytest", str(test_file), "-v"],
            check=False,
        )
        sys.exit(result.returncode)
    else:
        print("[-] No remediation tests found")
        sys.exit(1)


if __name__ == "__main__":
    main()
