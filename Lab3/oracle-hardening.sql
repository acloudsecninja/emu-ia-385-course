-- Lab 3 - Oracle XE hardening reference. Run via sqlplus as SYS AS SYSDBA.
-- Goal: separate duties, lock default accounts, apply a password profile.

-- 1) Create an application schema/user with least privilege
CREATE USER app_usr IDENTIFIED BY "AppC0mpl3x!Pass"
  DEFAULT TABLESPACE users QUOTA 50M ON users;
GRANT CREATE SESSION, CREATE TABLE, CREATE SEQUENCE TO app_usr;
-- NOT DBA. NOT SYSDBA.

-- 2) Password/lockout profile for interactive accounts
CREATE PROFILE ia385_profile LIMIT
  FAILED_LOGIN_ATTEMPTS     3
  PASSWORD_LIFE_TIME        90
  PASSWORD_LOCK_TIME        1
  PASSWORD_VERIFY_FUNCTION  ORA12C_VERIFY_FUNCTION;
ALTER USER app_usr PROFILE ia385_profile;

-- 3) Inventory default accounts, then lock what you don't need
SELECT username, account_status FROM dba_users ORDER BY username;
ALTER USER hr       ACCOUNT LOCK;                -- example: sample schema
ALTER USER hr       PASSWORD EXPIRE ACCOUNT LOCK;

-- 4) Who has DBA? Should be a very short list.
SELECT grantee FROM dba_role_privs WHERE granted_role = 'DBA';
