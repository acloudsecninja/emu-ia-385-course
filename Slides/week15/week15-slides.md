---
marp: true
theme: default
paginate: true
---

# Week 15 - Final Project Work & Course Review

---

# Final Exam & Capstone Overview

- Final exam: 2-hour in-person or remote proctored session
- Capstone deliverables: hardened Docker stack + threat model writeup
- All labs run in Docker; no VMs required for final submission
- Submit via GitHub repo with README documenting architecture

---

# Capstone Architecture (3-tier)

- Frontend: React/Node app container exposing HTTP/HTTPS
- Backend: Python/Go service container with API endpoints
- Database: MySQL/MariaDB container with TLS and hardened config
- Sidecars: auditd, cert-manager, and logging agents in separate containers

---

# Docker Compose Hardening

- Use `security_opt: [no-new-privileges:true]` on all containers
- Set `cap_drop: [ALL]` and add only required capabilities
- `read_only: true` with tmpfs for /tmp, /var/run
- Example snippet:
    ```yaml
    services:
      db:
        image: mariadb:10.11
        security_opt:
          - no-new-privileges:true
        cap_drop:
          - ALL
        read_only: true
        tmpfs:
          - /tmp
          - /var/run
    ```

---

# MySQL/MariaDB Hardening

- Set strong root password via `mysql_secure_installation`
- Create least-privilege DB users with `GRANT` statements
- Enable TLS: `require_secure_transport = ON` in `my.cnf`
- Disable `skip-networking` and use TCP with cipher requirements
- Reference: MariaDB official security hardening docs

---

# RBAC & Least Privilege

- Define service accounts per container (e.g., `app-user`, `db-user`)
- Use `sudoers.d/` entries for any host-level access needed
- Auditd rules to log privilege escalations
- Document RBAC matrix in final README

---

# TLS & Certificate Management

- Use cert-manager with Let's Encrypt for production certs
- Internal certs via self-signed CA for service mesh
- Rotate certs automatically; set `cert-renewal` cron job
- Verify with `openssl s_client -connect <host>:443 -showcerts`

---

# Audit Logging

- Install auditd on host; create rules for file access, syscalls
- Forward logs to journald or ELK stack
- Example audit rule:
    ```bash
    auditctl -a exit,always -F arch=b64 -S execve -k exec
    ```
- Retention policy: 90 days, rotate via logrotate

---

# Threat Model Writeup

- Use STRIDE framework: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege
- Map each threat to specific mitigation (e.g., TLS for disclosure, auditd for repudiation)
- Include data flow diagram (ASCII or Mermaid)
- Keep writeup under 2 pages for submission

---

# Course Topic Map

| Week | Topic | Skills |
|------|-------|--------|
| 1 | Intro, threat landscape | Risk assessment |
| 2 | OWASP Top 10 | App security mapping |
| 3 | SQLi, XSS | sqlmap, input sanitization |
| 4 | AuthN/AuthZ | RBAC, session mgmt |
| 5 | Cryptography | TLS, certs, hashing |
| 6 | Container basics | Docker CLI, images |
| 7 | Docker security | seccomp, namespaces |
| 8 | DB security | MySQL hardening |
| 9 | Network security | firewalls, segmentation |
| 10 | Logging & monitoring | auditd, ELK |
| 11 | CI/CD security | pipeline hardening |
| 12 | Incident response | forensics basics |
| 13 | Threat modeling | STRIDE, attack trees |
| 14 | Capstone design | architecture review |
| 15 | Final review | exam prep |

---

# OWASP Top 10 Alignment

- A01: Broken Access Control → RBAC implementation
- A02: Cryptographic Failures → TLS, cert rotation
- A03: Injection → parameterized queries, sqlmap tests
- A04: Insecure Design → threat model
- A05: Security Misconfiguration → CIS benchmarks
- A06: Vulnerable Components → container image scanning
- A07: AuthN/Session Mgmt → session timeouts
- A08: Data Integrity → audit logging
- A09: Availability → DoS mitigation
- A10: Server-Side Request Forgery → SSRF filters

---

# CIS Benchmarks & Hardening

- Apply CIS Docker Benchmark v1.4.0
- CIS MySQL Benchmark v1.2
- CIS Benchmark for Linux (server)
- Use `docker scan` for image vulnerabilities
- Reference: CIS Benchmarks official site

---

# Lab Review & Common Pitfalls

- sqlmap: always test for injection, not just assume
- Docker Compose: verify `depends_on` order
- TLS: ensure server and client both require certs
- Auditd: rules must be loaded before service starts
- Review all lab writeups for completeness

---

# Time Management for Final

- Week 15: allocate 6–8 hours for capstone build
- Week 14: start threat model draft
- Week 13: finalize architecture and RBAC
- Build buffer days for debugging
- Use Git commits per milestone for tracking

---

# Q&A Prep

- Be ready to justify design choices (why Docker over VMs)
- Know how to explain each OWASP mapping
- Practice walking through threat model aloud
- Review all lab outputs before exam

---

# Final Checklist

- [ ] Docker Compose file with hardened services
- [ ] MySQL config with TLS and secure users
- [ ] RBAC documentation (service accounts, sudoers)
- [ ] Auditd rules and log samples
- [ ] Threat model writeup with STRIDE table
- [ ] README linking all deliverables
- [ ] Code pushed to GitHub repo

---

# Thank You

- Exam location: [building room TBD]
- Remote option: Zoom link provided
- Office hours: Mon/Wed 14:00–16:00
- Questions? Email: ia385@emich.edu