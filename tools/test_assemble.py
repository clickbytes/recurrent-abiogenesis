#!/usr/bin/env python3
"""The helpers of tools/assemble.py, tested on constructed input, and seen to fail on a broken copy of each.

`tools/test_generators.py` compares what the renderers produce with the records, which tests the tables; it does not
test the small functions every output passes through, and a defect in one of them (a paragraph joined wrongly, a table
row counted as a record, a struck passage left in the reading edition) changes every output the same way, so that the
comparison with the records sees nothing. These cases are the test of those functions. For each function the cases
are also run against a deliberately broken stand-in and must fail there, which is what makes them a test; the two
marker patterns are regular expressions and are tested by what they match and what they do not.

    python tools/test_assemble.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import assemble  # noqa: E402

CASES = []


def case(name):
    def register(fn):
        CASES.append((name, fn))
        return fn
    return register


@case("a wrapped paragraph becomes one line")
def _(m):
    return m.paragraphs("one two\nthree four") == ["one two three four"]


@case("a table keeps its lines and a list item is joined to the line that opens it")
def _(m):
    t = m.paragraphs("| a | b |\n| --- | --- |\n| 1 | 2 |\n\n- first item\n  continues\n- second")
    return t == ["| a | b |\n| --- | --- |\n| 1 | 2 |", "- first item continues\n- second"]


@case("natural order puts 2.10 after 2.9 and not after 2.1")
def _(m):
    return sorted(["2.10", "2.9", "2.1"], key=m.natural) == ["2.1", "2.9", "2.10"]


@case("a heading with a bare section name is found and the next heading ends it")
def _(m):
    body = "## A\nfirst\n\n## B\nsecond\n"
    return m.raw_section(body, "A") == "first" and m.raw_section(body, "B") == "second" and m.raw_section(body, "C") == ""


@case("a table with a row of the wrong width is reported, naming its heading")
def _(m):
    bad = "## Heading\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n| 1 | 2 | 3 |\n"
    good = bad.replace("| 1 | 2 | 3 |", "| 1 | 2 |")
    found = m.ragged_tables(bad)
    return len(found) == 1 and "Heading" in found[0] and m.ragged_tables(good) == []


@case("the reading edition leaves out a struck passage and keeps a row whose cells were struck")
def _(m):
    text = "Kept ~~struck~~ words.\n~~Only struck.~~\n| a | ~~b~~ |\n"
    out = m.strike_out(text)
    return "struck" not in out.split("\n")[0] and "Only struck" not in out and "| a |" in out


@case("a heading left empty by striking goes with it")
def _(m):
    return "## ~~Gone~~" not in m.strike_out("## ~~Gone~~\n\ntext\n") and "text" in m.strike_out("## ~~Gone~~\n\ntext\n")


@case("a question's opening is read under either of its two headings")
def _(m):
    a = m.question_lead("## The question\nwhy\n\n## Steps\n- [ ] x\n")
    b = m.question_lead("## Discussion\nhow\n")
    return a == ("The question", "why") and b == ("Discussion", "how") and m.question_lead("## Steps\n") == ("", "")


@case("a statements marker names a kind and nothing else is a marker")
def _(m):
    ok = m.STATEMENTS_MARKER.search("<!-- statements: kind=record -->") is not None
    no = m.STATEMENTS_MARKER.search("<!-- statements: kind=thread -->") is None
    inline = m.STATEMENTS_MARKER.search("a <!-- statements: kind=clue --> inside a line") is None
    return ok and no and inline


@case("a marker is a line and naming it in prose is not one")
def _(m):
    r = m.marker_re("register")
    return r.search("<!-- register -->") is not None and r.search("the marker <!-- register --> in prose") is None


@case("a supplement is cut at its own heading and the rest closes up")
def _(m):
    text = "## Supplement A. One\nx\n\n## Supplement B. Two\ny\n\n## Supplement C. Three\nz\n"
    rest, one = m.split_supplement(text, "B")
    return "Two" in one and "y" in one and "Two" not in rest and "One" in rest and "Three" in rest


@case("the tables of one section of a record are found in order, and no table of another section is taken")
def _(m):
    body = ("## A\ntext\n\n| x | y |\n| --- | --- |\n| 1 | 2 |\n\nmore\n\n| p |\n| --- |\n| q |\n\n"
            "## B\n\n| z |\n| --- |\n| 9 |\n")
    found = m.tables_under(body, "A")
    return (len(found) == 2 and found[0] == "| x | y |\n| --- | --- |\n| 1 | 2 |" and found[1].endswith("| q |")
            and m.tables_under(body, "B") == ["| z |\n| --- |\n| 9 |"] and m.tables_under(body, "C") == [])


@case("a table marker is a line naming a record, a number and a heading, and naming it in prose is not one")
def _(m):
    hit = m.TABLE_MARKER.search("<!-- table: Q-036 #2 @ The table as it stands -->")
    return (hit is not None and hit.groups() == ("Q-036", "2", "The table as it stands")
            and m.TABLE_MARKER.search("see <!-- table: Q-036 #2 @ x --> here") is None)


def broken_copies():
    """A stand-in for the module in which one helper is wrong, for each helper tested."""
    import types
    base = {k: getattr(assemble, k) for k in dir(assemble) if not k.startswith("__")}
    out = {}

    def with_(**over):
        m = types.SimpleNamespace(**base)
        for k, v in over.items():
            setattr(m, k, v)
        return m

    out["paragraphs"] = with_(paragraphs=lambda raw: [raw])
    out["natural"] = with_(natural=lambda key: key)
    out["raw_section"] = with_(raw_section=lambda body, name: "")
    out["ragged_tables"] = with_(ragged_tables=lambda text: [])
    out["strike_out"] = with_(strike_out=lambda text: text)
    out["question_lead"] = with_(question_lead=lambda body: ("", ""))
    out["split_supplement"] = with_(split_supplement=lambda text, letter: (text, ""))
    out["tables_under"] = with_(tables_under=lambda body, heading: [])
    return out


def main():
    bad = 0
    for name, fn in CASES:
        ok = bool(fn(assemble))
        print("%-4s %s" % ("ok" if ok else "FAIL", name))
        bad += 0 if ok else 1
    print()
    caught = 0
    breaks = broken_copies()
    for helper, mod in breaks.items():
        failing = [n for n, fn in CASES if not _safe(fn, mod)]
        seen = bool(failing)
        caught += 1 if seen else 0
        print("%-4s a broken %s is noticed by %s" % ("seen" if seen else "NOT SEEN", helper,
                                                    "%d case(s)" % len(failing) if seen else "no case"))
    missed = len(breaks) - caught
    print("\n%d of %d cases failed on the real functions; %d of %d broken copies were not noticed." % (bad, len(CASES), missed, len(breaks)))
    return 1 if bad or missed else 0


def _safe(fn, mod):
    try:
        return bool(fn(mod))
    except Exception:
        return False


if __name__ == "__main__":
    sys.exit(main())
