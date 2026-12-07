# VulnLab Architecture

## Goals

- Reproducible, isolated vulnerability environments
- Clear separation between vulnerable code, exploit, and patch
- Automated verification that a fix actually closes the issue
- Lightweight enough for local use and CI

## Isolation Model

- Each CVE has its own `docker-compose.yml`
- Services run on a dedicated bridge network
- Resource limits (CPU / memory) are declared
- Prefer non-root users inside containers where practical
- No secrets or real credentials are used

## Workflow

1. **Lab Up** – Start the vulnerable version
2. **Reproduce** – Run the exploit script / reproduction tests
3. **Analyze** – Inspect source to locate root cause
4. **Patch** – Implement the fix in `patch/`
5. **Verify** – Run remediation tests against the patched version
6. **Report** – Generate a before/after Markdown report

## Extensibility

- New language runtimes can be added via additional Dockerfiles
- Semgrep custom rules can live under `tools/scanner/rules/`
- Report generator can be extended to PDF or HTML
