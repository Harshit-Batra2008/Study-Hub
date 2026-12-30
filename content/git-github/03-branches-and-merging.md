# Chapter 03: Branches and Merging

## 1. Introduction

Branching is often called Git's killer feature. In older VCS tools, creating a branch meant copying an entire project directory, which could take minutes on large codebases. In Git, creating a branch takes a fraction of a millisecond because a branch is nothing more than a tiny text file storing a single commit hash.

Cheap branching encourages clean workflows: isolate every feature, bug fix, or experiment on its own branch, keep `main` stable and deployable, and merge finished work back in with full confidence.

By the end of this chapter you will be able to:
- Explain what a Git branch and `HEAD` really are under the hood.
- Create, list, switch, rename, and safely delete branches using `git branch` and `git switch`.
- Distinguish a fast-forward merge from a 3-way merge commit.
- Read conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`), resolve merge conflicts step by step, and cancel a messy merge with `git merge --abort`.

## 2. Prerequisites

- Chapters 01 and 02 completed: comfortable with `git init`, `git add`, `git commit`, `git status`, and `git log --oneline --graph`.

## 3. Core Explanation

### 3.1 How Branches Work Internally (and `HEAD`)

When you run `git commit`, Git stores:
- **Blob objects**: checksummed file contents.
- **Tree objects**: directory listings mapping filenames to blob or subtree hashes.
- **A commit object**: a pointer to the root tree snapshot, author/committer metadata, commit message, and **parent pointer(s)**: 0 parents for the root commit, 1 parent for a normal commit, 2+ parents for a merge commit.

A **branch** in Git is simply a **lightweight, movable pointer** to one commit (literally a 41-byte file inside `.git/refs/heads/` containing a 40-character SHA-1 hash plus a newline). Whenever you commit, Git advances the current branch pointer automatically. Note that `main` (or `master`) has no magical internal status; it is just the name created by default on `git init`.

**`HEAD`** is Git's special pointer telling it what you currently have checked out. Normally, `HEAD` points *to a local branch name* (for example, `HEAD -> main`), which in turn points to a commit.

### 3.2 Creating, Listing, and Inspecting Branches

- **`git branch`**: Lists local branches; `*` marks the branch `HEAD` points to.
- **`git branch <name>`**: Creates a new branch pointer at the current commit **without switching to it**.
- **`git branch -v`**: Lists branches alongside their latest commit hash and subject.
- **`git branch --merged` / `--no-merged`**: Filters branches already merged (or not yet merged) into the current branch (pass another branch name, e.g. `--no-merged main`, to compare against `main`).

### 3.3 Switching Branches: `git switch` (Modern) vs `git checkout`

Since Git 2.23, **`git switch`** handles branch switching explicitly so it cannot accidentally overwrite a file:

- **`git switch <branch>`**: Moves `HEAD` to `<branch>`, updates the index, and updates your working directory to match that branch's latest commit.
- **`git switch -c <new-branch>`** (long form `--create`): Creates a new branch at `HEAD` and switches to it immediately. (Legacy equivalent: `git checkout -b <new-branch>`.)
- **`git switch -`**: Jumps straight back to the previously checked-out branch.

**Important**: Switching branches *modifies files in your working directory* to match the target branch snapshot. If you have uncommitted edits that conflict with the target branch, Git refuses to switch so it does not wipe your work.

### 3.4 Renaming and Deleting Branches

- **Renaming**: `git branch -m <old> <new>` (or `--move`) renames a branch while keeping its full history. Omit `<old>` to rename the currently checked-out branch (`git branch -m <new>`).
  - *Renaming a default branch (`master` -> `main`)*: Do not do this lightly on a shared repository. After `git branch --move master main` and `git push -u origin main`, you must update CI scripts, branch protection rules, default-branch host settings, open PR targets, and docs before running `git push origin --delete master`.
- **Safe delete (`-d`)**: `git branch -d <branch>` deletes the pointer *only if* its commits are already merged into the current branch (or upstream). If unmerged work exists, Git blocks deletion and prints an error.
- **Force delete (`-D`)**: `git branch -D <branch>` skips the safety check and deletes the branch pointer immediately. The commits become unreachable by branch name (recoverable only temporarily via `git reflog` until garbage collection).

### 3.5 Fast-Forward vs 3-Way Merge

When integrating branch `feature` into `main`, switch to the **receiving** branch first (`git switch main`), then run `git merge feature`. Git chooses between two cases:

1. **Fast-Forward Merge**: `main` has *not* moved since `feature` branched off. The commit on `feature` is a direct descendant of `main`. No divergent history exists, so Git simply **slides the `main` pointer forward** to the tip of `feature`. No merge commit is created.
2. **3-Way Merge**: Both `main` and `feature` gained new commits after diverging. Git finds three snapshots: the **common ancestor**, the tip of `main`, and the tip of `feature`. It combines the changes automatically (using the modern **`ort`** merge strategy in current Git; older Pro Git v2 examples show `'recursive'`) and creates a new **merge commit** with **two parents**.

### 3.6 Merge Conflicts: Anatomy and Step-by-Step Resolution

If both branches edited the **same lines of the same file** (or one deleted a file the other modified), Git pauses the merge and asks you to decide. Git inserts three markers into every conflicted region:

```text
<<<<<<< HEAD
content from your currently checked-out branch (e.g., main)
=======
content from the branch being merged in (e.g., feature/header)
>>>>>>> feature/header
```

Step-by-step resolution:
1. Run `git status` to list all **Unmerged paths** (marked `both modified:`).
2. Open each conflicted file and find every `<<<<<<<` block.
3. Keep the top side, keep the bottom side, or manually combine them into the correct final text.
4. **Delete all three marker lines** (`<<<<<<< HEAD`, `=======`, `>>>>>>> branch`).
5. Run `git add <file>` to mark that file as resolved.
6. Verify `git status` reports *"All conflicts fixed but you are still merging."*
7. Run `git commit` (Git pre-fills the merge commit message) to finish the merge.

If a merge turns messy or you started it on the wrong branch, cancel cleanly anytime before committing:

```bash
git merge --abort
```

This restores your branch, index, and working tree to their pre-merge state.

## 4. Worked Examples

Outputs below match real `git version 2.55.0.windows.3` runs from our verification repository.

### Example 1: Hotfix Fast-Forward Merge and Safe Delete

```bash
git switch -c hotfix/typo
# Switched to a new branch 'hotfix/typo'

# Edit README.md, then commit:
git commit -am "Fix wording in README"
# [hotfix/typo 2eeccb8] Fix wording in README

git switch main
# Switched to branch 'main'

git merge hotfix/typo
# Updating c1da3eb..2eeccb8
# Fast-forward
#  README.md | 2 +-
#  1 file changed, 1 insertion(+), 1 deletion(-)

git branch -d hotfix/typo
# Deleted branch hotfix/typo (was 2eeccb8).
```

### Example 2: Unmerged Delete Guard and 3-Way Merge (`ort` Strategy)

```bash
git switch -c feature/footer
# Edit guide.txt, commit:
git commit -am "Add footer note to guide"
# [feature/footer f73bcf0] Add footer note to guide

git switch main
# Edit README.md (a different file), commit:
git commit -am "Update README on main"
# [main 926a3f6] Update README on main

# Trying to delete feature/footer fails safely:
git branch -d feature/footer
# error: the branch 'feature/footer' is not fully merged
# hint: If you are sure you want to delete it, run 'git branch -D feature/footer'

# Now merge cleanly (creates a 2-parent merge commit):
git merge --no-edit feature/footer
# Merge made by the 'ort' strategy.
#  guide.txt | 1 +
#  1 file changed, 1 insertion(+)

git log --oneline --graph --decorate -n 4
# *   d70e800 (HEAD -> main) Merge branch 'feature/footer'
# |\
# | * f73bcf0 (feature/footer) Add footer note to guide
# * | 926a3f6 Update README on main
# |/
# * 2eeccb8 Fix wording in README
```

### Example 3: Merge Conflict, Abort, and Resolution

```bash
# Both main and feature/header edited line 1 of README.md differently:
git merge feature/header
# Auto-merging README.md
# CONFLICT (content): Merge conflict in README.md
# Automatic merge failed; fix conflicts and then commit the result.

git status
# On branch main
# You have unmerged paths.
#   (fix conflicts and run "git commit")
#   (use "git merge --abort" to abort the merge)
# Unmerged paths:
#   both modified:   README.md
```

Contents of `README.md`:

```text
<<<<<<< HEAD
# Study Hub Demo (main)
=======
# Study Hub Demo (feature)
>>>>>>> feature/header

A clear Git study repo.
Updated on main.
```

To bail out and check things later: `git merge --abort`.
To resolve: re-run `git merge feature/header`, edit line 1 to `# Study Hub Demo` (removing all three marker lines), then:

```bash
git add README.md
git commit --no-edit
# [main 3102012] Merge branch 'feature/header'
```

## 5. Visual Diagrams and Tables

### Fast-Forward vs 3-Way Merge

```text
FAST-FORWARD (no divergence):
  Before:  A --- B (main) --- C (hotfix/typo)
  After:   A --- B --- C (main, hotfix/typo)

3-WAY MERGE (diverged history):
  Before:  A --- B --- D (main)
                  \
                   C (feature/footer)

  After:   A --- B --- D --- M (HEAD -> main)
                  \         /
                   --- C ---  (feature/footer)
```

### Branch Management Summary Table

| Command | Action | Safety Note |
| :--- | :--- | :--- |
| `git branch` | List local branches | Read-only (`*` = current) |
| `git branch <name>` | Create branch at `HEAD` | Does *not* switch to it |
| `git switch -c <name>` | Create and switch | Modern alternative to `checkout -b` |
| `git switch -` | Switch to previous branch | Fast toggle |
| `git branch --merged` | Show branches merged into current | Safe candidates for `-d` |
| `git branch --no-merged` | Show unmerged branches | Protected from `-d` |
| `git branch -m <old> <new>` | Rename branch | Avoid on shared default branch without coordination |
| `git branch -d <name>` | Delete merged branch | Blocks unmerged loss |
| `git branch -D <name>` | Force-delete branch | Can orphan commits |
| `git merge --abort` | Cancel in-progress merge | Restores pre-merge state |

## 6. Key Commands and Rules

- Remember `git log` shows only commits reachable from the **current** branch. Pass `--all --graph --oneline --decorate` to see every branch at once.
- Always double-check *which branch you are on* (`git status` or `git branch`) before running `git merge`. The branch you are currently on is the one that moves.
- Delete temporary feature/hotfix branches with `git branch -d` after merging to keep the branch list clean.

## 7. Common Mistakes and Destructive Warnings

1. **Merging backwards**: Standing on `feature` and running `git merge main` merges `main` into `feature`, not `feature` into `main`. Always switch to the destination branch first.
2. **Leaving conflict markers in code**: If you run `git add` and `git commit` without deleting `<<<<<<<`, `=======`, and `>>>>>>>`, Git commits those literal marker lines straight into your source file and breaks builds.
3. **Thinking `git branch foo` switches to `foo`**: It only creates the pointer; your next commit still lands on the old branch unless you use `git switch foo` (or `git switch -c foo` in one step).
4. **Panic-deleting an unmerged branch with `git branch -D`**: Git blocks `-d` for a reason. Inspect `git log --oneline main..branch` before forcing deletion.
5. **Forgetting to commit or stash before switching**: While Git refuses conflicting switches, *non-conflicting* uncommitted edits silently follow you onto the new branch and can end up committed on the wrong branch.

## 8. Practical Exercises

1. In a scratch repo with one commit on `main`, create branch `exp` with `git branch exp`, inspect `git log --oneline --decorate`, verify `HEAD` still points to `main`, then switch to `exp` with `git switch exp`.
2. Make a fast-forward merge from `exp` into `main`, then create two branches that edit *different* files to observe a 3-way merge commit with `git log --oneline --graph --all`.
3. Deliberately create a conflict on line 1 of `README.md` across two branches. Practice aborting it once with `git merge --abort`, confirming `README.md` is clean again, then re-merging and resolving it cleanly.
4. Create a throwaway unmerged branch, try `git branch -d` to observe Git's refusal, check `git branch --no-merged`, and then remove it intentionally with `git branch -D`.

## 9. Quick Revision and Self-Test Questions

**Quick revision:**
- A branch is a 41-byte movable pointer to a commit; `HEAD` points to the active branch.
- `git switch` / `git switch -c` switch and create branches safely without overwriting files.
- Fast-forward = pointer slides ahead; 3-way merge = combines common ancestor + two tips into a 2-parent merge commit.
- Conflict resolution = edit file, delete all 3 marker lines, `git add`, `git commit`. Cancel anytime with `git merge --abort`.

**Self-test questions:**

1. Physically, what does Git store when you run `git branch feature-x`?
   Answer: It creates a lightweight pointer file (40-character SHA-1 commit hash plus newline, 41 bytes) pointing to the current commit. It does not copy project files.
2. Why might a commit you just made on `testing` appear to "disappear" after running `git switch main` and `git log`?
   Answer: By default `git log` shows only commits reachable from the currently checked-out branch (`HEAD`). Run `git log --all --oneline --graph` or `git log testing` to see it.
3. When does Git perform a fast-forward merge instead of creating a merge commit?
   Answer: When the target branch's commit is a direct ancestor of the branch being merged in (no divergent commits on the target branch).
4. In a conflict block, which branch's changes appear between `<<<<<<< HEAD` and `=======`?
   Answer: The changes from your currently checked-out branch (`HEAD`), into which you are merging the other branch.
5. Which command safely cancels a merge conflict before you commit, restoring your files to their pre-merge state?
   Answer: `git merge --abort`.

## 10. Sources

- Pro Git v2, Chapter 3.1: Branches in a Nutshell (`https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell`)
- Pro Git v2, Chapter 3.2: Basic Branching and Merging (`https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging`)
- Pro Git v2, Chapter 3.3: Branch Management (`https://git-scm.com/book/en/v2/Git-Branching-Branch-Management`)
- Local verification: `git version 2.55.0.windows.3` scratch repo outputs (`ort` strategy, `-d` error text, conflict markers)
