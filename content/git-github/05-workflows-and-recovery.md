# Chapter 05: End-to-End Workflows and Recovery

## 1. Introduction

Knowing individual commands is only half the skill. Real confidence comes from knowing *which sequence of commands* fits the situation in front of you: starting a project from scratch, pushing an existing folder to GitHub, juggling two features plus an urgent bug fix, collaborating with a teammate without stepping on each other, resolving a broken push, and recovering from mistakes without panicking.

By the end of this chapter you will be able to:
- Execute complete workflows for new projects, existing local projects (including fixing `remote origin already exists`), multi-feature branching, and teammate collaboration.
- Diagnose and fix `rejected (non-fast-forward)` pushes and merge conflicts calmly.
- Pick the right recovery tool for every situation: `git restore`, `git revert`, `git reset`, and `git reflog`.
- Apply the `.gitignore` secrets rule and respond properly if a credential or `.env` file is accidentally committed.

## 2. Prerequisites

- Chapters 01 through 04 completed: comfortable with core commands, branches, merges, remotes, upstream tracking, `.gitignore`, and Pull Requests.

## 3. Core Explanation

### 3.1 Workflow A: Starting a Brand-New Project

1. Create an empty folder locally, initialize on `main`, and add `.gitignore` **before** staging code.
2. Create an initial `README.md` and starter files, inspect `git status`, stage, and commit.
3. Create an **empty** GitHub repo (no starter README, license, or `.gitignore` on GitHub).
4. Add `origin` and push with `-u` (`git push -u origin main`).

### 3.2 Workflow B: Uploading an Existing Project (and `remote origin already exists`)

When a folder already has code (and maybe already had a `.git` folder from a template or old tutorial):
1. Check `git status`. If it says `not a git repository`, run `git init -b main`.
2. Add or verify `.gitignore` so secrets and bulky generated folders (`node_modules/`, `.venv/`, `dist/`) are excluded *before* `git add .`.
3. Commit your current files locally.
4. Run `git remote -v`.
   - If no remote exists: `git remote add origin https://github.com/<user>/<repo>.git`.
   - If `git remote add origin <url>` fails with **`error: remote origin already exists.`** (exit code 3, verified locally), *do not* delete `.git/`. Simply point `origin` at the right repo:
     ```bash
     git remote set-url origin https://github.com/<user>/<repo>.git
     ```
5. Push with `git push -u origin main`.

*What if you accidentally initialized the GitHub repo WITH a README?* Your first push fails because the two histories share no common ancestor. Either fetch and inspect first, or for a brand-new empty README repo, create a clean empty remote repo without starter files so history starts cleanly.

### 3.3 Workflow C: Multi-Feature Branching + Urgent Hotfix

Never mix two unrelated tasks on `main`. Use short-lived topic branches:
- Start every branch from an up-to-date `main`: `git switch main && git pull --ff-only`.
- Branch per task: `git switch -c feat/search` for feature 1, commit work incrementally.
- If an urgent bug appears mid-feature: commit (or `git stash push -m "wip search"`) on `feat/search`, switch back to `main`, create `git switch -c fix/login-crash`, fix, test, push, open a PR, merge, delete `fix/login-crash`, then return to `feat/search`.
- Pull updated `main` into `feat/search` (`git merge main` or local `git rebase main` if unpushed) before opening your feature PR so conflicts are solved on your branch, not blocking teammates.

### 3.4 Workflow D: Collaborating with a Teammate (Shared Repo + PR)

The daily rhythm for two or more teammates sharing one repo:
1. Sync `main`: `git switch main && git pull --ff-only`.
2. Create a descriptive branch (`feat/nav-bar`, `docs/setup-guide`).
3. Make small, focused commits; inspect `git diff --staged` before each commit.
4. Push branch: `git push -u origin feat/nav-bar`.
5. Open a Pull Request on GitHub; teammate reviews the **Files changed** diff and leaves comments.
6. Push follow-up review fixes to the **same branch**; the PR updates automatically.
7. Merge the PR on GitHub, then locally run `git switch main && git pull --ff-only` and `git branch -d feat/nav-bar`.

**When a push is rejected (`non-fast-forward`)**: Someone else pushed to the same branch first. Never reach blindly for `git push --force`. Run `git fetch origin`, inspect what changed (`git log --oneline main..origin/main`), integrate via `git pull` (or `git pull --rebase` on your personal branch), resolve conflicts if any, test, and push again.

### 3.5 Workflow E: Systematic Mistake Recovery (`restore`, `revert`, `reflog`)

Before running any undo command, answer one question: **Has this change been committed and/or pushed?**

1. **Uncommitted edit (throwaway)**: `git restore <file>` (or `git restore --staged <file>` if merely staged). *Warning*: discarding uncommitted edits cannot be undone.
2. **Committed locally, NOT pushed**:
   - Forgot a file or typo in last message: stage fix + `git commit --amend`.
   - Undo last commit but keep edits staged: `git reset --soft HEAD~1`.
   - Undo last commit and unstage edits (keep on disk): `git reset --mixed HEAD~1`.
3. **Committed AND pushed (shared branch)**:
   - Use **`git revert <commit-hash>`**. It creates a brand-new commit containing the *inverse patch* of `<commit-hash>`, leaving shared history intact so nobody's repository breaks.
   - To revert a merge commit, you must specify `-m 1` (usually the mainline parent); check parents first with `git show --no-patch <hash>`.
4. **Lost a commit after `reset --hard` or `branch -D`**:
   - Git secretly logs every movement of `HEAD` inside `.git/logs/`. Run **`git reflog`** (or `git log -g` for full commit details) to list recent `HEAD@{n}` positions!
   - Spot the lost commit hash right before the bad reset, and rescue it onto a safe new branch:
     ```bash
     git branch rescue-work <lost-hash>
     ```
   - Note: `reflog` is strictly **local** (never pushed) and old unreachable objects are eventually cleaned up by `git gc`, so recover promptly. (If `.git/logs/` was deleted, `git fsck --full` lists dangling commits as a last resort.)

### 3.6 The `.gitignore` Secrets Rule (and If a Secret Leaks)

Never commit `.env`, API keys, OAuth tokens, private SSH keys (`id_ed25519`), database passwords, or cloud credentials.
- **Prevention first**: Add `.env` and `*.pem` to `.gitignore` *before* creating them, and commit a sanitized `.env.example` with fake placeholder keys. Always scan `git diff --staged` before committing.
- **If a secret was already committed (even locally!)**:
  1. Running `git rm secret.env` + `git commit` **does NOT remove the secret from history**! Anyone who clones the repo gets the earlier commit containing the secret.
  2. **If already pushed to GitHub (or anywhere shared): assume the secret is compromised immediately.** Revoke and rotate the API key/token/password *first*, before worrying about Git history.
  3. Remove it from future commits with `git rm --cached secret.env` + `.gitignore`.
  4. Purging a secret from past commits requires rewriting history (commonly done with `git filter-repo`, a separate tool recommended over legacy `git filter-branch`, followed by coordinated force-pushing and having teammates re-clone).

## 4. Worked Examples

### Example 1: Fixing `remote origin already exists` (`git 2.55.0` verified)

```bash
# Suppose origin accidentally points to wrong.git:
git remote add origin https://github.com/asha/correct-repo.git
# error: remote origin already exists.   (exit code 3)

git remote set-url origin https://github.com/asha/correct-repo.git
git remote -v
# origin  https://github.com/asha/correct-repo.git (fetch)
# origin  https://github.com/asha/correct-repo.git (push)
```

### Example 2: Safe Undo on Shared History (`git revert`) + Rescue via `git reflog` (`git 2.55.0` verified)

```bash
# Undo the latest commit safely by adding an inverse commit:
git revert --no-edit HEAD
# [main 233d585] Revert "Re-add scratch.txt"
#  1 file changed, 1 deletion(-)
#  delete mode 100644 scratch.txt

# Oops! Suppose someone runs a hard reset that hides 233d585:
git reset --hard HEAD~1
# HEAD is now at bb4bf05 Re-add scratch.txt

# Recover it using git reflog:
git reflog -n 5
# bb4bf05 HEAD@{0}: reset: moving to HEAD~1
# 233d585 HEAD@{1}: revert: Revert "Re-add scratch.txt"
# bb4bf05 HEAD@{2}: commit: Re-add scratch.txt
# 3102012 HEAD@{3}: reset: moving to HEAD
# 3102012 HEAD@{4}: reset: moving to HEAD~1

# Point a rescue branch at 233d585 to inspect or merge it back:
git branch rescue-revert 233d585
```

### Example 3: Conflict Recovery During Teammate Sync (Illustrative)

```bash
# Teammate merged a PR into main editing index.html line 10.
# Your feature branch also edited index.html line 10.
git fetch origin
git merge origin/main
# CONFLICT (content): Merge conflict in index.html
# Automatic merge failed; fix conflicts and then commit the result.

# Option 1 (not ready to resolve):
git merge --abort

# Option 2 (resolve now):
# Edit index.html, remove <<<<<<<, =======, >>>>>>> markers, test locally, then:
git add index.html
git commit --no-edit
git push
```

## 5. Visual Diagrams and Tables

### Recovery Decision Flowchart

```text
  Mistake happened! Was it committed?
    |-- NO (working tree / index only)
    |     |-- Just staged?  ------> git restore --staged <file>  (safe)
    |     +-- Discard edit? ------> git restore <file>           (DESTRUCTIVE)
    |
    +-- YES! Was it already pushed to a shared branch?
          |-- NO (local only)
          |     |-- Tweak last commit? -> git commit --amend
          |     |-- Undo, keep staged? -> git reset --soft HEAD~1
          |     +-- Undo, unstage?     -> git reset --mixed HEAD~1
          |
          +-- YES (shared history)
                |-- Undo cleanly?      -> git revert <hash>      (safe!)
                +-- Bad reset/delete?  -> git reflog -> git branch rescue <hash>
```

### Scenario-to-Workflow Quick Map

| Situation | First Safe Command | Next Step |
| :--- | :--- | :--- |
| New local folder -> GitHub | `git init -b main` | Add `.gitignore`, commit, `remote add origin`, `push -u` |
| `remote origin already exists` | `git remote -v` | `git remote set-url origin <correct-url>` |
| Interrupted mid-feature | `git stash push -m "wip"` | Switch branch, fix bug, return & `git stash pop` |
| Push rejected (non-fast-forward) | `git fetch origin` | Check log, `git pull` (or `--rebase`), resolve, push |
| Bad commit already pushed | `git log --oneline -n 10` | `git revert <bad-hash>` and push |
| Hard reset hid commits | `git reflog` | `git branch rescue <hash>` |
| Secret committed & pushed | Revoke/rotate secret immediately | `git rm --cached`, `.gitignore`, notify team |

## 6. Key Commands and Rules

- Always create `.gitignore` *before* your first `git add .` in a new project.
- Inspect `git diff --staged` before every commit to catch stray debug prints and secrets.
- Prefer `git revert` on any shared branch; reserve `reset` and `--amend` for local-only commits.
- Treat `git reflog` as your local safety net for *committed* mistakes (it does not save uncommitted edits).

## 7. Common Mistakes and Destructive Warnings

1. **Running `git push --force` to fix a rejected push**: Force-pushing overwrites teammates' commits on the server. Pull/fetch and integrate their changes instead.
2. **Believing deleting a `.env` file in a new commit makes it safe**: History keeps the old snapshot forever until rewritten, and bots scrape public GitHub commits within seconds. Rotate leaked secrets immediately.
3. **Deleting `.git/` to fix `remote origin already exists`**: That destroys your entire commit history and branches. Always use `git remote set-url origin <new-url>`.
4. **Assuming `git reflog` rescues deleted uncommitted edits**: `reflog` tracks `HEAD` movements between commits, *not* unsaved working-tree changes lost via `git restore` or `git reset --hard`.
5. **Reverting an old commit without testing**: `git revert` applies cleanly most of the time, but can produce logical bugs (or conflict markers) if later commits depended on the reverted lines. Always re-run tests after reverting.

## 8. Practical Exercises

1. **Wrong-remote recovery drill**: In a scratch repo, run `git remote add origin https://example.com/wrong.git`, try running `git remote add origin` again to observe the exit-code-3 error, then fix it using `git remote set-url origin` and confirm with `git remote -v`.
2. **Safe revert drill**: Commit `v1.txt`, commit `bad.txt`, push to a local bare remote, then undo `bad.txt` with `git revert --no-edit HEAD` and inspect `git log --oneline -n 4` to confirm both the bad commit and the revert commit exist cleanly in history.
3. **Reflog rescue drill**: Make 3 commits (`c1`, `c2`, `c3`) on a scratch repo. Run `git reset --hard HEAD~2`, confirm `c2` and `c3` vanished from `git log`, find `c3`'s hash in `git reflog`, and restore it onto a new branch `rescue-c3`.
4. **Two-clone teammate drill**: Clone one local bare repo into `alice/` and `bob/`. Commit and push from `alice/`, make a conflicting commit in `bob/`, attempt `git push` to observe the non-fast-forward rejection, then fetch, merge/resolve in `bob/`, and push cleanly.

## 9. Quick Revision and Self-Test Questions

**Quick revision:**
- Fix `remote origin already exists` with `git remote set-url origin <url>`.
- Pushed mistakes -> `git revert <hash>`. Unpushed mistakes -> `--amend` or `reset --soft/--mixed`.
- Lost committed work -> `git reflog` + `git branch rescue <hash>`.
- Leaked secret -> **revoke/rotate first**, untrack with `git rm --cached`, add to `.gitignore`.

**Self-test questions:**

1. You see `error: remote origin already exists.` when connecting your local repo to GitHub. What command fixes it without losing history?
   Answer: `git remote set-url origin <correct-url>`.
2. Why should you use `git revert <hash>` instead of `git reset --hard HEAD~1` on a commit already pushed to a shared `main` branch?
   Answer: `git revert` preserves history by adding a new inverse commit, so collaborators can pull cleanly. `git reset --hard` rewrites history, requiring a force push that breaks everyone else's clones.
3. Can `git reflog` recover uncommitted edits you accidentally discarded with `git restore app.py`?
   Answer: No. `git reflog` records movements of `HEAD` and branch refs across *committed* snapshots; uncommitted edits that were never committed are not stored in the reflog.
4. You pushed an API key in `.env`, then immediately ran `git rm .env` and pushed a second commit. Is your API key now safe?
   Answer: No. The earlier commit still exists in repository history and anyone who clones or inspects old commits can read the key. You must immediately revoke/rotate the API key.
5. What does a `rejected (non-fast-forward)` error on `git push` mean?
   Answer: The remote branch contains commits that your local branch does not have yet. Fetch and integrate those remote commits (`git pull` or `git pull --rebase`), resolve any conflicts, and push again.

## 10. Sources

- Pro Git v2, Chapter 2.4: Undoing Things (`https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things`)
- Pro Git v2, Chapter 2.5: Working with Remotes (`https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes`)
- Pro Git v2, Chapter 7.7: Reset Demystified (`https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified`)
- Pro Git v2, Chapter 10.7: Maintenance and Data Recovery (`https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery`)
- GitHub Docs: Ignoring files (`https://docs.github.com/en/get-started/git-basics/ignoring-files`)
- Local verification: `git version 2.55.0.windows.3` scratch repo outputs (`remote already exists`, `revert`, `reset --hard`, `reflog`)
