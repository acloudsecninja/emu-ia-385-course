"""Generate IA 385 weekly slide decks using the local Lemonade server (Qwythos mythos model).

Writes Marp-compatible markdown decks to Slides/WeekNN/*.md.
Run: python tools/generate_slides.py
"""
import json, os, sys, time, urllib.request

BASE = "http://localhost:13305/api/v1/chat/completions"
MODEL = "Qwythos-9B-Claude-Mythos-5-1M-GGUF-Qwythos-9B-Claude-Mythos-5-1M-MTP-Q4_K_M"
OUT = os.path.join(os.path.dirname(__file__), "..", "Slides")

WEEKS = [
    ("week01", "Week 1 - Course Orientation & Professor Introduction",
     "Course intro for IA 385 Database & Web Application Security at Eastern Michigan University (instructor Ryan Weber). Cover: who the instructor is (industry security background placeholder), what database/web app security means, why data breaches happen, course format (Docker labs, GitHub workflow, weekly labs, midterm practical, final capstone, open-source project), expectations, communication via Slack/Canvas."),
    ("week01b", "Week 1 - Technology Requirements",
     "Technology setup for IA 385. Cover: Windows 11/10 with WSL2 (Ubuntu) or Linux/macOS, Docker Desktop install and verification (docker run hello-world, docker compose version), Git + GitHub account, 8GB RAM min/16GB recommended, 30GB disk, screen recording requirement (.wmv export), no virtual machines allowed in this course, troubleshooting basics."),
    ("week02", "Week 2 - GitHub Configuration, Docker & Tooling Setup",
     "Cover: GitHub account/repo setup, course reference repo vs private student upload repo, git clone/branch/commit/push basics, GitHub Desktop option; Docker fundamentals - images vs containers, docker run/ps/exec/logs, docker compose up/down, networks and volumes; pulling mysql/mssql/oracle-xe images; verifying the lab environment."),
    ("week03", "Week 3 - Security & Information Technology + Database Review",
     "Cover: nature of information systems security, common security threats (malware, viruses, insider threats), operational security types, information security life cycle, multilayered security architecture/defense in depth; then database review - DBMS components, schemas/tables/indexes, SQL DDL vs DML, where the database sits in a web application stack."),
    ("week04", "Week 4 - Database Installation & Hardening: MySQL",
     "Cover: MySQL architecture (connection layer, SQL layer, storage engines InnoDB/MyISAM, privilege tables mysql.user), network listener/bind-address; secure deployment in Docker (official mysql image, MYSQL_ROOT_PASSWORD handling, non-root app users); hardening checklist - remove anonymous users and test db, secure-file-priv, local-infile=0, TLS for connections, mysql_native vs caching_sha2, principle of least privilege."),
    ("week05", "Week 5 - Database Installation & Hardening: SQL Server",
     "Cover: Microsoft SQL Server architecture (instances, databases, schemas, securables, TDS protocol port 1433), authentication modes (Windows vs mixed/SA), running mssql server in Docker (mcr.microsoft.com/mssql/server, SA password requirements); attack surface - xp_cmdshell, CLR assemblies, ad hoc distributed queries; hardening - disable SA for apps, least-privilege logins, encrypt connections."),
    ("week06", "Week 6 - Database Installation & Hardening: Oracle",
     "Cover: Oracle architecture (instance vs database, SGA/PGA, tablespaces, data dictionary, TNS listener port 1521), SYS vs SYSTEM roles, default accounts and why they matter; Oracle XE in Docker (gvenzl/oracle-xe image); profiles for password policy; comparing the three engines' security models side by side."),
    ("week07", "Week 7 - Passwords, Profiles, Privileges & Roles",
     "Cover: authentication vs authorization; password policies (complexity, lockout, expiration) in MySQL validate_password, MSSQL CHECK_POLICY/LOGINPROPERTY, Oracle profiles (FAILED_LOGIN_ATTEMPTS, PASSWORD_LIFE_TIME); system vs object privileges; roles and GRANT/REVOKE; least privilege for application accounts; credential storage for apps (env vars vs secrets)."),
    ("week08", "Week 8 - Web Application Security Fundamentals (OWASP)",
     "Cover: the request path browser->web server->app->database; why the app layer is the database's front door; OWASP Top 10 2021 overview (A01 Broken Access Control, A02 Cryptographic Failures, A03 Injection highlighted, A05 Security Misconfiguration, A07 Auth failures); threat modeling a simple web app; how this connects to the midterm."),
    ("week09", "Week 9 - Midterm Review",
     "Review deck covering weeks 1-8: security fundamentals, DBMS architectures (MySQL/MSSQL/Oracle), secure installation checklist per engine, users/roles/privileges, OWASP top 10 basics, Docker workflow used in labs, what the midterm practical looks like (audit and harden an insecure docker-compose database stack, document findings)."),
    ("week10", "Week 10 - SQL Injection I: Identification",
     "Cover: SQLi anatomy - string concatenation turning input into query logic; classic ' OR '1'='1; identification techniques - single-quote error probing, boolean-based true/false tests, ORDER BY column counting, UNION SELECT probing, tautologies vs piggybacked queries vs inference; in-band vs out-of-band; reading DB error messages."),
    ("week11", "Week 11 - SQL Injection II: Exploitation with sqlmap",
     "Cover: exploitation workflow once injectable - banner/version enumeration, current user/db, table and column enumeration, data extraction (dump); blind and time-based injection inference; using sqlmap (--dbms, --tables, --columns, --dump, --technique flags); legal/ethical framing - only on your own lab; real-world breach context."),
    ("week12", "Week 12 - SQL Injection III: Defense & Secure Coding",
     "Cover: parameterized queries/prepared statements (why they are the primary fix - separation of code and data), stored procedures, input validation/allowlists, escaping and why it is weaker, least-privilege DB accounts for apps, WAFs as a compensating control, error handling so DB errors never reach users; re-testing to verify the fix."),
    ("week13", "Week 13 - Database Security Auditing",
     "Cover: audit objectives - accountability, detection, forensics; what to audit - logons, privilege changes, object access, DML on sensitive tables; mechanisms - MySQL/MariaDB audit plugin and general log, MSSQL Server Audit/SQL Audit specs, Oracle Unified Auditing and AUDIT statements; audit policy design, protecting logs from tampering, rotation/retention, alerting."),
    ("week14", "Week 14 - Database Security Testing & Vulnerability Assessment",
     "Cover: security testing methodology - scope, reconnaissance, scanning, verification, reporting; open-source tooling - CIS Benchmarks for databases, sqlmap as verification, OWASP ZAP baseline scans in Docker, checking for weak configs; building a repeatable dockerized test pipeline; writing findings that a manager and a DBA both understand."),
    ("week15", "Week 15 - Final Project Work & Course Review",
     "Cover: final exam/capstone requirements walkthrough - deploy a secure 3-tier dockerized app+db stack with hardened config, RBAC, TLS, audit logging, and a short threat model writeup; review map of the whole course topics to skills; Q&A prep; time management advice for the final."),
    ("week16", "Week 16 - Final Exam & Course Wrap-Up",
     "Cover: final exam logistics and submission checklist; retrospective - where database/web app security fits in industry (DBA, appsec engineer, pentester, auditor); how the skills transfer to cloud-managed databases; career and cert pointers (Security+, OSCP, vendor certs); course feedback and closing."),
]

SYSTEM = ("You are generating lecture slide decks for IA 385 Database & Web Application Security at "
          "Eastern Michigan University. Output ONLY Marp-compatible markdown. Start the file with a "
          "front-matter block:\n---\nmarp: true\ntheme: default\npaginate: true\n---\n"
          "Then the title slide, then content slides separated by '---' lines. Produce 14-18 slides. "
          "Each slide: a heading, 3-6 concise bullets, speaker-friendly facts. Include concrete commands "
          "in fenced code blocks where relevant. Where standards or docs apply, name the source "
          "(e.g., OWASP Top 10, CIS Benchmarks, MySQL/MariaDB/Microsoft/Oracle official docs, sqlmap docs). "
          "No preamble, no commentary, just the markdown file content.")


def gen(slug, title, desc):
    user = (f"Create the slide deck titled '{title}' for a 16-week university course "
            f"IA 385 Database & Web Application Security (all labs run in Docker, no VMs).\n\n"
            f"Topic coverage required: {desc}\n\n"
            "Remember: ONLY output the Marp markdown file content.")
    body = json.dumps({"model": MODEL,
                       "messages": [{"role": "system", "content": SYSTEM},
                                    {"role": "user", "content": user}],
                       "temperature": 0.4,
                       "max_tokens": 8000,
                       "chat_template_kwargs": {"enable_thinking": False}}).encode()
    req = urllib.request.Request(BASE, data=body, headers={"Content-Type": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                data = json.loads(r.read())
            content = data["choices"][0]["message"]["content"]
            if len(content) > 2500 and content.count("---") >= 10:
                return content
            print(f"[{slug}] weak output ({len(content)} chars), retrying", flush=True)
        except Exception as e:
            print(f"[{slug}] attempt {attempt+1} failed: {e}", flush=True)
            time.sleep(5)
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, title, desc in WEEKS:
        weekdir = os.path.join(OUT, slug)
        os.makedirs(weekdir, exist_ok=True)
        path = os.path.join(weekdir, f"{slug}-slides.md")
        if os.path.exists(path) and os.path.getsize(path) > 800:
            print(f"[{slug}] exists, skipping", flush=True)
            continue
        print(f"[{slug}] generating: {title}", flush=True)
        content = gen(slug, title, desc)
        if not content:
            print(f"[{slug}] FAILED", flush=True)
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[{slug}] wrote {len(content)} chars", flush=True)


if __name__ == "__main__":
    main()
