#!/usr/bin/env python3
"""Say if a session folder is safe to archive. Reads only. Usage: check_folder.py <folder>

Prints one verdict line (ready / not ready / look first), then the files that matter.
A worktree is a throwaway copy: archiving can delete it, git-ignored files (.env) too.
"""
import os
import subprocess
import sys


def git(folder, *args):
    return subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True)


def check(folder):
    """Return (verdict, reason, files)."""
    if not os.path.isdir(folder):
        return "look first", "folder is gone", []
    dirs = git(folder, "rev-parse", "--absolute-git-dir", "--git-common-dir")
    if dirs.returncode != 0:
        return "look first", "no git", []
    own, common = dirs.stdout.splitlines()[:2]
    if not os.path.isabs(common):
        common = os.path.join(folder, common)
    worktree = os.path.realpath(own) != os.path.realpath(common)
    args = ["status", "--porcelain", "--untracked-files=all"]
    if worktree:
        args.append("--ignored=traditional")
    status = git(folder, *args)
    if status.returncode != 0:
        return "look first", "git could not read the folder", []
    lines = status.stdout.splitlines()
    ignored = [line[3:] for line in lines if line.startswith("!! ")]
    unsaved = [line[3:] for line in lines if not line.startswith("!! ")]
    if unsaved:
        return "not ready", "unsaved changes", unsaved + ignored
    if ignored:
        return "not ready", "ignored files that archiving can delete", ignored
    return "ready", "nothing to lose", []


def main():
    if len(sys.argv) != 2:
        print("usage: check_folder.py <folder>")
        return 2
    verdict, reason, files = check(sys.argv[1])
    print(f"{verdict}: {reason}")
    for name in files[:20]:
        print(f"  {name}")
    if len(files) > 20:
        print(f"  and {len(files) - 20} more")
    return 0


if __name__ == "__main__":
    sys.exit(main())
