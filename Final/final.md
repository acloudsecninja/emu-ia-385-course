# Final Exam & Capstone — Secure Database-Backed Web Application (300 pts)

**Due:** Week 15/16 — see Canvas for the authoritative due date.
**Format:** Individual capstone build + threat model document + demo video (.wmv) + live or recorded walkthrough.
**Submission:** Pull request to your private student upload repo on a `final` branch containing the full stack, threat model doc, and evidence; PR link submitted in Canvas along with your .wmv recording.

## Mission

Take the starter stack in `Final/` and turn it into the **most secure version of a database-backed web application you can build in Docker**. This is where every week of the course converges: hardened install, least-privilege RBAC, injection-proof code, auditing, and a defensible security posture you can explain.

## Requirements

### A. Functional Stack (60 pts)

- Web tier serving the storefront (search + login) — you may reuse `app.py`/`Dockerfile.web` or write your own in any language
- Database tier (MariaDB or MySQL — **justify your engine choice** in the write-up)
- App fully functional for legitimate users; your demo must show a real search and a real login
- Clean `docker compose up -d` bring-up from scratch — we will rebuild it cold from your repo

### B. Hardening (80 pts)

- No plaintext secrets in the repo — `.env` (gitignored) or Docker secrets
- Database port not published to the host, or a documented reason it must be
- Server config hardening (your Lab 2/6 config is the floor, not the ceiling)
- RBAC: dedicated app account with minimal grants; no `root`/`sa`/`SYS` use by the app
- Column-level PII protection demonstrated (masked view or equivalent)
- Password policy enforced (validate_password / profiles / CHECK_POLICY)

### C. Injection Defense (60 pts)

- All queries parameterized — show the code
- sqlmap run against your final app in the video: **not injectable**
- No raw DB errors returned to clients
- At least one layered defense beyond parameterization (e.g., input allowlist, WAF/reverse proxy, least-privilege containment) — explain why it helps

### D. Auditing & Visibility (40 pts)

- Query/connect auditing enabled and demonstrated (server_audit, general_log, or equivalent)
- Show your own attack attempt appearing in the audit log
- Log rotation/retention configured and explained

### E. Threat Model Document (40 pts)

2–4 pages (`threat-model.md` or PDF) covering:

- Architecture diagram of your final stack (can be ASCII/mermaid)
- Assets (what's worth stealing: credentials, PII, flag data)
- Threat actors & entry points
- For each Week-1-through-14 control you applied: the threat it mitigates
- Residual risk — what you did *not* fix and why it's acceptable

### F. Demo Video / Walkthrough (20 pts)

.wmv walkthrough showing: cold `docker compose up`, app working, a SQLi attempt failing, the audit log catching it, and your two chosen extras (sidecar/WAF/backup/monitoring) running.

## Optional Extensions (bonus, up to +30)

- TLS between app and database with `require_secure_transport`-style enforcement
- Automated backup/restore job that actually restores
- OWASP ZAP baseline report committed to the repo with findings triaged
- A second engine (e.g., migrate the same schema to PostgreSQL) with a short comparison

## Academic Integrity

Individual work. Reuse of your own course-lab code is expected; copying another student's stack or report is misconduct. AI-generated submissions violate the course AI policy.
