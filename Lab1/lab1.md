# Lab 1 — GitHub, Docker & Tooling Setup (50 pts)

**Due:** Week 2 — see Canvas for the authoritative due date.
**Submission:** Screen recording (.wmv) + a short findings write-up via a pull request in your private student upload repo, with the PR link submitted in Canvas.

## Objectives

By the end of this lab you will have:

- A working GitHub account with the course repos cloned locally
- Docker Desktop installed and verified
- Your first MySQL database running as a container — **no VMs in this course**
- A validated local workflow you will use for every subsequent lab, the midterm, and the final

## Part 1 — GitHub Setup (15 pts)

1. Create a GitHub account if you do not have one (use your EMU email).
2. Accept the invite to the private student upload repo: `emu-ia-385-winter-2026`.
3. Clone both repos locally (see `git-workflow-guide.md` for GitHub Desktop and CLI instructions):
   - Course reference repo: `https://github.com/acloudsecninja/emu-ia-385-course`
   - Your student upload repo: `https://github.com/acloudsecninja-emu-org/emu-ia-385-winter-2026`
4. Create a branch `lab1-setup` in your student repo, add a file `lab1/notes.txt` containing your name and today's date, commit, push, and open a pull request.

## Part 2 — Docker Verification (15 pts)

1. Install Docker Desktop (Windows/macOS) or Docker Engine + Compose plugin (Linux).
2. On Windows, ensure WSL2 integration is enabled and an Ubuntu WSL distro is installed.
3. Verify in a terminal:

```powershell
docker --version
docker compose version
docker run hello-world
```

4. Pull the image families used this semester so slow pulls never surprise you later:

```bash
docker pull mysql:8.4
docker pull mcr.microsoft.com/mssql/server:2022-latest
docker pull ghcr.io/owasp/zaproxy/zap-stable:latest   # optional this week
```

## Part 3 — Your First Database Container (20 pts)

Every lab in this course ships as a `docker compose` stack. Run the Lab 1 stack:

```bash
cd Lab1
docker compose up -d
docker compose ps          # both services should be "healthy"/running
```

Connect to MySQL from the `client` container (demonstrates container-to-container networking):

```bash
docker exec -it ia385-lab1-client \
  mysql -h mysql -u root -pChangeMe_Lab1! -e "SHOW DATABASES; SELECT VERSION();"
```

Create a table and a row, then stop and destroy the stack:

```bash
docker exec -it ia385-lab1-client \
  mysql -h mysql -u root -pChangeMe_Lab1! iaclass \
  -e "CREATE TABLE students (id INT PRIMARY KEY, name VARCHAR(50));
      INSERT INTO students VALUES (1, 'yourname');
      SELECT * FROM students;"

docker compose down -v     # -v removes the volume for a clean slate
```

### Questions to answer in your write-up

1. What is the difference between `docker stop`, `docker compose down`, and `docker compose down -v`? Which one destroys your data?
2. The `client` service uses `sleep infinity` as its entrypoint. Why is that useful for a "toolbox" container?
3. Run `docker network ls` and `docker network inspect` on the compose network. How does `mysql` resolve as a hostname?
4. Why do we never expose port 3306 to the internet even in a lab?

## Grading Rubric

| Component | Points |
|---|---|
| Repo cloned, branch + PR created in student repo | 15 |
| Docker verified (`hello-world`, compose version) | 15 |
| Compose stack up, queries executed, stack torn down | 15 |
| Write-up answers (Q1–Q4) | 5 |

## Submission Checklist

- [ ] Screen recording (.wmv) showing: clone, PR, `docker run hello-world`, `docker compose up -d`, the `SELECT` output, and `docker compose down -v`
- [ ] Write-up answering Q1–Q4
- [ ] PR link in your private student upload repo submitted in Canvas
