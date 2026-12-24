---
marp: true
theme: default
paginate: true
---
# Week 12: SQL Injection III
## Defense & Secure Coding
**IA 385 Database & Web Application Security**
*Eastern Michigan University*

---
# The Primary Defense: Parameterized Queries
**Why they work: Separation of Code and Data**
- **Mechanism**: The database driver sends metadata (query structure) and data (values) in separate packets.
- **Result**: The database treats the input strictly as data, never as executable code.
- **Limitation**: Only protects against SQL syntax injection; does not stop logic flaws.
- **Standard**: Supported by all major DBMS (MySQL, MariaDB, PostgreSQL, Oracle, SQL Server).

---
# Implementing Prepared Statements (MySQL/MariaDB)
**Using PDO for robustness**
- **Benefit**: Handles escaping automatically; works across different DB drivers.
- **Command**:
```bash
# Using PDO in PHP
$pdo = new PDO("mysql:host=localhost;dbname=app", "app_user", "secret");
$stmt = $pdo->prepare("SELECT * FROM users WHERE email = :email");
$stmt->execute(["email" => $user_input]);
```
- **Alternative**: Native MySQLi (`mysqli_stmt_prepare`).
- **Verification**: Run `sqlmap` against the app to confirm no injection vectors remain.

---
# Stored Procedures: Security and Maintenance
**Pros and Cons of moving logic to the DB**
- **Pros**: Centralized logic; easier to audit; consistent behavior across environments.
- **Cons**: Harder to patch; debugging is difficult; performance can degrade.
- **Security**: Stored procedures execute with the privileges of the procedure owner, not the caller.
- **Best Practice**: Use them for complex queries, but keep authentication/authorization in the app layer.

---
# Input Validation and Allowlists
**The "Whitelist" approach**
- **Concept**: Only accept data known to be safe (e.g., specific IDs, allowed characters).
- **Example**: Validate that an ID is a positive integer before using it.
- **Benefit**: Prevents injection regardless of how the data is processed.
- **Caveat**: Must handle edge cases (e.g., negative numbers, empty strings).

---
# Escaping: Why It Is Weaker
**The Fragile Defense**
- **Mechanism**: Manually adding quotes or backslashes (e.g., `mysql_real_escape_string`).
- **Failure Mode**: If the escaping logic is applied incorrectly (e.g., wrong quote character), injection succeeds.
- **Risk**: High maintenance burden; easy to introduce bugs.
- **Verdict**: Use only as a last resort or for legacy code, not for new development.

---
# Least-Privilege DB Accounts for Applications
**Principle of Least Privilege (PoLP)**
- **Rule**: Grant the application account only the permissions it strictly needs.
- **Implementation**:
```sql
CREATE USER 'app_user'@'%' IDENTIFIED BY 'secure_password';
GRANT SELECT, INSERT, UPDATE ON mydb.* TO 'app_user'@'%';
REVOKE DROP, CREATE, ALTER ON *.* FROM 'app_user'@'%';
```
- **Benefit**: Limits damage if credentials are leaked or SQLi occurs.
- **Reference**: CIS Benchmarks, OWASP Access Control.

---
# Web Application Firewalls (WAFs)
**Compensating Controls**
- **Role**: Inspect HTTP traffic and block known attack patterns (e.g., `SELECT * FROM`).
- **Limitations**: Cannot protect against logic flaws or blind SQLi without proper signatures.
- **Deployment**: Often used alongside parameterized queries, not as a replacement.
- **Sources**: OWASP WAF, Cloudflare, ModSecurity.

---
# Error Handling: Never Leak DB Errors
**The "Silent" Approach**
- **Problem**: Raw DB errors reveal schema, data types, and query logic.
- **Solution**: Catch exceptions and return generic messages to the user.
- **Example**:
```php
try {
    $stmt->execute();
} catch (PDOException $e) {
    // Log $e->getMessage() to a secure log file
    echo "An error occurred.";
}
```
- **Goal**: Maintain user trust and avoid aiding attackers.

---
# Re-testing: Verify the Fixes
**Closing the Loop**
- **Tool**: `sqlmap` (automated SQL injection testing).
- **Process**:
  1. Run `sqlmap -u "http://target.com/page?id=1" --dbs` to enumerate databases.
  2. Run `sqlmap -u "..." --tables` to list tables.
  3. Run `sqlmap -u "..." --dump` to dump data.
- **Outcome**: If `sqlmap` cannot extract data, the injection vector is likely closed.

---
# Summary of Defenses
**Key Takeaways**
- Parameterized queries are the primary defense (separation of code and data).
- Stored procedures offer centralized logic but require careful privilege management.
- Input validation and allowlists are essential for robust security.
- Escaping is weak and should be avoided in new code.
- Least-privilege accounts and WAFs provide additional layers.
- Proper error handling prevents information leakage.
- Re-testing is mandatory to verify fixes.

---
# References & Standards
**Further Reading**
- OWASP Top 10: SQL Injection (A03:2021).
- CIS Benchmarks: Database hardening.
- PDO/MySQLi/PostgreSQL/Oracle official documentation.
- sqlmap documentation (v1.7+).