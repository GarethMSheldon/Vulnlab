# How to Add a New CVE to VulnLab

1. Create a new directory under `cves/`:

   ```
   cves/CVE-YYYY-NNNNN/
   ├── README.md
   ├── docker-compose.yml
   ├── Dockerfile
   ├── vulnerable/          # original vulnerable source
   ├── patch/               # fixed source
   ├── exploit/
   │   └── reproduce.py
   ├── tests/
   │   ├── test_reproduction.py
   │   └── test_remediation.py
   └── report/
   ```

2. Write a clear README describing:
   - Affected component and version
   - Root cause (file + line / pattern)
   - How to reproduce
   - What the patch changes

3. Provide a minimal, self-contained vulnerable application (preferably < 100 LOC).

4. Write an exploit script that only targets the local Docker service.

5. Write two pytest files:
   - `test_reproduction.py` – proves the issue exists
   - `test_remediation.py` – proves the issue is gone after the patch

6. Add a Makefile target or extend the existing scripts if needed.

7. Open a PR. CI will run Semgrep/CodeQL and the regression suite.
