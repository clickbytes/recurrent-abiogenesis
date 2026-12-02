#!/usr/bin/env python3
"""Generate TODO.md from the task records.

Outstanding work is a kind of record: `tasks/T-NNNN.md`, with a status. TODO.md was written by hand over
two hundred versions and is kept whole, as it stood at version 5.200, in `tasks/archive/`; from then on it is
output, and a list kept by hand beside a directory of records diverges from it within weeks.

Order: open tasks only, grouped decide, blocked, work; inside a group the tasks someone has looked at since the
migration (`checked: yes`) before those not looked at, then the newest identifier first. Tasks that are done,
dropped or superseded are counted and not listed.

Usage:
    python tools/tasks.py [--stdout]
    python tools/tasks.py --self-test
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

HEADER = ("<!-- Generated from tasks/ by tools/tasks.py (python build.py). "
          "Do not edit by hand: make or close a task instead. -->")
GROUPS = (
    ("decide", "Waiting for the author's decision",
     "needs the author's judgement, not more work; each is put as a choice between stated options"),
    ("blocked", "Blocked",
     "waiting on an answer, a text or a person from outside this repository"),
    ("work", "Work that can be done",
     "can be done now by whoever picks it up"),
)
ARCHIVE = "tasks/archive/TODO-through-5.200.md"


def order(tasks):
    """Open tasks in the order they are listed: group, then looked at before not, then newest first."""
    rank = {sort: n for n, (sort, _, _) in enumerate(GROUPS)}
    live = [t for t in tasks if t["status"] == "open"]
    return sorted(live, key=lambda t: (rank[t["sort"]], t["checked"] != "yes", _neg(t["id"])))


def _neg(task_id):
    return -int(task_id.split("-")[1])


def render(tasks, order_fn=order):
    live = order_fn(tasks)
    by_sort = {sort: [t for t in live if t["sort"] == sort] for sort, _, _ in GROUPS}
    unchecked = sum(1 for t in live if t["checked"] != "yes")
    closed = {s: sum(1 for t in tasks if t["status"] == s) for s in ("done", "dropped", "superseded")}
    out = [HEADER, "", "# Outstanding work", "",
           "Every item below is a record in [`tasks/`](tasks/), with a status. Three sorts, as in the list that "
           "was written by hand until version 5.200:", ""]
    for sort, _, meaning in GROUPS:
        out.append("- **%s**: %s" % (sort, meaning))
    out += ["",
            "A task is made with `python life.py new task T-NNNN \"TITLE\" --sort work --needs data` and closed "
            "with `python life.py set T-NNNN status done` (`dropped` and `superseded` are the other ways out). "
            "`python life.py tasks` lists them. The list as it was written by hand, with everything that was "
            "done, struck or narrative in it, is kept whole in [`%s`](%s)." % (ARCHIVE, ARCHIVE), "",
            "%d open: %s. %d of them have not been looked at since the migration of the hand-written list "
            "(`checked: no`): they say what the old list said and nothing has confirmed it."
            % (len(live), ", ".join("%d %s" % (len(by_sort[s]), s) for s, _, _ in GROUPS), unchecked), ""]
    for sort, title, _ in GROUPS:
        if not by_sort[sort]:
            continue
        out += ["## %s (%d)" % (title, len(by_sort[sort])), ""]
        for t in by_sort[sort]:
            out.append("- [**%s**](tasks/%s.md) [%s] %s"
                       % (t["id"], t["id"], ", ".join(atoms.aslist(t, "needs")), t["title"]))
        out.append("")
    out.append("Not listed: %d done, %d dropped, %d superseded."
               % (closed["done"], closed["dropped"], closed["superseded"]))
    return "\n".join(out).rstrip() + "\n"


def generate():
    return render(atoms.tasks())


def self_test():
    ok = True

    def task(n, sort="work", status="open", checked="no", needs=("data",)):
        return {"id": "T-%04d" % n, "title": "title %d" % n, "status": status, "sort": sort,
                "needs": list(needs), "checked": checked}

    sample = [task(1, "work"), task(2, "decide"), task(3, "blocked"), task(4, "work", checked="yes"),
              task(5, "decide", checked="yes"), task(6, "work"), task(7, "work", status="done"),
              task(8, "decide", status="dropped"), task(9, "blocked", status="superseded")]

    def listed(text):
        return [l.split("**")[1] for l in text.split("\n") if l.startswith("- [**T-")]

    # Each broken variant is a function of the same signature as the real one and must fail the case.
    def groups_reversed(ts):
        return list(reversed(order(ts)))

    def checked_ignored(ts):
        return sorted((t for t in ts if t["status"] == "open"),
                      key=lambda t: ([s for s, _, _ in GROUPS].index(t["sort"]), t["id"]))

    def oldest_first(ts):
        return sorted((t for t in ts if t["status"] == "open"),
                      key=lambda t: ([s for s, _, _ in GROUPS].index(t["sort"]), t["checked"] != "yes", t["id"]))

    def closed_listed(ts):
        return sorted(ts, key=lambda t: ([s for s, _, _ in GROUPS].index(t["sort"]), t["checked"] != "yes",
                                          _neg(t["id"])))

    def case(name, test, broken):
        nonlocal ok
        good = bool(test(order))
        seen_fail = not test(broken)
        passed = good and seen_fail
        ok = ok and passed
        print("%s  %s%s" % ("PASS" if passed else "FAIL", name,
                            "" if passed else "  (fails on the real order)" if not good
                            else "  (the broken variant was not caught)"))

    def text_of(fn):
        return render(sample, order_fn=fn)

    case("the decisions come first, then the blocked, then the work",
         lambda fn: listed(text_of(fn)) == ["T-0005", "T-0002", "T-0003", "T-0004", "T-0006", "T-0001"],
         groups_reversed)
    case("inside a group a task that was looked at comes before one that was not",
         lambda fn: listed(text_of(fn)).index("T-0005") < listed(text_of(fn)).index("T-0002"),
         checked_ignored)
    case("inside the same standing the newest identifier comes first",
         lambda fn: listed(text_of(fn)).index("T-0006") < listed(text_of(fn)).index("T-0001"),
         oldest_first)
    case("a task that is done, dropped or superseded is not listed",
         lambda fn: not {"T-0007", "T-0008", "T-0009"} & set(listed(text_of(fn))),
         closed_listed)
    t = text_of(order)
    for name, cond in (
            ("the first line says the file is generated", t.startswith("<!-- Generated from tasks/ by tools/tasks.py")),
            ("the counts line gives the open tasks by sort and those not looked at",
             "6 open: 2 decide, 1 blocked, 3 work. 4 of them" in t),
            ("the closing line counts what is not listed", t.rstrip().endswith("Not listed: 1 done, 1 dropped, 1 superseded.")),
            ("a task links to its file", "- [**T-0005**](tasks/T-0005.md) [data] title 5" in t)):
        ok = ok and cond
        print("%s  %s" % ("PASS" if cond else "FAIL", name))
    return 0 if ok else 1


def main():
    if "--self-test" in sys.argv:
        return self_test()
    text = generate()
    if "--stdout" in sys.argv:
        sys.stdout.write(text)
    else:
        atoms.write_text(os.path.join(atoms.ROOT, "TODO.md"), text)
        tasks = atoms.tasks()
        print("wrote TODO.md: %d open of %d tasks" % (sum(1 for t in tasks if t["status"] == "open"), len(tasks)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
