"""Validate the staged change without executing code from the proposal."""
import re
import subprocess


def git(*args):
    return subprocess.check_output(["git", *args])


def allowed(path):
    return path in {"index.html", "game.css", "DEVELOPMENT_PROGRESS.md"} or (
        re.fullmatch(r"[a-z][a-z0-9-]*\.js", path)
        and path != "playtest-worker.js"
    )


def check():
    raw = git("diff", "--cached", "--raw", "--no-renames", "-z")
    if not raw:
        return
    fields = raw.rstrip(b"\0").split(b"\0")
    if len(fields) % 2 or len(fields) > 16:
        raise SystemExit("Patch exceeds eight files")
    for entry, name in zip(fields[::2], fields[1::2]):
        old_mode, new_mode, _, _, status = entry.decode().lstrip(":").split()
        path = name.decode()
        if status != "M" or old_mode != "100644" or new_mode != "100644" or not allowed(path):
            raise SystemExit("Patch contains a disallowed file or operation")
    changes = git("diff", "--cached", "--numstat").decode().splitlines()
    try:
        sizes = [sum(map(int, row.split("\t", 2)[:2])) for row in changes]
    except ValueError:
        raise SystemExit("Binary changes require human review") from None
    if sum(sizes) > 400:
        raise SystemExit("Patch exceeds 400 changed lines")
    git("diff", "--cached", "--check")


if __name__ == "__main__":
    check()
