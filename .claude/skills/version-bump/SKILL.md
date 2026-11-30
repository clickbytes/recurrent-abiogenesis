---
name: version-bump
description: Use when closing a pass of work on this repository — tagging a version, recording what changed, or when the user says "zamknij etap", "podbij wersję", "wypchnij to jako nową wersję".
---

# Closing a version

The order matters, because every step after the first depends on the first being honest.

## 1. Find out what actually changed

```sh
python life.py diff <previous-tag>
```

Records added and removed, fields changed, `EXPECT.json` movements. **Do not write the revision-history row from memory** — that is how a row comes to omit a change. Checked against a row written by hand for version 3.2, the tool reproduced it exactly; that is the standard to hold it to.

## 2. Write the row

In `manuscript/supplements/H-revision-history.md`, a table with a **Cut** column marking each change `against`, `for`, or `neutral`. The running ratio across the whole history is what a reader is told to weigh the authors' judgement by, so a self-flattering row corrupts the one honest instrument the paper has. A correction of our own claim is `against` even when making it is an improvement. A purely structural version says so and marks its rows `neutral`.

## 3. The version line

`manuscript/00-front.md`, the line beginning `Version`. Nothing else in the repository states the version.

## 4. Verify

```sh
python build.py --check
```

All checks green, including that the committed build matches the sources. If the build is stale, commit the rebuilt output together with the rest — `build/` is tracked on purpose.

## 5. Commit, tag, push

One commit. The message **leads with what was overturned or lost**, not with what was added: the version 3.2 message opens with the four claims that did not survive its own review.

```sh
git tag -a vX.Y -m "<one line: what this version cost or settled>"
git push origin master && git push origin vX.Y
```

On this machine git needs `-c safe.directory=D:/Git/life` on every call, unless the user has added the global exception.

## 6. Leave a state that can be resumed

`TODO.md` reordered if priorities moved, and **anything left unresolved written down before the next thread opens** — the rule at the top of `CLAUDE.md`, which exists because this project lost a fully specified plan twice by not following it.
