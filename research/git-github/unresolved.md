# Unresolved Items and Verification Boundaries

Items listed below could not be fully verified via static documentation fetches or local offline `git` tests and should be checked interactively during QA or by the learner on GitHub.

## 1. Interactive GitHub Web UI Flows (Not Tested Offline)
- **Creating a new repository in the GitHub UI**: Exact button labels, default branch prompt, README/`.gitignore`/license starter dropdowns, and visibility toggles were not visually exercised in a browser session.
- **GitHub Skills interactive exercise ("Introduction to GitHub")**: We fetched and read `README.md` from `https://raw.githubusercontent.com/skills/introduction-to-github/main/README.md`, which describes the 4-step workflow (branch, commit, open PR, merge PR), but did not execute the live template copy or Actions bot workflow on an authenticated GitHub account.
- **Pull Request UI tabs**: GitHub Docs (`https://docs.github.com/en/pull-requests/reference/pull-requests`) currently documents five tabs: `Conversation`, `Commits`, `Checks`, `Files changed`, and `Findings`. Some repositories without code scanning enabled may hide or omit `Findings`; verify appearance in a live repo during QA.
- **GitHub Pages deployment UI**: Deploying a static site via Settings -> Pages (branch source vs GitHub Actions workflow) and verifying propagation time or custom domain DNS records requires a live repository. Note that GitHub Docs states Pages is available on public repos with GitHub Free and on private repos only with Pro/Team/Enterprise plans.
- **GitHub Releases web UI**: Creating a release, attaching binary assets (limit: up to 1000 assets per release, under 2 GiB each), and clicking auto-generated release notes were verified against docs only, not performed live.
- **GitHub Authentication flows (HTTPS Personal Access Tokens vs SSH keys vs GitHub CLI `gh auth login`)**: We did not test live push/pull authentication against `github.com`. Remote push/fetch/pull examples were verified against a local bare repository instead.

## 2. Docs Redirects and Older vs Newer Git Terminology
- **Pro Git Book v2 terminology lag**: Many Pro Git v2 chapters still show `master` as the default branch and `git checkout` / `git reset HEAD <file>` in older examples, although newer inline notes in Pro Git mention `init.defaultBranch main` (Git 2.28+), `git switch` / `git restore` (Git 2.23+), and `git stash push`. Our chapters teach modern `main`, `git switch`, `git restore`, and `git stash push` while briefly explaining legacy equivalents learners will encounter online.
- **Redirected GitHub Docs URLs**:
  - Requested `about-pull-requests` redirected (`HTTP 200` after `-L`) to `https://docs.github.com/en/pull-requests/reference/pull-requests`.
  - Requested `about-github-pages` redirected (`HTTP 200` after `-L`) to `https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages`.
  - Requested `about-forks` redirected (`HTTP 200` after `-L`) to `https://docs.github.com/en/pull-requests/reference/forks`.
- **SHA-1 vs SHA-256 note**: Pro Git v2 chapters describe 40-character SHA-1 hashes. Modern Git also supports experimental/optional SHA-256 object format repositories, which is out of scope for beginner chapters and only noted here as a boundary; verify if Study Hub later adds an internals module.

## 3. Items Not Tested Locally
- **`git filter-repo` for purging leaked secrets**: GitHub and the Git community generally recommend `git filter-repo` (third-party tool) over legacy `git filter-branch` (which Pro Git v2 chapter 10.7 still shows). We did not check whether `git-filter-repo` is installed locally, so Chapter 05 emphasizes rotating/revoking leaked secrets immediately and notes history rewriting conceptually with a pointer to official guidance rather than giving unverified `git filter-repo` flags.
- **OS-specific installers**: Linux (`dnf`/`apt`), macOS (Xcode Command Line Tools / installer), and Windows (Git for Windows) install commands were confirmed against Pro Git v2 (`Getting-Started-Installing-Git`), not executed on Linux/macOS machines. Local testing ran on Windows with `git version 2.55.0.windows.3`.
