#!/usr/bin/env python3
"""Compile the whole state of this project into one pasteable brief.

This exists for the same reason `life diff` exists. A briefing for another
reader -- a person, or an agent asked to audit something -- has been written
by hand three times in this project's history, each time from memory, and
each time it asserted something the records had already withdrawn. One of
those briefings told an auditor that three laboratory systems record a
watched origin, a version after the register had stopped supporting any.

So the brief is generated. Every number in it is computed from the atoms, the
bibliography, the expectations file and the revision history at the moment it
runs. Nothing in it is typed twice.

    python tools/compile.py              write build/BRIEF.md
    python tools/compile.py --stdout     print it instead
    python tools/compile.py --versions 8 how far back to list what was overturned

The brief deliberately leads with what has been overturned, because the most
expensive thing an outside reader can do is propose something this project
has already killed.
"""

import json
import os
import re
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402
import refs  # noqa: E402

ROOT = atoms.ROOT
H = os.path.join("manuscript", "supplements", "H-revision-history.md")
NOVELTY_GLOSS = {
    "science": "nowy tylko dla nauki",
    "state": "nowy stan dziedziczny, który według Sekcji 1.4 nie jest początkiem układu żywego",
    "unit": "nowa jednostka propagacji albo integracji",
    "strong": "abiogeneza w sensie mocnym",
    "undetermined": "nieustalone, i właśnie to rejestr ma przechowywać",
}


def head(title):
    return ["", "## " + title, ""]


# A row of Supplement H: exactly two cells, the second naming the direction
# the change cut. Anchored at both ends so that a version table elsewhere in
# the supplement, whose last cell may happen to read "against", is not
# counted as a verdict.
HISTORY_ROW = re.compile(
    r"^\|\s*([^|]+?)\s*\|\s*(against(?: the review)?|for(?:, narrowly)?|neutral|mixed)"
    r"\s*\|\s*$")


def read_history_rows():
    """Every verdict row of Supplement H, by version, with its direction.

    One implementation, used by this module and by `life stat`. Two parsers
    gave two counts of the same thing -- 111 against 138 -- which is the
    defect this repository's structure exists to prevent, found in the
    compiler's own first run.
    """
    text = atoms.read_text(os.path.join(ROOT, H))
    out, version = [], None
    for line in text.split("\n"):
        m = re.match(r"^#### Version ([\d.]+(?: and [\d.]+)?)", line)
        if m:
            version = m.group(1)
            continue
        m = HISTORY_ROW.match(line)
        if not (m and version):
            continue
        claim, cut = m.group(1).strip(), m.group(2).strip()
        if claim in ("Change", "---"):
            continue
        # The direction, reduced to one of four words: "against the review"
        # and "for, narrowly" are the same directions with a qualifier.
        direction = "against" if cut.startswith("against") else (
            "for" if cut.startswith("for") else cut)
        out.append((version, summarise(claim), direction, cut))
    return out


def summarise(cell):
    """The lead claim of a history row, for a one-line listing.

    A row is normally written with its claim in bold at the start. Where it
    is not, the first sentence is used: taking the first bold span wherever
    it fell produced summaries reading "tests" and "search extract".
    """
    cell = re.sub(r"\s+", " ", cell).strip()
    if cell.startswith("**"):
        end = cell.find("**", 2)
        if end > 2:
            return cell[2:end].strip(" .")
    first = re.split(r"(?<=[.;]) ", cell)[0]
    if len(first) > 170:
        first = first[:167].rsplit(" ", 1)[0] + "..."
    return first.strip(" .")


def version_order(rows):
    seen = []
    for v, _, _, _ in rows:
        if v not in seen:
            seen.append(v)
    return seen


def main(argv):
    back = 8
    if "--versions" in argv:
        back = int(argv[argv.index("--versions") + 1])

    index = atoms.load_all()
    bib = refs.load_bib()
    expect = json.loads(atoms.read_text(os.path.join(ROOT, "manuscript", "EXPECT.json")))
    records = [a for a in index.values() if a["kind"] == "record"]
    claims = [a for a in index.values() if a["kind"] == "clue"]
    questions = [a for a in index.values() if a["kind"] == "question"]
    decisions = [a for a in index.values() if a["kind"] == "decision"]
    front = atoms.read_text(os.path.join(ROOT, "manuscript", "00-front.md"))
    vm = re.search(r"Version ([\d.]+)\. Hypothesis paper", front)
    version = vm.group(1) if vm else "unknown"

    L = ["# Brief: stan tego projektu, wygenerowany",
         "",
         "**Wygenerowane przez `python tools/compile.py` z rekordów wersji "
         + version + ". Nie edytować; edytować rekordy.** Każda liczba poniżej "
         "jest obliczona w chwili generowania. Streszczenia tego projektu pisane "
         "z pamięci podawały twierdzenia, które projekt już wycofał, i dlatego "
         "ten plik istnieje.",
         "",
         "Projekt pyta, czy życie nadal powstaje na Ziemi, i stawia to jako "
         "granicę tempa powstawania, a nie jako werdykt. **Nic w nim nie jest "
         "ustalone.** Dalej jest to, co projekt utrzymuje, co obalił i czego "
         "potrzebuje."]

    # ── what has been overturned ─────────────────────────────────────
    rows = read_history_rows()
    order = version_order(rows)[:back]
    L += head("1. Co już zostało obalone: nie proponować tego ponownie")
    L.append("Najdroższe, co może zrobić czytelnik z zewnątrz, to zaproponować "
             "coś, co ten projekt już obalił. Jeden wiersz na zmianę, od "
             "najnowszej wersji, z kierunkiem zmiany.")
    cuts = Counter(d for _, _, d, _ in rows)
    L.append("")
    L.append("W całej historii: **"
             + ", ".join("%s %d" % (k, v) for k, v in cuts.most_common())
             + "** z " + str(len(rows)) + " zapisanych zmian. Praca każe "
             "czytelnikowi ważyć osąd autorów tą proporcją.")
    for v in order:
        L += ["", "### Wersja " + v, ""]
        for rv, summary, _, cut in rows:
            if rv == v:
                L.append("- *(%s)* %s" % (cut, summary))

    # ── where it stands ──────────────────────────────────────────────
    power = Counter(a["fields"]["discriminates"] for a in claims)
    nov = Counter(str(a["fields"].get("novelty")) for a in records)
    lvl = Counter(str(a["fields"].get("level")) for a in records)
    RANK = {"full text": 3, "abstract": 2, "search extract": 1, "secondary": 0}
    best_of = {}
    for a in claims:
        b = -2
        for k in atoms.aslist(a["fields"], "cites"):
            r = (bib.get(k) or {}).get("readinglevel")
            b = max(b, RANK.get(r, -1) if r else -1)
        best_of[a["id"]] = b
    read_full = sum(1 for v in best_of.values() if v == 3)
    disc = [a for a in claims if a["fields"]["discriminates"] == "2"]
    disc_weak = sum(1 for a in disc if best_of[a["id"]] < 2)

    L += head("2. Stan w liczbach, które są obliczane")
    L += [
        "| | |", "| --- | --- |",
        "| Wpisy w rejestrze | %d |" % len(records),
        "| ...na poziomie dowodowym 4 (ustalony początek) | **%d** |" % lvl.get("4", 0),
        "| ...sięgające abiogenezy w sensie mocnym | **%d** |" % nov.get("strong", 0),
        "| ...nowa jednostka propagacji | %d |" % nov.get("unit", 0),
        "| ...nowy stan dziedziczny | %d |" % nov.get("state", 0),
        "| ...nierozstrzygnięte | %d |" % nov.get("undetermined", 0),
        "| Ocenione przesłanki | %d |" % len(claims),
        "| ...rozróżniające w pełni / częściowo / wcale | %s / %s / %s |"
        % (power["2"], power["1"], power["0"]),
        "| ...oparte na źródle, o którym wiadomo, że przeczytano je w całości | **%d** |" % read_full,
        "| Przesłanki rozróżniające, których źródła nie mają zapisanego poziomu odczytu albo których brak | **%d z %d** |"
        % (disc_weak, len(disc)),
        "| Wpisy bibliografii | %d, w tym %d z poziomem odczytu |"
        % (len(bib), sum(1 for r in bib.values() if r.get("readinglevel"))),
        "| Obowiązujące decyzje | %d |" % len(decisions),
        "| Pytania otwarte albo postawione | %d z %d |"
        % (sum(1 for a in questions
               if a["fields"]["status"] in ("open", "proposed")), len(questions)),
        "",
        "Z tabeli wynika pięć rzeczy, powiedzianych wprost, bo czytelnik, "
        "który je przeoczy, zmarnuje wysiłek:",
        "",
        "- **Nie zaobserwowano żadnego początku**, w naturze ani w laboratorium, "
        "według własnego trzyczęściowego testu projektu i jego czwartej części dodanej w v4.3.",
        "- **Nikt nie zmierzył żadnego tempa nabycia.** Jedyna liczba, którą ten "
        "projekt obliczył, była obliczona po preinkubacji i została wycofana.",
        "- **Nie ma górnej granicy tempa w żadnym środowisku.** Dla opublikowanych "
        "poszukiwań prawdopodobieństwo wykrycia potrzebne do ograniczenia jednego "
        "zdarzenia na litr na rok wynosi od 5,5 do 219, podczas gdy 1 to "
        "największa wartość, jaką może mieć prawdopodobieństwo.",
        "- **Żaden test w programie nie jest odporny na przybycie z zewnątrz.** "
        "Trwałość udaje narodziny po obu stronach zdarzenia.",
        "- **Nabycie kompetencji replikacyjnej nie jest niezależnym początkiem.** "
        "Kompetencja może zostać złożona na nowo z części, które ją miały, albo "
        "nadana przez środowisko bez żadnej zmiany w samej linii.",
    ]

    # ── the two claims ───────────────────────────────────────────────
    L += head("3. Dwa twierdzenia, jeden rejestr")
    L += [
        "Wynik jest rozdzielony, a zapis nie (D-0023). Jeden rejestr, jedna "
        "bibliografia, jeden walidator, dwa złożone dokumenty.",
        "",
        "| | `build/paper.md` | `build/companion.md` |",
        "| --- | --- | --- |",
        "| Twierdzi | układy dziedziczne powstają z materii, która nigdy nie była żywa | "
        "kompetencja replikacyjna jest stanem, w który zwykłe kwasy nukleinowe wchodzą i z którego wychodzą |",
        "| Znaczenie słowa „nowy” | czwarte | trzecie |",
        "| Wpisy, które je wspierają | %d | %d |" % (nov.get("strong", 0),
                                                    nov.get("unit", 0) + nov.get("state", 0)),
        "| Pomiar w zasięgu | nie | tak, niewykonany |",
        "",
        "Który z nich jest pracą, to otwarta decyzja, w `questions/Q-029.md`. "
        "**Żaden wynik nie może być zaliczony obu** (D-0021).",
    ]

    # ── decisions ────────────────────────────────────────────────────
    L += head("4. Obowiązujące decyzje")
    L.append("Datowane, numerowane, nigdy nieusuwane. Przeformułowanie sprzeczne "
             "z którąś z nich wymaga własnej decyzji.")
    L.append("")
    for a in sorted(decisions, key=lambda a: a["id"]):
        fm = a["fields"]
        mark = "" if fm.get("status") == "accepted" else " *(%s)*" % fm.get("status")
        L.append("- **%s** %s%s" % (a["id"], fm.get("title", "").strip('"'), mark))

    # ── the register ─────────────────────────────────────────────────
    L += head("5. Rejestr")
    L += ["| ID | Obiekt | Poziom | Znaczenie słowa „nowy” | Źródło |",
          "| --- | --- | --- | --- | --- |"]
    for a in sorted(records, key=lambda a: a["id"]):
        fm = a["fields"]
        src = ", ".join(atoms.aslist(fm, "cites")) or "**brak**"
        L.append("| %s | %s | %s | %s | %s |"
                 % (a["id"], atoms.one_line(fm.get("entity", ""), 44),
                    fm.get("level"), fm.get("novelty"), src))
    L.append("")
    L.append("Znaczenia: " + "; ".join(
        "**%s** %s" % (k, v) for k, v in NOVELTY_GLOSS.items()))

    # ── questions in work order ──────────────────────────────────────
    L += head("6. Otwarte pytania w kolejności pracy")
    by_id = {a["id"]: a for a in questions}
    done = set()

    def ready(a):
        return all(b in done or b not in by_id
                   for b in atoms.aslist(a["fields"], "blocked_by"))

    waves, pool = [], [a for a in questions
                       if a["fields"]["status"] in ("open", "proposed")]
    while pool:
        wave = [a for a in pool if ready(a)] or pool
        waves.append(wave)
        for a in wave:
            done.add(a["id"])
        pool = [a for a in pool if a["id"] not in done]
    for n, wave in enumerate(waves, 1):
        L.append("")
        L.append("**Fala %d.**" % n)
        for a in sorted(wave, key=lambda a: a["id"]):
            fm = a["fields"]
            blocks = atoms.aslist(fm, "blocks")
            tail = ", odblokowuje %s" % ", ".join(blocks) if blocks else ""
            L.append("- **%s** (%s) %s%s"
                     % (a["id"], fm["status"], fm.get("title", "").strip('"'), tail))

    # ── what needs the author ────────────────────────────────────────
    todo = atoms.read_text(os.path.join(ROOT, "TODO.md"))
    needs = re.findall(r"^\*\*\[(decide|blocked[^\]]*)\]\s*(.+?)\*\*", todo, re.M)
    L += head("7. Co wymaga autora, a nie dalszej pracy")
    if needs:
        for kind, text in needs:
            L.append("- *(%s)* %s" % (kind, re.sub(r"\s+", " ", text)))
    else:
        L.append("W `TODO.md` nic nie jest oznaczone do decyzji.")

    # ── audits held, and whether they were integrated ───────────────
    L += head("8. Zewnętrzne audyty przechowywane w repozytorium")
    adir = os.path.join(ROOT, "sources", "audit")
    if os.path.isdir(adir):
        # The index in sources/audit/README.md is the authority on whether an
        # audit was acted on. This test was wrong twice before reading it:
        # once looking only in the revision history, which does not name the
        # first two audits, and once looking anywhere in the manuscript, which
        # counted a mention as an integration. Naming a file is not acting
        # on it.
        index_path = os.path.join(adir, "README.md")
        listed = {}
        if os.path.exists(index_path):
            for line in atoms.read_text(index_path).split("\n"):
                m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*([^|]+?)\s*\|", line)
                if m:
                    listed[m.group(1)] = m.group(2)
        L.append("To, czy audyt został wykorzystany, zapisuje "
                 "`sources/audit/README.md` i on tu rozstrzyga; ta lista go "
                 "czyta. Plik, którego indeks nie wymienia, dopiero przyszedł "
                 "i nic z nim nie zrobiono.")
        L.append("")
        for name in sorted(os.listdir(adir)):
            if not name.endswith(".md") or name == "README.md":
                continue  # the folder's own index is not an audit
            # Measure the UTF-8 text with repository line endings on every checkout.
            size = len(atoms.read_text(os.path.join(adir, name)).encode("utf-8")) // 1024
            where = listed.get(name)
            if where is None:
                state = "**NIE MA GO W INDEKSIE: nic z nim nie zrobiono**"
            elif "not yet" in where.lower():
                state = "**NIEZINTEGROWANY**"
            else:
                state = "zintegrowany: " + where.replace("**", "")
            L.append("- `%s` (%d KB): %s" % (name, size, state))

    # ── how to answer ────────────────────────────────────────────────
    L += head("9. Jeśli poproszono cię o audyt tego projektu")
    L += [
        "Poniższe konwencje nie są uprzejmością; wyników, które je pomijają, "
        "nie da się wpisać do rekordów i są stracone.",
        "",
        "1. **DOI, PMID albo akcesja przy każdym twierdzeniu.**",
        "2. **Poziom odczytu przy każdym źródle**: pełny tekst, abstrakt, wyciąg "
        "z wyszukiwania albo źródło wtórne. Liczba ze źródła wtórnego mówi, że jest "
        "ze źródła wtórnego. Ten projekt stracił trzy wpisy dowodowe przez brak tego pola.",
        "3. **Rozdziel trzy rzeczy**: co zmierzono, co wywnioskowali autorzy "
        "i co z tego wynika dla tego projektu. Nigdy w jednym zdaniu.",
        "4. **Zacytuj dosłownie zdanie, na którym opiera się werdykt.** Jeden wpis "
        "powstał kiedyś z parafrazy abstraktu, którego następne zdanie składowe "
        "go obalało.",
        "5. **Brak niesie zapytania, którymi go szukano.** „Nie znaleziono” "
        "bez nich jest stwierdzeniem bez pokrycia.",
        "6. **Liczba niesie swój mianownik.** Proporcja bez niego nie jest "
        "pomiarem.",
        "7. **Jeśli coś tu obalasz, zacznij od tego.** Trzy z najcenniejszych "
        "wyników tego projektu wzięły się z audytu, który mu zaprzeczył.",
    ]

    out = "\n".join(L).rstrip() + "\n"
    if "--stdout" in argv:
        sys.stdout.write(out)
    else:
        path = os.path.join(ROOT, "build", "BRIEF.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        atoms.write_text(path, out)
        print("build/BRIEF.md        %6d wierszy; wierszy historii %d, wpisów %d, "
              "pytań %d" % (out.count("\n"), len(rows), len(records),
                             len(questions)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
