# Lab 6 — SQL Injection Defense & Database Auditing (50 pts)

**Due:** Week 12 — see Canvas for the authoritative due date.
**Submission:** Screen recording (.wmv) + write-up via a pull request in your private student upload repo, with the PR link submitted in Canvas.

## Scenario

The same Acme Storefront — now the defense side. This stack ships **two** app containers: `web` (patched, parameterized queries, `VULN_MODE=false`) and `web-vuln` (the Lab 5 build as your "before" control). Behind them runs **MariaDB with the `server_audit` plugin enabled** — every connection and query is logged. You'll prove the defense works, then prove the audit layer *sees* the attack.

## Part 1 — Verify the Defense (15 pts)

```bash
cd Lab6
docker compose up -d --build
```

Re-run your best Lab 5 payloads against the patched app at `http://localhost:5000/search?q=`:

- `q='` — no DB error leaks; generic "an error occurred"
- `q=' OR '1'='1` — treated as literal search text, zero rows
- `q=%' UNION SELECT flag,2 FROM secrets-- -` — same; the payload is data, not code

Then point sqlmap at it:

```bash
docker compose --profile tools run --rm sqlmap \
  -u "http://web:5000/search?q=test" --batch --level=5 --risk=3
```

Record that sqlmap declares the parameter **not injectable**. Compare with a quick re-test of the vulnerable control if you want the contrast on video:

```bash
docker compose --profile demo up -d web-vuln   # serves on :5001
```

## Part 2 — Read the Attack in the Audit Log (15 pts)

Every query — including blocked injection attempts — hits the audit log:

```bash
docker exec -it ia385-lab6-db tail -f /var/log/mysql/server_audit.log
```

In a second terminal, fire your payloads at `web` (and `web-vuln` if up). Document:

- The log line showing `svc_app` connecting (CONNECT event)
- A QUERY event containing your literal `' OR '1'='1` search term — proof parameterized queries sent it as a *value*
- From `web-vuln` (if running): the *expanded* query with injected syntax — what a real attack looks like in logs

Answer: what fields does each audit record contain (timestamp, user, host, query)? How would an analyst distinguish attack traffic from normal queries at scale?

## Part 3 — Harden the Audit Posture (10 pts)

`conf/audit.cnf` currently logs **all** queries — fine for a lab, noisy for prod. Create `conf/audit-tuned.cnf` that:

- Logs `CONNECT,QUERY_DDL,QUERY_DML_NO_SELECT` (or `TABLE` ops) instead of full `QUERY`
- Excludes a noisy service user via `server_audit_excl_users`
- Keeps rotation at a sane size

Swap it in via the `CONF` build arg (`db/Dockerfile` bakes the conf into the image — bind-mounted `.cnf` files are world-writable on Windows and get ignored), rebuild, and show in the log that routine SELECTs are no longer captured but DDL is:

```bash
# docker-compose.yml -> args -> CONF: audit-tuned
docker compose up -d --build db
```

## Part 4 — Application-Layer Scan with OWASP ZAP (10 pts)

Run a ZAP baseline scan from the tools profile against the *patched* app:

```bash
docker compose --profile tools run --rm zap \
  zap-baseline.py -t http://web:5000 -r /zap/wrk/zap-report.html -l
```

Read `zap/zap-report.html` locally. Document the top findings — expect header hardening issues (missing `Content-Security-Policy`, `X-Frame-Options`, etc.). Add **one** fix to `app.py` (e.g., a `@app.after_request` header handler), rebuild, rescan, and show the finding is gone.

### Questions

1. Why are parameterized queries the *primary* fix while WAFs are only compensating?
2. The audit log captured your attack — what stops an attacker who gains DB superuser from wiping the log, and what would you do about it?
3. Compare `server_audit` output with MySQL's `general_log` from Lab 2 — what does structured auditing add?

## Rubric

| Component | Points |
|---|---|
| Manual + sqlmap re-test proves fix | 15 |
| Audit log evidence of attack (vuln + patched) | 15 |
| Tuned audit policy working | 10 |
| ZAP scan + one verified header fix | 10 |

## Cleanup

```bash
docker compose --profile tools --profile demo down -v
```
