# Chapter 06: Advanced Foundations and Complete Cheat Sheet

## 1. Introduction

Once daily branching, merging, PRs, and recovery feel natural, a handful of intermediate tools dramatically improve your speed and history clarity: **rebasing** for clean local histories, **cherry-picking** for moving a single fix between branches, **stashing** (and safely previewing `git clean`) when switching contexts mid-edit, **tags** for marking releases, understanding **detached `HEAD`**, and keeping commit history readable.

This chapter closes the Git and GitHub series with those essential concepts, a complete single-page command reference table, and capstone hands-on lab exercises.

By the end of this chapter you will be able to:
- Compare `git rebase` and `git merge` and apply the Golden Rule of Rebasing without exception.
- Use `git cherry-pick` and `git stash` (`push`, `list`, `apply`, `pop`, `drop`, `-u`, `branch`).
- Create, inspect, push, and delete lightweight and annotated tags.
- Diagnose and exit a detached `HEAD` state without losing commits.
- Practice clean commit history hygiene and run through a full command reference sheet.

## 2. Prerequisites

- Chapters 01 through 05 completed: fluent with core commands, branches, merges, conflicts, remotes, PRs, and `reflog`.

## 3. Core Explanation

### 3.1 `git rebase` vs `git merge` (and the Golden Rule)

There are two ways to integrate changes from one branch into another:
- **`git merge`**: Preserves exact branching history, joining two tips with a 2-parent merge commit (unless fast-forward). Best for integrating completed PRs and updating shared branches.
- **`git rebase <base>`**: Finds the common ancestor, saves the diff of each commit on your current branch as a temporary patch, resets your branch onto `<base>`, and **replays** your commits on top as *brand-new commits* (new SHA-1 hashes!). The result is a linear history.
  - Advanced form: `git rebase --onto master server client` replays only commits unique to `client` since it split from `server` directly onto `master`.

**The Golden Rule of Rebasing** (Pro Git 3.6):
> *"Do not rebase commits that exist outside your repository and that people may have based work on."*

Why? Rewriting pushed commits abandons the old SHAs and creates lookalike commits with new SHAs. Teammates pulling the rewritten branch end up duplicating commits inside messy merge commits. (If someone *does* force-push rewritten history, `git pull --rebase` helps because Git computes a content-based **`patch-id`** to skip duplicate patches automatically.)

**Best of both worlds**: Rebase **local, unpushed** topic commits to keep them linear and tidy before opening a PR; use **merge** on shared/public branches.

### 3.2 `git cherry-pick`

**`git cherry-pick <commit-hash>`** copies the patch introduced by one specific commit from another branch and applies it as a **new commit** on your current branch.
- Useful for backporting one urgent bug fix from `main` to a release branch without merging unrelated features.
- Supports `--continue`, `--abort`, and `--skip` if a conflict occurs, plus `-x` to record the source hash in the commit message and `-n` (`--no-commit`) to stage changes without committing yet.
- Nice modern Git behavior verified locally: if you later rebase the branch containing the original commit onto `main`, Git notices the identical patch-id and automatically skips duplicating it (`warning: skipped previously applied commit <hash>`).

### 3.3 `git stash` (and Previewing `git clean`)

When your working tree has messy half-done edits and you need to switch branches urgently *without* making a throwaway commit, **`git stash`** saves modified tracked files and staged changes onto a stack:

- **`git stash push -m "short label"`** (modern form; replaces deprecated `git stash save`): Stashes changes and restores a clean working tree. Add **`-u`** (`--include-untracked`) to stash new untracked files too, **`-a`** (`--all`) to include ignored files, or **`--keep-index`** to keep already-staged changes in place, or **`--patch`** to stash hunk by hunk.
- **`git stash list`**: Lists saved stashes (`stash@{0}` is newest).
- **`git stash apply [stash@{n}]`**: Reapplies a stash **while keeping it on the stack**. Pass **`--index`** if you also want previously staged files re-staged.
- **`git stash pop [stash@{n}]`**: Reapplies the stash **and immediately drops it** (unless conflicts occur, in which case Git keeps it on the stack for safety).
- **`git stash drop stash@{n}`**: Deletes a specific stash entry.
- **`git stash branch <new-branch>`**: Creates a new branch at the commit where the stash was created, applies the stash there, and drops it if clean. Ideal when a stash conflicts with newer commits on the original branch.

**`git clean`**: Permanently deletes *untracked* files from disk (unlike `stash`, nothing is saved!). Always preview with **`git clean -n -d`** (dry run, including directories) before running `git clean -f -d`. Avoid `-x` (deletes ignored files like `.env`) unless you specifically need a fresh build. A second `-f` (`-ff`) even deletes nested Git repositories.

### 3.4 Lightweight vs Annotated Tags

Tags mark important historical milestones (most commonly releases such as `v1.0.0`):
- **Lightweight tag** (`git tag v1.0-lw`): Just a fixed pointer file to a commit checksum. `git show` displays only the commit.
- **Annotated tag** (`git tag -a v1.0 -m "First stable release"`): Stored as a full checksummed Git object containing tagger name, email, date, message, and optional GPG signature (`-s`). Recommended for releases!
- Tag an older commit later by appending its hash: `git tag -a v1.2 9fceb02`.
- Filter tags with `git tag -l "v1.*"`.
- **Sharing tags**: `git push` does **not** send tags automatically.
  - Push one tag: `git push origin v1.0`.
  - Push all tags (both types): `git push origin --tags`.
  - Push annotated tags reachable from pushed commits: `git push origin --follow-tags`.
- **Deleting tags**: Locally with `git tag -d <tag>`; remotely with `git push origin --delete <tag>` (or `:refs/tags/<tag>`).

### 3.5 `HEAD` and Detached `HEAD`

Normally, `HEAD` points symbolically to a branch (`HEAD -> main`), so committing advances `main`. When you check out a raw commit hash or a tag (`git switch --detach v1.0`, legacy `git checkout v1.0`), **`HEAD` points directly to that commit instead of any branch**. This is **detached `HEAD`**.
- **Safe uses**: Reading historical code, testing an old release tag, or running quick experiments you plan to throw away.
- **The risk**: Commits created while detached do *not* move any branch pointer. If you run `git switch main` without naming them, those commits become unreachable (recoverable temporarily via `git reflog`).
- **How to keep detached commits**: Create a branch right there: `git switch -c fix/from-v1`.
- **How to exit cleanly**: Return to a real branch with `git switch main` (or `git switch -`).

### 3.6 Commit History Hygiene

A readable history saves hours during code review and debugging:
- **Atomic commits**: One logical change per commit (do not mix a feature, formatter pass, and typo fix in one giant commit).
- **Clear imperative messages**: Short summary line (roughly 50 characters or less), e.g., `Add input validation for signup email` rather than `stuff` or `final fix`. Explain *why* in the body when non-obvious.
- **Keep `main` working**: Avoid committing broken code on shared branches.
- **Polish only before pushing**: Use `git commit --amend` or interactive local rebase (`git rebase -i`) only on unpushed personal commits.

## 4. Worked Examples

Outputs below match real `git version 2.55.0.windows.3` runs.

### Example 1: `stash push`, `list`, `apply`, and `drop`

```bash
git stash push -m "guide wip"
# Saved working directory and index state On main: guide wip

git stash list
# stash@{0}: On main: guide wip

git stash apply
# Changes not staged for commit:
#         modified:   guide.txt

git stash drop stash@{0}
# Dropped stash@{0} (70abbb6835b6646671dd1fdd2ef552f3710d9109)
```

### Example 2: Lightweight vs Annotated Tags and Detached `HEAD`

```bash
git tag v1.0-lw
git tag -a v1.0 -m "First stable release"
git tag -l
# v1.0
# v1.0-lw

git show --no-patch v1.0-lw
# commit bb4bf05... (no tagger metadata)

git show --no-patch v1.0
# tag v1.0
# Tagger: Asha Rao <asha@example.com>
# Date:   Wed Dec 30 12:38:26 2026 +0530
#
# First stable release
#
# commit bb4bf05...

git switch --detach v1.0
# HEAD is now at bb4bf05 Re-add scratch.txt
git switch main
# Switched to branch 'main'
```

### Example 3: `cherry-pick` Followed by `rebase`

```bash
# On branch exp: commits 8c080eb ("Exp commit 1") and c305f3d ("Exp commit 2")
git switch main
git cherry-pick 8c080eb
# [main 6da246e] Exp commit 1

git switch exp
git rebase main
# warning: skipped previously applied commit 8c080eb
# hint: use --reapply-cherry-picks to include skipped commits
# Rebasing (1/1)
# Successfully rebased and updated refs/heads/exp.

git log --oneline --graph --decorate -n 3
# * 889a6c2 (HEAD -> exp) Exp commit 2
# * 6da246e (main) Exp commit 1
# * bb4bf05 (tag: v1.0-lw, tag: v1.0) Re-add scratch.txt
```

## 5. Visual Diagrams and Tables

### Rebase vs Merge Diagram

```text
Initial:      A --- B --- C (main)
                     \
                      D --- E (feature)

MERGE:        A --- B --- C --- M (main)
                     \         /
                      D --- E (feature)

REBASE:       A --- B --- C (main) --- D' --- E' (feature)   [new hashes D', E'!]
```

### Complete Git & GitHub Command Reference Sheet

| Category | Command | What It Does |
| :--- | :--- | :--- |
| Setup | `git config --global user.name "Name"` | Set global author name |
| Setup | `git config --global user.email "mail"` | Set global author email |
| Setup | `git config --global init.defaultBranch main` | Default branch name for `git init` |
| Setup | `git config --list --show-origin` | Show active settings and source files |
| Create | `git init -b main` | Initialize local repo on `main` |
| Create | `git clone <url> [dir]` | Clone full remote repo locally |
| Inspect | `git status` / `git status -s` | Full or compact two-column status |
| Inspect | `git diff` / `git diff --staged` | Unstaged diff / staged diff vs `HEAD` |
| Inspect | `git log --oneline --graph --decorate --all` | Visual history of all branches |
| Inspect | `git show <ref>` | Inspect commit or tag object |
| Record | `git add <file>` / `git add .` | Stage snapshot of file(s) |
| Record | `git commit -m "msg"` / `-am "msg"` | Record staged snapshot (or tracked edits) |
| Record | `git commit --amend` | Replace last **local** commit |
| Files | `git mv <old> <new>` | Rename/move and stage |
| Files | `git rm <file>` / `git rm --cached <file>` | Delete tracked file / untrack only |
| Branch | `git branch` / `-v` / `-vv` | List branches / commits / tracking |
| Branch | `git branch --merged` / `--no-merged` | Check merge safety before deleting |
| Branch | `git switch <name>` / `-c <name>` / `-` | Switch / create+switch / previous |
| Branch | `git branch -m <old> <new>` | Rename branch |
| Branch | `git branch -d <name>` / `-D <name>` | Safe delete / force delete |
| Integrate | `git merge <branch>` / `--abort` | Merge into current branch / cancel |
| Integrate | `git rebase <base>` / `--abort` / `--continue` | Replay local commits onto `<base>` |
| Integrate | `git cherry-pick <hash>` | Copy single commit onto current branch |
| Undo | `git restore --staged <file>` | Unstage safely (keep edits) |
| Undo | `git restore <file>` | **Discard** unstaged edits in working tree |
| Undo | `git reset --soft/--mixed/--hard <commit>` | Move branch (+ index / + worktree) |
| Undo | `git revert <hash>` | Safe inverse commit for shared history |
| Undo | `git reflog` | View local `HEAD` history to rescue commits |
| Temp | `git stash push -m "msg"` (`-u`, `-a`) | Save unfinished work on stack |
| Temp | `git stash list` / `apply` / `pop` / `drop` | Inspect / reapply / pop / delete stash |
| Temp | `git stash branch <name>` | Apply stash safely on a new branch |
| Temp | `git clean -n -d` (dry run) / `-f -d` | Preview / permanently delete untracked files |
| Tags | `git tag <name>` / `-a <name> -m "msg"` | Lightweight / annotated tag |
| Tags | `git push origin --tags` / `--follow-tags` | Push all tags / annotated tags only |
| Tags | `git tag -d <name>` / `push origin --delete <t>` | Delete local / remote tag |
| Remote | `git remote -v` / `add` / `set-url` / `show` | Manage remote connections |
| Remote | `git fetch origin` / `git pull --ff-only` | Safe download / fast-forward update |
| Remote | `git push -u origin <branch>` | Push and configure upstream tracking |

## 6. Key Commands and Rules

- Follow the Golden Rule: **never rebase pushed/shared commits**.
- Always preview `git clean` with `-n -d` first; prefer `git stash -u` or `-a` if unsure.
- Prefer annotated tags (`-a`) for releases and `git push origin --follow-tags`.
- Leave detached `HEAD` by either switching back (`git switch main`) or creating a branch (`git switch -c backup`).

## 7. Common Mistakes and Destructive Warnings

1. **Rebasing `main` onto a feature branch (or rebasing pushed commits)**: Rewrites shared history and breaks collaborator clones.
2. **Running `git clean -fdx` blindly**: Permanently deletes untracked *and ignored* files, wiping local `.env` secrets, notes, and IDE configs with no recovery.
3. **Forgetting `-u` on `git stash push` when you have brand-new files**: New untracked files stay behind in your working tree unless you pass `-u`.
4. **Assuming `git push` publishes tags**: Tags stay local until pushed explicitly (`git push origin v1.0`, `--tags`, or `--follow-tags`).
5. **Committing in detached `HEAD` and switching away**: Your commit disappears from branch logs until rescued with `git reflog` before garbage collection.

## 8. Practical Hands-On Capstone Labs

1. **Lab 1 (Context-Switch Stash)**: Start editing `app.txt` on `feat/a` plus add a new untracked file `draft.txt`. Save both with `git stash push -u -m "feat-a wip"`, verify `git status` is clean, switch to `main`, create a quick fix, return to `feat/a`, inspect `git stash list`, and restore with `git stash pop`.
2. **Lab 2 (Local Rebase Clean-Up)**: Create `feat/b` off `main`, add 2 commits. Switch to `main` and add 1 commit to a different file. Switch to `feat/b`, run `git rebase main`, inspect `git log --oneline --graph --all`, then switch to `main` and observe a fast-forward merge!
3. **Lab 3 (Cherry-Pick + Release Tag)**: Make 2 commits on `experiment`, cherry-pick only the first onto `main`, create annotated tag `v1.0.0` with `git tag -a v1.0.0 -m "Release 1.0.0"`, check `git show --no-patch v1.0.0`, and practice pushing it with `git push origin --follow-tags` to a local bare remote.
4. **Lab 4 (Detached HEAD Rescue)**: Run `git switch --detach v1.0.0`, make a commit, switch straight to `main` (notice Git's warning/tip), then rescue that commit via `git reflog` and `git branch rescued-detached <hash>`.

## 9. Quick Revision and Self-Test Questions

**Quick revision:**
- Rebase = replay commits as new hashes (linear history; local-only!). Merge = keep branching truth.
- `cherry-pick` copies one commit; `stash` shelves unfinished edits; `clean` deletes untracked files permanently.
- Annotated tags store metadata + message; lightweight tags are bare commit pointers.
- Detached `HEAD` points directly to a commit instead of a branch.

**Self-test questions:**

1. State the Golden Rule of Rebasing and explain why breaking it harms teammates.
   Answer: Do not rebase commits that exist outside your repository and that people may have based work on. Rebasing creates new commit hashes for rewritten work, causing duplicate commits and messy merge conflicts for collaborators who pulled the old commits.
2. What is the difference between `git stash apply` and `git stash pop`?
   Answer: `apply` reapplies the stashed changes while keeping the entry on the stash stack. `pop` reapplies them and drops the entry immediately (if no conflict occurs).
3. Does `git push origin main` upload a newly created annotated tag `v1.0`?
   Answer: No. Tags must be pushed explicitly with `git push origin v1.0`, `git push origin --tags`, or `git push origin --follow-tags` (for annotated tags only).
4. Why should you always run `git clean -n -d` before `git clean -f -d`?
   Answer: `git clean` permanently deletes untracked files (they are not in Git history). `-n` performs a dry run showing exactly what would be removed before anything is deleted.
5. You checked out tag `v1.0`, committed a quick bug fix, and then realized you are in detached `HEAD`. How do you keep that commit safely on a branch?
   Answer: Run `git switch -c fix/v1-hotfix` (or `git branch fix/v1-hotfix`) while still on that commit, which creates a branch pointer referencing it.

## 10. Sources

- Pro Git v2, Chapter 2.6: Tagging (`https://git-scm.com/book/en/v2/Git-Basics-Tagging`)
- Pro Git v2, Chapter 3.6: Rebasing (`https://git-scm.com/book/en/v2/Git-Branching-Rebasing`)
- Pro Git v2, Chapter 7.3: Stashing and Cleaning (`https://git-scm.com/book/en/v2/Git-Tools-Stashing-and-Cleaning`)
- Pro Git v2, Chapter 10.7: Maintenance and Data Recovery (`https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery`)
- Local verification: `git version 2.55.0.windows.3` (`cherry-pick`, `rebase`, `stash`, `tag`, `switch --detach`, `clean -n -d`)
