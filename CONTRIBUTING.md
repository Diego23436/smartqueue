# Contributing to SmartQueue: how we work

Hello team,

This is our way of working for the whole project. Follow these steps in order.
If you are blocked at any step, tell me in the group. I am here to help.

---

## Part 1: Prepare your PC (one time only)

### 1. Install these tools

- **Git**: https://git-scm.com (keep the default options; it installs **Git Bash**)
- **VS Code**: https://code.visualstudio.com
- **Python 3.12**: https://www.python.org (tick **"Add Python to PATH"** during install)
- **Node.js 20 LTS**: https://nodejs.org
- **Docker Desktop**: https://www.docker.com (we need it later, in Sprint 3)

### 2. Setup your PC

Install the dependencies for the frontend and backend:

```bash
winget install --id Git.Git -e --source winget && \
winget install --id Microsoft.VisualStudioCode -e --source winget && \
winget install --id Python.Python.3.12 -e --source winget && \
winget install --id Nodejs.Nodejs -e --source winget
```

### 3. Use Git Bash inside VS Code

In VS Code, press `Ctrl + Shift + P`, type **Terminal: Select Default Profile**, and choose **Git Bash**.
Open a terminal with ``Ctrl + ` ``. All the commands below are typed in this terminal.

### 4. Tell Git who you are

Use the same name and email as your GitHub account. This puts your name on your commits, and the lecturer checks it.

```bash
git config --global user.name "Your Name" && \
git config --global user.email "your-github-email@example.com" && \
git config --global init.defaultBranch main && \
git config --global pull.rebase true
```

### 5. Get the project (fresh copy)

The `main` branch was reset, so delete any old `smartqueue` folder on your PC first. Then:

```bash
cd ~/Desktop && \
git clone https://github.com/Diego23436/smartqueue.git && \
cd smartqueue && \
code .
```

`code .` opens the project in VS Code.
The first time you push, a window asks you to log in to GitHub: click **Sign in with your browser**.

### 6. Install `make` (needed for the Python services)

```bash
winget install --id ezwinports.make -e --source winget
```

Close and reopen VS Code after this.

---

## Part 2: Work on a ticket (repeat for every ticket)

### Step 1: Take your ticket

- Open the board: GitHub, then **Projects**, then **SmartQueue**.
- Only work on tickets **assigned to you**, and only when they are in **Todo**.
- Move your card to **In Progress**.
- Open the issue and read everything: goal, steps, acceptance criteria.
- Check that the tickets it **depends on** are already **Done**.

### Step 2: Start from an up-to-date `main` and create your branch

The branch name is written in your ticket. It always follows this format:

```text
type/SQ-<number>-short-name
```

Example: `feat/SQ-07-services-counters`

```bash
git switch main && \
git pull && \
git switch -c feat/SQ-11-components
```

Never work directly on `main`. Your branch is your own space.

### Step 3: Work, and save often (commit)

Make small commits, at least at the end of each work session.

```bash
git status && \
git add . && \
git commit -m "feat(frontend): add button component"
```

Commit messages follow the Conventional Commits format: `type(scope): what you did`

- **types:**

  | Type | When to use it |
  |---|---|
  | `feat` | A new feature |
  | `fix` | A bug fix |
  | `test` | Adding or changing tests |
  | `docs` | Documentation only |
  | `ci` | Changes to the pipeline |
  | `build` | Build system or dependencies |
  | `refactor` | A code change that is not a feature or a fix |
  | `chore` | Other small tasks (config, tooling, cleanup) |

- **scope:** `office`, `ticket`, `frontend`, `notify`

Use `git status` to check which files changed.
Never commit `.env`, `.venv` or `node_modules`.
For local settings, copy `.env.example` to `.env` and change the values there.

### Step 4: Check your work before you push

- Python services:

```bash
make lint && \
make test
```

- Frontend:

```bash
npm run lint && \
npm test -- --run
```

If something is red, fix it before pushing.

### Step 5: Push your branch

```bash
git push -u origin feat/SQ-11-components
```

The first time, `-u` links your branch to GitHub. After that, just `git push`.

### Step 6: Open a pull request (PR)

- On GitHub, click **Compare & pull request**.
- Fill in the template: **What**, **Why**, **How to test**, and write `Closes #11` (your issue number).
- Choose a reviewer (see the list at the end), then move your card to **In Review**.
- Wait for the checks (pipeline) to be **green**.
  If one is red: click it, read the error, fix it, commit and push again. The PR updates by itself.

### Step 7: Review and changes

If the reviewer asks for changes, do them on the **same branch**, then:

```bash
git add . && \
git commit -m "fix(frontend): apply review changes" && \
git push
```

Never merge your own PR. When it is approved and green, the reviewer or Forlan clicks **Squash and merge**.

### Step 8: After the merge, clean up

```bash
git switch main && \
git pull && \
git branch -d feat/SQ-11-components
```

The card moves to **Done** by itself. Then take your next ticket.

---

## Part 3: Useful situations

### My branch is old and `main` has new work

```bash
git switch main && \
git pull && \
git switch feat/SQ-11-components && \
git rebase main
```

If Git shows a conflict, stop and tell Forlan. Don't force anything.

### I made a mistake in my last commit message (not pushed yet)

```bash
git commit --amend -m "feat(frontend): correct message"
```

### I want to see what I changed

```bash
git status && \
git diff
```

---

## Definition of Done

A ticket is **done** only when all of these are true:

- [ ] The acceptance criteria are met
- [ ] Tests are added
- [ ] Test coverage is at least 80%
- [ ] The pipeline is green
- [ ] One approval from another member
- [ ] Docs are updated
- [ ] The pull request is merged
- [ ] The issue is closed

## Rules

1. Never push to `main`. GitHub refuses it anyway.
2. One ticket = one branch = one pull request.
3. Only work on tickets assigned to you. If you finish early, ask Forlan for the next one.
4. Every PR needs one approval. Review your mates' PRs within 24 hours.
5. Write a short daily update in the group: **done / next / blocked**.
6. Using an AI assistant is fine, but read and understand the code before you commit it.
   You must be able to explain your work to the lecturer.

## Reviewers

| Author | Reviewer |
|---|---|
| Clauidele25 | Forlan (Diego23436) |
| bradly2025 | Forlan, or Clauidele25 for small frontend PRs |
| King-Wealth247 | Forlan |
| Forlan (Diego23436) | King-Wealth247 |

Thanks, and let's do a clean project.

Forlan
