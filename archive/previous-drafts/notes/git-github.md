# Git & GitHub Study Notes (Developer Essentials - P0)

> Status: Hosted on Study Hub. Pair with **GitHub Skills** and **Pro Git Book** for interactive labs and deep internals.

## Overview
- **Covers**: Git mental model, everyday commands, branching, pull requests, resolving merge conflicts, safe undo operations, and deploying static sites to GitHub Pages.
- **Why it matters**: Version control is mandatory for every real software project, team workflow, and portfolio repo.
- **Prerequisites**: Comfortable running basic commands in a terminal.
- **Outcomes**: Track changes safely, recover from mistakes without panic, collaborate via PRs, and publish repos cleanly.

## 1. The Four Areas Mental Model
```text
Working Tree  --git add-->  Staging Index  --git commit-->  Local Repo  --git push-->  Remote (GitHub)
                                                               <--git fetch / pull---
```
- **Working Tree**: Files on disk right now.
- **Staging Area**: Draft snapshot of what goes into the next commit.
- **Local Repo (`.git/`)**: Full commit history stored offline.
- **Remote (`origin`)**: Hosted copy on GitHub.

## 2. Essential Commands Cheat Sheet

| Goal | Command |
| :--- | :--- |
| Check state & branch | `git status -sb` |
| Start a new repo on `main` | `git init -b main` |
| Clone a repo | `git clone <url>` |
| Stage one file / all files | `git add file.txt` / `git add .` |
| Inspect unstaged / staged diff | `git diff` / `git diff --staged` |
| Commit staged snapshot | `git commit -m "Clear summary"` |
| Compact commit history | `git log --oneline --graph -n 15` |
| Create & switch branch | `git switch -c feature/name` |
| Switch back to `main` | `git switch main` |
| Update local branch safely | `git pull --ff-only` |
| Push new branch upstream | `git push -u origin feature/name` |
| Change remote URL | `git remote set-url origin <url>` |

## 3. Safe Daily Workflow (Branch + PR)
1. Update `main`: `git switch main && git pull`
2. Create a feature branch: `git switch -c redesign/my-change`
3. Make small logical edits; check with `git status` and `git diff`.
4. Stage and commit: `git add ... && git commit -m "Describe why"`
5. Push branch: `git push -u origin redesign/my-change`
6. Open a Pull Request on GitHub, review the diff, then merge.

## 4. Safe Undo Matrix (Do Not Guess!)
- **Discard uncommitted edits in one file**: `git restore path/to/file` (irreversible for uncommitted work!).
- **Unstage a file (keep edits)**: `git restore --staged path/to/file`
- **Undo a pushed commit safely**: `git revert <commit-hash>` (adds a new inverse commit; safe for shared history).
- **Save unfinished work temporarily**: `git stash` / `git stash pop`.
- **Avoid `git reset --hard`** and **`git push --force`** on `main` unless you know exactly what history you are overwriting.

## 5. Resolving Merge Conflicts
1. Run `git status` to list conflicted files.
2. Open each file and look for markers:
   ```text
   <<<<<<< HEAD
   (your branch's lines)
   =======
   (incoming branch's lines)
   >>>>>>> other-branch
   ```
3. Edit the file to the final intended code and **delete all three marker lines**.
4. Run `git add <file>` and `git commit` (or `git rebase --continue` if rebasing).
5. To abort a messy merge: `git merge --abort`.

## 6. `.gitignore` & Secrets Rule
- Never commit `.env` files, API keys, passwords, `node_modules/`, `__pycache__/`, or build artifacts.
- Check `git status` and `git diff --staged` before every commit.

## 7. Common Errors & Fixes
- `error: remote origin already exists` -> Use `git remote set-url origin <new-url>`.
- `rejected (non-fast-forward)` -> Remote has newer commits; run `git pull` first and resolve conflicts.
- `detached HEAD` -> You checked out a raw commit; create a branch (`git switch -c backup-work`) or return via `git switch main`.

## 8. Quick Self-Check Questions
1. Difference between `git revert` and `git reset --hard`?
   - Answer: `revert` creates a safe new undo commit keeping history; `reset --hard` rewrites history and discards working changes.
2. How do you unstage a file without losing edits?
   - Answer: `git restore --staged <file>`.
3. What file prevents temporary or secret files from being committed?
   - Answer: `.gitignore` (note: it only ignores untracked files).

## External Resources
- GitHub Skills: https://skills.github.com/
- Introduction to GitHub: https://github.com/skills/introduction-to-github
- Pro Git Book: https://git-scm.com/book/en/v2
