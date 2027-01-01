#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Marc Hoffmann (b14ckyy)
#
# Kite Ground Control — release text of one automatic build
#
#   nightly-notes.py --source <clone> --version <v> --sha <commit> --date <YYYY-MM-DD> [--since <commit>]
#                    [--repo <owner/name>] [--branch <name>] [--kind nightly|prerelease]
#
# Prints the header and the pull requests merged into the built branch since the previous build of the
# same kind (--since, a short hash is enough). Without it, or when that commit is not part of the
# history any more, the newest merges stand in. --source is a full clone of the source repository.
# --kind picks the wording: a nightly of the development branch, or a build of the release line.

import argparse
import re
import subprocess
import sys

FALLBACK_MERGES = 10
PR_SUBJECT = re.compile(r"Merge pull request #(\d+) from \S+")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--version", required=True)
    ap.add_argument("--sha", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--since")
    ap.add_argument("--repo", default="b14ckyy/Kite-GC")
    ap.add_argument("--branch", default="development")
    ap.add_argument("--kind", choices=("nightly", "prerelease"), default="nightly")
    a = ap.parse_args()

    def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", a.source, *args], check=check, stdout=subprocess.PIPE,
                              stderr=None if check else subprocess.DEVNULL, text=True, encoding="utf-8")

    since = a.since
    if since and git("merge-base", "--is-ancestor", since, a.sha, check=False).returncode != 0:
        since = None

    span = [f"{since}..{a.sha}"] if since else [f"-{FALLBACK_MERGES}", a.sha]
    log = git("log", "--first-parent", "--merges", "--pretty=%s%x1f%b%x1e", *span).stdout
    url = f"https://github.com/{a.repo}"
    changes = []
    for entry in filter(None, (e.strip() for e in log.split("\x1e"))):
        subject, _, body = entry.partition("\x1f")
        title = body.strip().splitlines()[0] if body.strip() else ""
        pr = PR_SUBJECT.match(subject)
        if pr:
            # A bare "#123" would link into the repository the release lives in.
            changes.append(f"- {title or subject} ([#{pr.group(1)}]({url}/pull/{pr.group(1)}))")
        else:
            changes.append(f"- {subject}")

    short = a.sha[:8]
    if since:
        previous = "nightly" if a.kind == "nightly" else "pre-release build"
        heading = f"## Changes since the previous {previous} ([all commits]({url}/compare/{since[:8]}...{short}))"
        changes = changes or ["- Direct commits only, no pull request merged."]
    else:
        heading = "## Latest merged pull requests"

    if a.kind == "nightly":
        intro = [
            "> [!WARNING]",
            "> Built automatically, untested. Features can be unfinished or broken. Use it to try what is coming,",
            f"> not to fly. For flying, take the [latest release]({url}/releases/latest).",
            "",
            "Portable builds only: unpack and run. The data stays in the `data` folder next to the program and an",
            "installed Kite is not touched. Do not copy a flight database from a nightly back into a release: a",
            "newer build can change it so that the release no longer opens it.",
        ]
    else:
        intro = [
            "> [!IMPORTANT]",
            "> The release line as it stands: the last release candidate plus the fixes merged since. Built",
            "> automatically and not smoke-tested like a release candidate. The program still shows version",
            f"> {a.version}: when you report a bug, name this build (date and commit, as in its title).",
            "",
            "Portable builds only: unpack and run. The data stays in the `data` folder next to the program and an",
            "installed Kite is not touched. Do not copy a flight database from this build back into an older",
            "major version: the newer one changes it so that the older no longer opens it.",
        ]

    print("\n".join([
        f"**Kite Ground Control {a.version}**, built on {a.date} from `{a.branch}` at "
        f"[`{short}`]({url}/commit/{a.sha}).",
        "",
        *intro,
        "",
        heading,
        "",
        *changes,
    ]))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
