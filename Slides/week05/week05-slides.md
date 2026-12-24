---
marp: true
theme: default
paginate: true
---
# Week 5 - Database Installation & Hardening: SQL Server

- IA 385 Database & Web Application Security
- All labs run in Docker; no VMs
- Focus: Microsoft SQL Server architecture, secure deployment, and hardening

---
# Course Context: Docker-Based Labs

- Every lab containerized for reproducibility
- No VMs; we use official Microsoft SQL Server Docker image
- This week: install, configure, and harden SQL Server in Docker

---
# SQL Server Architecture Overview

- **Instances**: default (single) vs named instances
- **Databases**: system databases (master, model, msdb, tempdb) + user databases
- **Schemas**: dbo (default) vs custom schemas for separation
- **Securables**: logins, users, roles, permissions, objects

---
# TDS Protocol & Default Port

- SQL Server uses **Tabular Data Stream (TDS)** protocol
- Default TCP port: **1433**
- Always ensure firewall allows inbound 1433 for remote access
- Named instances require SQL Server Browser service (UDP 1434)

---
# Authentication Modes

- **Windows Authentication**: trusted connections only (recommended)
- **Mixed Mode**: Windows + SQL Server Authentication
- **SA (sysadmin)**: default account, password `Password1` on first install
- Mixed mode is required when using Docker with custom SA credentials

---
# Running SQL Server in Docker

- Official image: `mcr.microsoft.com/mssql/server`
- **SA password requirements** (min 14 chars):
  - 1 uppercase letter
  - 1 lowercase letter
  - 1 digit
  - 1 special character (e.g., `!`, `#`, `$`)
- Use `ACCEPT_EULA=Y` and `MSSQL_PID=Developer` for labs

---
# Docker Command Example

```bash
docker run --name sqlserver \
  -e ACCEPT_EULA=Y \
  -e SA_PASSWORD="MyStr0ng!P@ssw0rd" \
  -e MSSQL_PID=Developer \
  -p 1433:1433 \
  -d mcr.microsoft.com/mssql/server:latest
```

- `-p 1433:1433` exposes default port for client connections
- Use `docker exec -it sqlserver sqlcmd -S localhost` to connect

---
# Attack Surface: xp_cmdshell

- `xp_cmdshell` executes OS commands from SQL Server
- Enables remote code execution (RCE) if enabled
- Default state: **disabled**
- Disable explicitly: `sp_configure 'xp_cmdshell', 0; RECONFIGURE;`

---
# Attack Surface: CLR Assemblies

- CLR (Common Language Runtime) allows executing .NET code
- Dangerous: arbitrary code execution via SQL Server
- Default state: **disabled**
- Disable explicitly: `sp_configure 'clr enabled', 0; RECONFIGURE;`

---
# Attack Surface: Ad Hoc Distributed Queries

- Allows remote data access via OPENROWSET/OPENDATASOURCE
- Enables data exfiltration to external sources
- Default state: **disabled**
- Disable explicitly: `sp_configure 'ad hoc distributed queries', 0; RECONFIGURE;`

---
# Hardening: Disable SA for Applications

- **Never** use `sa` for application accounts
- Create dedicated login with least privilege
- Example: `CREATE LOGIN appuser WITH PASSWORD = '...';`
- Grant only required permissions, e.g., `CREATE DATABASE`

---
# Hardening: Least-Privilege Logins

- Use role-based access control (RBAC)
- Example roles: `db_datareader`, `db_datawriter`, custom roles
- Avoid granting `sysadmin` to any service account
- Review and remove unnecessary logins periodically

---
# Hardening: Encryption

- Enable **TLS** for all connections (default in modern SQL Server)
- Consider **Always Encrypted** for sensitive columns
- Use certificate-based authentication where possible
- Verify encryption: `SELECT name, is_encrypted FROM sys.databases;`

---
# Hardening: CIS Benchmarks for SQL Server

- Follow Microsoft's official CIS Benchmark for SQL Server
- Key checks: disable xp_cmdshell, CLR, ad hoc queries
- Strong password policy enforcement
- Regular audit of permissions and audit logs

---
# OWASP Top 10 Context

- SQL Injection (A03:2021) mitigated by least privilege
- Hardened SQL Server reduces A03:2021 attack surface
- Combine with input validation in application layer
- Reference: OWASP Top 10 2021

---
# Summary & Next Steps

- SQL Server architecture: instances, databases, schemas, securables
- Authentication: Windows preferred; mixed mode only when needed
- Docker deployment: use official image, meet SA password requirements
- Attack surface: disable xp_cmdshell, CLR, ad hoc distributed queries
- Hardening: disable SA, least-privilege logins, encryption, CIS benchmarks

---
# Lab Preview: Secure Docker SQL Server

- Next lab: connect via `sqlcmd` and verify security settings
- Run `sp_configure` checks for disabled features
- Create a test login with minimal permissions
- Confirm encryption is active on the database