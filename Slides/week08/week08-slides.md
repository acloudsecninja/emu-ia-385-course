---
marp: true
theme: default
paginate: true
---
# Week 8 - Web Application Security Fundamentals (OWASP)
## IA 385 Database & Web Application Security
### Eastern Michigan University

---
# The Request Path
- Browser → Web Server → App → Database
- Each layer has distinct security responsibilities
- App layer is the database's front door
- Lab: trace a request in the Docker network

---
# Why the App Layer is the Front Door
- Direct SQL injection target
- Parameterized queries mitigate but don't eliminate risk
- OWASP Top 10 2021 A03 Injection
- Lab: sqlmap scan against our app container

---
# OWASP Top 10 2021 Overview
- A01 Broken Access Control
- A02 Cryptographic Failures
- A03 Injection
- A05 Security Misconfiguration
- A07 Authentication Failures
- A08 Software and Data Integrity Failures
- A09 Security Logging and Monitoring Failures
- A10 Server-Side Request Forgery

---
# A01 Broken Access Control
- IDOR, privilege escalation
- Lab: check for missing role checks in our app
- CIS Benchmark 1.1.1 (least privilege)

---
# A02 Cryptographic Failures
- TLS termination at web server vs app
- Lab: verify TLS in Docker network
- OWASP Crypto Cheat Sheet

---
# A03 Injection
- SQL, command, LDAP injection
- Lab: sqlmap scan against our app container
- OWASP Injection Prevention Cheat Sheet

---
# A05 Security Misconfiguration
- Default credentials, open ports
- Lab: scan Docker network for exposed services
- CIS Benchmark 1.1.1 (least privilege)

---
# A07 Authentication Failures
- Weak password policies, session management
- Lab: test session fixation in our app
- OWASP Authentication Cheat Sheet

---
# Threat Modeling a Simple Web App
- Data flow diagram
- Identify trust boundaries
- Lab: draw threat model on whiteboard

---
# Connecting to the Midterm
- Midterm covers OWASP Top 10, threat modeling
- Lab deliverables: sqlmap report, threat model diagram
- Review schedule

---
# Lab Environment Setup
- Docker Compose file
- Run `docker compose up -d`
- Verify containers with `docker ps`

---
# Lab: Trace a Request
- `curl` to app endpoint
- `tcpdump` on Docker network
- Inspect logs

---
# Lab: sqlmap Scan
- `sqlmap -u "http://app:8080/api/users" --batch`
- Review output

---
# Lab: Check Access Control
- `curl -H "Authorization: Bearer <token>"`
- Verify role checks

---
# Lab: Verify TLS
- `openssl s_client -connect app:8443`
- Check cipher suite

---
# Lab: Scan for Misconfigurations
- `nmap -sV -sC -p- app`
- Review open ports

---
# Summary & Next Steps
- Review OWASP Top 10
- Prepare midterm materials
- Next week: A04 Insecure Design