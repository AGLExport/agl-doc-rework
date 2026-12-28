"""List branch snapshots for the Pages build matrix."""
import hashlib
import json
import re
import subprocess
import sys


def directory(name):
    if name == "main":
        return ""
    # Keep simple names readable and reserve ~ for encoded branch names.
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,99}", name):
        name = "~" + hashlib.sha256(name.encode()).hexdigest()[:24]
    return f"branches/{name}/"


def snapshots():
    refs = subprocess.check_output(
        ["git", "for-each-ref", "--format=%(objectname) %(refname:strip=3)",
         "refs/remotes/origin/"], text=True
    )
    for line in refs.splitlines():
        sha, name = line.split(" ", 1)
        if name == "HEAD":
            continue
        if subprocess.run(["git", "cat-file", "-e", f"{sha}:mkdocs.yml"],
                          stderr=subprocess.DEVNULL).returncode:
            print(f"Skipping {name}: no mkdocs.yml", file=sys.stderr)
            continue
        yield {"name": name, "sha": sha, "path": directory(name)}


if __name__ == "__main__":
    print(json.dumps(list(snapshots())))
