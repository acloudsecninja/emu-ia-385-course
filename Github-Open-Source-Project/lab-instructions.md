# Lab Instructions — GitHub Open-Source Docker Project (200 pts)

Follow this process end-to-end. Everything runs in Docker; no VMs.

## Step 1 — Select and Get Approval

Pick your project per `project-selection-guidance.md`, post it for approval. Do not start the build work for credit before approval.

## Step 2 — Set Up Your Workspace

- Create a `project/` directory in your **private student upload repo** on a `project` branch
- Clone the upstream project (or add it as a git submodule — preferred, keeps provenance clean)
- Record the upstream commit hash you used: `git rev-parse HEAD` — reproducibility matters

## Step 3 — Containerize and Build

- Use the project's official image/compose if provided; otherwise write your own `Dockerfile`/`docker-compose.yml` in `project/`
- Pin base image versions (`mysql:8.4`, not `mysql:latest`)
- Document every command you ran and every error you hit — **troubleshooting is graded**, not penalized
- If the project needs a database, run the DB as a container on the same compose network — never install one on your host

## Step 4 — Exercise the Tool

Run the project against a legitimate target:

- Scanners/SQLi tools → against your Lab 5/6 storefront or your own compose stack only
- Audit/monitoring tools → against a database container you own
- Vulnerable apps → bind to localhost; never expose publicly

Capture real output demonstrating the tool works.

## Step 5 — Security Analysis (write-up)

In `project/writeup.md`:

- What the tool does and which course topic it maps to
- Trust assessment of the project: license, maintainers, last release, open CVEs, how it handles credentials
- Supply-chain notes: image provenance, dependency pinning, anything you'd verify before running this in production
- What you would change before trusting it in a real environment

## Step 6 — Record and Submit

- `.wmv` video (5–10 min): clone → build → run → working demo → security takeaways
- Push `project/` + `writeup.md` to your student repo and open a PR
- PR link to your private student upload repo submitted in Canvas

## Rules

- Your own infrastructure only — scanning or exploiting anything you don't own is misconduct
- Same recording/format standards as the labs (`.wmv`, no personal content)
- AI policy applies to all artifacts
