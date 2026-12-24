---
marp: true
theme: default
paginate: true
---
# Week 16 - Final Exam & Course Wrap-Up
**IA 385: Database & Web Application Security**
*   **Exam Logistics**: Comprehensive final covering Weeks 1–16; closed-book, 90-minute window.
*   **Submission Checklist**: Verify PDF generation, check file size limits, and confirm upload to LMS before deadline.
*   **Review Strategy**: Focus on OWASP Top 10, SQL injection variants, and Docker container escape scenarios.
*   **Academic Integrity**: Plagiarism detection enabled; ensure all code snippets are your own or properly cited.
---
# Course Retrospective: Industry Context
*   **Database Administrator (DBA)**: Focus on performance tuning, backup/recovery, and securing enterprise data silos.
*   **Application Security Engineer**: Embed security into CI/CD pipelines; secure SDLC (DevSecOps) practices.
*   **Penetration Tester**: Offensive mindset; targeting web apps and cloud-managed databases (AWS RDS, Azure SQL).
*   **Auditor**: Compliance frameworks (SOC2, PCI-DSS, HIPAA) and risk assessment methodologies.
---
# Skills Transfer: Cloud-Managed Databases
*   **Infrastructure as Code**: Terraform/CloudFormation for provisioning secure DB instances (e.g., `aws_db_instance` with encryption enabled).
*   **Secrets Management**: Integrate AWS Secrets Manager or Azure Key Vault; never hardcode credentials in Docker images.
*   **Network Segmentation**: Use private subnets and security groups; limit inbound traffic to application ports only.
*   **Patch Management**: Leverage cloud provider patching services vs. manual `yum`/`apt` updates in Docker.
---
# Career Pathways & Certifications
*   **Security+**: Foundational knowledge for entry-level roles; covers network security and risk management.
*   **OSCP**: Offensive Security Certified Professional; hands-on penetration testing skills highly valued.
*   **Vendor Certs**: Microsoft Certified: Azure Database Administrator Associate; Oracle Certified Professional.
*   **Cloud Certs**: AWS Certified Security – Specialty; Google Professional Cloud Security Engineer.
---
# Docker Lab Environment Recap
*   **Isolation**: All labs ran in Docker containers; no host-level VMs required for scalability.
*   **Networking**: Used Docker networks to simulate isolated subnets for lateral movement exercises.
*   **Persistence**: Data volumes (`-v`) ensured state retention across container restarts for grading consistency.
*   **Cleanup**: Final exam environment reset via `docker-compose down -v` to clear artifacts.
---
# Final Exam Content Breakdown
*   **Web App Security**: SQL injection, XSS, CSRF, and authentication bypass mechanisms.
*   **Database Security**: Privilege escalation, stored procedure vulnerabilities, and encryption at rest.
*   **Container Security**: Docker daemon attacks, privilege escalation within containers, and image scanning.
*   **Cloud Security**: IAM misconfigurations, S3 bucket permissions, and cloud logging analysis.
---
# Key Standards & Documentation
*   **OWASP Top 10**: The definitive list of critical web application security risks.
*   **CIS Benchmarks**: Hardening guides for Linux, Windows, and cloud environments.
*   **Official Docs**: MySQL/MariaDB, Microsoft SQL Server, Oracle Database, and PostgreSQL documentation.
*   **sqlmap Docs**: Understanding automated SQL injection detection and exploitation.
---
# Practical Command Reference
*   **Docker Image Scan**: `docker scan <image_name>` or `trivy image <image_name>`.
*   **Privilege Check**: `docker exec -it <container> id` to verify user context.
*   **SQL Injection Test**: `sqlmap -u "http://target.com" --dbs --batch`.
*   **Cloud IAM Check**: `aws iam list-users --query 'Users[*].Arn'`.
---
# Security Mindset: Defense in Depth
*   **Layering**: Combine network segmentation, encryption, and access controls.
*   **Least Privilege**: Grant minimal permissions; review `GRANT` statements regularly.
*   **Monitoring**: Enable audit logs (MySQL `general_log`, Azure Monitor, AWS CloudTrail).
*   **Incident Response**: Know the steps: contain, eradicate, recover, and document.
---
# Course Feedback & Closing
*   **Feedback**: Please complete the end-of-semester survey on Canvas by Friday.
*   **Resources**: Course GitHub repository contains all lab scripts and cheat sheets.
*   **Office Hours**: Virtual office hours available via Zoom link posted on the portal.
*   **Thank You**: Congratulations on completing IA 385; stay curious and keep learning.
---