---
name: version-bump
description: Use when closing a pass of work on this repository — closing a version, recording what changed, or when the user says "zamknij etap", "podbij wersję", "wypchnij to jako nową wersję".
---

# Closing a version

A version is closed on the branch `next` and released by the merge of `next` into the main branch, which the author approves; the pipeline sets the tag (D-0044). **Nobody pushes a version tag.** The order below matters, because every step after the first depends on the first being honest.

## 0. Does this need a version at all

```sh
python tools/release.py --decide
```

A version number means a change to what a reader is given: the paper, its supplements (every record shows there) or the lead article. `nothing` means the committed texts are as at the last tag: a change to tooling, to the rules or to the list of outstanding work takes no number, so commit it and stop here. A refusal that *the paper changed and the version did not* means a version is owed: go on.

## 1. Find out what actually changed

```sh
python life.py diff <previous-tag>
```

Records added and removed, fields changed, `EXPECT.json` movements. **Do not write the revision-history row from memory** — that is how a row comes to omit a change. Checked against a row written by hand for version 3.2, the tool reproduced it exactly; that is the standard to hold it to. If a merge brought changes in from a research branch, they are part of what changed and have their rows here.

## 2. Write the row

In `manuscript/supplements/H-revision-history.md`, a table with a **Cut** column marking each change `against`, `for`, or `neutral`. The running ratio across the whole history is what a reader is told to weigh the authors' judgement by, so a self-flattering row corrupts the one honest instrument the paper has. A correction of our own claim is `against` even when making it is an improvement. A purely structural version says so and marks its rows `neutral`. The rows become the notes of the public release, as written.

## 3. The version line

`manuscript/00-front.md`, the line beginning `Version`. Nothing else states the version by hand; the README takes it from there.

## 4. Verify

```sh
python build.py
python build.py --check
python build.py --test
python tools/release.py --decide
```

Each on its own and never through a pipe. All green, the committed build matching the sources, and the last one saying `release`. If the build is stale, commit the rebuilt output together with the rest — `build/` is tracked on purpose.

## 5. Commit and push to `next`

One commit. The message **leads with what was overturned or lost**, not with what was added: the version 3.2 message opens with the four claims that did not survive its own review.

```sh
git push origin next
```

The push builds a draft (`.github/workflows/ci.yml`): the PDFs, the popular summary and images of the pages, kept with the run and released nowhere (the repository is public, so anyone signed in to GitHub can fetch them). **Look at the pages.** A print is not good until its pages have been looked at.

## 6. The release is the author's

Open a pull request from `next` into the main branch, or say that one is ready. Its checks say what merging will do: *will release version N*, *releases nothing*, or a refusal. **The merge is the author's act**, or made on the author's word for that version. After it the pipeline sets the tag and publishes; do not start the workflow by hand beside it.

On this machine git needs `-c safe.directory=D:/Git/life` on every call, unless the user has added the global exception.

## 7. Leave a state that can be resumed

A task for **anything left unresolved, made before the next thread opens** (`python life.py new task`), and the tasks this pass finished closed with a line saying by what — the rule at the top of `CLAUDE.md`, which exists because this project lost a fully specified plan twice by not following it.
