# Chapter 04: Remotes and GitHub Collaboration

## 1. Introduction

Working purely on your laptop keeps history safe from local editing mistakes, yet modern software relies on sharing repositories with teammates, open-source contributors, and backup servers. In Git, a **remote** is simply another copy of your repository stored elsewhere (on GitHub, a private server, or even another folder on your machine).

GitHub wraps remote Git repositories with a complete collaboration layer: documentation (`README.md`), `.gitignore` templates, **Issues**, **Pull Requests**, **Forks**, **Releases**, and **GitHub Pages** static hosting.

By the end of this chapter you will be able to:
- Manage remotes with `git remote` and explain what remote-tracking branches (`origin/main`) and upstream branches (`-u`) do.
- Choose correctly between `git fetch`, `git pull`, `git pull --ff-only`, and `git push`.
- Write accurate `.gitignore` rules (including negation and untracking already-tracked files).
- Navigate core GitHub features: README, Issues, Pull Requests (including Draft PRs), Forks vs Branches, Releases/SemVer tags, and GitHub Pages.

## 2. Prerequisites

- Chapters 01 through 03 completed: comfortable with `git commit`, `git switch`, `git branch`, `git merge`, and conflict resolution.
- A GitHub account to practice creating repos, issues, pull requests, and Pages sites.

## 3. Core Explanation

### 3.1 Remotes and Remote-Tracking Branches

- **`git remote`** lists remote shortnames; **`git remote -v`** prints fetch and push URLs. When you clone, Git automatically names the source remote **`origin`** (a convention, not a special internal feature; `git clone -o upstream <url>` changes it).
- **`git remote add <name> <url>`** adds a new remote; **`git remote set-url <name> <new-url>`** updates an existing remote URL; **`git remote rename <old> <new>`** renames it (and updates tracking refs); **`git remote remove <name>`** deletes the remote reference and its tracking branches locally.
- **`git remote show <name>`** inspects fetch/push URLs, the remote `HEAD` branch, and which local branches track which remote branches.

**Remote-tracking branches** look like `origin/main`. They are **read-only local bookmarks** recording where each branch on the remote pointed the last time you talked to it. You cannot edit `origin/main` directly; Git updates it during `fetch`, `pull`, or `push`.

### 3.2 `git fetch` vs `git pull` vs `git push`

- **`git fetch <remote>`**: Downloads new commits, branches, and tags from `<remote>` and updates remote-tracking refs (like `origin/main`). It **never** touches your local branches or working tree, making it completely safe to run anytime.
- **`git pull`**: Roughly **`git fetch` followed immediately by `git merge`** (or `git rebase` when configured via `--rebase` or `pull.rebase true`). Because it alters your current branch, it can trigger merge conflicts. Use **`git pull --ff-only`** when you want Git to refuse creating an unexpected merge commit if histories diverged.
  - Note: Since Git 2.27, `git pull` warns when `pull.rebase` is unset and branches diverge. Choose explicitly: `git config --global pull.rebase false` (merge) or `true` (rebase).
- **`git push <remote> <branch>`**: Uploads local commits to `<remote>`. Git rejects pushes (**non-fast-forward**) if someone else pushed newer commits first; fetch and integrate their commits before pushing again.
  - **Upstream / Tracking branches**: Running **`git push -u origin <branch>`** (`--set-upstream`) links your local branch to `origin/<branch>` so future `git push`, `git pull`, and `@{u}` shorthand work with no extra arguments. For an existing branch, set upstream with `git branch -u origin/<branch>`.
  - **`git branch -vv`** displays every local branch, its upstream, and cached `[ahead N, behind M]` counts (run `git fetch --all` first so those counts are fresh).
  - Delete a remote branch with `git push origin --delete <branch>`.

### 3.3 README and Repository Documentation

A root-level **`README.md`** is the front page of your GitHub repository. GitHub automatically renders it using Markdown directly beneath the file list. A strong beginner README includes: what the project does, how to install/run it, example usage, folder layout, and license or contribution notes.

### 3.4 `.gitignore`: Patterns, Precedence, and Negation

A **`.gitignore`** file tells Git which *untracked* files (logs, build artifacts, `node_modules/`, `__pycache__/`, `.env` secrets) should stay untracked and invisible to `git status`.

Git checks ignore patterns in this precedence order (highest to lowest):
1. Command-line ignore patterns (where supported).
2. `.gitignore` in the same directory or parent directories (closer files override higher ones).
3. `.git/info/exclude` (repo-specific, local only, **not** committed).
4. `core.excludesFile` (default `~/.config/git/ignore`, user-global across all repos).

Key pattern rules (from `man gitignore` and Pro Git 2.2):
- Blank lines and `#` comments are ignored (escape literal `#` or `!` with `\`).
- Standard globs work recursively: `*` matches anything except `/`; `?` matches one char except `/`; `[0-9]` matches a range; `**` matches across directories (`doc/**/*.pdf`, `**/logs`).
- Leading or middle `/` anchors the pattern relative to that `.gitignore` file (`/TODO` ignores root `TODO`, not `docs/TODO`).
- Trailing `/` matches **directories only** (`build/`).
- Prefix `!` **negates** a previous ignore rule (`*.a` followed by `!lib.a` keeps `lib.a` tracked). **Critical trap**: You *cannot* re-include a file if its parent directory is ignored (`build/` prevents `!build/keep.txt`).
- **Already-tracked files are never ignored by `.gitignore`**. Untrack them first with `git rm --cached <file>`, add the pattern to `.gitignore`, and commit.

Starter templates for dozens of languages live in GitHub's `github/gitignore` repo.

### 3.5 Issues, Pull Requests, and Forks vs Branches

- **GitHub Issues**: Track bugs, feature requests, tasks, and ideas. Supports **labels**, **milestones**, **issue types**, **assignees**, **sub-issues** (hierarchies), **issue dependencies** (blocked-by relationships), **issue artifacts**, and **Projects** boards. Reference issues with `#12`, and automatically close an issue when a PR merges by writing keywords like `Fixes #12` or `Closes #12`. Use **Discussions** instead for open-ended Q&A or announcements.
- **Pull Requests (PRs)**: Proposals to merge one branch into another with discussion, review, and checks. GitHub Docs organizes each PR into five tabs:
  1. **Conversation**: description, timeline, review comments, and merge status.
  2. **Commits**: commit-by-commit progression of the PR branch.
  3. **Checks**: CI builds, tests, and automated validations.
  4. **Files changed**: line-by-line diff for code review.
  5. **Findings**: automated review results such as code scanning alerts.
  - **Draft PRs** let you share work-in-progress early without notifying code owners or enabling the merge button until marked *Ready for review*.
  - Note: GitHub's **compare** page and **PR** page can show different diffs if the base branch moved after the PR opened, because PRs compare from the merge base while compare views the two current refs.
- **Two collaboration models**:
  1. **Shared repository model** (teams): Collaborators have push access and open PRs from topic branches inside the same repo.
  2. **Fork and pull model** (open source): External contributors **fork** the upstream repo, push to their fork, and open a cross-repo PR.
- **Forks vs Branches**: A **branch** exists inside *one* repository sharing permissions, issues, and settings. A **fork** is a *separate* repository inside a linked **repository network**, with its own branches, issues, PRs, Actions, and settings. **Security caveat**: forks in a network share Git data, so commits pushed to a fork (even after deleting the fork) may remain accessible from upstream and other forks. Removing a user's access to a private repo deletes their private GitHub forks (local clones remain).

### 3.6 Releases and Semantic Versioning (SemVer)

A **GitHub Release** packages a deployable snapshot built on top of a **Git tag** (note: tag date and release date can differ). GitHub automatically attaches downloadable ZIP and tarball source archives at that tag, supports manual or auto-generated release notes, and allows up to **1000 binary release assets** per release (each **under 2 GiB**, with no total-size or bandwidth cap).

Teams commonly name release tags using **Semantic Versioning (`vMAJOR.MINOR.PATCH`)**:
- **MAJOR** (`v2.0.0`): breaking, incompatible API or behavior changes.
- **MINOR** (`v1.3.0`): new backward-compatible features.
- **PATCH** (`v1.2.4`): backward-compatible bug fixes.

### 3.7 GitHub Pages

**GitHub Pages** hosts static sites (HTML, CSS, JS, with optional build process such as Jekyll or Actions) directly from a GitHub repository:

| Site Type | Repo Naming | Default URL | Limit |
| :--- | :--- | :--- | :--- |
| **User / Org site** | `<owner>.github.io` | `https://<owner>.github.io` | 1 per account |
| **Project site** | Any `<repo>` | `https://<owner>.github.io/<repo>` | 1 per repo |

Availability: **Public repositories** on GitHub Free (personal/org); **public and private repositories** on GitHub Pro, Team, Enterprise Cloud, and Enterprise Server. Custom domains are supported. Note: GitHub logs visitor IP addresses for security purposes on Pages sites.

## 4. Worked Examples

### Example 1: Adding a Remote, Setting Upstream, and Checking Tracking (`git 2.55.0` verified)

```bash
# Attach a remote named origin:
git remote add origin https://github.com/asha/demo-project.git
git remote -v
# origin  https://github.com/asha/demo-project.git (fetch)
# origin  https://github.com/asha/demo-project.git (push)

# First push sets upstream tracking (-u):
git push -u origin main
# branch 'main' set up to track 'origin/main'.
#  * [new branch]      main -> main

git branch -vv
# * main 3102012 [origin/main] Merge branch 'feature/header'
```

*(Note: Local test verified identical `git push -u` and `git branch -vv` output against a bare local repo path instead of `github.com`.)*

### Example 2: Practical `.gitignore` File

```gitignore
# Environment & secrets (never commit!)
.env
*.pem

# Dependencies & build output
node_modules/
__pycache__/
build/

# Logs anywhere, except one sample log
*.log
!sample.log

# Ignore root TODO only (not docs/TODO)
/TODO
```

To exclude `secret.env` *after* it was already committed once:

```bash
git rm --cached secret.env
echo "secret.env" >> .gitignore
git add .gitignore
git commit -m "Stop tracking secret.env and ignore it"
```

## 5. Visual Diagrams and Tables

### Local vs Remote Synchronization

```text
   Local Repo (.git)                        Remote (GitHub: origin)
  +----------------------------+           +-------------------------+
  | main  (editable local ref) | --push--> | main                    |
  |                            |           |                         |
  | origin/main (read-only     | <-fetch-- | main (latest on server) |
  |   remote-tracking ref)     |           +-------------------------+
  +----------------------------+
     |
     +-- git merge origin/main (combined with fetch = git pull)
```

### `git fetch` vs `git pull` vs `git pull --ff-only`

| Command | Downloads Objects? | Updates `origin/main`? | Modifies Current Branch? | Can Cause Merge Conflict? |
| :--- | :--- | :--- | :--- | :--- |
| `git fetch origin` | Yes | Yes | No | No |
| `git pull --ff-only` | Yes | Yes | Only if fast-forward | No (aborts cleanly if diverged) |
| `git pull` | Yes | Yes | Yes (merge or rebase) | Yes |

### Forks vs Branches at a Glance

| Aspect | Branch | Fork |
| :--- | :--- | :--- |
| Location | Inside the same repository | Separate repository in the network |
| Own issues / PRs / settings | No (shared) | Yes (independent) |
| Typical use | Team feature work (push access) | Open-source contributions (no push access) |

## 6. Key Commands and Rules

| Command | Purpose |
| :--- | :--- |
| `git remote -v` | List remotes and fetch/push URLs |
| `git remote add <name> <url>` | Add a remote |
| `git remote set-url <name> <url>` | Change a remote's URL |
| `git remote show <name>` | Inspect remote branches and tracking |
| `git fetch origin` | Safely download updates without merging |
| `git pull --ff-only` | Fast-forward update local branch safely |
| `git push -u origin <branch>` | Push branch and link upstream tracking |
| `git branch -vv` | Show local branches and ahead/behind counts |
| `git push origin --delete <branch>` | Delete a remote branch |

## 7. Common Mistakes and Destructive Warnings

1. **Assuming `git branch -vv` talks to GitHub**: Ahead/behind counts are *cached* locally. Run `git fetch --all` before trusting them.
2. **Expecting `.gitignore` to hide an already-tracked file**: `.gitignore` ignores *untracked* files only. Run `git rm --cached <file>` first.
3. **Trying `!dir/file.txt` after ignoring `dir/`**: Git skips descending into ignored directories, so negation inside an excluded folder has no effect. Use `dir/*` and `!dir/file.txt` instead.
4. **Assuming deleted fork commits are private**: In a GitHub fork network, Git data is shared across forks and upstream. Never push secrets to a fork!
5. **Pushing directly to a protected/shared `main` without pulling**: Leads to `rejected (non-fast-forward)`. Always sync first (`git fetch` / `git pull --ff-only`) and prefer feature branches + PRs.

## 8. Practical Exercises

1. **Simulate a remote locally**: Create a bare repo (`git init --bare -b main origin.git`), add it as `origin` to a practice repo, push with `git push -u origin main`, and inspect `git branch -vv` and `git remote show origin`.
2. **`.gitignore` drill**: Create `debug.log`, `notes.md`, and `keep.log`. Write rules ignoring `*.log` except `!keep.log`, then verify with `git status`. Next, track `accidental.tmp`, commit it, add it to `.gitignore`, observe Git still tracks edits to it, and fix it with `git rm --cached accidental.tmp`.
3. **GitHub UI lab**: Open a test repo on GitHub, add a clear `README.md`, create an Issue with a label, open a branch + Draft PR referencing `Fixes #1`, inspect all available PR tabs, mark it ready, and merge.
4. **GitHub Pages preview**: On a public test repo, add `index.html` and check how Project site URLs (`<owner>.github.io/<repo>`) differ from User site URLs (`<owner>.github.io`).

## 9. Quick Revision and Self-Test Questions

**Quick revision:**
- `origin/main` is a read-only bookmark updated on network contact; `origin` is just a default name.
- `fetch` = download only (safe); `pull` = `fetch` + `merge` (or `rebase`).
- `-u` sets upstream tracking so plain `git push`/`git pull` work afterward.
- `.gitignore` ignores untracked files only; negation cannot rescue files inside an ignored parent directory.
- Fork = separate repo in a shared network; Branch = pointer inside one repo.

**Self-test questions:**

1. Why is `git fetch` considered safer than `git pull` when checking whether teammates pushed new commits?
   Answer: `git fetch` only downloads new objects and updates remote-tracking references like `origin/main` without changing your local branch or working tree, so it cannot cause merge conflicts.
2. You add `config.local` to `.gitignore`, yet `git status` still shows `modified: config.local`. Why, and how do you fix it without deleting the file?
   Answer: `config.local` is already tracked by Git, and `.gitignore` only ignores untracked files. Run `git rm --cached config.local` and commit the removal from the index (the file remains on disk).
3. Why does `!build/output.txt` fail when `.gitignore` contains `build/` above it?
   Answer: Git does not traverse into excluded directories for performance reasons, so you cannot re-include a file inside a parent directory that is itself ignored. Ignore `build/*` instead of `build/` if you need to re-include a child file.
4. What is the maximum number of assets and individual file size allowed in a single GitHub Release?
   Answer: Up to 1000 release assets per release, with each file under 2 GiB (per GitHub Docs).
5. On GitHub Free, which repositories can publish a GitHub Pages site?
   Answer: Public repositories only. Private repositories require GitHub Pro, Team, Enterprise Cloud, or Enterprise Server.

## 10. Sources

- Pro Git v2, Chapter 2.5: Working with Remotes (`https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes`)
- Pro Git v2, Chapter 3.5: Remote Branches (`https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches`)
- Git Manual: `gitignore` (`https://git-scm.com/docs/gitignore`)
- GitHub Docs: Ignoring files (`https://docs.github.com/en/get-started/git-basics/ignoring-files`)
- GitHub Docs: About issues (`https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues`)
- GitHub Docs: Pull requests (`https://docs.github.com/en/pull-requests/reference/pull-requests`)
- GitHub Docs: Forks (`https://docs.github.com/en/pull-requests/reference/forks`)
- GitHub Docs: About releases (`https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases`)
- GitHub Docs: What is GitHub Pages? (`https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages`)
- GitHub Skills: Introduction to GitHub README (`https://raw.githubusercontent.com/skills/introduction-to-github/main/README.md`)
- Local verification: `git version 2.55.0.windows.3` using a local bare remote
