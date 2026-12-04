#!/usr/bin/env python3
"""The project's findings as one JSON document, for the clickbytes index. Standard library only.

    python tools/findings.py              print the findings as JSON
    python tools/findings.py --out FILE   write them to FILE
    python tools/findings.py --self-test  what must hold of the document, each also on a broken input

The index (github.com/clickbytes/clickbytes) runs this command on a fresh clone and compiles its README from
what it prints. Nothing is written into the repository, so the findings cannot drift from the records they are
computed from. The shape is the index's contract, `clickbytes-findings/1`: a key is never removed or renamed
under that number.

What is reported, and how the grades of this repository are carried into that shape. Nothing here judges.

    clue          one claim of type `observation`. Certainty A or B (published, undisputed or not contradicted)
                  is `reported` with novelty `known`: it is the literature's observation, not a result of this
                  project. Certainty C (disputed, or an inference of ours) is `open` with novelty `unknown`.
                  `statement_check` is the clue's own mark against its source. `weight` is its discriminating
                  power (0, 1 or 2), so that the index can put first the clues the two views read differently.
    conjecture    one claim of type `conjecture`, `open`: a what-if resting on clues, not a finding.
    question      open and proposed questions are the open questions.
    decision      the highest-numbered accepted decision is the last decision.

A struck passage is left out, as in the reading edition.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

SCHEMA = "clickbytes-findings/1"
REPOSITORY = "https://github.com/clickbytes/recurrent-abiogenesis"
STATEMENT_LIMIT = 400
CERTAINTY = {"A": ("reported", "known"), "B": ("reported", "known"), "C": ("open", "unknown")}


def plain(text):
    """A record's words quoted outside it: no struck passage, links reduced to their text, no emphasis marks."""
    text = atoms.without_struck(text or "")
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    return " ".join(re.sub(r"\*\*|(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)", "", text).split())


def cut(text, limit):
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def first_sentence(text, limit=240):
    # Not after a lone capital or a digit: an initial or a decimal is not a full stop.
    m = re.match(r"(.+?(?<![A-Z0-9])[.!?])(\s|$)", text)
    return cut(m.group(1) if m else text, limit)


def version():
    m = re.search(r"^Version (\d+(?:\.\d+)+)\.", atoms.read_text(os.path.join(atoms.ROOT, "manuscript", "00-front.md")), re.M)
    return m.group(1) if m else ""


def hypothesis():
    """The question and the state of its answer, as the README template states them."""
    text = atoms.read_text(os.path.join(atoms.ROOT, "tools", "readme-template.md"))
    blocks = [b.strip() for b in text.split("\n\n") if b.strip()]
    lead = next((plain(b) for b in blocks if not b.startswith(("#", "<!--", "|"))), "")
    lead = lead.replace("Unpublished, not peer reviewed.", "").strip()
    m = re.search(r"\*\*(No independent origin[^*]+)\*\*", text)
    return " ".join(x for x in (lead, m.group(1) if m else "") if x)


def clues():
    out = []
    for path, f, body in atoms.load("claims"):
        if not f or f.get("kind") != "clue":
            continue
        observed = plain(atoms.section(body, "What was observed"))
        reads = plain(atoms.section(body, "How it reads under the hypothesis"))
        status, novelty = CERTAINTY.get(f.get("certainty"), ("reported", "unknown"))
        out.append({
            "id": f.get("id", ""),
            "path": path,
            "title": first_sentence(observed),
            "type": "observation",
            "status": status,
            "novelty": novelty,
            "statement_check": f.get("statement", "not compared"),
            "introduced": f.get("introduced", ""),
            "statement": cut(observed + (" Under the hypothesis: " + reads if reads else ""), STATEMENT_LIMIT),
            "weight": int(f["discriminates"]) if str(f.get("discriminates", "")).isdigit() else 0,
            "certainty": f.get("certainty", ""),
            "thread": f.get("thread", ""),
        })
    return out


def conjectures():
    out = []
    for path, f, body in atoms.load("conjectures"):
        if not f or f.get("kind") != "conjecture":
            continue
        what_if = plain(atoms.section(body, "What if"))
        out.append({
            "id": f.get("id", ""),
            "path": path,
            "title": first_sentence(what_if),
            "type": "conjecture",
            "status": "open",
            "novelty": "unknown",
            "statement_check": "not compared",
            "introduced": f.get("introduced", ""),
            "statement": cut(what_if, STATEMENT_LIMIT),
            "weight": 0,
        })
    return out


def last_decision():
    accepted = [(p, f, b) for p, f, b in atoms.load("decisions") if f and f.get("status") == "accepted"]
    if not accepted:
        return None
    path, f, body = accepted[-1]
    return {"id": f.get("id", ""), "path": path, "title": plain(f.get("title", "")), "question": "", "closed": "",
            "decision": first_sentence(re.sub(r"^1\. ", "", plain(atoms.section(body, "Decision"))), 400),
            "direction": None}


def collect():
    found = clues()
    what_ifs = conjectures()
    questions = [(p, f) for p, f, _b in atoms.load("questions") if f and f.get("kind") == "question"]
    tally = lambda key: {v: len([c for c in found if str(c[key]) == v]) for v in sorted({str(c[key]) for c in found})}
    return {
        "schema": SCHEMA,
        "title": "Recurrent Abiogenesis on Earth",
        "repository": REPOSITORY,
        "version": version(),
        "state": None,
        "released": None,
        "hypothesis": hypothesis() or None,
        "counts": {"clues": len(found), "by_certainty": tally("certainty"), "by_discriminating_power": tally("weight"),
                   "conjectures": len(what_ifs), "questions": len(questions),
                   "questions_open": len([1 for _p, f in questions if f.get("status") in ("open", "proposed")])},
        "claims": found + what_ifs,
        "overturned": [],
        "last_iteration": last_decision(),
        "open_questions": [{"id": f.get("id", ""), "title": plain(f.get("title", "")), "needs": atoms.aslist(f, "needs")}
                           for _p, f in questions if f.get("status") in ("open", "proposed")],
    }


def render():
    return json.dumps(collect(), indent=2, ensure_ascii=False) + "\n"


KEYS = ("schema", "title", "repository", "version", "state", "released", "hypothesis", "counts",
        "claims", "overturned", "last_iteration", "open_questions")
CLAIM_KEYS = ("id", "path", "title", "type", "status", "novelty", "statement_check", "introduced", "statement")


def problems(data, clue_ids, conjecture_ids):
    """What is wrong with a document, given the ids the records hold. Empty when nothing is."""
    out = ["the key '%s' is missing" % k for k in KEYS if k not in data]
    if out:
        return out
    if data["schema"] != SCHEMA:
        out.append("the schema is '%s'" % data["schema"])
    for key in ("title", "version", "hypothesis"):
        if not data[key]:
            out.append("'%s' is empty" % key)
    ids = [c.get("id") for c in data["claims"]]
    if len(ids) != len(set(ids)):
        out.append("an id is reported twice")
    if sorted(ids) != sorted(list(clue_ids) + list(conjecture_ids)):
        out.append("the claims are not every clue and every conjecture once")
    for c in data["claims"]:
        for k in CLAIM_KEYS:
            if k not in c:
                out.append("%s lacks '%s'" % (c.get("id"), k))
        if not c.get("title") or not c.get("statement"):
            out.append("%s has an empty title or statement" % c.get("id"))
        if "~~" in (c.get("title") or "") + (c.get("statement") or ""):
            out.append("%s carries a struck passage" % c.get("id"))
        if not os.path.isfile(os.path.join(atoms.ROOT, c.get("path") or "?")):
            out.append("%s names a file that is not there: %s" % (c.get("id"), c.get("path")))
        if c.get("type") == "observation" and c.get("weight") not in (0, 1, 2):
            out.append("%s has a weight that is not a discriminating power" % c.get("id"))
        if c.get("statement_check") not in atoms.STATEMENT:
            out.append("%s has the mark '%s'" % (c.get("id"), c.get("statement_check")))
    last = data["last_iteration"]
    if last and not os.path.isfile(os.path.join(atoms.ROOT, last["path"])):
        out.append("the last decision names a file that is not there")
    return out


def self_test():
    import copy
    data = collect()
    clue_ids = [f["id"] for _p, f, _b in atoms.load("claims") if f and f.get("kind") == "clue"]
    conjecture_ids = [f["id"] for _p, f, _b in atoms.load("conjectures") if f and f.get("kind") == "conjecture"]
    bad = problems(data, clue_ids, conjecture_ids)
    for line in bad:
        print("findings: " + line)

    def broken(label, change):
        """A check that has not been seen to fail is not a check."""
        copy_ = copy.deepcopy(data)
        change(copy_)
        if not problems(copy_, clue_ids, conjecture_ids):
            print("findings: a broken document passed: %s" % label)
            bad.append(label)

    broken("a key removed", lambda d: d.pop("claims"))
    broken("a clue left out", lambda d: d["claims"].pop(0))
    broken("a clue twice", lambda d: d["claims"].append(d["claims"][0]))
    broken("an empty title", lambda d: d["claims"][0].update(title=""))
    broken("a struck passage", lambda d: d["claims"][0].update(statement="~~old~~ new"))
    broken("a path that is not there", lambda d: d["claims"][0].update(path="claims/none.md"))
    broken("a weight out of range", lambda d: d["claims"][0].update(weight=3))
    broken("an unknown mark", lambda d: d["claims"][0].update(statement_check="yes"))
    broken("another schema", lambda d: d.update(schema="other/1"))
    if plain("a ~~b~~ [c](d.md) **e**") != "a c e":
        print("findings: plain() keeps a struck passage, a link target or an emphasis mark")
        bad.append("plain")
    if first_sentence("Read by M. J. Rau at 1.5 kb. Then more.") != "Read by M. J. Rau at 1.5 kb.":
        print("findings: first_sentence() stops at an initial or a decimal")
        bad.append("first_sentence")
    if json.loads(render()) != data:
        print("findings: two runs differ")
        bad.append("render")
    print("self-test %s" % ("FAILED" if bad else "passed"))
    return 1 if bad else 0


def main(argv):
    if argv == ["--self-test"]:
        return self_test()
    if argv == []:
        # Bytes, not text: a console on Windows may not encode every character a record holds.
        sys.stdout.buffer.write(render().encode("utf-8"))
        return 0
    if len(argv) == 2 and argv[0] == "--out":
        atoms.write_text(argv[1], render())
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
