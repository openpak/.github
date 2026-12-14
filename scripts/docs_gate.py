"""Check Git pushes and pull requests without executing files from the change."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def published(sha):
    url = f"https://api.github.com/repos/openpak/docs/compare/{sha}...main"
    args = ["curl", "-fsS", "--max-time", "25"]
    # Keep authentication out of process arguments and CalledProcessError.
    headers = b""
    if token := os.getenv("GH_TOKEN"):
        args += ["--header", "@-"]
        headers = f"Authorization: Bearer {token}\n".encode()

    def fetch(endpoint):
        return json.loads(subprocess.check_output([*args, endpoint], input=headers))

    result = fetch(url)
    return result["status"] in ("ahead", "identical") and any(
        f["filename"].startswith("docs/") for f in fetch(
            f"https://api.github.com/repos/openpak/docs/commits/{sha}"
        )["files"]
    )


def document(path):
    return path.endswith((".md", ".mdx", ".rst", ".adoc")) or path in (
        "docs/assets/setup.json", "docs/contributors/ports.md"
    )


def check(files, text, pr=False):
    if not pr and files and all(map(document, files)):
        return
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    for line in text.splitlines():
        if not line.startswith("Docs: "):
            continue
        value = line[6:].strip()
        if value.startswith("local ") and value[6:] in files and document(value[6:]):
            return
        if re.fullmatch(r"none - [^<>\n]{16,}", value) and len(value.split()) >= 6:
            return
        match = re.fullmatch(r"openpak/docs@([0-9a-f]{7,40})", value)
        if match and published(match[1]):
            return
    raise ValueError("Add Docs: local <changed Markdown path>, Docs: openpak/docs@<SHA>, "
                     "or Docs: none - <specific reason>. See https://docs.openpak.org/contributors/conventions/")


def review(base, head, body=None):
    if not base.strip("0"):
        # New branch. Compare with the default branch where available.
        default = "refs/remotes/origin/HEAD"
        try:
            base = git("merge-base", default, head)
            if base == head:
                return
        except subprocess.CalledProcessError:
            base = None
    if base:
        files = git("diff", "--name-only", "--no-renames", base, head).splitlines()
        commits = base + ".." + head
    else:
        files = git("ls-tree", "-r", "--name-only", head).splitlines()
        commits = head
    if files or body is not None:
        check(files, body if body is not None else git("log", "-n", "100", "--format=%B", commits),
              body is not None)


def main():
    if len(sys.argv) == 1:
        for line in sys.stdin:
            _, head, remote, base = line.split()
            if remote.startswith("refs/heads/") and head.strip("0"):
                review(base, head)
        return
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    if "pull_request" in event:
        pr = event["pull_request"]
        head = pr["head"]["sha"]
        review(git("merge-base", pr["base"]["sha"], head), head, pr["body"] or "")
    elif not event.get("deleted"):
        review(event["before"], event["after"])


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        sys.exit(str(exc))
