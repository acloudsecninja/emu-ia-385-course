---
marp: true
theme: default
paginate: true
---
# Week 13 - Database Security Auditing
## IA 385 Database & Web Application Security

- **Course Context**: All labs run in Docker; no VMs.
- **Goal**: Establish a robust audit framework to detect, investigate, and prevent security incidents.
- **Scope**: Covers MySQL/MariaDB, MSSQL, and Oracle auditing mechanisms.
- **Outcome**: Ability to design policies, protect logs, and respond to alerts.

---
# Audit Objectives: Accountability, Detection, Forensics

- **Accountability**: Map every action to a specific user or process; essential for compliance (PCI-DSS, HIPAA, SOC2).
- **Detection**: Identify unauthorized access, privilege escalation, and data exfiltration attempts in real-time or near-real-time.
- **Forensics**: Provide immutable evidence trails for post-incident analysis and legal proceedings.
- **Investigation**: Enable reconstruction of attack chains by correlating timestamps and user actions.
- **Deterrence**: Visible auditing discourages malicious insiders and external attackers.
- **Compliance**: Meets regulatory requirements mandating audit trails for sensitive data processing.

---
# What to Audit: The Critical Data Points

- **Logons**: Track successful and failed authentication attempts (SQL `AUTHENTICATION_SUCCESS`, `AUTHENTICATION_FAILURE`).
- **Privilege Changes**: Monitor `GRANT`, `REVOKE`, `ALTER USER`, and role assignments.
- **Object Access**: Audit `SELECT`, `INSERT`, `UPDATE`, `DELETE` on sensitive tables (PII, financial, health records).
- **DDL Operations**: Capture `CREATE`, `ALTER`, `DROP` to detect schema manipulation attacks.
- **Replication/Backup Events**: Ensure integrity of data movement and recovery processes.
- **System Events**: Include `AUDIT_TRAIL` system events for comprehensive coverage.

---
# MySQL/MariaDB: The Audit Plugin

- **Mechanism**: Uses the `audit_log` plugin to capture events based on `AUDIT_TRAIL` system events.
- **Installation**: Requires enabling the plugin and configuring the audit log path.
- **Configuration**: Defined via `my.cnf` or `my.ini` under `[mysqld]`.
- **Event Types**: Supports `AUTHENTICATION_SUCCESS`, `AUTHENTICATION_FAILURE`, `ACCESS_DENIED`, `USER`, `USER_PRIVILEGE_CHANGE`, `OBJECT_ACCESS`, `DDL`, `DDL_OBJECT_ACCESS`, `SYSTEM`, `SYSTEM_USER`, `SYSTEM_PRIVILEGE_CHANGE`, `SYSTEM_OBJECT_ACCESS`, `REPLICATION`, `BACKUP`, `BACKUP_OBJECT_ACCESS`.
- **Filtering**: Allows filtering by user, database, table, or statement type.
- **Output**: Logs to files, syslog, or custom destinations.

---
# MySQL/MariaDB: General Log and Policy Design

- **General Log**: Captures all statements; high volume, not recommended for production without filtering.
- **Audit Plugin vs General Log**: Plugin is preferred for security-focused auditing due to lower overhead and event-specific filtering.
- **Policy Design**: Define what constitutes a "sensitive" event (e.g., any `SELECT` on `customers` table).
- **Rotation Strategy**: Implement log rotation (e.g., `logrotate`) to prevent disk exhaustion.
- **Retention**: Align retention periods with compliance mandates (e.g., 1 year for PCI-DSS).
- **Tamper Protection**: Write logs to a read-only filesystem or external storage; consider immutable object storage (S3 with Object Lock).

---
# MSSQL Server: Built-in Auditing

- **Mechanism**: Uses SQL Audit specifications to track events defined in the `sys.fn_trace_geteventinfo` catalog.
- **Installation**: Requires enabling the `SQL Audit` feature (often part of the Standard or Enterprise edition).
- **Configuration**: Defined via T-SQL `CREATE AUDIT` and `CREATE AUDIT SPECIFICATION`.
- **Event Types**: Includes `LOGON`, `DATABASE_OBJECT_ACCESS`, `DDL`, `USER_CHANGE`, `SECURITY_CHANGE`.
- **Target**: Directs audit data to files, queues, or tables.
- **Integration**: Can integrate with Azure Monitor or Windows Event Logs for centralized management.

---
# MSSQL Server: SQL Audit Specs and Policy Design

- **Policy Design**: Identify critical objects (e.g., `dbo.Payments`) and define actions (e.g., `SELECT`, `INSERT`).
- **Filtering**: Use `WHERE` clauses in audit specifications to reduce noise (e.g., exclude `sys` schema).
- **Rotation**: Configure audit log file sizes and rotation intervals to manage disk usage.
- **Tamper Protection**: Store audit logs in a separate, protected database or file system with integrity checks.
- **Alerting**: Set up SQL Server Agent jobs or integrate with external SIEMs to trigger alerts on specific audit events.
- **Retention**: Ensure logs are archived according to organizational policy before rotation.

---
# Oracle: Unified Auditing and AUDIT Statements

- **Mechanism**: Oracle Unified Auditing (OUA) replaces legacy audit trails with a centralized, scalable architecture.
- **Configuration**: Enabled via `ALTER SYSTEM SET unified_auditing = TRUE`.
- **AUDIT Statements**: Use `AUDIT` and `NOAUDIT` to define what to track (e.g., `AUDIT SELECT ON hr.employees BY ACCESS`).
- **Event Types**: Supports `ACCESS`, `BY ACCESS`, `BY SESSION`, `BY USER`, `BY SCHEMA`, `BY PRIVILEGE`, `BY ROLE`, `BY AUDIT OPTION`, `BY ACTION`.
- **Target**: Logs to `AUD$` tables or external destinations (e.g., Oracle Audit Vault).
- **Performance**: OUA is designed to handle high volumes with minimal performance impact.

---
# Oracle: Policy Design and Log Protection

- **Policy Design**: Define audit policies for sensitive data (e.g., `BY ACCESS` for all DML on credit card tables).
- **Rotation**: Use Oracle Audit Vault or external log rotation tools to manage `AUD$` table growth.
- **Tamper Protection**: Store audit logs in a separate, read-only tablespace or external storage with checksums.
- **Alerting**: Configure Oracle Audit Vault alerts or integrate with SIEMs to notify on policy violations.
- **Retention**: Implement archiving strategies to meet compliance requirements (e.g., 7 years for financial data).
- **Integration**: Ensure audit logs are accessible to forensic tools and compliance reporting systems.

---
# Protecting Logs from Tampering

- **Immutable Storage**: Write logs to object storage with Object Lock (S3, Azure Blob) to prevent modification.
- **Read-Only Filesystems**: Mount audit log directories on read-only partitions or network shares.
- **Checksums**: Generate and store hashes (e.g., SHA-256) of log files to detect alterations.
- **Digital Signatures**: Sign log entries or batches using a trusted key for cryptographic verification.
- **Access Control**: Restrict write permissions to the database process only; remove write access for all other users.
- **Monitoring**: Set up integrity checks (e.g., `INTEGRITY_CHECK` in Oracle) to alert on unauthorized changes.

---
# Log Rotation and Retention Strategies

- **Rotation**: Use `logrotate` (Linux) or Windows Task Scheduler to split logs into manageable chunks.
- **Retention**: Define retention periods based on compliance (e.g., 1 year for PCI-DSS, 7 years for SOX).
- **Archiving**: Move old logs to cold storage (e.g., S3 Glacier) to preserve them without consuming active disk space.
- **Cleanup**: Automate deletion of logs exceeding the retention period to maintain performance.
- **Testing**: Regularly test rotation and archival scripts to ensure they function correctly.
- **Audit Trail of Rotation**: Log the rotation events themselves to maintain a complete audit trail.

---
# Alerting and Incident Response Integration

- **Thresholds**: Define alert triggers (e.g., >10 failed logins per minute, any `GRANT` on `SYSDBA`).
- **Channels**: Send alerts to email, Slack, PagerDuty, or SIEM (e.g., Splunk, Elastic).
- **Automation**: Use scripts or orchestration tools (e.g., Ansible, Terraform) to automate response actions (e.g., disable user, block IP).
- **Forensic Capture**: Ensure alerts include sufficient context (timestamp, user, statement, source IP) for investigation.
- **Testing**: Conduct regular tabletop exercises to validate alerting and response workflows.
- **Documentation**: Maintain runbooks for each alert type to guide responders.

---
# Practical Lab: Configuring MySQL Audit Plugin

- **Step 1**: Install the audit plugin (`plugin_dir` in `my.cnf`).
- **Step 2**: Define audit log path and enable the plugin.
- **Step 3**: Configure `AUDIT_TRAIL` system events (e.g., `ACCESS_DENIED`, `USER_PRIVILEGE_CHANGE`).
- **Step 4**: Restart MySQL and verify logs are written.
- **Step 5**: Query `mysql.audit_log` to inspect captured events.
- **Step 6**: Implement log rotation and tamper protection.

---
# Practical Lab: Configuring MSSQL Audit

- **Step 1**: Enable SQL Audit feature and create an audit specification.
- **Step 2**: Define events (e.g., `LOGON`, `DATABASE_OBJECT_ACCESS`).
- **Step 3**: Create an audit target (file or table).
- **Step 4**: Start the audit and verify data collection.
- **Step 5**: Configure rotation and protection.
- **Step 6**: Integrate with SIEM for alerting.

---
# Practical Lab: Configuring Oracle Unified Auditing

- **Step 1**: Enable unified auditing (`ALTER SYSTEM SET unified_auditing = TRUE`).
- **Step 2**: Define audit statements (e.g., `AUDIT SELECT ON hr.employees BY ACCESS`).
- **Step 3**: Configure audit destinations (e.g., `AUD$` table or external file).
- **Step 4**: Verify audit trail with `SELECT * FROM sys.aud$`.
- **Step 5**: Implement rotation and protection.
- **Step 6**: Set up alerts for critical events.

---
# Summary: Building a Defense-in-Depth Audit Framework

- **Layer 1**: Select appropriate auditing mechanisms for each database platform.
- **Layer 2**: Design policies that focus on high-value assets and sensitive data.
- **Layer 3**: Protect logs from tampering using immutable storage and checksums.
- **Layer 4**: Implement rotation and retention to manage storage and compliance.
- **Layer 5**: Integrate alerting and incident response for real-time visibility.
- **Layer 6**: Continuously review and refine audit policies based on threat landscape.

---
# Final Thoughts and Next Steps

- **Continuous Improvement**: Audit policies should evolve with new threats and compliance requirements.
- **Cross-Platform Consistency**: Aim for a unified approach to auditing across MySQL, MSSQL, and Oracle.
- **Documentation**: Maintain clear documentation of audit policies, configurations, and procedures.
- **Training**: Ensure DBAs and security teams understand how to interpret audit logs.
- **Automation**: Leverage automation tools to reduce manual effort in audit management.
- **Future Topics**: In upcoming weeks, we will cover encryption, access control, and secure coding practices.

---