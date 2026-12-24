---
marp: true
theme: default
paginate: true
---
# Week 7 - Passwords, Profiles, Privileges & Roles
## IA 385 Database & Web Application Security
### Eastern Michigan University
---
# Learning Objectives
- Authentication vs. Authorization fundamentals
- Password policies across MySQL, MSSQL, Oracle
- System vs. object privileges
- Roles and GRANT/REVOKE operations
- Least privilege for application accounts
- Credential storage: env vars vs. secrets
---
# Authentication vs. Authorization
- **Authentication:** Verifying identity (who you are)
- **Authorization:** Granting permissions (what you can do)
- OWASP Top 10 A01: Broken Access Control
- SQL injection exploits often bypass auth, then abuse authZ
- sqlmap docs describe privilege escalation via authZ abuse
---
# MySQL Password Policies
- `validate_password` plugin controls complexity
- `policy` parameter: `MEDIUM`, `STRONG`, `VERIFY`
- `check_password_strength()` returns numeric score
- CIS Benchmark 4.1.2: password policy enforcement
- MariaDB docs: password validation plugin configuration
---
# MSSQL Password Policies
- `CHECK_POLICY` property controls complexity requirements
- `LOGINPROPERTY('CHECK_POLICY')` returns 1 if enforced
- `sys.dm_server_login_properties` shows policy details
- Microsoft docs: login policy configuration
- Password expiration via `PASSWORD_EXPIRATION_POLICY`
---
# Oracle Profiles
- `CREATE PROFILE` sets password lifetime and lockout
- `FAILED_LOGIN_ATTEMPTS` limits lockouts
- `PASSWORD_LIFE_TIME` sets expiration
- `PASSWORD_LOCK_TIME` defines lockout duration
- Oracle docs: profile creation and management
---
# System vs. Object Privileges
- **System privileges:** `ALTER SYSTEM`, `CREATE USER`, `DROP ANY`
- **Object privileges:** `SELECT`, `INSERT`, `UPDATE`, `DELETE`
- `GRANT` syntax differs for each category
- `PUBLIC` role grants default privileges to all users
- MySQL docs: privilege hierarchy
---
# Roles and GRANT/REVOKE
- Roles bundle privileges for easier management
- `CREATE ROLE`, `GRANT ROLE TO USER`, `REVOKE ROLE FROM USER`
- Oracle: `CREATE ROLE` with `GRANT`
- MSSQL: `CREATE ROLE` with `GRANT ROLE TO USER`
- MySQL: `CREATE ROLE` (8.0+), `GRANT ROLE TO USER`
---
# Least Privilege for Application Accounts
- Never use `root`/`sa`/`SYS` for apps
- Grant only required object privileges
- CIS 4.1.1: disable unused accounts
- OWASP A01: restrict access to minimize blast radius
- Use separate accounts per environment (dev/test/prod)
---
# Credential Storage: Environment Variables
- Simple but plaintext in `/proc` and logs
- Docker secrets mount as files, not env vars
- Kubernetes Secrets: base64 encoded, mounted as files
- HashiCorp Vault: dynamic secrets with TTL
- AWS Secrets Manager: encrypted at rest
---
# Credential Storage: Secrets Management
- Env vars: `DB_PASSWORD` exposed in `ps aux`
- Secrets: mounted files with restricted permissions
- Vault: `vault read secret/database` with token auth
- Kubernetes: `volumeMount` with `secretKeyRef`
- Always encrypt secrets in transit (TLS)
---
# OWASP Top 10 - A01 Broken Access Control
- Access control flaws let attackers escalate privileges
- SQL injection + authZ abuse = data exfiltration
- sqlmap docs: `--privileges` option reveals user rights
- Mitigation: RBAC, least privilege, audit logs
- CIS Benchmark 4.1.3: access control enforcement
---
# CIS Benchmarks - Database Security
- 4.1.2: password policy enforcement
- 4.1.3: access control enforcement
- 4.1.4: disable unused accounts
- 4.1.5: restrict default privileges
- CIS docs: database hardening controls
---
# Lab Environment Overview
- All labs run in Docker, no VMs
- `docker run -e MYSQL_ROOT_PASSWORD=...`
- `docker exec -it <container> mysql -u root -p`
- `docker-compose.yml` defines services
- `docker-compose up -d` starts containers
- `docker logs <container>` for debugging
---
# Summary
- Auth verifies identity; authZ grants permissions
- Password policies differ by database
- System vs. object privileges require careful separation
- Roles simplify privilege management
- Least privilege reduces attack surface
- Secrets management beats plaintext env vars
---
# References
- OWASP Top 10 2021
- CIS Benchmarks for MySQL/MSSQL/Oracle
- MySQL/MariaDB official docs
- Microsoft Learn: SQL Server security
- Oracle Docs: profiles and privileges
- sqlmap docs: privilege escalation
---
# Q&A
- Questions on password policies?
- Need help with GRANT/REVOKE syntax?
- Docker lab environment issues?
- Let's discuss credential storage choices
---