---
marp: true
theme: default
paginate: true
---
# Week 3 - Security & Information Technology + Database Review
## IA 385 Database & Web Application Security

---
# Nature of Information Systems Security
- **CIA Triad**: Confidentiality, Integrity, Availability — foundational security goals
- **Security vs Privacy**: Security protects systems; privacy protects data subjects
- **Threat Actors**: Nation-states, criminal groups, insiders, script kiddies
- **Attack Vectors**: Network, physical, social engineering, supply chain
- **Security Posture**: Measured by risk assessment, compliance audits, incident response capability
- **Security Culture**: Training, awareness programs, zero-trust mindset

---
# Common Security Threats
- **Malware**: Trojans, worms, ransomware, rootkits — often delivered via phishing
- **Viruses**: Self-replicating code requiring host files; slower spread than worms
- **Insider Threats**: Malicious employees, negligent staff, compromised credentials
- **DDoS Attacks**: Denial-of-service via botnets; targets availability
- **Phishing/Social Engineering**: Credential harvesting, business email compromise
- **Zero-Day Exploits**: Unpatched vulnerabilities; mitigated by WAFs, EDR, backups

---
# Operational Security (OPSEC) Types
- **Administrative Security**: Policies, procedures, access controls, training
- **Technical Security**: Firewalls, IDS/IPS, encryption, MFA, logging
- **Physical Security**: Badge systems, biometrics, surveillance, secure facilities
- **Procedural Security**: Change management, incident response, disaster recovery
- **People Security**: Background checks, least privilege, security awareness
- **Compliance**: NIST CSF, ISO 27001, GDPR, HIPAA, PCI-DSS

---
# Information Security Life Cycle
1. **Planning**: Risk assessment, business impact analysis, policy creation
2. **Implementation**: Controls deployment, configuration, testing
3. **Monitoring**: SIEM, log analysis, vulnerability scanning
4. **Response**: Incident handling, containment, eradication
5. **Recovery**: Restoration, lessons learned, updates
6. **Maintenance**: Patching, configuration drift management

---
# Multilayered Security Architecture
- **Defense in Depth**: No single point of failure; overlapping controls
- **Network Layer**: Perimeter firewall, segmentation, micro-segmentation
- **Host Layer**: OS hardening, EDR, endpoint encryption
- **Application Layer**: WAF, input validation, secure coding
- **Data Layer**: Encryption at rest/in transit, tokenization, secrets management
- **Identity Layer**: SSO, MFA, PAM, certificate management

---
# Defense in Depth Principles
- **Redundancy**: Multiple paths, failover systems
- **Least Privilege**: Users/systems get minimum required permissions
- **Segmentation**: Network zones, VLANs, container isolation
- **Monitoring**: Centralized logging, alerting, forensic readiness
- **Compartmentalization**: Limit blast radius of breaches
- **Verification**: Continuous compliance testing, penetration tests

---
# Database Management System (DBMS) Components
- **Server Process**: Core engine (e.g., mysqld, postgres)
- **Storage Engine**: InnoDB, MyISAM, RocksDB, columnar stores
- **Query Optimizer**: Parses, plans, executes SQL
- **Logging**: Binary logs, redo logs, WAL
- **Replication**: Master-slave, multi-master, synchronous/async
- **Administration**: Users, roles, privileges, configuration

---
# Database Schemas & Tables
- **Schema**: Logical design; tables, views, stored procedures
- **Normalization**: 1NF, 2NF, 3NF — reduces redundancy
- **Primary/Foreign Keys**: Enforce referential integrity
- **Indexes**: B-tree, hash, full-text; speed queries, add write overhead
- **Constraints**: CHECK, UNIQUE, NOT NULL, DEFAULT
- **Views**: Virtual tables; can mask sensitive data

---
# SQL DDL vs DML
| DDL (Data Definition) | DML (Data Manipulation) |
|----------------------|------------------------|
| CREATE, ALTER, DROP | SELECT, INSERT, UPDATE, DELETE |
| Defines structure | Operates on data |
| Auto-commits in most DBs | Requires transactions |
| Schema changes often require downtime | Fast, usually non-blocking |

---
# Where the Database Sits in a Web Stack
```
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│   User  │───▶│  Web    │───▶│ App     │───▶│ Database │───▶│ Cache   │
└─────────┘    │ Server  │    │ Server  │    │  (SQL)  │    │ (Redis)  │
               └─────────┘    └─────────┘    └─────────┘    └─────────┘
```
- **Client**: Browser, mobile app, API gateway
- **Web Server**: Nginx, Apache, HAProxy — handles TLS, static content
- **App Server**: Node.js, Java, Python — business logic, ORM
- **Database**: MySQL, PostgreSQL, Oracle, SQL Server
- **Caching/Message**: Redis, Kafka — decouple tiers, improve performance

---
# Database Security Controls
- **Authentication**: Password policy, MFA, Kerberos, LDAP integration
- **Authorization**: Roles, RBAC, column-level privileges
- **Encryption**: TLS for connections, TDE for storage, client-side encryption
- **Auditing**: Enable audit logs, SIEM integration, retention policies
- **Backup**: Full, incremental, point-in-time recovery; offsite storage
- **Secrets Management**: HashiCorp Vault, AWS Secrets Manager, Kubernetes Secrets

---
# OWASP Top 10 & Database
| ID | Category | Database Relevance |
|----|----------|-------------------|
| A01 | Broken Access Control | Privilege escalation, SQL injection via auth bypass |
| A02 | Cryptographic Failures | Weak TLS, unencrypted backups, plaintext secrets |
| A03 | Injection | SQL injection — input validation, parameterized queries |
| A05 | Security Misconfiguration | Default DB configs, exposed ports, weak passwords |

---
# CIS Benchmarks for Database Servers
- **CIS Controls**: 17 controls including asset management, vulnerability management
- **Hardening**: Disable unused services, restrict network access
- **Patching**: Automated patch management, vulnerability scanning
- **User Management**: Disable accounts, enforce password complexity
- **Logging**: Enable all audit events, ship to centralized SIEM
- **Reference**: CIS Benchmarks — https://www.cisecurity.org/benchmark

---
# Docker & Database Containers
```bash
docker run -d --name mysql \
  -e MYSQL_ROOT_PASSWORD=SecurePass123! \
  -v /data/mysql:/var/lib/mysql \
  -p 3306:3306 \
  mysql:8.0
```
- **Networking**: Use bridge or host network; avoid exposing ports directly
- **Volumes**: Persist data; bind-mount or named volumes
- **Security**: Run as non-root, drop capabilities, use official images
- **Best Practice**: Compose with `docker-compose.yml`, separate config files

---
# Lab Overview
- **Environment**: All labs run in Docker; no VMs required
- **Tools**: sqlmap (SQL injection testing), OWASP ZAP (web scanner)
- **DBMS**: MySQL/MariaDB, PostgreSQL, MongoDB
- **Workflows**: Container orchestration, vulnerability scanning, remediation
- **Deliverables**: Lab reports, security findings, hardening scripts
- **Resources**: EMU course materials, Docker Hub, official DB docs

---
# Key Takeaways
- Security is layered; defense in depth is essential
- Databases are high-value targets; secure them rigorously
- SQL injection remains a top web vulnerability — parameterize queries
- Docker simplifies deployment but requires container security best practices
- Always follow vendor hardening guides (CIS, OWASP, official docs)

---
# References
- OWASP Top 10 — https://owasp.org/www-project-top-ten/
- CIS Benchmarks — https://www.cisecurity.org/benchmark
- MySQL/MariaDB Official Documentation
- PostgreSQL Security — https://www.postgresql.org/docs/current/security.html
- sqlmap — https://sqlmap.org/
- Docker Security Best Practices — https://docs.docker.com/engine/security/