#!/usr/bin/env python3
"""Refuse a commit whose build does not match its sources.

Used two ways:

  * as a Claude Code PreToolUse hook on Bash, reading the proposed command
    from the hook JSON on stdin and exiting 2 to block it;
  * as a git pre-commit hook, with no stdin, exiting 1 to block.

In both cases the gate is `python build.py --check`. The build is tracked in
this repository, so without this a stale one is committed silently: it
happened twice before the hook existed.

Install as a git hook (git does not version .git/hooks, so this is deliberate):

    cp tools/hooks/pre-commit .git/hooks/pre-commit
"""

import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GIT = ["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/")]

GENERATED = ["build/paper.md", "build/supplements.md", "build/paper.html",
             "build/references.md", "OPEN_QUESTIONS.md",
             "figures/figure-01-axes.svg", "figures/figure-08-register.svg"]


def is_commit(command):
    """True for a git commit invoked as a command, false otherwise.

    Matching on the mere presence of the words blocks any command that
    merely mentions one, including the tests for this hook. So each
    shell segment is examined on its own, and only a segment whose first
    word is git — optionally after a cd, and allowing `-c key=value`
    options before the subcommand — counts. `--dry-run` is let through.
    """
    for segment in re.split(r"&&|\|\||;|\||\n", command):
        words = segment.split()
        if words[:1] == ["cd"] and len(words) > 2:
            words = words[2:]
        if not words or os.path.basename(words[0]) != "git":
            continue
        rest = words[1:]
        while rest and rest[0].startswith("-"):
            rest = rest[2:] if rest[0] in ("-c", "-C") else rest[1:]
        if rest[:1] == ["commit"] and "--dry-run" not in segment:
            return True
    return False


def unstaged_generated():
    """Generated files whose working copy differs from what is staged.

    `build.py --check` rebuilds a stale file as a side effect of comparing
    it. Without this check the first commit attempt is refused, the file is
    quietly repaired, and a second attempt succeeds while the repaired file
    sits outside the index — committing the staleness after all.
    """
    out = []
    for rel in GENERATED:
        if not os.path.exists(os.path.join(ROOT, rel)):
            continue
        r = subprocess.run(GIT + ["diff", "--quiet", "--", rel],
                           cwd=ROOT, capture_output=True)
        if r.returncode != 0:
            out.append(rel)
    return out


def run_check():
    return subprocess.run([sys.executable, "-I", os.path.join(ROOT, "build.py"), "--check"],
                          capture_output=True, encoding="utf-8", errors="replace", cwd=ROOT)


def block(lines, as_hook):
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    print("\n".join(lines), file=sys.stderr)
    return 2 if as_hook else 1


def main():
    raw = ""
    if not sys.stdin.isatty():
        try:
            raw = sys.stdin.read()
        except Exception:
            raw = ""

    as_hook = bool(raw.strip())
    if as_hook:
        try:
            payload = json.loads(raw)
        except ValueError:
            return 0
        if not is_commit((payload.get("tool_input") or {}).get("command", "")):
            return 0

    result = run_check()
    loose = unstaged_generated()

    if result.returncode != 0:
        failures = [line.strip() for line in (result.stdout + result.stderr).split("\n")
                    if "BŁĄD" in line]
        return block(["build.py --check się nie powiodło, więc ten commit został odrzucony."]
                     + ["  " + f for f in failures[:8]]
                     + ["",
                        "Uruchom `python build.py`, potem dodaj do indeksu odtworzony wynik,",
                        "albo napraw źródła, które wskazuje komunikat."], as_hook)

    if loose:
        return block(["Sprawdzenia przechodzą, ale pliki generowane nie są w indeksie:"]
                     + ["  " + rel for rel in loose]
                     + ["",
                        "`build.py --check` naprawia nieaktualny wynik budowania, gdy go porównuje,",
                        "więc commit teraz zapisałby wynik starszy od źródeł.",
                        "Dodaj je przez `git add` i zatwierdź ponownie."], as_hook)

    return 0


if __name__ == "__main__":
    sys.exit(main())
