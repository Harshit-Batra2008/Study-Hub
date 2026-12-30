# Git and GitHub Syllabus Checklist

Status legend:
- `Not started`: No notes drafted yet.
- `Notes drafted`: Primary sources inspected and chapter drafted; pending independent QA review.
- `Verified`: QA-checked against primary sources and executed commands.
- `Published`: Integrated and live in Study Hub UI.

Note: Do not mark items `Verified` or `Published` during authoring. That transition belongs to the QA reviewer.

## Chapter 01: Foundations and Setup (`content/git-github/01-foundations-and-setup.md`)

| Syllabus Topic | Status | Target Chapter |
| :--- | :--- | :--- |
| What version control is and why it exists | Verified | `01-foundations-and-setup.md` |
| Local VCS vs Centralized VCS vs Distributed VCS | Verified | `01-foundations-and-setup.md` |
| Git vs GitHub distinction | Verified | `01-foundations-and-setup.md` |
| Snapshots vs deltas storage model | Verified | `01-foundations-and-setup.md` |
| Checksums (SHA-1) and local-first operations | Verified | `01-foundations-and-setup.md` |
| Three states and three trees/areas (working directory, staging area/index, `.git` repository) | Verified | `01-foundations-and-setup.md` |
| Installing Git (Linux, macOS, Windows) | Verified | `01-foundations-and-setup.md` |
| `git config` scopes (`--system`, `--global`, `--local`) and precedence | Verified | `01-foundations-and-setup.md` |
| Identity setup (`user.name`, `user.email`) and `core.editor` | Verified | `01-foundations-and-setup.md` |
| Default branch configuration (`init.defaultBranch main`) and inspecting config | Verified | `01-foundations-and-setup.md` |
| Terminal setup and first GitHub repository setup | Verified | `01-foundations-and-setup.md` |

## Chapter 02: Core Commands (`content/git-github/02-core-commands.md`)

| Syllabus Topic | Status | Target Chapter |
| :--- | :--- | :--- |
| `git init` (new local repo and `-b main`) | Verified | `02-core-commands.md` |
| `git clone` (HTTPS/SSH, custom folder name, full history copy) | Verified | `02-core-commands.md` |
| `git status` and short status (`-s`) two-column format | Verified | `02-core-commands.md` |
| `git add` (files, directories, staging snapshot timing, re-staging edits) | Verified | `02-core-commands.md` |
| `git commit` (editor, `-m`, `-v`, `-a`, `--amend` caveat) | Verified | `02-core-commands.md` |
| `git log` (formatting, `--oneline`, `--graph`, `--stat`, `-p`, limiting filters) | Verified | `02-core-commands.md` |
| `git diff` vs `git diff --staged` (`--cached`) | Verified | `02-core-commands.md` |
| `git restore` (discard working tree edits vs `--staged` unstaging) | Verified | `02-core-commands.md` |
| `git reset` (`--soft`, `--mixed`, `--hard`, and path-level reset) | Verified | `02-core-commands.md` |
| `git rm` (working tree + index, `-f`, and `--cached` untracking) | Verified | `02-core-commands.md` |
| `git mv` (implicit rename detection vs `mv` + `rm` + `add`) | Verified | `02-core-commands.md` |

## Chapter 03: Branches and Merging (`content/git-github/03-branches-and-merging.md`)

| Syllabus Topic | Status | Target Chapter |
| :--- | :--- | :--- |
| How branches work internally (lightweight movable pointer to commit) | Verified | `03-branches-and-merging.md` |
| `HEAD` pointer and commit parent links | Verified | `03-branches-and-merging.md` |
| Creating, listing, inspecting branches (`git branch`, `-v`, `--merged`, `--no-merged`) | Verified | `03-branches-and-merging.md` |
| Switching branches (`git switch`, `-c`, `-`, and legacy `git checkout`) | Verified | `03-branches-and-merging.md` |
| Renaming branches (`git branch -m` / `--move`, including `master` to `main` caveats) | Verified | `03-branches-and-merging.md` |
| Deleting branches (`-d` safe vs `-D` forced) | Verified | `03-branches-and-merging.md` |
| Fast-forward merge vs 3-way merge commit | Verified | `03-branches-and-merging.md` |
| Merge conflict anatomy (`<<<<<<<`, `=======`, `>>>>>>>`) | Verified | `03-branches-and-merging.md` |
| Step-by-step conflict resolution and `git merge --abort` | Verified | `03-branches-and-merging.md` |

## Chapter 04: Remotes and GitHub (`content/git-github/04-remotes-and-github.md`)

| Syllabus Topic | Status | Target Chapter |
| :--- | :--- | :--- |
| `git remote` (`-v`, `add`, `show`, `rename`, `remove`, `set-url`) | Verified | `04-remotes-and-github.md` |
| Remote-tracking branches (`origin/main`) and why `origin` is not special | Verified | `04-remotes-and-github.md` |
| `git fetch` vs `git pull` (and `pull.rebase` / `--ff-only`) | Verified | `04-remotes-and-github.md` |
| `git push` and non-fast-forward rejection | Verified | `04-remotes-and-github.md` |
| Upstream/tracking branches (`-u`, `--set-upstream-to`, `git branch -vv`, `@{u}`) | Verified | `04-remotes-and-github.md` |
| GitHub README and repository documentation basics | Verified | `04-remotes-and-github.md` |
| `.gitignore` pattern rules, negation (`!`), global ignore, `.git/info/exclude`, untracking tracked files | Verified | `04-remotes-and-github.md` |
| GitHub Issues (labels, milestones, sub-issues, dependencies, auto-closing keywords) | Verified | `04-remotes-and-github.md` |
| Pull Requests (tabs, draft PRs, shared-repo vs fork-and-pull model) | Verified | `04-remotes-and-github.md` |
| Forks vs Branches (separate repo, visibility, permissions, network caveats) | Verified | `04-remotes-and-github.md` |
| Releases and SemVer tags (release assets, archives, quotas) | Verified | `04-remotes-and-github.md` |
| GitHub Pages (user/org vs project sites, plan availability, custom domains) | Verified | `04-remotes-and-github.md` |

## Chapter 05: Workflows and Recovery (`content/git-github/05-workflows-and-recovery.md`)

| Syllabus Topic | Status | Target Chapter |
| :--- | :--- | :--- |
| Starting a brand-new project locally and connecting to GitHub | Verified | `05-workflows-and-recovery.md` |
| Uploading an existing project (including `remote origin already exists` fix) | Verified | `05-workflows-and-recovery.md` |
| Multi-feature branching workflow (isolated topic branches + hotfix) | Verified | `05-workflows-and-recovery.md` |
| Collaborating with a teammate (fetch, rebase/merge, PR review, sync) | Verified | `05-workflows-and-recovery.md` |
| Merge conflict recovery workflow | Verified | `05-workflows-and-recovery.md` |
| Recovering mistakes with `git restore`, `git revert`, and `git reflog` | Verified | `05-workflows-and-recovery.md` |
| `.gitignore` secrets rule (and what to do if a secret was already committed) | Verified | `05-workflows-and-recovery.md` |

## Chapter 06: Advanced Foundations and Cheat Sheet (`content/git-github/06-advanced-foundations-and-cheatsheet.md`)

| Syllabus Topic | Status | Target Chapter |
| :--- | :--- | :--- |
| `git rebase` vs `git merge` and `--onto` concept | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| The Golden Rule of Rebasing and recovering via `patch-id` / `git pull --rebase` | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| `git cherry-pick` (usage, flags, conflict handling) | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| `git stash` (`push`, `list`, `apply`, `pop`, `drop`, `--index`, `-u`, `-a`, `branch`) | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| `git clean` dry-run (`-n -d`) and destructive warnings | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| Lightweight vs annotated tags (`git tag`, `git show`, pushing and deleting tags) | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| `HEAD` and detached `HEAD` state (causes, risks, recovery) | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| Commit history hygiene (atomic commits, messages, amending only local commits) | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| Complete command reference table | Verified | `06-advanced-foundations-and-cheatsheet.md` |
| Practical hands-on lab exercises | Verified | `06-advanced-foundations-and-cheatsheet.md` |


## Technical Review Sign-Off

- **Date:** 2026-12-30
- **Reviewer:** Independent Technical & QA Reviewer (Agents 6 & 8)
- **Result:** **PASS** (6 chapters, 60 syllabus topics verified, 0 blocking issues)
- **Checks completed:**
  - Confirmed all 6 chapter files exist with substantial depth (236 to 273 lines, 2,354 to 2,807 words each), 0 em-dashes (`U+2014`), 0 en-dashes (`U+2013`), 0 unclosed code fences, 0 broken relative links, and 0 placeholder stubs (`TODO` hits in Chapter 04 are `.gitignore` pattern examples).
  - Confirmed strict 10-part template adherence across all 6 chapters (`## 1. Introduction` through `## 10. Sources`), each with 5 self-test questions using `Answer:`.
  - Cross-checked all 31 chapter source URLs against `research/git-github/sources.md` (100% match); verified `unresolved.md` discloses offline/UI boundaries honestly (no overclaims).
  - Verified destructive warnings for `git reset --hard`, `git rm` vs `git rm --cached`, `git push --force`, `git rebase` (Golden Rule), `git clean -n -d` / `-fdx`, `git restore <file>`, `git branch -D`, `git commit --amend`, and `.git/` deletion.
  - Spot-checked modern Git CLI behavior locally against `git version 2.55.0.windows.3` in a temporary repo (deleted afterward): `status` pre-initial-commit hint, duplicate `remote add` exit 3, unmerged `branch -d` message, `'ort'` merge strategy, `reset --soft`/`--mixed`, `restore --staged`/`restore`, `rm --cached`, `revert`, `clean -n -d`, and `cherry-pick` + `rebase` skipped-commit warning. Verified GitHub Releases quotas (1,000 assets, under 2 GiB each, no total-size/bandwidth cap) via web search.
  - Confirmed no stray `.git` directory exists anywhere inside `content/`.
- **Non-blocking note:** Bash examples using `&&` assume Git Bash (as recommended in Chapter 01); interactive GitHub Web UI, live push auth, and `git filter-repo` remain documented in `unresolved.md` as out-of-band checks.
