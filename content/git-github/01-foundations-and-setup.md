# Chapter 01: Foundations and First-Time Setup

## 1. Introduction

Every developer eventually runs into the `final_project_v2_REAL_FINAL_backup.zip` problem. You edit a working file, break something subtle an hour later, and realize you can no longer recall exactly what changed, when it broke, or which folder holds the last good copy. When a second person edits the same folder, copying files over email or chat quickly becomes chaotic.

**Git** solves this problem on your machine by recording clean, recoverable snapshots of your project over time. **GitHub** builds on top of Git to host repositories online, back them up off your laptop, and add collaboration features like pull requests, issues, releases, and static site hosting.

By the end of this chapter you will be able to:
- Explain why version control exists and distinguish Local, Centralized, and Distributed VCS models.
- Separate Git (the local tool) from GitHub (the hosted platform).
- Describe Git's snapshot storage model, SHA-1 integrity checks, and the Three Trees mental model.
- Install Git, verify your terminal environment, configure your identity and default branch, and prepare your first GitHub repository.

## 2. Prerequisites

- Comfort opening a terminal (`Git Bash` or PowerShell on Windows, Terminal on macOS or Linux) and running basic navigation commands (`pwd`, `ls`, `cd`, `mkdir`).
- A plain-text code editor (for example, VS Code, Notepad++, Vim, or Emacs).
- An internet connection and a free GitHub account for the final repository setup section.

## 3. Core Explanation

### 3.1 What Version Control Is (and the Three Generations)

A **Version Control System (VCS)** records changes to a file or set of files over time so that you can recall any specific version later, inspect who changed a line and when, compare two states, and recover cleanly from mistakes. Although developers use VCS primarily for source code, it works on nearly any project text or asset.

Version control evolved through three main models:

1. **Local VCS**: Developers started by copying folders manually (often with timestamps), which is error-prone. Early tools like **RCS** replaced manual copying with a local database storing patch sets (differences between versions) on one computer.
   - *Limitation*: It offers no built-in collaboration and stores history in one place.
2. **Centralized VCS (CVCS)**: Tools such as **CVS**, **Subversion (SVN)**, and **Perforce** moved the versioned database to a single central server. Clients check out files from that server.
   - *Advantage*: Teams gain visibility and central access control.
   - *Limitation*: The server is a **single point of failure**. If the server goes down, nobody can save commits or collaborate; if its disk fails without backups, the entire project history is lost.
3. **Distributed VCS (DVCS)**: Tools such as **Git**, **Mercurial**, and **Darcs** eliminate the single-snapshot client model. Every client mirrors the **entire repository, including its full commit history**.
   - *Advantage*: Every clone acts as a full backup. You can commit, inspect history, diff versions, and switch branches offline at local disk speed, and you can collaborate with multiple remotes simultaneously.

### 3.2 Git vs GitHub

Beginners often treat "Git" and "GitHub" as synonyms. They are different layers of the same workflow:

- **Git** is free, open-source **command-line software** installed on your computer. It manages local history inside a hidden `.git` folder. You can use Git completely offline without ever creating a GitHub account.
- **GitHub** is a **web hosting platform** built around Git repositories (similar in category to GitLab or Bitbucket). It stores remote copies of your repos and adds web-based collaboration tools: README rendering, Issues, Pull Requests, code review comments, Releases, CI automation (Actions), and GitHub Pages.

### 3.3 Why Git Feels Different: Snapshots, Local Speed, and Integrity

Git has four core design principles that explain nearly every command you will learn later:

1. **Snapshots, Not Deltas**: Older VCS tools conceptually store a base file plus a list of line-by-line differences ("deltas") over time. Git conceptually stores a **stream of full project snapshots**. Each time you commit, Git records the state of all tracked files at that moment; if a file did not change since the last commit, Git stores only a lightweight link to the previous identical copy rather than duplicating it.
2. **Nearly Every Operation Is Local**: Commands like `git log`, `git diff`, `git status`, and `git commit` read and write only your local disk. No network call is needed until you explicitly push, pull, or fetch from a remote.
3. **Content Integrity via Checksums**: Git checksums every stored object using a 40-character hexadecimal **SHA-1 hash** (for example, `24b9da6552252987aa493b52f8696cd6d3b00373`). Git references stored data by hash, not filename, so silent file corruption or tampering cannot pass unnoticed. (Modern Git also offers optional SHA-256 repositories, though standard repos default to SHA-1.)
4. **Git Generally Only Adds Data**: Most Git commands append new objects to the database rather than erasing old ones. Once work is committed, it is hard to lose completely. Uncommitted edits in your working directory, however, *can* be overwritten permanently.

### 3.4 The Three Areas (and Three File States)

The single most useful mental model in Git connects **three locations** on your computer to **three states** a tracked file can occupy:

- **Working Tree (Working Directory)**: The ordinary files unpacked on your disk where you edit code. When you edit a tracked file here without staging it, its state is **modified**.
- **Staging Area (Index)**: A file inside `.git/` that acts as a draft manifest for your *next* commit. Running `git add` copies the current version of a file into the staging area, making it **staged**.
- **Git Directory (`.git/` Repository)**: The permanent object database and metadata folder storing all snapshots (commits), branches, tags, and config. Running `git commit` writes the staged snapshot permanently into `.git/`, making it **committed**.

New files that were neither in the last commit nor added to the staging area are **untracked** until you explicitly stage them with `git add` (or hide them with `.gitignore`).

### 3.5 Installing Git and Setting Up Your Terminal

Verify whether Git is already installed by running:

```bash
git --version
```

If Git is missing or outdated:
- **Linux (Debian/Ubuntu)**: `sudo apt install git-all` (or `git` for the minimal package).
- **Linux (Fedora/RHEL)**: `sudo dnf install git-all`.
- **macOS**: Run `git --version` to trigger the Xcode Command Line Tools prompt, or download the installer from `https://git-scm.com/download/mac`.
- **Windows**: Install **Git for Windows** from `https://git-scm.com/download/win` (includes **Git Bash**, a POSIX-like shell matching Linux/macOS tutorials). Community Chocolatey users can also install the Git package. On Windows, you can run Git from either **Git Bash** (recommended when following Unix-style commands) or **PowerShell**.

### 3.6 First-Time Configuration (`git config`)

Git reads configuration variables from three cascading scopes. More specific scopes override broader ones:

1. `--system` (`[path]/etc/gitconfig`, plus `C:\ProgramData\Git\config` on modern Git for Windows): Applies to every user on the computer. Requires administrator privileges to edit.
2. `--global` (`~/.gitconfig` or `~/.config/git/config`; on Windows `$HOME\.gitconfig`, usually `C:\Users\<You>\.gitconfig`): Applies to all repositories owned by your user account.
3. `--local` (`.git/config` inside the current repository): Applies only to that single repository. This is the default when you omit a scope flag inside a repo.

Set your identity first because Git bakes your name and email immutably into every commit you create:

```bash
git config --global user.name "Your Full Name"
git config --global user.email "you@example.com"
```

Next, set your default branch name for new repositories (supported since Git 2.28; aligns with GitHub's `main` convention):

```bash
git config --global init.defaultBranch main
```

Optionally configure your commit message editor so Git does not drop you unexpectedly into Vim if you prefer another tool:

```bash
# VS Code (waits until you close the commit tab)
git config --global core.editor "code --wait"

# Windows Notepad++ example from Pro Git
git config --global core.editor "'C:/Program Files/Notepad++/notepad++.exe' -multiInst -notabbar -nosession -noPlugin"
```

### 3.7 Setting Up Your First GitHub Repository

After verifying local Git, prepare a clean remote home on GitHub:
1. Sign in to GitHub and choose **New repository**.
2. Give it a concise lowercase name with hyphens (for example, `study-notes`).
3. Choose visibility (**Public** for open portfolios/GitHub Pages on Free plans; **Private** for personal drafts).
4. Notice the starter checkboxes (README, `.gitignore`, license):
   - If starting **fresh on GitHub** to clone down, adding a README and `.gitignore` is convenient.
   - If you already have a **local Git repo** you plan to push up, leave the GitHub repo **empty** so you do not start with two unrelated initial commits.
5. Copy the HTTPS URL (`https://github.com/<user>/<repo>.git`) or SSH URL (`git@github.com:<user>/<repo>.git`).

Note: GitHub does not accept your normal account password for HTTPS Git pushes; you will authenticate using a Personal Access Token (managed via Git Credential Manager), GitHub CLI (`gh auth login`), or an SSH key pair.

## 4. Worked Examples

### Example 1: First-Time Setup and Inspection

This session checks the installed version, applies global settings, and confirms *which file* supplied each setting using `--show-origin`:

```bash
git --version
# Sample verified Windows output: git version 2.55.0.windows.3

git config --global user.name "Asha Rao"
git config --global user.email "asha@example.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"

git config --list --show-origin
```

Illustrative output from `--list --show-origin`:

```text
file:C:/Program Files/Git/etc/gitconfig   diff.astextplain.textconv=astextplain
file:C:/Users/Asha/.gitconfig             user.name=Asha Rao
file:C:/Users/Asha/.gitconfig             user.email=asha@example.com
file:C:/Users/Asha/.gitconfig             init.defaultbranch=main
file:C:/Users/Asha/.gitconfig             core.editor=code --wait
```

Notice that Git reads the same key multiple times if set in more than one scope and uses the **last** (most specific) value it reads.

### Example 2: Overriding Identity for One Work Repository

If you use a personal email globally (`--global`) but need a university or work email inside one folder:

```bash
cd my-work-repo
git config user.email "asha.rao@company.example"
git config --show-origin user.email
# file:.git/config    asha.rao@company.example
```

Every other repository on your machine keeps `asha@example.com`.

## 5. Visual Diagrams and Tables

### The Three Areas Workflow

```text
  +--------------------+    git add    +--------------------+   git commit   +--------------------+
  |   Working Tree     | ------------> |    Staging Area    | -------------> |   .git Directory   |
  |  (files on disk)   |               |      (index)       |                |  (commit history)  |
  +--------------------+               +--------------------+                +--------------------+
            ^                                    |                                     |
            |       git restore <file>           |      git restore --staged <file>    |
            +------------------------------------+-------------------------------------+
                         (discard edits)                      (unstage)
```

### Snapshots vs Deltas

```text
Delta-based VCS:     File A -> +delta1 -> +delta2 -> +delta3
Snapshot-based Git:  Commit 1: [A v1, B v1, C v1]
                     Commit 2: [A v1*, B v2, C v1*]   (* = link to stored v1 blob)
                     Commit 3: [A v2, B v2*, C v1*]
```

### Configuration Scope Precedence

| Scope Flag | Typical File Path | Applies To | Overrides |
| :--- | :--- | :--- | :--- |
| `--system` | `/etc/gitconfig` (Windows: Git install `etc/gitconfig`) | All users, all repos | Built-in defaults |
| `--global` | `~/.gitconfig` or `~/.config/git/config` | Current user, all repos | `--system` |
| `--local` (default) | `.git/config` inside repo | Current repo only | `--global` and `--system` |

## 6. Key Commands and Rules

| Command | Purpose |
| :--- | :--- |
| `git --version` | Verify Git is installed and inspect version |
| `git config --global user.name "Name"` | Set global commit author name |
| `git config --global user.email "mail"` | Set global commit author email |
| `git config --global init.defaultBranch main` | Use `main` as default branch on `git init` |
| `git config --global core.editor "<cmd>"` | Choose default editor for commit messages |
| `git config --list --show-origin` | Print all active settings and their source files |
| `git config <key>` | Check the final resolved value of a single key |
| `git help <command>` / `git <command> -h` | Open full manual or compact usage summary |

**Core rules to remember:**
- Configure `user.name` and `user.email` *before* your first commit.
- Think of Git as local-first snapshots; GitHub is a remote host for collaboration and backup.
- Prefer `--local` whenever one repository needs a different email or setting.

## 7. Common Mistakes and Destructive Warnings

1. **Expecting `user.email` changes to rewrite old commits**: Your name and email are baked immutably into each commit object. Changing `git config` only affects *future* commits.
2. **Committing with a private or placeholder email unintentionally**: If you push to a public GitHub repo, anyone can read the email recorded in `git log`. GitHub offers a `noreply` email address in account settings if you want privacy.
3. **Leaving `core.editor` unconfigured on Windows/CLI**: When `git commit` opens Vim unexpectedly, beginners sometimes force-close the terminal, leaving a stale editor or aborted commit. Set `core.editor` to an editor you know (or learn `:wq` to save/quit Vim and `:q!` to quit without saving).
4. **Confusing `.git/` deletion with "untracking a file"**: Never delete the hidden `.git` folder unless you intentionally want to destroy the entire local commit history, branches, stashes, and remotes of that project.
5. **Initializing a GitHub repo *with* a README before pushing an existing local repo**: Creating files on GitHub creates a separate commit history that collides with your local repo on the first push. Leave the remote empty when uploading an existing project.

## 8. Practical Exercises

1. **Verify and configure**: Run `git --version`, set your `user.name`, `user.email`, and `init.defaultBranch main` globally, then run `git config --list --show-origin` and identify which lines came from your user config file versus system config.
2. **Test editor launching**: Run `git config core.editor` to check your configured editor. Ensure you know how to save and exit it cleanly.
3. **Scope override drill**: Create a temporary folder, run `git init`, set a local `user.email` (`test@example.com`), confirm `git config user.email` returns `test@example.com` inside that folder and your global email outside it, then delete the temporary folder.
4. **GitHub readiness check**: Verify you can log in to GitHub and inspect the difference between the HTTPS URL and SSH URL shown on a repository's **Code** button.

## 9. Quick Revision and Self-Test Questions

**Quick revision:**
- DVCS gives every developer a full history backup and instant offline operations.
- Git = local VCS tool; GitHub = hosted Git service plus collaboration tools.
- Snapshots (not deltas), SHA-1 checksums, local-first execution, and add-only storage define Git.
- Every file moves between Working Tree, Staging Area (index), and `.git` Repository.
- Config precedence runs `--system` < `--global` < `--local`.

**Self-test questions:**

1. Why does a Centralized VCS like Subversion have a single point of failure that Git avoids?
   Answer: In a CVCS, all versioned history lives on one central server, so downtime stops commits and disk loss risks total history loss. In Git (a DVCS), every clone contains the full history, enabling offline commits and acting as a full backup.
2. Does Git duplicate every unchanged file on disk inside every commit snapshot?
   Answer: No. Conceptually each commit is a full snapshot, but for efficiency Git stores a link to the previously stored identical blob whenever a file has not changed.
3. You set `user.email` globally to `a@example.com` and locally in one repo to `b@example.com`. Which email goes into commits inside that repo?
   Answer: `b@example.com`, because `--local` (`.git/config`) overrides `--global`.
4. What is the difference between a **modified** file and a **staged** file?
   Answer: A modified file has changes in the working tree that have not yet been copied into the staging area (index). A staged file has been marked via `git add` so its current snapshot is included in the next commit.
5. Which command configures `git init` (Git 2.28+) to name the initial branch `main`?
   Answer: `git config --global init.defaultBranch main`.

## 10. Sources

- Pro Git v2, Chapter 1.1: About Version Control (`https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control`)
- Pro Git v2, Chapter 1.3: What is Git? (`https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F`)
- Pro Git v2, Chapter 1.5: Installing Git (`https://git-scm.com/book/en/v2/Getting-Started-Installing-Git`)
- Pro Git v2, Chapter 1.6: First-Time Git Setup (`https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup`)
- Local verification: `git version 2.55.0.windows.3` on Windows
