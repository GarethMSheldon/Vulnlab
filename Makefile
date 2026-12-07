.PHONY: help lab-up lab-down reproduce patch-test report scan clean

CVE ?= CVE-2023-EXAMPLE

help:
	@echo "VulnLab commands:"
	@echo "  make lab-up          - Start the example vulnerable lab"
	@echo "  make lab-down        - Stop and remove lab containers"
	@echo "  make reproduce CVE=... - Run reproduction exploit for a CVE"
	@echo "  make patch-test CVE=... - Apply patch and run regression tests"
	@echo "  make report CVE=...  - Generate before/after security report"
	@echo "  make scan            - Run Semgrep on labs and patches"
	@echo "  make clean           - Clean temporary files"

lab-up:
	docker compose -f cves/$(CVE)/docker-compose.yml up -d --build
	@echo "Lab for $(CVE) is up"

lab-down:
	docker compose -f cves/$(CVE)/docker-compose.yml down -v
	@echo "Lab for $(CVE) stopped"

reproduce:
	python scripts/reproduce.py --cve $(CVE)

patch-test:
	python scripts/patch_test.py --cve $(CVE)

report:
	python scripts/generate_report.py --cve $(CVE)

scan:
	semgrep --config=auto labs/ cves/ || true
	@echo "Semgrep scan complete (install semgrep if missing: pip install semgrep)"

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	rm -rf reports/ artifacts/ tmp/ 2>/dev/null || true
	@echo "Cleaned"
