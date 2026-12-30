# Linux & Terminal Study Notes (Developer Essentials - P1)

> Status: Hosted on Study Hub. Pair with **Linux Journey**, **Linux Foundation LFS101**, and **MIT Missing Semester**.

## Overview
- **Covers**: Filesystem layout, core commands, pipes & redirection, permissions, processes, searching, and SSH basics.
- **Why it matters**: Servers, Docker containers, CI pipelines, and most developer toolchains run in POSIX/Linux shells.
- **Prerequisites**: None (works on Linux, macOS, WSL, or Git Bash).
- **Outcomes**: Navigate efficiently, compose commands with pipes, fix permission errors, and inspect running processes.

## 1. Key Directories
- `/` : Root directory.
- `/home/<user>` (shortcut `~`) : User files and configs.
- `/etc` : System configuration files.
- `/var/log` : Log files.
- `/tmp` : Temporary files cleared on reboot.
- `/usr/bin` : Installed user executables.

## 2. Everyday Commands

| Category | Commands |
| :--- | :--- |
| Navigate & list | `pwd`, `ls -la`, `cd ..`, `cd -` |
| Files & dirs | `mkdir -p a/b`, `cp -r src dst`, `mv old new`, `rm file` (careful with `rm -r`!) |
| Read files | `cat`, `less`, `head -n 20`, `tail -f app.log`, `wc -l` |
| Search text/files | `grep -rn "pattern" .`, `find . -name "*.py"` |
| Processes & disk | `ps aux`, `top` / `htop`, `kill <pid>`, `du -sh *`, `df -h` |
| Network | `curl -sI https://example.com`, `ping -c 3 host`, `ssh user@host` |
| Help | `man ls`, `ls --help`, `which python3` |

## 3. Pipes & Redirection
- `cmd1 | cmd2` : Send stdout of `cmd1` as stdin of `cmd2`.
- `cmd > out.txt` : Overwrite `out.txt` with stdout.
- `cmd >> out.txt` : Append stdout to `out.txt`.
- `cmd 2>&1` : Redirect stderr (`2`) into stdout (`1`).
- Example: `grep -rn "TODO" src/ | wc -l` counts TODO lines.
- Chain safely: `cmd1 && cmd2` runs `cmd2` only if `cmd1` exits with status `0`.

## 4. Permissions (`rwx`)
Output example: `-rwxr-xr--` -> owner `rwx` (7), group `r-x` (5), others `r--` (4).
- `r` = 4 (read), `w` = 2 (write), `x` = 1 (execute / enter directory).
- Make a script executable: `chmod +x deploy.sh`.
- Private SSH key: `chmod 600 ~/.ssh/id_ed25519`.
- Change owner: `chown user:group file`.
- **Avoid `chmod 777`** except rare throwaway tests; grant least privilege.

## 5. Troubleshooting Tips
- `Permission denied` -> Check `ls -la` and executable bit (`+x`), not blind `sudo`.
- `command not found` -> Check `echo $PATH` and `which <tool>`.
- Spaces in filenames -> Always wrap paths in double quotes: `cd "my folder"`.

## 6. Quick Self-Check Questions
1. What numeric mode equals `rwxr-xr-x`?
   - Answer: `755` (owner 4+2+1=7, group 4+1=5, others 4+1=5).
2. Difference between `>` and `>>`?
   - Answer: `>` overwrites the file; `>>` appends to the end.
3. How do you find the line where a previous command failed in a chain?
   - Answer: Inspect exit status immediately with `echo $?` (0 means success).

## External Resources
- Linux Journey (LabEx): https://labex.io/linuxjourney
- Introduction to Linux (LFS101): https://training.linuxfoundation.org/courses/introduction-to-linux/
- MIT Missing Semester: https://missing.csail.mit.edu/
