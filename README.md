# IA 385 — Database & Web Application Security

**Eastern Michigan University | Winter 2026 | Instructor: Ryan Weber, MSIA**

> This repository holds the syllabus, weekly slide decks, lab instructions, midterm, and final exam materials for IA 385 at Eastern Michigan University.  
> Created and maintained by [A Cloud Security Ninja LLC](https://www.acloudsec.ninja/booking-calendar/free-15-minute-consultation)

## Course Focus

This course covers the essential processes and protocols that protect database systems and the web applications that talk to them — from secure installation and configuration of MySQL, Microsoft SQL Server, and Oracle, through authentication, authorization, roles and privileges, to SQL injection identification, exploitation, and defense, plus database security auditing and security testing.

**All labs run in Docker containers — no virtual machines required.** Every lab, the midterm, and the final are delivered as `docker compose` stacks you can build, break, fix, and tear down on any machine that runs Docker Desktop.

## Repository Layout

| Path | Contents |
|------|----------|
| `Syllabus/syllabus.md` | Full 16-week course syllabus (Winter 2026) |
| `Slides/` | Weekly lecture slide decks (Weeks 1–16, Marp-compatible Markdown) |
| `Lab1/` – `Lab6/` | Graded labs — each includes a `docker compose` environment |

| `Midterm/` | Midterm practical exam environment and requirements |
| `Final/` | Final exam / capstone environment and requirements |
| `Github-Open-Source-Project/` | Open-source project instructions, rubric, and checklist |
| `git-workflow-guide.md` | How to fork, branch, commit, and submit work |

## Graded Work

| Assignment | Points |
|------------|--------|
| Labs (×6 @ 50 pts each) | 300 |
| Midterm Exam (Docker practical) | 200 |
| GitHub Docker / Open-Source Project | 200 |
| Final Exam / Capstone | 300 |
| **Total** | **1,000** |

## Tech Requirements

- Windows 11/10 with WSL2 enabled (Ubuntu recommended), Linux, or macOS
- **Docker Desktop** (or Docker Engine + Compose plugin on Linux)
- Git + a GitHub account
- 8 GB RAM minimum, 30+ GB free disk (Oracle XE and MSSQL images are large)
- Screen recording software for lab submissions — export `.wmv`

## Weekly Topic Map

| Week | Topic | Deliverable |
|------|-------|-------------|
| 1 | Course Orientation & Introduction | — |
| 2 | GitHub Configuration, Docker & Tooling Setup | Lab 1 |
| 3 | Security & Information Technology + Database/SQL Review | — |
| 4 | Database Installation & Hardening: MySQL | Lab 2 |
| 5 | Database Installation & Hardening: SQL Server | — |
| 6 | Database Installation & Hardening: Oracle | Lab 3 |
| 7 | Passwords, Profiles, Privileges & Roles | Lab 4 |
| 8 | Web Application Security Fundamentals (OWASP) | — |
| 9 | Midterm Review & Midterm Exam | Midterm |
| 10 | SQL Injection I: Identification | Lab 5 |
| 11 | SQL Injection II: Exploitation with sqlmap | — |
| 12 | SQL Injection III: Defense & Secure Coding | Lab 6 |
| 13 | Database Security Auditing | — |
| 14 | Database Security Testing & Vulnerability Assessment | — |
| 15 | Final Project Work & Review | — |
| 16 | Final Exam & Course Wrap-Up | Final |

See `Syllabus/syllabus.md` for full policies, grading scale, and weekly to-do lists.
