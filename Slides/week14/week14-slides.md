---
marp: true
theme: default
paginate: true
---
# Week 14: Database Security Testing & Vulnerability Assessment
**IA 385 Database & Web Application Security**
*   **Objective:** Establish a repeatable, containerized methodology for assessing database security posture.
*   **Scope Definition:** Distinguishing between system-level (OS/Config) and application-level (SQL injection) testing boundaries.
*   **Reconnaissance:** Enumerating database services, listening ports, and exposed endpoints within the Docker network.
*   **Scanning Strategy:** Utilizing CIS Benchmarks for configuration validation and sqlmap for injection verification.
*   **Reporting:** Structuring findings for both technical DBAs and non-technical management stakeholders.

---
# 1. Defining the Testing Scope
*   **In-Scope Assets:** All database containers (MySQL/MariaDB/PostgreSQL) and their associated sidecars (e.g., ProxySQL).
*   **Out-of-Scope:** Host OS kernel exploits unless explicitly part of a container breakout scenario.
*   **Network Boundaries:** Testing only the Docker bridge network and any published ports (e.g., 3306, 5432).
*   **Data Sensitivity:** Define rules for handling data at rest during testing (e.g., no PII extraction for reporting).
*   **Application Context:** Differentiate between testing the DB server itself vs. the web app connecting to it.

---
# 2. Reconnaissance & Enumeration
*   **Port Scanning:** Identify open ports using `nmap` to map exposed database services.
*   **Service Fingerprinting:** Determine DB versions (e.g., MySQL 8.0 vs 5.7) which dictates specific vulnerability checks.
*   **Credential Harvesting:** Check for default credentials or leaked secrets in container environment variables.
*   **Network Discovery:** Use `arp-scan` or `nmap -sn` to find other hosts in the Docker network.
*   **Documentation Review:** Cross-reference findings with internal architecture diagrams.

```bash
# Example: Scan Docker network for DB ports
nmap -p 3306,5432,1433 --open -sV -sC <docker-network-ip>
```

---
# 3. Configuration Baseline: CIS Benchmarks
*   **Source:** CIS Benchmarks for MySQL/MariaDB/PostgreSQL (latest version).
*   **Key Checks:** Verifying `secure_file_priv`, disabling `skip_grant_tables`, and enforcing strong password policies.
*   **Automation:** Using `cis-mysql-benchmark` or `cis-postgresql-benchmark` scripts to validate settings.
*   **Hardening:** Ensuring `skip-networking` is off for production but on for isolated test containers.
*   **Audit Logging:** Confirming `general_log` or `audit_log` is enabled for forensics.

---
# 4. Vulnerability Verification: sqlmap
*   **Purpose:** Verify SQL Injection (SQLi) vulnerabilities in the application layer interacting with the DB.
*   **Baseline Scan:** Run `sqlmap` against the application entry point to establish a "clean" state.
*   **Verification:** Re-run after applying patches to confirm remediation.
*   **Docker Integration:** Run sqlmap inside a container to avoid host contamination.
*   **Output:** Generate a detailed report including payload type, database version, and affected tables.

```bash
# Run sqlmap verification in a Docker container
docker run --rm -it --network=app-network \
  -v /app/target:/target \
  sqlmapproject/sqlmap \
  -u "http://target-app/login" --batch --dbs --level=5 --risk=3
```

---
# 5. OWASP ZAP Baseline Scans
*   **Tool:** OWASP ZAP (Zed Attack Proxy) for automated passive and active scanning.
*   **Setup:** Configure ZAP to scan the application tier, not the DB tier directly (DBs usually lack web interfaces).
*   **Baseline:** Establish a "Day 0" scan result before any security hardening is applied.
*   **Re-scanning:** Compare post-hardening scans against the baseline to identify closed gaps.
*   **Reporting:** Export findings to HTML/PDF for management review.

---
# 6. Building a Repeatable Dockerized Pipeline
*   **Infrastructure:** Use a CI/CD runner (e.g., GitHub Actions or Jenkins) to orchestrate the pipeline.
*   **Steps:**
    1.  Pull base DB images (clean state).
    2.  Apply CIS benchmark scripts.
    3.  Run sqlmap verification.
    4.  Run ZAP baseline.
    5.  Generate JSON report.
*   **Reproducibility:** Ensure all steps are idempotent and run in ephemeral containers.
*   **Artifact Storage:** Store reports in a shared S3 bucket or Git repository.

---
# 7. Interpreting Findings: The DBA Perspective
*   **Technical Context:** Explain *why* a setting is risky (e.g., `sql_mode` defaults allow dangerous queries).
*   **Remediation Steps:** Provide specific `ALTER` or `UPDATE` commands to fix issues.
*   **Risk Level:** Classify as Critical, High, Medium, or Low based on exploitability.
*   **False Positives:** Clarify which findings are environment-specific (e.g., test data present).
*   **Verification:** Show how to confirm the fix worked (e.g., "Run this query to prove the patch").

---
# 8. Interpreting Findings: The Manager Perspective
*   **Business Impact:** Translate technical risks into financial or reputational loss (e.g., GDPR fines).
*   **Executive Summary:** One-page overview of the current security posture.
*   **Prioritization:** Recommend immediate actions vs. scheduled maintenance.
*   **Cost-Benefit:** Briefly mention the cost of fixing vs. cost of a breach.
*   **Compliance:** Highlight alignment with industry standards (PCI-DSS, HIPAA).

---
# 9. Reporting Standards & Documentation
*   **Format:** Use structured JSON for machine readability and PDF/HTML for human consumption.
*   **Naming Convention:** `Report_<Date>_<Scope>_<Version>.pdf`.
*   **Metadata:** Include scanner version, target IP, and timestamp.
*   **Executive Summary:** Non-technical overview at the top of the document.
*   **Technical Details:** Full logs and query results in an appendices section.

---
# 10. Handling Data Privacy During Testing
*   **Constraint:** Never extract or store actual production data in reports.
*   **Technique:** Use `sqlmap --dump` only for schema verification, not data extraction.
*   **Sanitization:** If data must be shown, mask PII (e.g., `REPLACE` statements).
*   **Cleanup:** Ensure test containers are wiped after the pipeline runs.
*   **Policy:** Adhere to the organization's Data Retention Policy.

---
# 11. Common Database-Specific Vulnerabilities
*   **MySQL/MariaDB:** `sql_mode` misconfiguration, weak `user` accounts, missing `audit_log`.
*   **PostgreSQL:** `pg_hba.conf` overly permissive, default `pg_stat_statements` enabled (info leak).
*   **Oracle:** Weak SYS/SYSTEM passwords, exposed `listener.ora` details.
*   **MongoDB:** Default admin password, unencrypted connections.
*   **General:** Unpatched versions, missing TLS/SSL certificates.

---
# 12. The Verification Loop
*   **Initial Scan:** Run full suite (CIS + sqlmap + ZAP).
*   **Remediation:** Apply fixes (e.g., update `my.cnf`, patch DB).
*   **Re-Scan:** Run the same suite to ensure no regressions.
*   **Comparison:** Generate a delta report showing what changed.
*   **Sign-off:** Get DBA and Security Lead approval before closing the ticket.

---
# 13. Continuous Integration for Security
*   **Pipeline Integration:** Embed security scans into the main CI/CD workflow.
*   **Branch Protection:** Require passing security scans before merging to `main`.
*   **Automated Alerts:** Notify the team via Slack/Email when critical findings appear.
*   **Regression Testing:** Ensure new code doesn't re-introduce old vulnerabilities.
*   **Documentation:** Auto-update the security policy document with new findings.

---
# 14. Summary & Next Steps
*   **Review:** Recap the methodology: Scope -> Recon -> CIS -> sqlmap -> ZAP -> Reporting.
*   **Action:** Schedule a live demo of the Dockerized pipeline in the next lab session.
*   **Homework:** Write a mock report for a fictional DBA and manager audience.
*   **Q&A:** Open floor for questions on tooling or specific DB configurations.
*   **Closing:** Thank the class for their engagement.