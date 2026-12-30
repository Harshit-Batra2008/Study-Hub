# Git and GitHub Research Synthesis Notes

Compiled from the primary sources listed in [sources.md](sources.md) and verified locally on Windows with `git version 2.55.0.windows.3`.

## 1. Key Extracted Definitions

- **Version Control System (VCS)**: Records changes to a file or set of files over time so specific versions can be recalled, compared, attributed, and restored (Pro Git 1.1).
- **Local vs Centralized vs Distributed VCS**:
  - Local VCS (e.g., RCS): patch sets in a local database; single machine risk.
  - Centralized VCS (e.g., CVS, Subversion, Perforce): single server holds versioned files; server outage halts collaboration and disk loss risks full history.
  - Distributed VCS (e.g., Git, Mercurial, Darcs): clients mirror the entire repository and history; every clone serves as a backup and enables offline commits (Pro Git 1.1, 1.3).
- **Snapshots, Not Deltas**: Git models each commit as a snapshot of the project filesystem. Unchanged files link to the previously stored blob instead of duplicating data (Pro Git 1.3).
- **SHA-1 Integrity**: Objects are checksummed with a 40-character hexadecimal SHA-1 hash and addressed by content hash (Pro Git 1.3). Note: modern Git also supports optional SHA-256 repositories, outside beginner scope.
- **Three Trees / Three Sections**:
  - **Working Tree (Working Directory)**: Checked-out files on disk (sandbox).
  - **Staging Area (Index)**: Flattened manifest (`.git/index`) describing the proposed next commit snapshot.
  - **Git Directory (`.git/`) / HEAD**: Object database and metadata; `HEAD` points to the current branch reference (or a raw commit in detached `HEAD` state), representing the last commit snapshot / next parent (Pro Git 1.3, 7.7).
- **Branch**: A lightweight movable pointer (a 41-byte file: 40-char hash + newline) pointing to a commit object (Pro Git 3.1). Neither `main`/`master` nor `origin` has special internal status; they are default naming conventions (Pro Git 3.1, 3.5).
- **Remote-Tracking Branch**: Read-only local bookmark formatted `<remote>/<branch>` (e.g., `origin/main`) recording where the remote branch pointed at the last network contact (Pro Git 3.5).
- **Tracking Branch / Upstream Branch**: A local branch linked to a remote-tracking branch so `git pull` and `git branch -vv` know what it tracks (Pro Git 3.5).
- **Fork (GitHub)**: A separate repository connected to an upstream repository inside a repository network, with its own settings, permissions, issues, PRs, Actions, and branches (GitHub Docs: Forks).
- **Release (GitHub)**: A deployable packaged iteration built on top of a Git tag, with optional binary assets (up to 1000 assets, each under 2 GiB) plus automatic ZIP/tarball source archives (GitHub Docs: About releases).
- **GitHub Pages**: Static site hosting (HTML/CSS/JS, optional build process) for user/org sites (`<owner>.github.io`, one per account) or project sites (`<owner>.github.io/<repo>`, one per repo). Free for public repos; private repos require Pro/Team/Enterprise (GitHub Docs: What is GitHub Pages?).

## 2. Cross-Source Comparisons

### A. `git restore` vs `git checkout` vs `git switch` (Git 2.23+)
| Goal | Modern Command (2.23+) | Legacy Command | Risk / Scope |
| :--- | :--- | :--- | :--- |
| Switch to existing branch | `git switch <branch>` | `git checkout <branch>` | Working-directory safe (refuses conflicting overwrites) |
| Create & switch branch | `git switch -c <branch>` | `git checkout -b <branch>` | Creates ref at HEAD and moves HEAD |
| Switch to previous branch | `git switch -` | `git checkout -` | Convenience shortcut |
| Unstage file (keep edits) | `git restore --staged <file>` | `git reset HEAD <file>` | Safe for working directory; updates index only |
| Discard unstaged edits in file | `git restore <file>` | `git checkout -- <file>` | **Destructive**: overwrites working-tree file permanently |
| Inspect a commit/tag detached | `git switch --detach <ref>` | `git checkout <ref>` | Enters detached `HEAD` state |

Why modern Git split `checkout`: `git checkout` overloaded branch switching and destructive file discarding into one command. Separating `switch` (branches/commits) and `restore` (files in index/worktree) reduces accidental data loss (Pro Git 2.4, 3.1, local `git -h`).

### B. `git reset` (`--soft`, `--mixed`, `--hard`) vs `git revert`
From Pro Git 7.7's 3-step algorithm (`reset` moves the current branch ref, never `HEAD` detached from the branch unless already detached):

| Command | Step 1: Moves branch pointer? | Step 2: Updates Index? | Step 3: Updates Working Tree? | WD Safe? | Shared-branch safe? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `git reset --soft <commit>` | Yes | No | No | Yes | No (rewrites history) |
| `git reset --mixed <commit>` (default) | Yes | Yes | No | Yes | No (rewrites history) |
| `git reset --hard <commit>` | Yes | Yes | Yes | **NO** | No (rewrites history) |
| `git reset [commit] <path>` | No | Yes | No | Yes | Yes (local index only) |
| `git revert <commit>` | No (adds new commit) | Yes (inverse patch) | Yes (inverse patch) | Checks cleanliness | **Yes** (preserves history) |

### C. `git merge` vs `git rebase`
| Dimension | `git merge` | `git rebase` |
| :--- | :--- | :--- |
| History shape | Preserves true parallel branches; 3-way merge creates a merge commit with 2 parents (unless fast-forward) | Linear story; replays commits as new commits with new SHA-1 hashes |
| Safety on pushed/shared branches | Safe | **Unsafe** if others based work on those commits |
| Conflict cadence | Resolved once for the final merged state | Resolved commit-by-commit during replay |
| Best combined strategy (Pro Git 3.6) | Use to integrate shared/public branches and PRs | Use locally to clean up unpushed commits before pushing/PR |

Note on duplicate patches: Git computes a `patch-id` based on the diff content. When rebasing a branch after someone force-pushed rewritten commits (or after a `cherry-pick`), Git skips commits whose patch is already present. Verified locally on Git 2.55.0: `git rebase main` printed `warning: skipped previously applied commit 8c080eb`.

### D. `git fetch` vs `git pull`
- `git fetch <remote>`: Downloads new objects and updates remote-tracking refs (`origin/main`), leaving your local branch, index, and working tree untouched. Safe to run anytime (Pro Git 2.5, 3.5).
- `git pull`: Roughly `git fetch` followed by `git merge` (or `git rebase` if `--rebase` / `pull.rebase true`). Modifies the current branch and can trigger merge conflicts.
- `git pull --ff-only`: Safe update rule that refuses to create an unexpected merge commit if histories diverged.
- Since Git 2.27, `git pull` warns when `pull.rebase` is unset and branches diverge (Pro Git 2.5).

### E. Forks vs Branches (GitHub)
- A **branch** lives inside one repository and shares permissions, issues, and settings.
- A **fork** is a separate repository tied to an upstream network with its own branches, issues, PRs, Actions, and settings.
- Critical security nuance from GitHub Docs: repositories in a fork network share Git data, so commits pushed to any fork (even deleted forks) may remain accessible from upstream and other forks in the network.

### F. Lightweight vs Annotated Tags
- **Lightweight tag** (`git tag v1.0-lw`): Just a pointer file to a commit checksum. `git show` displays only the commit.
- **Annotated tag** (`git tag -a v1.0 -m "..."`): Full checksummed Git object storing tagger name, email, date, message, and optional GPG signature. Recommended for releases.
- `git push` does **not** push tags by default. `git push origin --tags` sends both types; `git push origin --follow-tags` sends only annotated tags (Pro Git 2.6).

### G. `.gitignore` Precedence and Key Trap
Precedence from highest to lowest (Git `gitignore` manual):
1. Command-line patterns (for commands supporting them)
2. `.gitignore` in the same directory or parent directories (deeper files override higher ones)
3. `$GIT_COMMON_DIR/info/exclude` (typically `.git/info/exclude`, local-only, not committed)
4. `core.excludesFile` (default `$XDG_CONFIG_HOME/git/ignore`, fallback `~/.config/git/ignore`, user-global)

Two key rules:
- `.gitignore` only affects **untracked** files. Already-tracked files must be removed from the index with `git rm --cached <file>`.
- You **cannot** re-include a file with `!` if a parent directory of that file is excluded, because Git skips listing excluded directories for performance (`gitignore` docs).

## 3. Exact Caveats and Destructive Warnings

1. **Uncommitted edits are fragile**: `git restore <file>` (or `git checkout -- <file>`) and `git reset --hard` overwrite working-tree changes that were never committed; those cannot be recovered from Git (Pro Git 2.4, 7.7).
2. **`git clean` deletes untracked files permanently**: Always dry-run with `git clean -n -d` before `-f -d` (and be extra cautious with `-x`, which deletes ignored files such as `.env` or local configs, or `-ff`, which deletes nested `.git` directories). Safer alternative: `git stash --all` (Pro Git 7.3).
3. **Never amend or rebase shared commits**: `git commit --amend` replaces the last commit with a new SHA-1; `git rebase` replaces a chain of commits. Doing either on commits collaborators already pulled causes divergent duplicate history (Pro Git 2.4, 3.6).
4. **The Golden Rule of Rebasing**: "Do not rebase commits that exist outside your repository and that people may have based work on." (Pro Git 3.6).
5. **Force-deleting branches**: `git branch -d` blocks deletion of unmerged commits; `git branch -D` bypasses the safety check and orphans commits (recoverable only temporarily via `git reflog` / `git fsck --full` before GC expires them) (Pro Git 3.3, 10.7).
6. **Deleting a committed secret does not erase it**: Because `git clone` downloads full history, `git rm secret.env` + commit still leaves the secret in earlier commits (Pro Git 10.7). Always rotate/revoke compromised credentials immediately.
7. **Renaming `master`/`main` breaks integrations**: Changing a default branch requires updating CI/CD, default branch host settings, docs, PR target branches, and notifying collaborators before running `git push origin --delete master` (Pro Git 3.3).
8. **Detached `HEAD` risk**: Committing after `git switch --detach <tag>` or `git checkout <tag>` creates commits belonging to no branch. Leaving detached `HEAD` without creating a branch (`git switch -c <name>`) makes them unreachable except via hash/`reflog` (Pro Git 2.6).
9. **Private fork access & data sharing**: Removing a user's access to a private repo deletes their private GitHub forks (not their local clones). Push rulesets propagate across fork networks (GitHub Docs: Forks).

## 4. Verified Local Git 2.55.0 Differences vs Older Pro Git Examples

- **Default merge strategy**: Local Git 2.55.0 reports `Merge made by the 'ort' strategy.` rather than `'recursive'`.
- **`git status` before initial commit**: Suggests `git rm --cached <file>...` to unstage a newly added file before the first commit (since `HEAD` does not yet exist for `git restore --staged`).
- **`git branch -d` message**: Prints `error: the branch '<name>' is not fully merged` (lowercase `the`) plus an `advice.forceDeleteBranch` hint.
- **`git remote add` duplicate error**: Exit code `3`, stderr `error: remote origin already exists.`
- **Cherry-pick + rebase interaction**: `git rebase main` automatically skips an already-applied patch and prints `warning: skipped previously applied commit <hash>`.
- **`git push -u origin main`**: Prints `branch 'main' set up to track 'origin/main'.` and updates `git branch -vv` to display `[origin/main]`.
