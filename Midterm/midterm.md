# Midterm Exam — Database Stack Security Audit & Hardening (200 pts)

**Due:** Week 9 — see Canvas for the authoritative due date.
**Format:** Individual, hands-on Docker practical + written findings report + screen recording (.wmv).
**Time expectation:** Designed to be completable within one sitting (~2–3 hours).
**Submission:** Pull request to your private student upload repo on a `midterm` branch containing your findings report, hardened stack, and evidence; PR link submitted in Canvas along with your .wmv recording.

## Scenario

You are the new security admin. The previous developer left behind the stack in `Midterm/` — a Flask storefront backed by MySQL 8.4 — and it is headed to production next week. Your manager wants: **(a)** a complete audit of what is wrong, **(b)** proof of what an attacker could do, **(c)** a hardened version of the stack, and **(d)** verification that the fixes work. Everything runs in Docker — no VMs.

## Deliverables

### 1. Findings Report (60 pts)

Copy `Midterm/` into your student repo on a `midterm` branch (leave the original files untouched — they're your "before" evidence). Audit **three layers**:

- `docker-compose.yml` — published ports, plaintext secrets, missing controls
- `conf/insecure.cnf` — server settings
- `init/seed.sql` + live `mysql.user` — accounts and privileges
- `app/app.py` — how the app queries and what it leaks

Produce a findings table: `# | Layer | Finding | Severity (Crit/High/Med/Low) | Evidence (command + output) | Recommended fix`. **Minimum 10 findings** — there are more than that present.

### 2. Exploitation Proof (50 pts)

Demonstrate, with captured output, at least **three** of:

- SQLi on `http://localhost:80/search` extracting `FLAG{...}` from `webapp.secrets`
- Authentication bypass on `/login`
- `LOAD_FILE` or `INTO OUTFILE` succeeding as a non-root DB user
- Login to MySQL as `backup`/`test` and show you hold `ALL PRIVILEGES ... WITH GRANT OPTION`
- Root login with **no password**
- Any additional exploit you discover and can explain

### 3. Hardened Stack (60 pts)

In your copied directory, produce a hardened stack that fixes **every** finding you reported:

- `docker-compose.hardened.yml` — no published DB port (or justified), secrets via `.env`, healthchecks, least-privilege app account, `CONF: secure` build arg
- `conf/secure.cnf` — hardened mysqld settings (Lab 2 baseline is a fair reference); `mysql/Dockerfile` bakes it in (`docker cp`-style permissions, since bind mounts are world-writable on Windows and get ignored)
- `init/seed-secure.sql` — cleaned account model (roles, scoped hosts, strong passwords)
- `app/` — parameterized queries (`VULN_MODE=false`) and no raw error leaks

Your hardened stack must still **work**: the search and login functions operate normally for legitimate input.

### 4. Verification Evidence (30 pts)

For each of your Part-2 exploits: re-run it against the hardened stack and show it now fails. Side-by-side before/after captures earn full credit.

### Bonus (up to +20)

- Add a MariaDB `server_audit`-equivalent or MySQL `general_log` capture proving the hardened stack logs attack attempts
- Map 3+ findings to CIS MySQL Benchmark or OWASP Top 10 identifiers

## Grading Notes

- Reports with no evidence commands/outputs lose half credit per finding.
- "It works" is not the bar — "it works *and* the attack fails" is.
- Your .wmv must show the exploit working on the insecure stack **and** failing on the hardened stack.

## Academic Integrity

This is individual work. Do not share findings, configs, or exploits with classmates. Identical reports will be treated as academic misconduct.
