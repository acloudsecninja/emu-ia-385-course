---
marp: true
theme: default
paginate: true
---
# Week 10 - SQL Injection I: Identification
## IA 385 Database & Web Application Security
### Eastern Michigan University
- All labs run in Docker, no VMs

---
# Introduction: What is SQL Injection?
- SQL Injection (SQLi): attacker-supplied data becomes part of SQL query logic
- OWASP Top 10 2021: A01 Broken Access Control, A02 Cryptographic Failures, A03 Injection
- CIS Benchmarks: DBMS hardening includes input validation checks
- Goal: identify vulnerable endpoints before exploitation

---
# Anatomy of SQLi
- Input fields: form parameters, URL query strings, headers
- Backend: string concatenation or format functions (e.g., sprintf, f-string)
- Example: `SELECT * FROM users WHERE id = $id` becomes malicious when `$id` contains `' OR 1=1--`
- Result: query logic changes, bypassing intended filters

---
# Classic ' OR '1'='1
- Payload: `' OR '1'='1` (single quote, OR, literal 1=1)
- How it works: `'` closes the string, `OR '1'='1` adds a tautology, `--` comments rest
- Effect: returns all rows, bypassing WHERE clause
- Detection: observe unexpected row count or data

---
# Single-quote error probing
- Technique: inject `'` and watch for syntax error messages
- MySQL/MariaDB: error code 1064, message includes position of quote
- Oracle: ORA-00932: incompatible datatypes
- PostgreSQL: syntax error near quote
- Use to confirm input is concatenated, not parameterized

---
# Boolean-based true/false tests
- Payload: `admin` OR `1` OR `1` = `admin` (true) vs `admin` OR `1` = `admin` (false)
- Observe response time, status code, or page content differences
- Example: `?id=1` vs `?id=1' OR 1=1` vs `?id=1' OR 1=2`
- Helps infer whether input is treated as logical condition

---
# ORDER BY column counting
- Payload: `ORDER BY 1` vs `ORDER BY 2` vs `ORDER BY 3`
- If column 3 exists, no error; if not, DB returns error or different result
- Example: `SELECT * FROM users ORDER BY 3`
- Useful when UNION SELECT not possible (e.g., different column types)

---
# UNION SELECT probing
- Payload: `UNION SELECT NULL, NULL, NULL`
- Requires same number of columns and compatible types
- Example: `?id=1 UNION SELECT NULL, NULL, NULL`
- Extract data: `UNION SELECT username, password, email FROM users`

---
# Tautologies vs piggybacked queries vs inference
- Tautology: `OR 1=1` always true
- Piggybacked: `OR 1=1 UNION SELECT ...` combines both
- Inference: `AND 1=1` vs `AND 1=2` to test logical conditions
- Helps determine if backend uses logical operators on input

---
# In-band vs out-of-band
- In-band: data returned in HTTP response (e.g., UNION SELECT)
- Out-of-band: data exfiltrated via DNS, HTTP request, or SMTP (e.g., `LOAD_FILE`)
- Example: `SELECT LOAD_FILE('/etc/passwd')` (MySQL)
- Out-of-band requires DB to support network functions

---
# Reading DB error messages
- MySQL/MariaDB: error code 1064, message includes position
- Oracle: ORA-00932, ORA-01756