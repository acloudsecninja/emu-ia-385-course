# IA 385
## Database & Web Application Security

Winter 2026 · 16-Week Online and/or Campus Format
Eastern Michigan University · School of Information Security & Applied Computing
*Important Note: Some policies apply only to on-campus formats. Please review each and apply to the format this course is delivered in.*

---

## Instructor Information

| Instructor | Email | Preferred Contact | Slack Channel | Office Hours |
|---|---|---|---|---|
| Ryan Weber, MSIA | rweber12@emich.edu | Slack (sign up with EMU email, DM @acloudsecninja) | https://emusec.slack.com | Zoom — Online — By Appointment Only (request via email) |

## Ownership of Class Materials

- All materials — assignments, lecture notes, lab instructions — remain the copyright of Ryan Weber.
- Materials are for individual student use only. Do NOT copy, modify, or distribute.
- At semester end, access to all materials within GitHub and Canvas (besides public information) will be revoked.

## Course Information

### Description

As a society that relies on technology to thrive, we face a growing number of potentially catastrophic threats to the security of our data daily. This course delivers the know-how and skills IT Professionals must have to protect technology infrastructures, intellectual property, and the company's prosperity. From database installation and testing to auditing and SQL Injection, this course delves into the essential processes and protocols that prevent intrusions — reinforced with hands-on, containerized labs against real database engines (MySQL, Microsoft SQL Server, and Oracle) and a live vulnerable web application. **All labs run inside Docker containers; no virtual machines are used in this course.**

### Course Objectives

Students who successfully complete this course will be able to:

- Define and identify the nature of database and information systems security: security threats, operational security types, the information security life cycle, and the multilayered nature of security architecture.
- Define a database and identify the basic components of a database management system.
- Identify and describe the architecture of Oracle, MySQL, and Microsoft SQL Server.
- Secure the installation and configuration of MySQL server, Microsoft SQL Server, and Oracle — deployed and hardened as Docker containers.
- Implement authentication, authorization, user management, passwords, roles and privileges with SQL Server, MySQL, and Oracle.
- Understand SQL injection and identify how injections are executed, as well as defense strategies against SQL injection exploits.
- Understand the security and database auditing processes.
- Understand the methodology used to perform a database security test.

### Prerequisite

IT 110 (or instructor approval).

## Course Materials

### Textbook

No textbook is required for this course. All readings, resources, and lab materials are provided via Canvas and GitHub. *Suggested reference:* Database Security (Basta & Zgola, Cengage, ISBN-13: 978-1435453906) — the topics map to its chapter structure.

### Course GitHub Repositories

- Course Reference Repo (public) — https://github.com/acloudsecninja/emu-ia-385-course
- Student Upload Repo (private, invite-only) — https://github.com/acloudsecninja-emu-org/emu-ia-385-winter-2026

## Course Requirements & Grading

### Grade Breakdown

| Assignment Category | Points |
|---|---|
| Labs (×6 @ 50 pts each) | 300 |
| Midterm Exam (Docker practical) | 200 |
| GitHub Docker / Open-Source Project | 200 |
| Final Exam / Capstone | 300 |
| **Total:** | **1,000 points** |

### Grading Scale

| Range | Grade |
|---|---|
| 93–100% | A |
| 90–93% | A− |
| 87–89% | B+ |
| 84–86% | B |
| 80–83% | B− |
| 77–79% | C+ |
| 74–76% | C |
| 70–73% | C− |
| 67–69% | D+ |
| 64–66% | D |
| 60–63% | D− |
| ≤59% | E |

### Late Work & Submission Policy

- All labs, video uploads, and assignments must be completed by their predetermined due date.
- Late submissions will be accepted but graded accordingly and is at instructor discretion — partial credit may apply or you may get a 0 if you have not communicated your issues or any personal issue was not sent via email.
- All work is submitted as a pull request in your private student upload repo (`emu-ia-385-winter-2026`); the PR link is then posted to the matching Canvas assignment. Large artifacts (e.g., .wmv recordings) are uploaded to the repo release or the method specified in Canvas for that assignment. The instructor reserves the right to adjust point values due to unforeseen issues. Canvas is the authoritative source for due dates. The syllabus is the source of truth for policies.
- Critical changes will be communicated via email.

## Technology Requirements

### Operating System & Hardware

- Windows 11/10 required (WSL2 Ubuntu enabled). Linux (Ubuntu) and macOS are supported but instructor support may be limited.
- **Docker Desktop** installed and running (Docker Engine + Compose plugin on Linux). This course uses **no virtual machines** — every lab, the midterm, and the final run as `docker compose` stacks.
- Minimum: 8 GB RAM and 30 GB free storage for the container images used by course labs (Oracle XE and MSSQL images are ~2 GB each).
- Recommended: 16 GB RAM or more and 40+ GB storage for a smoother experience when running multi-database stacks concurrently.

### Screen Recording Software

Students are required to record their desktop for lab and assignment submissions. Recordings are viewed only by the instructor and deleted at semester end.

- Recommended software: freescreenrecording.com
- CRITICAL: Export video in `.wmv` format. Incorrect formats cannot be graded.
- Do not record any personal or out-of-scope material.
- Questions? Reach out via Slack or Email.

## Course Schedule (Tentative)

*Important: The instructor reserves the right to make additions, deletions, or changes to this schedule. Always check Canvas and this syllabus for the most current information. Canvas is the authoritative source for all assignment due dates.*

### WEEK 1 — Course Orientation & Introduction

**This Week:**
- Instructor introductions and Technology Requirements — Course Reference Repo · Student Upload Repo
- Review course format, expectations, and syllabus
- Set up Slack communication channel
- Lab upload expectations
- Slide decks: Week 1 — Professor Introductions / Technology Requirements *(deck link TBD — posted in Canvas)*
- Video: Week 1 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Post your Introduction in the Canvas Discussion board (do NOT upload — keep it public). Share your background, what you want to learn about database and web application security, why you chose this course. Respond to at least two classmates.
- Read the full syllabus and understand the weekly format and expectations.
- Sign up for Slack using your EMU email (you should have been invited already).
- Install Docker Desktop and verify `docker run hello-world` works.
- Nothing graded is due this week — focus on setup and orientation.

### WEEK 2 — GitHub Configuration, Docker & Tooling Setup

**This Week:**
- GitHub.com account creation and repository setup — Student Upload Repo (private) · Course Reference Repo (public)
- Docker fundamentals: images, containers, `docker compose`, networking between containers
- Overview of course labs and GitHub workflow, plus validation of your own Git configuration
- Slide deck: Week 2 — GitHub Configuration, Docker & Tooling Setup *(deck link TBD — posted in Canvas)*
- Video: Week 2 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Complete GitHub.com account setup and follow the course setup guide — check the Week 2 video walkthrough.
- **Lab 1 (50 pts)** — Lab 1 · GitHub, Docker & Tooling Setup. Submit via Canvas.

### WEEK 3 — Security & Information Technology + Database/SQL Review

**This Week:**
- The nature of information systems security — threats, vulnerabilities, operational security types, the security life cycle, multilayered security architecture
- Database fundamentals review — DBMS components, schemas, tables, SQL DDL/DML refresher
- Slide deck: Week 3 — Security & Information Technology, Database Review *(deck link TBD — posted in Canvas)*
- Video: Week 3 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Review slide presentations and lecture video for this week.
- SQL refresher exercises in the Course Reference Repo (ungraded warm-up for Labs 2–6).

### WEEK 4 — Database Installation & Hardening: MySQL

**This Week:**
- MySQL architecture — server layers, storage engines, privilege tables, network listeners
- Secure installation and configuration in Docker — bind address, root account, anonymous users, test databases, TLS, secure-file-priv, local-infile
- Slide deck: Week 4 — Database Installation & Hardening: MySQL *(deck link TBD — posted in Canvas)*
- Video: Week 4 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- **Lab 2 (50 pts)** — Lab 2 · MySQL Installation & Hardening (Docker). Submit via Canvas.

### WEEK 5 — Database Installation & Hardening: SQL Server

**This Week:**
- Microsoft SQL Server architecture — instances, schemas, securables, TDS endpoint
- Secure installation and configuration in Docker — SA account, server logins, CLR, xp_cmdshell surface, encryption
- Slide deck: Week 5 — Database Installation & Hardening: SQL Server *(deck link TBD — posted in Canvas)*
- Video: Week 5 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Review lecture materials and compare MSSQL hardening steps to the MySQL baseline from Lab 2.
- Continue working on any open lab assignments.

### WEEK 6 — Database Installation & Hardening: Oracle

**This Week:**
- Oracle architecture — instance vs. database, tablespaces, profiles, the data dictionary, TNS listener
- Secure installation and configuration in Docker — Oracle XE container, SYS/SYSTEM separation, default accounts
- Slide deck: Week 6 — Database Installation & Hardening: Oracle *(deck link TBD — posted in Canvas)*
- Video: Week 6 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- **Lab 3 (50 pts)** — Lab 3 · SQL Server + Oracle Installation & Hardening (Docker). Submit via Canvas.

### WEEK 7 — Passwords, Profiles, Privileges & Roles

**This Week:**
- Authentication vs. authorization — password policies, profiles, roles, grants/revokes, least privilege across MySQL, MSSQL, and Oracle
- Slide deck: Week 7 — Passwords, Profiles, Privileges & Roles *(deck link TBD — posted in Canvas)*
- Video: Week 7 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- **Lab 4 (50 pts)** — Lab 4 · Passwords, Profiles, Privileges & Roles (Docker). Submit via Canvas.
- Begin planning your GitHub Docker / Open-Source Project (200 pts) — details in `Github-Open-Source-Project/`.

### WEEK 8 — Web Application Security Fundamentals (OWASP)

**This Week:**
- How web applications talk to databases — the request/response path, the app layer as the attack surface
- OWASP Top 10 overview with emphasis on injection — where SQLi sits in the threat model
- Midterm preview and Q&A
- Slide deck: Week 8 — Web Application Security Fundamentals *(deck link TBD — posted in Canvas)*
- Video: Week 8 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Review Weeks 1–7 material for the Midterm.
- Ensure your lab environment (Docker + course repos) is fully functional.

### WEEK 9 — Midterm Review & Midterm Exam

**This Week:**
- Comprehensive review of Weeks 1–8 material
- Q&A session and exam preparation
- Video: Week 9 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- **Midterm Exam (200 pts)** — Midterm Exam Requirements (`Midterm/midterm.md`). Hands-on Docker practical: audit and harden a provided insecure database stack.
- Review all prior lecture materials, labs, and slide presentations.
- Submit Midterm by due date in Canvas.

### WEEK 10 — SQL Injection I: Identification

**This Week:**
- SQL injection anatomy — how unsanitized input becomes query structure
- Identification techniques — error-based, boolean-based, UNION probing, tautologies
- Slide deck: Week 10 — SQL Injection I: Identification *(deck link TBD — posted in Canvas)*
- Video: Week 10 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- **Lab 5 (50 pts)** — Lab 5 · SQL Injection: Identification & Exploitation (Docker). Submit via Canvas.

### WEEK 11 — SQL Injection II: Exploitation with sqlmap

**This Week:**
- Automated exploitation — sqlmap techniques, banner/table/column enumeration, data extraction
- Blind and time-based injection — inference when the application returns no errors
- Slide deck: Week 11 — SQL Injection II: Exploitation *(deck link TBD — posted in Canvas)*
- Video: Week 11 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Review lecture materials and practice the sqlmap workflow against your Lab 5 target.
- Continue development of your GitHub Docker / Open-Source Project.

### WEEK 12 — SQL Injection III: Defense & Secure Coding

**This Week:**
- Defense in depth — parameterized queries/prepared statements, stored procedures, least-privilege DB accounts, input validation, WAFs
- Verifying a fix — re-exploit the patched endpoint and prove the vulnerability is closed
- Slide deck: Week 12 — SQL Injection III: Defense *(deck link TBD — posted in Canvas)*
- Video: Week 12 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- **Lab 6 (50 pts)** — Lab 6 · SQL Injection Defense & Auditing (Docker). Submit via Canvas.
- GitHub Docker / Open-Source Project checkpoint — ensure significant progress.

### WEEK 13 — Database Security Auditing

**This Week:**
- Audit objectives — who/what/when, accountability, forensic value
- Audit mechanisms — general/audit logs, statement auditing, privilege auditing, object access auditing across MySQL, MSSQL, and Oracle
- Audit policy design — what to log, storage, rotation, tamper protection
- Slide deck: Week 13 — Database Security Auditing *(deck link TBD — posted in Canvas)*
- Video: Week 13 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Review lecture materials and practice reading audit logs in the Lab 6 stack.
- Continue refining your GitHub Docker / Open-Source Project.

### WEEK 14 — Database Security Testing & Vulnerability Assessment

**This Week:**
- The security testing methodology — reconnaissance, vulnerability scanning, penetration testing, reporting
- Open-source tooling — CIS benchmarks, OWASP ZAP, sqlmap as a verification tool
- Building a repeatable test pipeline in Docker
- Slide deck: Week 14 — Database Security Testing *(deck link TBD — posted in Canvas)*
- Video: Week 14 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Review lecture materials and any remaining open assignments.
- Begin preparing your Final Exam & Capstone — `Final/final.md`.

### WEEK 15 — Final Project Work & Review

**This Week:**
- Open lab / project work time
- Final review of all course topics
- Q&A and exam preparation session
- Video: Week 15 lecture will be posted to Slack after class each week.

**Student To-Do List:**
- Finalize your GitHub Docker / Open-Source Project.
- **Final Submission (300 pts)** — Final Exam & Project. Due this week or per Canvas due date.
- Ensure all prior labs and assignments have been submitted.

### WEEK 16 — Final Exam & Course Wrap-Up

**This Week:**
- Final Exam period
- Course retrospective

**Student To-Do List:**
- FINAL EXAM — `Final/final.md` requirements. Submit by the due date within Canvas.
- Review all course materials and ensure all assignments are submitted.
- Complete any outstanding Canvas assignments.

## Student Responsibilities & Classroom Conduct

### Respectful Conduct

All students and the instructor are expected to engage respectfully. Unwelcome conduct directed toward another person based upon that person's actual or perceived culture, gender, gender identity, religion, race, age, sexual orientation, and/or ability — or for any other reason — may constitute a violation of the EMU Code of Community Responsibility and may be reported.

### University Policies

Students are responsible for understanding all applicable university guidelines, policies, and procedures. The EMU Student Handbook is the primary resource for university policies, support resources, and student rights and responsibilities. For questions, contact the Office of the Ombuds: 248 Student Center, 734.487.0074, emu_ombuds@emich.edu, or visit emich.edu/ombuds.

### Artificial Intelligence (AI) — Prohibited

All work submitted must be generated by the student. Students may NOT use AI tools to contribute to, formulate, generate, or improve any assignment. Using an AI tool to generate content may qualify as academic misconduct in this course. AI is prohibited however I cannot stop you from using it. My advice is that AI is a tool and is only as good as the user that is controlling it. Use it wisely and only for learning or it will only hurt your work in my course.

### Preferred Gender Pronoun

This course affirms people of all gender expressions and identities. Feel free to correct the instructor or classmates on your preferred pronouns. If you prefer a different name than what appears on the roster, please notify the instructor.

### Academic Integrity

All students must read and abide by the EMU Code of Community Responsibility and Student Conduct Standards. Cheating or plagiarism in any course activity will result in a zero for that activity and potential disciplinary action.

### Disability Accommodations

Students needing accommodations should arrange a meeting with the instructor during the first week of class. Contact the Disability Resource Center: 246 Student Center, 734.487.2470, drc@emich.edu.

### Religious Observances

Students have the right to observe religious holidays without penalty. Provide advance notice to the instructor to arrange make-up work or examinations.

### Withdrawals

If you are concerned about your ability to succeed, speak with the instructor as soon as possible. Withdrawals or incomplete grades will be issued pursuant to university policy.

### EMU Email Communication

Students are responsible for all email and Canvas announcements. Check your EMU email regularly.

### EMU Writing Center

EMU's University Writing Center (UWC) offers writing resources and support to all undergraduate and graduate students, faculty, and staff.

## Quick-Reference Link Index

| Resource | Link |
|---|---|
| Course Reference Repo (public) | https://github.com/acloudsecninja/emu-ia-385-course |
| Student Upload Repo (private) | https://github.com/acloudsecninja-emu-org/emu-ia-385-winter-2026 |
| Lab 1 — GitHub, Docker & Tooling Setup | Lab1/lab1.md |
| Lab 2 — MySQL Installation & Hardening | Lab2/lab2.md |
| Lab 3 — SQL Server + Oracle Installation & Hardening | Lab3/lab3.md |
| Lab 4 — Passwords, Profiles, Privileges & Roles | Lab4/lab4.md |
| Lab 5 — SQL Injection: Identification & Exploitation | Lab5/lab5.md |
| Lab 6 — SQL Injection Defense & Auditing | Lab6/lab6.md |
| Midterm Exam | Midterm/midterm.md |
| Final Exam & Capstone | Final/final.md |
| GitHub Docker / Open-Source Project | Github-Open-Source-Project/ |
