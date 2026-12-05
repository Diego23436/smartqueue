# Contributing to SmartQueue

Thank you for helping. Please read this page before you start working.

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
