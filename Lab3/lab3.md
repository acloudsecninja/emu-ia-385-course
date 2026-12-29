# Lab 3 — SQL Server + Oracle Installation & Hardening in Docker (50 pts)

**Due:** Week 6 — see Canvas for the authoritative due date.
**Submission:** Screen recording (.wmv) + comparison write-up via a pull request in your private student upload repo, with the PR link submitted in Canvas.

## Scenario

Same job as Lab 2, two new engines. You'll run **Microsoft SQL Server 2022** and **Oracle 21c XE** side-by-side in Docker, inventory each engine's security surface, and apply least-privilege hardening using the provided reference SQL.

> These images are ~1.5–2 GB each — pull early. Oracle XE takes 1–3 minutes to initialize; watch `docker logs -f ia385-lab3-oracle` until `DATABASE IS READY TO USE!` appears.

## Part 1 — Bring Up Both Engines (10 pts)

```bash
cd Lab3
docker compose up -d
docker compose ps   # wait for both to show (healthy)
```

Connect to each:

```bash
# MSSQL (from the sqlclient toolbox container)
docker exec -it ia385-lab3-sqlclient \
  /opt/mssql-tools/bin/sqlcmd -S mssql -U sa -P 'Str0ng!Passw0rd' -C -Q "SELECT @@VERSION;"

# Oracle (sqlplus ships inside the oracle container)
docker exec -it ia385-lab3-oracle \
  sqlplus sys/OraclePass_385@//localhost:1521/XEPDB1 as sysdba
```

> `sqlcmd` is not on PATH in the tools image — use the full `/opt/mssql-tools/bin/sqlcmd`. Alternatively run it inside the mssql container: `docker exec -it ia385-lab3-mssql /opt/mssql-tools18/bin/sqlcmd -S localhost -U sa -P 'Str0ng!Passw0rd' -C`
>
> Git Bash users: prefix `docker exec` commands that contain container paths with `MSYS_NO_PATHCONV=1` (Git Bash rewrites `/opt/...` to a Windows path otherwise). PowerShell users are unaffected.

## Part 2 — Security Surface Inventory (15 pts)

Run and record output for each engine:

**MSSQL:**

```sql
SELECT name, type_desc, is_disabled FROM sys.server_principals;
EXEC sp_configure 'xp_cmdshell';
EXEC sp_configure 'clr enabled';
SELECT name, state_desc FROM sys.databases;
```

**Oracle:**

```sql
SELECT username, account_status FROM dba_users ORDER BY username;
SELECT grantee FROM dba_role_privs WHERE granted_role = 'DBA';
SELECT resource_name, limit FROM dba_profiles WHERE profile = 'DEFAULT';
```

In your write-up: which accounts are privileged by default, what attack-surface features ship enabled, and how does each engine's model compare to MySQL's `mysql.user` table?

## Part 3 — Harden Both (15 pts)

Apply the provided scripts (copy into containers or pipe via `docker exec -i`):

```bash
# MSSQL
docker exec -i ia385-lab3-mssql /opt/mssql-tools18/bin/sqlcmd \
  -S localhost -U sa -P 'Str0ng!Passw0rd' -C < mssql-hardening.sql

# Oracle
docker cp oracle-hardening.sql ia385-lab3-oracle:/tmp/
docker exec -it ia385-lab3-oracle \
  sqlplus sys/OraclePass_385@//localhost:1521/XEPDB1 as sysdba @/tmp/oracle-hardening.sql
```

## Part 4 — Prove It (10 pts)

- Connect as `app_login`/`app_usr` and show they **cannot**: read system catalogs beyond their scope, run `xp_cmdshell`, or alter server config.
- Show `xp_cmdshell`, `clr enabled`, and `ad hoc distributed queries` report `0`.
- Show Oracle `hr` is LOCKED and `ia385_profile` limits are in effect.
- Trigger the Oracle lockout: 3 failed logins on `app_usr`, then show `ACCOUNT_STATUS` becomes `LOCKED(TIMED)`.

### Questions

1. Why is `sa`/`SYS` acceptable for install but unacceptable for application connections?
2. MSSQL's `CHECK_POLICY` and Oracle's profiles solve the same problem differently — explain.
3. Name one thing each engine exposes that MySQL does not (hint: CLR, profiles/tablespaces).

## Rubric

| Component | Points |
|---|---|
| Both engines running + connectivity evidence | 10 |
| Surface inventory on both engines documented | 15 |
| Hardening scripts applied on both | 15 |
| Verification evidence + Q1–Q3 | 10 |
