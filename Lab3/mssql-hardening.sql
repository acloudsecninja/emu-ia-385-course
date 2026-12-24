-- Lab 3 - MSSQL hardening reference. Run via sqlcmd as sa.
-- Goal: stop apps using sa, shrink surface area, enforce least privilege.

-- 1) Dedicated login + least-privilege user for the app
CREATE LOGIN app_login WITH PASSWORD = 'AppC0mpl3x!Pass', CHECK_POLICY = ON, CHECK_EXPIRATION = OFF;
CREATE USER app_user FOR LOGIN app_login;
ALTER ROLE db_datareader ADD MEMBER app_user;
ALTER ROLE db_datawriter ADD MEMBER app_user;
-- NOT db_owner. NOT sysadmin. Prove it below.

-- 2) Reduce attack surface (requires 'show advanced options')
EXEC sp_configure 'show advanced options', 1; RECONFIGURE;
EXEC sp_configure 'xp_cmdshell', 0;        RECONFIGURE;
EXEC sp_configure 'clr enabled', 0;        RECONFIGURE;
EXEC sp_configure 'ad hoc distributed queries', 0; RECONFIGURE;

-- 3) Confirm app_login is NOT privileged
SELECT sp.name, sp.type_desc, sp.is_disabled
FROM sys.server_principals sp
WHERE sp.name IN ('sa','app_login');

SELECT IS_SRVROLEMEMBER('sysadmin','app_login') AS app_is_sysadmin;  -- must be 0
