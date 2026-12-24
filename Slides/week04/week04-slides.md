---
marp: true
theme: default
paginate: true
---
# Week 4 - Database Installation & Hardening: MySQL
## IA 385 Database & Web Application Security

---
# MySQL Architecture Overview
- **Connection layer**: Handles client connections, authentication, and session management
- **SQL layer**: Parser, optimizer, and query execution engine
- **Storage engines**: InnoDB (default, ACID, row-level locking) vs MyISAM (table-level locking, no transactions)
- **Privilege tables**: `mysql.user`, `mysql.db`, `mysql.tables_priv`, `mysql.columns_priv`

---
# Storage Engines Deep Dive
- **InnoDB**: Supports transactions, foreign keys, crash-safe, row-level locking, MVCC
- **MyISAM**: Faster reads on simple data, table-level locking, no foreign keys, no transactions
- **Memory/Archive**: Specialized use cases; InnoDB recommended for production

---
# Privilege System & mysql.user
- `mysql.user` table: `user`, `host`, `authentication_string`, `plugin`
- `plugin` values: `mysql_native_password` (legacy), `caching_sha2_password` (default in 8.0)
- Privileges granted per user/host combination; separate from database-level grants

---
# Network Configuration
- Default `bind-address = 0.0.0.0` (listens on all interfaces)
- Change to `127.0.0.1` for local-only access; add firewall rules for port 3306
- MySQL 8.0+ supports SSL/TLS for encrypted connections
- Reference: MySQL 8.0 Docs, Section 28.2.1

---
# Docker Deployment Basics
- Use official `mysql:8.0` image from Docker Hub
- Mount `/etc/mysql/conf.d` for custom configuration
- Environment variable `MYSQL_ROOT_PASSWORD` is required at container start
- No VMs; all labs run in Docker containers

---
# Docker Hardening - Root Password
- Never hardcode passwords; use env vars or secrets management
- Example: `docker run -e MYSQL_ROOT_PASSWORD=StrongPass123 -d mysql:8.0`
- For production: integrate with Vault, AWS Secrets Manager, or Docker secrets
- Reference: OWASP Top 10 (A01:2021 Broken Access Control)

---
# Docker Hardening - Non-Root Users
- Create a scoped app user: `GRANT SELECT, INSERT, UPDATE, DELETE ON appdb.* TO 'app'@'%' IDENTIFIED BY 'AppPass123';`
- Run container as non-root user (UID 999 in MySQL image)
- Drop anonymous users: `DROP USER ''@'localhost'; DROP USER ''@'%';`
- Remove test database: `DROP DATABASE test;`

---
# Hardening Checklist - secure-file-priv
- `secure-file-priv` controls where MySQL can write files (LOAD DATA INFILE)
- Set to empty string to disable file writes: `SET GLOBAL secure_file_priv = '';`
- Or restrict to a specific directory: `SET GLOBAL secure_file_priv = '/var/lib/mysql-files';`
- Reference: MySQL 8.0 Docs, Section 28.2.2

---
# Hardening Checklist - local-infile
- `local_infile` allows clients to load files from host filesystem
- Disable for containers: `SET GLOBAL local_infile = 0;`
- Verify: `SHOW VARIABLES LIKE 'local_infile';` should return 0
- Prevents attackers from exfiltrating data via LOAD DATA INFILE

---
# Hardening Checklist - TLS/SSL
- Enable SSL in `my.cnf`: `ssl-ca`, `ssl-cert`, `ssl-key`
- Create SSL users: `CREATE USER 'secure'@'%' IDENTIFIED WITH mysql_native_password BY 'pass' REQUIRE SSL;`
- Verify: `SHOW STATUS LIKE 'Ssl_cipher';` after connecting with SSL
- Reference: MySQL 8.0 Docs, Section 28.2.3

---
# Hardening Checklist - Authentication Plugins
- MySQL 8.0 defaults to `caching_sha2_password` (SHA-256)
- Older clients may require `mysql_native_password` (legacy SHA-1)
- Convert: `ALTER USER 'user'@'%' IDENTIFIED WITH mysql_native_password BY 'pass';`
- Balance security with compatibility needs

---
# Principle of Least Privilege
- Grant only required permissions: `GRANT SELECT, INSERT, UPDATE, DELETE ON db.* TO 'app'@'%';`
- Avoid `GRANT ALL PRIVILEGES ON *.*`
- Separate users for different tiers (web, batch, admin)
- Reference: CIS Benchmarks for MySQL

---
# Verification & Testing
- Use `sqlmap` to enumerate databases, users, and detect weak plugins
- `sqlmap -u "http://target" --dbs --users --passwords --current-db`
- Confirm anonymous users removed: `SELECT User, Host FROM mysql.user WHERE User='';`
- Confirm test db removed: `SHOW DATABASES LIKE 'test';`

---
# References & Further Reading
- MySQL 8.0 Official Documentation (security section)
- OWASP Top 10 (A01:2021 Broken Access Control)
- CIS Benchmarks for MySQL
- sqlmap documentation for security testing

---
# Q&A / Next Steps
- Review hardening checklist items in Docker environment
- Practice granting/restricting privileges
- Prepare for Week 5: Microsoft SQL Server installation and hardening