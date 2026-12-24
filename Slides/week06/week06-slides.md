---
marp: true
theme: default
paginate: true
---

# Week 6 - Database Installation & Hardening: Oracle

- IA 385 Database & Web Application Security
- All labs run in Docker, no VMs
- Focus: Oracle architecture, hardening, and cross-engine comparison

---

# Course Overview

- Dockerized Oracle XE (gvenzl/oracle-xe)
- No VMs — container isolation only
- Security model comparison: Oracle vs MySQL vs SQL Server
- Sources: OWASP Top 10, CIS Benchmarks, vendor docs

---

# Oracle Architecture

- Instance = memory + processes; Database = physical data
- SGA (shared pool, buffer cache) + PGA (session memory)
- Tablespaces: SYSTEM, SYSAUX, USERS, TEMP, UNDOTBS1
- Data dictionary: DBA, ALL, USER views
- TNS listener port 1521 (default)

---

# SYS vs SYSTEM Roles

- SYS = superadmin, owns data dictionary, SYSDBA privilege
- SYSTEM = default admin, owns default schema, SYSOPER
- Never use SYSTEM for daily admin — use SYS or create new user
- SYS and SYSTEM are both privileged; audit them heavily

---

# Default Oracle Accounts

- SYS, SYSTEM, SCOTT, OUTLN, MDSYS, WMSYS, CTXSYS
- SCOTT is often used for examples — change password
- OUTLN, MDSYS, CTXSYS are Oracle-specific — review permissions
- Oracle docs: `SELECT * FROM DBA_USERS WHERE ACCOUNT_STATUS='OPEN';`

---

# Oracle XE in Docker

- Image: `gvenzl/oracle-xe:18.4.0` (official Docker Hub)
- Env vars: `ORACLE_PWD`, `ORACLE_CHARACTERSET`
- Run: `docker run -d --name oracle-xe -e ORACLE_PWD=Oracle123 -e ORACLE_CHARACTERSET=AL32UTF8 gvenzl/oracle-xe:18.4.0`
- Connect: `docker exec -it oracle-xe sqlplus / as sysdba`
- CIS Benchmarks: `CIS Oracle 19c`

---

# Profiles for Password Policy

- Oracle profiles: `CREATE PROFILE "secure" LIMIT PASSWORD_LIFE_TIME 180 FAILED_LOGIN_ATTEMPTS 5 PASSWORD_GRACE_TIME 7;`
- Apply to SYS: `ALTER USER SYS PROFILE secure;`
- Password complexity: Oracle 12c+ enforces by default
- Oracle docs: `ALTER USER` command reference

---

# Hardening Oracle

- Disable unused users: `ALTER USER OUTLN ACCOUNT LOCK;`
- Set strong password policy via profile
- Enable auditing: `AUDIT SELECT ON SYS.DBA_USERS BY ACCESS;`
- CIS Benchmarks: Oracle 19c hardening checklist
- OWASP Top 10: A01:2021 Broken Access Control

---

# Comparing Three Engines

| Engine | Authentication | Privileges | Default Accounts |
|--------|----------------|------------|------------------|
| Oracle | SYSDBA, SYSOPER | DBA, CONNECT,