---
marp: true
theme: default
paginate: true
---
# Week 9 - Midterm Review
## IA 385 Database & Web Application Security

---
# Security Fundamentals & Architecture
- CIA triad: Confidentiality, Integrity, Availability
- Defense in depth: layers from network to application
- Principle of least privilege (PoLP)
- Threat modeling basics (STRIDE)
- NIST CSF: Identify, Protect, Detect, Respond, Recover
- OWASP Top 10 (2021) overview

---
# DBMS Architectures (MySQL/MSSQL/Oracle)
- MySQL: InnoDB storage engine, replication modes (async, semi-sync)
- MSSQL: Always On Availability Groups, TDE encryption
- Oracle: RAC, ASM, TDE, multitenant architecture
- Shared-nothing vs shared-disk considerations
- Docker container networking (bridge vs host)
- Port exposure (3306, 1433, 1521)

---
# Secure Installation Checklist – MySQL
- Disable root passwordless login (`mysql_secure_installation`)
- Remove test database and anonymous users
- Create dedicated app user with minimal privileges
- Enable `bind-address=127.0.0.1` (or restrict via firewall)
- Configure strong root password (use keyring or env var)
- Review `/etc/mysql/mysql.conf.d/security.cnf`

---
# Secure Installation Checklist – MSSQL
- Set SA password via `sqlcmd -S localhost -U SA -P`
- Disable default accounts (guest, sa) via `ALTER LOGIN`
- Enable Always Encrypted for sensitive columns
- Configure firewall (Windows Firewall + Docker network)
- Review SQL Server Configuration Manager (TCP/IP, remote login)
- CIS Benchmark for SQL Server (v2.0)

---
# Secure Installation Checklist – Oracle
- Set `ORACLE_SID` and `ORACLE_PWD` in docker-compose
- Create DBA user with password (`create user dba identified by "StrongPwd"`)
- Enable TDE (transparent data encryption) via `ALTER DATABASE`
- Restrict listener to localhost (`LISTENER = (ADDRESS = (PROTOCOL = TCP)(HOST = 127.0.0.1))`)
- Review Oracle Security Guide (Oracle docs)

---
# Users, Roles & Privileges
- MySQL: `GRANT SELECT, INSERT ON db.* TO 'app'@'%' IDENTIFIED BY 'Secret'`
- MSSQL: `CREATE USER [app] WITH PASSWORD = 'Secret'; ALTER ROLE db_datareader ADD MEMBER [app]`
- Oracle: `GRANT SELECT, INSERT ON schema.table TO user; REVOKE ALL PRIVILEGES FROM user`
- Principle of least privilege (PoLP)
- Role-based access control (RBAC) vs attribute-based
- Audit trails (mysql_audit, SQL Server Audit, Oracle Audit Vault)

---
# OWASP Top 10 Basics (2021)
- A01: Broken Access Control
- A02: Cryptographic Failures
- A03: Injection (SQLi)
- A04: Insecure Design
- A05: Security Misconfiguration
- A06: Vulnerable Components
- A07: Auth/Session Mgmt
- A08: Data Integrity
- A09: Logging/Monitoring
- A10: SSRF

---
# Docker Workflow Used in Labs
- `docker-compose.yml` with services: mysql, webapp, app
- Volumes: `- ./data:/var/lib/mysql`
- Environment variables: `MYSQL_ROOT_PASSWORD`, `MYSQL_USER`
- Network: bridge (default) or custom
- Ports: `3306:3306` (or `0.0.0.0:3306:3306`)
- Health checks: `docker-compose exec mysql mysql -e "SELECT 1"`
- Cleanup: `docker-compose down -v`

---
# Midterm Practical Overview
- Audit an insecure docker-compose database stack
- Identify misconfigurations (root user, exposed ports, weak passwords)
- Document findings in a markdown report
- Recommend hardening steps (PoLP, encryption, firewall)
- Submit report before the live hardening session
- Use sqlmap or manual queries to verify injection

---
# Midterm Practical – Steps
1. Inspect `docker-compose.yml` (services, env vars, volumes)
2. Run `docker-compose exec mysql mysql -u root -p -e "SHOW GRANTS;"`
3. Check for root access: `SELECT USER, HOST FROM mysql.user WHERE USER='root'`
4. Review firewall rules: `iptables -L -n | grep 3306`
5. Test for SQL injection: `curl http://localhost:8080?id=1 OR 1=1 --`
6. Capture screenshots and copy output to markdown

---
# Midterm Practical – Documentation
- Use GitHub markdown or plain text
- Include command outputs in fenced code blocks
- Reference OWASP Top 10 and CIS Benchmarks
- Provide remediation commands (e.g., `ALTER USER 'root'@'localhost' IDENTIFIED BY 'StrongPwd'`)
- Add notes on encryption (TDE, SSL)
- Submit as a single markdown file

---
# Quick Hardening Commands (MySQL)
```
mysql_secure_installation
ALTER USER 'root'@'localhost' IDENTIFIED BY 'StrongPwd';
DROP USER 'root'@'localhost';
CREATE USER 'app'@'127.0.0.1' IDENTIFIED BY 'Secret';
GRANT SELECT, INSERT ON db.* TO 'app'@'127.0.0.1';
FLUSH PRIVILEGES;
systemctl restart mysqld
```

---
# Quick Hardening Commands (MSSQL)
```
sqlcmd -S localhost -U SA -P "StrongPwd" -Q "ALTER LOGIN sa DISABLE"
sqlcmd -S localhost -U SA -P "StrongPwd" -Q "CREATE USER [app] WITH PASSWORD = 'Secret'"
sqlcmd -S localhost -U SA -P "StrongPwd" -Q "ALTER ROLE db_datareader ADD MEMBER [app]"
ALTER DATABASE [db] SET ENCRYPTION ON
```

---
# Quick Hardening Commands (Oracle)
```
ALTER DATABASE SET ENCRYPTION=ALWAYS;
