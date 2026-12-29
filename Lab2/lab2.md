# Lab 2 — MySQL Installation & Hardening in Docker (50 pts)

**Due:** Week 4 — see Canvas for the authoritative due date.
**Submission:** Screen recording (.wmv) + findings write-up via a pull request in your private student upload repo, with the PR link submitted in Canvas.

## Scenario

You inherit a MySQL 8.4 container that a previous admin deployed "quickly." The `docker-compose.yml`, `conf/insecure.cnf`, and `init/00-seed.sql` in this directory reproduce that deployment exactly. Your job: **audit it, exploit the worst misconfiguration, then harden it** — and prove each fix works.

## Part 1 — Baseline Audit (15 pts)

Bring the stack up **as shipped** (insecure):

```bash
cd Lab2
docker compose up -d --build
docker compose ps
```

> The MySQL config is baked into the image by `mysql/Dockerfile` (build arg `CONF`). On Docker Desktop for Windows, bind-mounted `.cnf` files arrive world-writable and `mysqld` silently ignores them — baking the config avoids that trap and is how config should ship anyway.

From the `client` container, enumerate the account and config surface:

```bash
docker exec -it ia385-lab2-client mysql -h mysql -u root -proot
```

```sql
SELECT user, host, plugin FROM mysql.user;
SHOW GRANTS FOR 'appuser'@'%';
SHOW VARIABLES LIKE 'local_infile';
SHOW VARIABLES LIKE 'secure_file_priv';
SELECT @@bind_address, @@port;
SHOW VARIABLES LIKE 'have_ssl';
```

Document every problem you find. You are looking for at least **six** distinct issues across the compose file, config, and accounts. (Hint: passwords, privileges, file-access variables, host scoping, port exposure.)

## Part 2 — Demonstrate the Risk (10 pts)

Prove one misconfiguration is exploitable, not just theoretical:

```sql
-- As 'appuser' (not root!), try to read a file off the DB server:
SELECT LOAD_FILE('/etc/hostname');

-- Or write one:
SELECT 'owned' INTO OUTFILE '/var/lib/mysql-files/pwned.txt';
```

Record which statements succeed and which account you ran them as. Screenshot the output for your video.

## Part 3 — Harden (15 pts)

1. Stop the stack, change the build arg `CONF: insecure` to `CONF: secure` in `docker-compose.yml`, wipe the data volume, and rebuild:

```bash
docker compose down -v
# edit docker-compose.yml: args -> CONF: secure
docker compose up -d --build
```

2. Replace the seed accounts with least-privilege equivalents. In `init/00-seed.sql` (a fresh volume re-runs it) or live SQL:

```sql
DROP USER IF EXISTS 'temp'@'%';
DROP USER IF EXISTS 'appuser'@'%';
CREATE USER 'app_rw'@'ia385-lab2-client.%.ia385_default' IDENTIFIED BY 'a-real-password';
GRANT SELECT, INSERT, UPDATE, DELETE ON shopdb.* TO 'app_rw'@'ia385-lab2-client.%.ia385_default';
ALTER USER 'report'@'%' IDENTIFIED BY 'a-stronger-password';
REVOKE ALL PRIVILEGES ON *.* FROM 'report'@'%';
GRANT SELECT ON shopdb.* TO 'report'@'%';
```

3. Rotate the root password and stop shipping it in `docker-compose.yml` — move secrets to a `.env` file (add `.env` to `.gitignore`) or Docker secrets.

## Part 4 — Verify the Fix (10 pts)

Re-run every check from Parts 1–2 and show the difference:

- `LOAD_FILE` / `INTO OUTFILE` now fail or are confined to `secure_file_priv`
- `local_infile = 0`
- `app_rw` can read/write `shopdb` but nothing else — prove it by attempting `DROP DATABASE mysql` or reading `mysql.user`
- Root password is no longer in plaintext in the repo file
- Port 3306 reachability decision documented (keep published for the lab, or unpublish — justify either)

### Questions

1. Why does `secure_file_priv` only restrict file operations instead of blocking them entirely?
2. Why scope the `app_rw` account to the client network instead of `'%'`?
3. What does `WITH GRANT OPTION` let `appuser` do, and why is that catastrophic for an app account?
4. Compare your hardened config to the CIS MySQL Benchmark family — name two additional controls you did *not* implement.

## Rubric

| Component | Points |
|---|---|
| ≥6 findings documented from baseline audit | 15 |
| Successful exploit demo (LOAD_FILE or OUTFILE) | 10 |
| Hardened config + least-privilege accounts applied | 15 |
| Verification evidence + Q1–Q4 | 10 |
