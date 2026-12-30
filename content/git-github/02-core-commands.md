# Chapter 02: Core Daily Commands

## 1. Introduction

Roughly 80% of daily Git work revolves around eleven core commands: starting or cloning a repository, checking status, inspecting diffs, staging and committing snapshots, browsing history, moving or removing tracked files, and undoing mistakes before or after a commit.

Learning these commands as *movements between the three trees* (`HEAD`, Staging Index, and Working Tree) removes guesswork. Instead of memorizing flags blindly, you will know exactly which area each command reads or overwrites and whether uncommitted work is at risk.

By the end of this chapter you will be able to:
- Create or clone a repository and track files accurately through `git status` and `git status -s`.
- Distinguish unstaged diffs (`git diff`) from staged diffs (`git diff --staged`).
- Record clean commits with `git commit` and understand why `git add` captures a snapshot at staging time.
- Inspect history with `git log` formatting and filter flags.
- Undo changes safely using `git restore`, `git reset` (`--soft`, `--mixed`, `--hard`), `git rm` (`--cached`), and `git mv`.

## 2. Prerequisites

- Chapter 01 completed: Git installed and `user.name`, `user.email`, and `init.defaultBranch main` configured.
- Familiarity with the Three Trees mental model (`HEAD` / `.git` repo, Staging Index, Working Tree).

## 3. Core Explanation

### 3.1 Getting a Repository: `git init` and `git clone`

- **`git init [-b <branch>]`**: Turns the current folder into a new Git repository by creating a hidden `.git/` directory skeleton. Nothing is tracked until you run `git add` and `git commit`. Using `git init -b main` guarantees the starting branch is named `main` regardless of global config.
- **`git clone <url> [<target-dir>]`**: Downloads an existing repository from HTTPS (`https://github.com/...`), SSH (`git@github.com:...`), or even a local folder path. Unlike a CVCS `checkout`, `clone` copies **nearly all versioned history**, sets up a remote named `origin`, and checks out a working copy of the default branch. Pass an optional second argument (`git clone <url> my-folder`) to rename the destination folder.

### 3.2 Inspecting State: `git status` and `git diff`

- **`git status`**: Reports the current branch, whether there are commits yet, and groups files into three clear headings: *Changes to be committed* (staged), *Changes not staged for commit* (modified tracked files), and *Untracked files*. It also prints context-aware hints (for example, `git restore --staged` once commits exist, or `git rm --cached` before the first commit).
- **`git status -s` (or `--short`)**: Compact two-column view. The **left column** is the staging index; the **right column** is the working tree:
  - `??` = untracked
  - `A ` = new file staged
  - ` M` = tracked file modified, not staged
  - `M ` = tracked file modified and staged
  - `AM` or `MM` = staged *and* modified again afterward!
  - `R ` = renamed/moved staged, `D ` = deletion staged
- **`git diff`**: Compares **Working Tree vs Staging Index** (shows *unstaged* edits only). If you already staged everything, `git diff` prints nothing.
- **`git diff --staged`** (synonym: `git diff --cached`): Compares **Staging Index vs `HEAD`** (shows exactly what will go into your next commit).

### 3.3 Staging and Committing: `git add` and `git commit`

- **`git add <path>...`**: Multi-purpose command meaning *"copy this exact content as it exists right now into the staging index"*. It starts tracking new files, stages edits to tracked files, and marks resolved merge conflicts. Passing a directory stages recursively; `git add .` stages all new/modified files in the current directory tree (respecting `.gitignore`).
  - **Crucial timing detail**: If you stage `README.md`, then edit `README.md` again, Git lists it as *both* staged and unstaged (`MM` or `AM`). Committing right now saves only the *earlier* staged snapshot; run `git add README.md` again to stage the newer edit.
- **`git commit [-m "<msg>"] [-a] [-v] [--amend]`**: Converts the Staging Index into a permanent commit object pointing to the previous commit (`HEAD`) and advances the current branch pointer.
  - Without `-m`, Git launches your `core.editor`. Adding `-v` embeds the full diff below the comment lines so you can review while typing.
  - `-a` (`git commit -am "msg"`) auto-stages *already-tracked* modified or deleted files, skipping `git add`. It **does not** stage brand-new untracked files.
  - `--amend` replaces the most recent commit (combining newly staged changes and/or a revised message into a new commit hash). **Only amend local, unpushed commits.**

### 3.4 Viewing History: `git log`

By default, `git log` prints commits reachable from `HEAD` in reverse chronological order (newest first), showing SHA-1 hash, author, date, and message. Useful flags:

- Formatting: `--oneline` (abbreviated hash + subject), `--graph` (ASCII branch/merge lines), `--decorate` (shows branch/tag labels; automatic in interactive terminals), `--stat` (changed-file summary), `-p` / `--patch` (full diff per commit), `--pretty=format:"%h - %an, %ar : %s"`.
- Limiting: `-n 10` (or `-10`), `--since=2.weeks`, `--until="2026-01-01"`, `--author="Asha"`, `--grep="fix"` (search commit message; combine with `--all-match`), `-S function_name` ("pickaxe" search for commits changing occurrences of a string), `-- path/to/file` (commits touching that file).
- Author vs Committer: The **author** originally wrote the patch; the **committer** last applied it (for instance, during a rebase or cherry-pick).

### 3.5 Undoing Safely: `git restore` vs `git reset`

Git 2.23 introduced `git restore` to separate file-level undoing from branch-level `git reset`:

- **`git restore --staged <file>`**: Copies the file from `HEAD` back into the **index only**, unstaging it while keeping your working-tree edits intact. Safe. (Legacy equivalent: `git reset HEAD <file>`.) Note: before a repository's very first commit (`HEAD` does not exist yet), use `git rm --cached <file>` to unstage.
- **`git restore <file>`**: Overwrites the file in the **working tree** using the staging index (or `HEAD` if unstaged). **Destructive**: unsaved uncommitted edits are permanently lost. (Legacy equivalent: `git checkout -- <file>`.)

**`git reset [--soft | --mixed | --hard] <commit>`** executes up to **three steps in exact order**, stopping at the mode you pick:

1. **Move the current branch ref** (what `HEAD` points to) to `<commit>`. Stop here if **`--soft`**.
   - Effect: Undoes the commit(s) while leaving all changes staged (`A` / `M` in index). Useful for squashing local commits or redoing a commit message.
2. **Update the Staging Index** to match the new `HEAD`. Stop here if **`--mixed`** (the default when no flag is given).
   - Effect: Undoes the commit(s) and unstages changes, but leaves your working-tree files untouched. Safe for working edits.
3. **Overwrite the Working Tree** to match the Index. Runs only with **`--hard`**.
   - Effect: Discards both staged and unstaged changes in tracked files and moves the branch back. **Destructive** for uncommitted work!

Note on path-level reset: `git reset [commit] <file>` skips step 1 (cannot move part of a branch) and only updates the index for `<file>`.

### 3.6 Removing and Moving Files: `git rm` and `git mv`

- **`git rm <file>`**: Removes the file from **both** the staging index and the working tree, staging its deletion for the next commit. Git refuses if the file has unstaged edits or newly staged changes unless you force it with `-f`.
- **`git rm --cached <file>`**: Removes the file from the **staging index only**, keeping the actual file safely on your disk. Essential when you accidentally tracked a `.env`, log, or build file and want `.gitignore` to take over.
- **`git mv <from> <to>`**: Convenience shorthand for renaming a file on disk, running `git rm <from>`, and running `git add <to>`. Git does not store explicit rename metadata; it detects renames implicitly by matching file content snapshots (shown as `R` in `git status -s`).

## 4. Worked Examples

All outputs below were executed directly with `git version 2.55.0.windows.3` (hashes vary on your machine).

### Example 1: `init`, `status`, Staged vs Unstaged Edit, `diff`, and `commit`

```bash
mkdir demo-project && cd demo-project
git init -b main
# Initialized empty Git repository in .../demo-project/.git/

# Create README.md (3 lines) and notes.txt (2 lines), then check status:
git status
# On branch main
# No commits yet
# Untracked files:
#   (use "git add <file>..." to include in what will be committed)
#         README.md
#         notes.txt

git add README.md
git status
# Changes to be committed:
#   (use "git rm --cached <file>..." to unstage)
#         new file:   README.md

# Edit README.md again by appending "Extra unstaged line."
git status -s
# AM README.md
# ?? notes.txt

git diff
# Shows ONLY "+Extra unstaged line." (working tree vs index)

git diff --staged
# Shows the initial 3 lines added earlier (index vs empty HEAD)

git add README.md notes.txt
git commit -m "Initial project setup"
# [main (root-commit) 7a12bb6] Initial project setup
#  2 files changed, 6 insertions(+)
```

### Example 2: `restore`, `mv`, and `rm --cached`

```bash
# Stage an unwanted edit to notes.txt, unstage it, then discard it:
git add notes.txt
git status -s
# M  notes.txt
git restore --staged notes.txt
git status -s
#  M notes.txt
git restore notes.txt
git status -s
# (clean - no output)

# Rename notes.txt to guide.txt:
git mv notes.txt guide.txt
git status -s
# R  notes.txt -> guide.txt
git commit -m "Rename notes.txt to guide.txt"
# [main 976bdaa] Rename notes.txt to guide.txt
#  rename notes.txt => guide.txt (100%)

# Untrack an accidentally committed secret.env while keeping it on disk:
git rm --cached secret.env
# rm 'secret.env'
# secret.env still exists on disk!
```

### Example 3: Comparing `git reset --soft` vs `--mixed`

```bash
# Suppose we just committed scratch.txt as HEAD:
git reset --soft HEAD~1
git status -s
# A  scratch.txt   (still staged, ready to re-commit)

git reset --mixed HEAD
git status -s
# ?? scratch.txt   (unstaged, still safely on disk!)
```

## 5. Visual Diagrams and Tables

### File Lifecycle State Diagram

```text
  Untracked ----git add----> Staged ----git commit----> Unmodified (committed)
      ^                        ^  ^                             |
      |                        |  |   git add                   | edit file
  git rm --cached   git restore|  +-------------------+         v
      |             --staged   |                      |     Modified
      +------------------------+                      +---------+
                                 (discard edits: git restore <file>)
```

### `git reset` vs `git restore` Matrix

| Command | Moves Branch Ref? | Changes Index? | Changes Working Tree? | WD Safe? |
| :--- | :--- | :--- | :--- | :--- |
| `git reset --soft <commit>` | Yes | No | No | Yes |
| `git reset --mixed <commit>` (default) | Yes | Yes | No | Yes |
| `git reset --hard <commit>` | Yes | Yes | Yes | **NO** |
| `git restore --staged <file>` | No | Yes (from `HEAD`) | No | Yes |
| `git restore <file>` | No | No | Yes (from Index) | **NO** |
| `git rm --cached <file>` | No | Yes (removes entry) | No (file stays!) | Yes |

### Common `git log --pretty=format` Specifiers

| Specifier | Meaning | Specifier | Meaning |
| :--- | :--- | :--- | :--- |
| `%H` / `%h` | Full / abbreviated commit hash | `%an` / `%ae` | Author name / email |
| `%P` / `%p` | Full / abbreviated parent hashes | `%ar` | Relative author date |
| `%cn` / `%ce` | Committer name / email | `%s` | Commit subject line |

## 6. Key Commands and Rules

- Always check `git status -s` and `git diff --staged` before committing.
- Use `git restore --staged <file>` to unstage; use `git rm --cached <file>` to stop tracking a file while keeping it on disk (and before the very first commit).
- Remember `git diff` alone hides staged changes; pass `--staged` (or `--cached`) to inspect what you are actually committing.
- Use `git log --oneline --graph --decorate -n 15` as your go-to compact history view.

## 7. Common Mistakes and Destructive Warnings

1. **Forgetting to re-stage after editing**: Editing a file after `git add` produces `MM`/`AM`. Running `git commit` without re-running `git add` leaves the latest edits uncommitted.
2. **Expecting `git commit -a` to include new files**: `-a` stages only tracked files. Brand-new untracked files stay behind and are silently omitted.
3. **Treating `git restore <file>` as reversible**: It overwrites working-tree edits that were never committed. Git cannot undo that overwrite.
4. **Running `git reset --hard` carelessly**: It wipes *all* staged and unstaged changes in tracked files simultaneously. Never run it unless you explicitly want those changes gone (or have checked `git status` first).
5. **Amending a pushed commit**: `git commit --amend` creates a brand-new commit hash. Amending after pushing forces history rewriting and confuses collaborators.
6. **Using plain `git rm` when you meant `git rm --cached`**: `git rm secret.env` deletes the file from your hard drive too. Use `--cached` whenever you still need the file locally.

## 8. Practical Exercises

1. Initialize a folder with `git init -b main`, add `app.txt`, stage it, append a second line without re-staging, run `git status -s`, `git diff`, and `git diff --staged`, and predict the output of each before executing.
2. Commit `app.txt` (both lines), create `temp.log`, accidentally stage and commit `temp.log`, then untrack it with `git rm --cached temp.log` while verifying it still exists on disk.
3. Rename `app.txt` to `main.txt` with `git mv`, commit it, and view the change with `git log --stat -n 2` and `git log --pretty=format:"%h | %an | %s"`.
4. Practice the three reset levels safely on throwaway commits (`temp1.txt`, `temp2.txt`): run `git reset --soft HEAD~1`, inspect `git status -s`; run `git reset --mixed HEAD`, inspect `git status -s`; then discard a throwaway tracked edit with `git restore main.txt`.

## 9. Quick Revision and Self-Test Questions

**Quick revision:**
- `git diff` = Working Tree vs Index; `git diff --staged` = Index vs `HEAD`.
- `git add` snapshots content *at the moment you run it*.
- `git reset` moves the branch pointer first (`--soft`), then updates Index (`--mixed`, default), then overwrites Working Tree (`--hard`).
- `git restore --staged` is safe; `git restore <file>` permanently overwrites uncommitted edits.
- `git rm --cached` removes from Index while keeping the file on disk.

**Self-test questions:**

1. You run `git status -s` and see `MM index.html`. What does each `M` mean?
   Answer: The left `M` means `index.html` has staged changes in the index (differing from `HEAD`). The right `M` means it was modified again in the working tree after being staged.
2. Why does `git diff` output nothing right after you run `git add file.txt`?
   Answer: Because `git diff` compares the working tree to the staging index, and staging made them identical. Use `git diff --staged` to compare the index to `HEAD`.
3. Which command unstages `config.json` without deleting your edits in the file (assuming at least one commit already exists)?
   Answer: `git restore --staged config.json` (legacy: `git reset HEAD config.json`).
4. What is the difference between `git reset --soft HEAD~1` and `git reset --hard HEAD~1`?
   Answer: `--soft` moves the branch pointer back one commit while keeping the index and working tree untouched (changes remain staged). `--hard` moves the branch pointer back, resets the index, and overwrites the working tree, discarding those changes from tracked files.
5. Does `git mv old.txt new.txt` record special rename metadata inside Git's database?
   Answer: No. Git detects renames implicitly after the fact by comparing file contents; `git mv` is just a convenience shorthand for renaming the file, `git rm old.txt`, and `git add new.txt`.

## 10. Sources

- Pro Git v2, Chapter 2.1: Getting a Git Repository (`https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository`)
- Pro Git v2, Chapter 2.2: Recording Changes to the Repository (`https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository`)
- Pro Git v2, Chapter 2.3: Viewing the Commit History (`https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History`)
- Pro Git v2, Chapter 2.4: Undoing Things (`https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things`)
- Pro Git v2, Chapter 7.7: Reset Demystified (`https://git-scm.com/book/en/v2/Git-Tools-Reset-Demystified`)
- Local verification: `git version 2.55.0.windows.3` scratch repo outputs
