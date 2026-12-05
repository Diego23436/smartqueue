# Contributing to SmartQueue

Thank you for helping. Please read this page before you start working.

## Set up your PC

**Every member must do this once**, before their first commit.
On Windows, run the commands in **Git Bash**.

### 1. Install the tools

| Tool           | Version | Where to get it                                   |
|----------------|---------|---------------------------------------------------|
| Git            | latest  | https://git-scm.com/downloads (includes Git Bash) |
| Python         | 3.12    | https://www.python.org/downloads/                 |
| Node.js        | 20      | https://nodejs.org/                               |
| Docker Desktop | latest  | https://www.docker.com/products/docker-desktop/   |

### 2. Install `make`

Windows does not have `make` by default. Install it in Git Bash:

```
winget install --id ezwinports.make -e --source winget
```

Then **close and reopen Git Bash**, and check that it works:

```
make --version
```

### 3. Install the Git hooks

Go to the project folder and run:

```
pip install pre-commit && \
pre-commit install --hook-type pre-commit --hook-type commit-msg && \
pre-commit run --all-files
```

- `pre-commit install` adds the hooks to your local Git. From now on,
  every commit is checked automatically (code style, and the commit
  message format described in part 2 below).
- `pre-commit run --all-files` checks the whole project once.
  The first run is slow because it downloads the tools.

If a hook fails or fixes a file, look at the changes, run `git add` again,
then commit again.

To check that it works, this commit must be **refused**:

```
git commit --allow-empty -m "bad message"
```

> Only the project lead runs `pre-commit autoupdate`. It moves every tool
> in `.pre-commit-config.yaml` to its latest version, and that change goes
> in its own pull request.

## 1. Branch names

Create one branch per ticket. Use this format:

```
type/SQ-<number>-short-name
```

Example: `feat/SQ-07-services-counters`

- `type` is one of the commit types below (`feat`, `fix`, `docs`, ...).
- `SQ-<number>` is the ticket number.
- `short-name` is a few words in lowercase, separated by `-`.

Always start your branch from an up-to-date `main`:

```
git checkout main
git pull
git checkout -b feat/SQ-07-services-counters
```

## 2. Commit messages

We use [Conventional Commits](https://www.conventionalcommits.org/):

```
type(scope): message
```

Example: `feat(office): add services endpoints`

- `scope` is the part of the project you changed (for example `office`, `ticket`, `frontend`, `ci`).
- `message` is short, in lowercase, and says what the commit does.

Allowed types:

| Type       | Use it for                                   |
|------------|----------------------------------------------|
| `feat`     | a new feature                                |
| `fix`      | a bug fix                                    |
| `test`     | adding or changing tests                     |
| `docs`     | documentation only                           |
| `ci`       | the CI pipeline (GitHub Actions)             |
| `build`    | build tools, Docker, dependencies            |
| `refactor` | code change that does not change behaviour   |
| `chore`    | other small tasks (config, cleanup, ...)     |

## 3. Pull requests

- **One pull request per ticket.**
- **Fill in the template** that appears when you open the PR.
- Write `Closes #<issue number>` in the "Why" part, so the issue closes when the PR is merged.
- Make sure the pipeline is green before asking for a review.

## 4. Reviews

- Every PR needs **one approval from another team member**.
- **Never merge your own PR.**
- Merge with **"Squash and merge"**, so each ticket becomes one clean commit on `main`.
- As a reviewer: read the code, run it if needed, and leave clear and polite comments.

## 5. Definition of Done

A ticket is **done** only when all of these are true:

- [ ] The acceptance criteria are met
- [ ] Tests are added
- [ ] Test coverage is at least 80%
- [ ] The pipeline is green
- [ ] The PR has one approval
- [ ] The docs are updated
- [ ] The PR is merged
- [ ] The issue is closed

## 6. Daily update

Every day, post a short message in the group chat with three points:

- **Done:** what I finished yesterday
- **Next:** what I will do today
- **Blocked:** what stops me (or "nothing")
