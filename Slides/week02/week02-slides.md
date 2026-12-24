---
marp: true
theme: default
paginate: true
---
# Week 2 - GitHub Configuration, Docker & Tooling Setup
IA 385 Database & Web Application Security
All labs run in Docker (no VMs)

---
# GitHub Account Setup
- Create account at github.com (email verification required)
- Use strong password + enable 2FA in settings
- Fork course reference repo to your account
- Clone to local machine: `git clone https://github.com/YOUR-USER/ia385-reference.git`

---
# GitHub Reference Repo vs. Private Student Repo
- Reference repo = instructor-provided starter code (read-only)
- Private student repo = where you submit your work
- Always pull from reference first, then push your changes to your private repo
- Reference repo contains all lab instructions and starter files

---
# Git Clone Basics
```bash
git clone https://github.com/emu-ia385/ia385-reference.git
# or shallow clone for speed:
git clone --depth 1 https://github.com/emu-ia385/ia385-reference.git
```
- Verify clone: `ls -la ia385-reference`
- Check git status: `git status`
- Review README.md for lab requirements

---
# Git Branching Basics
```bash
git checkout -b feature-branch
git branch -a
git checkout main
```
- Use descriptive branch names: `git checkout -b lab-2-sqli`
- Always merge back to main before pushing
- `git log --oneline` to review commit history

---
# Git Commit & Push Basics
```bash
git add .
git commit -m "Add feature X"
git push origin feature-branch
```
- Commit messages should be concise and descriptive
- Push to your private student repo, not reference repo
- Use `git remote add myrepo https://github.com/YOUR-USER/ia385-private.git` if needed

---
# GitHub Desktop
- GUI for Git operations (clone, commit, push, pull)
- Good for beginners, but CLI is required for lab work
- Can push to private student repo after linking account
- Requires login; not suitable for automated lab environments

---
# Docker Fundamentals - Images vs. Containers
- Image = blueprint (read-only, stored in registry)
- Container = running instance (writable, ephemeral)
- `docker images` lists local images
- `docker ps` lists running containers
- `docker pull` downloads images from registry

---
# Docker Commands - run, ps, exec, logs
```bash
docker run -it --rm mysql:8.0
docker ps -a
docker exec -it <container-id> sh
docker logs <container-id>
```
- `-it` = interactive terminal, `--rm` = auto-remove on exit
- Use `docker ps -q` to get container IDs for scripting

---
# Docker Compose
```bash
docker compose up -d
docker compose down
docker compose ps
```
- `docker-compose.yml` defines multi-container apps
- `-d` flag runs containers in background
- Use compose for lab environments with multiple services

---
# Docker Networks & Volumes
- Networks isolate containers (default bridge network)
- Volumes persist data across container restarts
- `docker network create` for custom networks
- `docker volume create` for persistent storage
- Lab containers communicate via shared networks

---
# Pulling Database Images
```bash
docker pull mysql:8.0
docker pull mssql/server:latest
docker pull gvenzl/oracle-xe:18.4.0
```
- Use official images from Docker Hub
- Verify image tags match lab requirements
- Store images locally to avoid repeated pulls

---
# Verifying the Lab Environment
```bash
docker ps -a
docker port <container-id>
```
- Ensure MySQL/MSSQL/Oracle containers are up
- Check exposed ports (3306, 1433, 22)
- Test connectivity with `docker exec`

---
# Summary - Week 2
- GitHub: account, reference vs. private repo, git workflow
- Docker: images/containers, run/ps/exec/logs, compose, networks/volumes
- Database images pulled and verified
- All labs run in Docker (no VMs)

---
# Next Week: SQL Injection Basics
- OWASP Top 10: A01 Broken Access Control, A02 Cryptographic Failures
- MySQL/MariaDB injection vectors
- Lab: vulnerable database app setup
- Review CIS Benchmarks for database hardening