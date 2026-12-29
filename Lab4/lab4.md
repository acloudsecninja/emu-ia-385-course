# Lab 4 — Passwords, Profiles, Privileges & Roles (50 pts)

**Due:** Week 7 — see Canvas for the authoritative due date.
**Submission:** Screen recording (.wmv) + write-up via a pull request in your private student upload repo, with the PR link submitted in Canvas.

## Scenario

The `payroll` database holds SSNs and salaries. Three teams need access: the **app** (full CRUD on app tables, no DDL, no PII table), **HR reporting** (read-only on employees — but you must decide how SSN is handled), and a **junior DBA** (user administration only, no data access). Implement this RBAC model on **all three engines** — MySQL, MSSQL, and Oracle — using each engine's native role/profile features. Then enforce real password policy.

> Tip: this stack is heavy. If RAM is tight, bring up one engine at a time: `docker compose up -d mysql`

## Part 1 — MySQL RBAC (15 pts)

```bash
docker exec -it ia385-lab4-mysql mysql -u root -pRootPass!385
```

```sql
-- Roles, not per-user grant spaghetti
CREATE ROLE IF NOT EXISTS 'app_rw', 'hr_report', 'jr_dba';

GRANT SELECT, INSERT, UPDATE, DELETE ON payroll.audit_events TO 'app_rw';
-- app_rw must NOT read employees directly: grant via a view
CREATE OR REPLACE VIEW payroll.employees_safe AS
  SELECT id, name, CONCAT('XXX-XX-', RIGHT(ssn,4)) AS ssn_masked, salary
  FROM payroll.employees;
GRANT SELECT ON payroll.employees_safe TO 'app_rw';

GRANT SELECT ON payroll.employees_safe TO 'hr_report';

-- junior DBA: user admin only
GRANT CREATE USER, ROLE_ADMIN ON *.* TO 'jr_dba';

CREATE USER 'svc_app'@'%'  IDENTIFIED BY 'SvcApp!2026'  DEFAULT ROLE 'app_rw';
CREATE USER 'svc_hr'@'%'   IDENTIFIED BY 'SvcHR!2026'   DEFAULT ROLE 'hr_report';
CREATE USER 'jdba'@'%'     IDENTIFIED BY 'Jdba!2026'    DEFAULT ROLE 'jr_dba';
```

Install and enforce the password validation component:

```sql
INSTALL COMPONENT 'file://component_validate_password';
SHOW VARIABLES LIKE 'validate_password%';
SET GLOBAL validate_password.policy = 'STRONG';
-- Then attempt a weak password and record the rejection:
CREATE USER 'weak'@'%' IDENTIFIED BY 'abc';
```

## Part 2 — MSSQL RBAC (15 pts)

```sql
CREATE LOGIN svc_app WITH PASSWORD = 'SvcApp!2026', CHECK_POLICY = ON;
CREATE USER svc_app FOR LOGIN svc_app;
CREATE ROLE app_rw AUTHORIZATION dbo;
GRANT SELECT, INSERT, UPDATE, DELETE ON SCHEMA::dbo TO app_rw;
ALTER ROLE app_rw ADD MEMBER svc_app;
DENY SELECT ON OBJECT::dbo.employees TO svc_app;  -- or replicate the masked-view approach

-- Prove password policy is enforced:
SELECT name, is_policy_checked FROM sys.sql_logins;
SELECT LOGINPROPERTY('svc_app', 'IsLocked'), LOGINPROPERTY('svc_app', 'BadPasswordCount');
```

Attempt `CREATE LOGIN bad WITH PASSWORD = 'abc', CHECK_POLICY = ON;` and capture the policy rejection.

## Part 3 — Oracle RBAC (15 pts)

```sql
CREATE ROLE app_rw;
GRANT CREATE SESSION TO app_rw;
-- create the app schema & masked view mirroring Part 1, then:
CREATE USER svc_app IDENTIFIED BY "SvcApp!2026" PROFILE app_profile;
GRANT app_rw TO svc_app;

CREATE PROFILE app_profile LIMIT
  FAILED_LOGIN_ATTEMPTS 3
  PASSWORD_LIFE_TIME 90
  PASSWORD_LOCK_TIME 1;
```

## Part 4 — Cross-Engine Proof (5 pts)

Show, on each engine, `svc_app`:
1. **can** perform its allowed action
2. **cannot** select raw `ssn` from `payroll.employees` (or equivalent)
3. **cannot** create/drop tables in schemas it doesn't own
4. gets **locked or rejected** after 3 bad passwords or by policy on creation

### Questions

1. Why grant through roles instead of directly to users? What breaks at scale otherwise?
2. Compare `DENY` (MSSQL) vs. view-based masking (used for MySQL) — which is safer for column-level PII protection and why?
3. What does MySQL's `DEFAULT ROLE` change about activation, and why does it matter for ops?

## Rubric

| Component | Points |
|---|---|
| MySQL roles + users + password component | 15 |
| MSSQL role + policy-checked logins | 15 |
| Oracle profile + role grants | 15 |
| All 4 cross-engine proofs + Q1–Q3 | 5 |
