# Project Selection Guidance

## What Qualifies

Your project must be a **public open-source GitHub repository** related to database security or web application security. It must be something you can build/run in Docker. You need **instructor approval** before starting — post your pick + repo link in the Slack channel or email by Week 7.

## Good Categories (examples)

- **SQLi / appsec tooling:** sqlmap, OWASP ZAP, nuclei, wapiti
- **Vulnerable training apps:** DVWA, OWASP Juice Shop, WebGoat, bWAPP, sqli-labs
- **Database auditing/monitoring:** pgaudit setups, mariadb server_audit harnesses, Percona monitoring (PMM)
- **Secrets & config security:** trufflehog, gitleaks, vault (dev mode), SOPS
- **WAFs / proxies:** ModSecurity + OWASP CRS, Coraza, BunkerWeb
- **DB security scanners/benchmarks:** CIS benchmark checkers, prowler-style tools for DBs, OScap-related checkers
- **ORM/framework security demos:** projects showing safe vs unsafe query building (e.g., SQLAlchemy, Django ORM demos)

## Disqualifiers

- No `Dockerfile`/container story and no reasonable way to containerize it
- Abandoned for years with broken dependencies you can't reasonably fix (a little troubleshooting is expected — a rewrite is not)
- Pure commercial SaaS demos with no local execution
- Tools whose only purpose is attacking third parties in the wild

## Approval Criteria

When you submit your pick, include:

1. Repo URL + stars/activity snapshot
2. One sentence: what it does
3. One sentence: which course topic it maps to (injection, auditing, hardening, testing, secrets, WAF…)
4. Your plan for containerizing it (existing image? `docker compose`? you'll write the Dockerfile?)

First come, first served — no two students may use the same project.
