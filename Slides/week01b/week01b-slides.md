---
marp: true
theme: default
paginate: true
---

# Week 1 - Technology Requirements

- Course code: IA 385
- Database & Web Application Security
- All labs run in Docker
- No VMs allowed
- Instructor: Qwythos (Empero AI)

---

# Course Overview & Lab Environment

- Weekly lab modules with hands-on exercises
- All labs containerized using Docker Compose
- No virtual machines permitted in this course
- Git for version control and collaboration
- Screen recordings required for lab submissions

---

# Operating System Requirements

- Windows 10/11 with WSL2 (Ubuntu recommended)
- macOS 12+ or Linux (Ubuntu 22.04 LTS)
- Minimum 8 GB RAM, 16 GB recommended
- 30 GB free disk space
- No VMs allowed (WSL2 is not a VM)

---

# Docker Desktop Setup (Windows)

- Download Docker Desktop from official site
- Install WSL2 backend (Ubuntu recommended)
- Enable Docker Desktop integration
- Verify with `docker run hello-world`
- Check `docker compose version`

---

# Docker Desktop Setup (macOS/Linux)

- Install Docker Desktop (macOS) or Docker Engine (Linux)
- Verify with `docker run hello-world`
- Run `docker compose version`
- Ensure Docker daemon is running
- Follow official Docker docs for OS-specific steps

---

# Git & GitHub Account Setup

- Install Git from GitHub releases
- Create GitHub account
- Clone course repository
- Verify with `git status`
- Commit initial changes

---

# Hardware Requirements (RAM & Disk)

- Minimum 8 GB RAM, 16 GB recommended
- 30 GB free disk space
- Check with `free -h` and `df -h`
- Ensure WSL2 has sufficient resources
- Close unnecessary applications

---

# Screen Recording Requirements

- Record labs with OBS Studio
- Export as `.wmv` format
- Include audio commentary
- Verify with `ffmpeg` if needed
- Submit via course portal

---

# No Virtual Machines Policy

- Labs must run in Docker
- No VMs allowed
- WSL2 is not a VM
- Parallels/VMware not permitted
- Violations will be penalized

---

# Troubleshooting Basics

- Check Docker daemon logs
- Verify network connectivity
- Restart Docker Desktop
- Use `docker system prune` for cleanup
- Consult official Docker docs

---

# Verification Commands Quick Reference

- `docker run hello-world`
- `docker compose version`
- `git status`
- `free -h`
- `df -h`
- `docker ps -a`

---

# Common Docker Issues & Fixes

- Docker Desktop not starting → check WSL2 backend
- Permission denied → run Docker Desktop as admin
- Compose not found → install Docker Compose plugin
- Refer to Docker docs for detailed fixes

---

# Git & GitHub Verification

- Clone repo
- `git status`
- Commit with `git add . && git commit -m "initial"`
- Push to GitHub
- Verify remote URL

---

# Hardware Troubleshooting Tips

- Low RAM → close other apps
- Disk full → clean temporary files
- WSL2 performance → adjust memory limits
- Check system logs for errors

---

# Final Checklist

- OS verified
- Docker installed
- Git configured
- Hardware meets specs
- Screen recording setup
- No VMs
- All verification commands passed

---

# Q&A / Next Steps

- Questions?
- Review Week 1 notes
- Next week: Docker fundamentals
- Lab 1 preview
- Contact instructor for issues