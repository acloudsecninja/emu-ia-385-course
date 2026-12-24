---
marp: true
theme: default
paginate: true
---
# Week 1 - Course Orientation & Professor Introduction

---
# Instructor: Ryan Weber

- Industry security background with focus on database and web application protection
- Experience in threat modeling, penetration testing, and secure architecture design
- Available for office hours and Slack support throughout the semester

---
# What is Database & Web App Security?

- Protecting data at rest, in transit, and during processing
- Securing web applications from OWASP Top 10 vulnerabilities
- Implementing CIS Benchmarks and NIST CSF controls
- Understanding the attack surface of modern cloud-native stacks

---
# Why Data Breaches Happen

- Misconfigured containers and exposed secrets
- Unpatched dependencies and vulnerable frameworks
- SQL injection, XSS, and authentication bypass flaws
- Insider threats and compromised credentials

---
# Course Format Overview

- All labs run in Docker — no VMs required
- Weekly hands-on labs with guided and open-ended challenges
- GitHub workflow: fork repo, commit work, push to origin
- Midterm practical exam + final capstone project

---
# Docker-Lab Environment

```bash
docker run -it --rm mysql:8.0 mysql -uroot -p
```

- Every lab container is pre-seeded with vulnerable/secure examples
- Use `docker-compose` where multi-container scenarios are specified
- Always pull official images from Docker Hub or verified mirrors

---
# GitHub Workflow & Version Control

- Clone course repo: `git clone https://github.com/emu-ia385/ia385.git`
- Create feature branches: `git checkout -b lab-01`
- Commit with clear messages: `git commit -m "Add SQLi fix"`
- Push to origin: `git push origin lab-01`

---
# Weekly Lab Expectations

- Complete assigned lab by Sunday 11:59 PM ET
- Submit via GitHub PR with self-review checklist
- Include brief writeup of approach and findings
- Peer review required before final merge

---
# Midterm Practical Exam

- Hands-on assessment in Docker environment
- Identify and remediate security issues in provided app
- Time limit: 90 minutes
- Graded on accuracy, documentation, and defense rationale

---
# Final Capstone Project

- Design and implement a secure database-backed web application
- Include threat model, architecture diagram, and security controls
- Present findings and defense strategy in written report
- Open-source license required for submission

---
# Open-Source Project Component

- All lab code must be released under MIT or Apache 2.0
- Include `LICENSE` and `README.md` in repo
- Tag releases with semantic versioning
- Contribute fixes back to course repository

---
# Communication Channels

- Primary: Slack workspace (channel `#ia385-general`)
- Canvas: announcements, assignments, and grades
- Office hours: posted weekly on Canvas
- Email: for formal requests and documentation

---
# Academic Integrity & Grading

- Zero tolerance for plagiarism or unauthorized collaboration
- Labs graded on code quality, security depth, and documentation
- Participation points for timely PRs and peer reviews
- Late work accepted with penalty per Canvas policy

---
# Resources & Documentation

- OWASP Top 10 (latest version)
- CIS Benchmarks for MySQL, PostgreSQL, Apache, Nginx
- MySQL/MariaDB official security docs
- sqlmap docs for lab exercises

---
# Q&A / Next Steps

- Questions about course structure or lab setup?
- Review the GitHub repo for starter templates
- Join the Slack channel — introductions welcome
- See you next week: Lab 1 begins Monday