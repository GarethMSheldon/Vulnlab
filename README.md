# VulnLab – Vulnerability Reproduction and Remediation Framework

**Purpose**  
Controlled, isolated environment for security engineers to:

- Deploy intentionally vulnerable applications
- Reproduce documented CVEs with reliable scripts
- Identify root causes in source code
- Develop and validate patches
- Run regression tests proving the vulnerability is fixed
- Generate clear before/after security reports

Designed to match expectations for engineers who must demonstrate practical vulnerability handling (reproduction → root cause → fix → verification).

## Quick Start

```bash
# Clone and enter
git clone <your-repo-url> vulnlab
cd vulnlab

# Start the example lab
make lab-up

# Reproduce the example vulnerability
make reproduce CVE=CVE-2023-EXAMPLE

# Apply the patch and verify
make patch-test CVE=CVE-2023-EXAMPLE

# Generate report
make report CVE=CVE-2023-EXAMPLE
```

## Requirements

- Docker + Docker Compose
- Python 3.11+
- Make
- (Optional) Go 1.21+ for advanced checkers
- GitHub account for Actions / CodeQL

## Project Layout

```
vulnlab/
├── labs/                  # Base intentionally vulnerable applications
├── cves/                  # One directory per CVE (reproduction + patch + tests)
├── tools/                 # Scanners, report generators, helpers
├── scripts/               # Automation helpers
├── docs/                  # Architecture and contribution guides
└── .github/workflows/     # CI: Semgrep, CodeQL, regression tests
```

## Adding a New CVE

See [docs/how-to-add-a-cve.md](docs/how-to-add-a-cve.md).

## Safety Model

- All labs run in isolated Docker networks
- No external network access by default
- Resource limits and non-root containers where possible
- Exploits are written only against the local lab instances
- This repository is for defensive security research and training only

## License

MIT (see LICENSE)
