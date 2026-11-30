#!/usr/bin/env python3
"""Sprawdza, czy tłumaczenie nie zmieniło niczego poza językiem.

Decyzja D-0025, punkt 7: zgodność z wersją `en-final` jest sprawdzana, a nie
zakładana. To narzędzie niczego nie zmienia. Dla każdego pliku tekstowego,
który istniał w tagu odniesienia, porównuje z nim stan bieżący w tym, co nie
zależy od języka:

    liczby          jako ciągi cyfr po sklejeniu grup: kropka albo przecinek
                    między cyframi znika, tak samo spacja przed grupą trzech
                    cyfr. 1,108 i 1108 dają 1108; 96,462 i 96 462 dają 96462;
                    41.6 i 41,6 dają 416. Wynik nie zależy od zgadywania
                    języka pliku, co zawiodło na pierwszym pliku mieszanym.
                    Cena: 41.6 i 416 są nieodróżnialne
    DOI i adresy    dosłownie
    identyfikatory  Q-029, D-0021, T-11, W-25, FM-Q07 i podobne
    kod             fragmenty w odwrotnych apostrofach, dosłownie
    pola rekordu    wszystkie poza tymi, które są prozą (title, name, entity)
    budowa          liczba przekreśleń, wierszy tabel, nagłówków, kroków

Plik identyczny z odniesieniem jest raportowany jako nieprzetłumaczony. Plik
zmieniony przechodzi, gdy niczego mu nie brakuje. To, co w nim przybyło, jest
wypisywane jako uwaga, bo plik mógł zostać uzupełniony po `en-final`; z
`--strict` przybytek też jest błędem, i tak należy sprawdzać plik zaraz po
przetłumaczeniu.

    python tools/translation_check.py en-final
    python tools/translation_check.py en-final --strict register/ threads/
    python tools/translation_check.py en-final --quiet

Kod wyjścia jest niezerowy, gdy którykolwiek sprawdzany plik coś zgubił.
"""

import os
import re
import subprocess
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atoms  # noqa: E402

ROOT = atoms.ROOT
TEXT = (".md", ".bib", ".cff", ".txt")
# Katalogi, których D-0025 nie każe tłumaczyć, oraz wyniki budowania.
SKIP = ("sources/", "build/", "figures/", ".git/")
# Pola rekordu, które są prozą i zmieniają się w tłumaczeniu.
PROSE_FIELDS = frozenset(("title", "name", "entity", "sources", "uncited_because"))

DOI = re.compile(r"10\.\d{4,9}/[^\s|)\]}>\"']+")
URL = re.compile(r"https?://[^\s|)\]}>\"']+")
CODE = re.compile(r"`[^`\n]+`")
IDENT = re.compile(r"(?<![\w-])(?:FM-)?(?:Q-?\d{2,3}|D-?\d{3,4}|T-\d{2}|W-?\d{1,2}|ENT-\d{3})\b")
NUMBER = re.compile(r"\d+")
# Separator między cyframi: kropka albo przecinek.
INNER = re.compile(r"(?<=\d)[.,](?=\d)")
# Spacja tysięcy: jedna do trzech cyfr, potem grupy po trzy. Znaki odstępu
# podane numerami, żeby nie zależały od edytora.
SPACED = re.compile(r"(?<![\d.,])\d{1,3}(?:[ %s%s]\d{3})+(?![\d])" % (chr(0xA0), chr(0x202F)))
# Jedyna liczba, która ma prawo różnić się od odniesienia: bieżący numer
# wersji pracy, podany raz, w jednym pliku. Każda zamknięta wersja go zmienia,
# więc bez tego wyjątku narzędzie zgłaszałoby brak po każdym podbiciu wersji.
VERSION_FILE = "manuscript/00-front.md"
VERSION_LINE = re.compile(r"(?:Version|Wersja) \d+(?:\.\d+)*\.")


def git_show(ref, rel):
    r = subprocess.run(
        ["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/"),
         "show", "%s:%s" % (ref, rel)],
        capture_output=True, cwd=ROOT)
    if r.returncode != 0:
        return None
    return r.stdout.decode("utf-8", "replace").replace("\r\n", "\n")


def git_files(ref):
    r = subprocess.run(
        ["git", "-c", "safe.directory=" + ROOT.replace(os.sep, "/"),
         "ls-tree", "-r", "--name-only", "-z", ref],
        capture_output=True, cwd=ROOT)
    if r.returncode != 0:
        raise SystemExit("Nie ma odniesienia %r w tym repozytorium." % ref)
    return [f for f in r.stdout.decode("utf-8").split("\0") if f]


def split_frontmatter(text):
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end > 0:
            return text[4:end], text[end + 5:]
    return "", text


def machine_fields(front):
    """Pola rekordu, które nie są prozą, jako posortowane wiersze."""
    out, keep = [], True
    for line in front.split("\n"):
        m = re.match(r"^([a-z_]+):", line)
        if m:
            keep = m.group(1) not in PROSE_FIELDS
        if keep and line.strip():
            out.append(" ".join(line.split()))
    return Counter(out)


def invariants(text):
    front, body = split_frontmatter(text)
    inv = {"pola rekordu": machine_fields(front)}
    inv["DOI"] = Counter(m.rstrip(".,;:") for m in DOI.findall(body))
    inv["adresy"] = Counter(m.rstrip(".,;:") for m in URL.findall(body))
    inv["kod"] = Counter(CODE.findall(body))
    inv["identyfikatory"] = Counter(IDENT.findall(body))
    # Liczby liczy się w prozie: bez adresów, DOI i kodu, które mają własne
    # porównanie, i bez identyfikatorów, żeby D-0021 nie było liczbą 0021.
    prose = body
    for pattern in (URL, DOI, CODE, IDENT):
        prose = pattern.sub(" ", prose)
    prose = SPACED.sub(lambda m: re.sub(r"\D", "", m.group(0)), prose)
    prose = INNER.sub("", prose)
    inv["liczby"] = Counter(NUMBER.findall(prose))
    lines = body.split("\n")
    inv["budowa"] = Counter({
        "przekreślenia": body.count("~~") // 2,
        "wiersze tabel": sum(1 for l in lines if l.lstrip().startswith("|")),
        "nagłówki": sum(1 for l in lines if re.match(r"^#{1,6} ", l)),
        "kroki otwarte": body.count("- [ ]"),
        "kroki zamknięte": body.count("- [x]"),
        "odnośniki": len(re.findall(r"\]\([^)\s]+\)", body)),
    })
    return inv


def compare(reference, current, rel=""):
    """Zwraca (braki, przybytki) jako listy opisów."""
    if rel == VERSION_FILE:
        reference = VERSION_LINE.sub("", reference, count=1)
        current = VERSION_LINE.sub("", current, count=1)
    ref = invariants(reference)
    cur = invariants(current)
    missing, added = [], []
    for kind in ref:
        lost = ref[kind] - cur[kind]
        gained = cur[kind] - ref[kind]
        if lost:
            missing.append("%s: brakuje %s" % (kind, describe(lost)))
        if gained:
            added.append("%s: przybyło %s" % (kind, describe(gained)))
    return missing, added


def describe(counter, limit=8):
    items = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))
    shown = ", ".join("%s%s" % (k, " ×%d" % v if v > 1 else "") for k, v in items[:limit])
    more = len(items) - limit
    return shown + (" i %d innych" % more if more > 0 else "")


def self_test():
    """Przykłady sztuczne, nie dane: narzędzie musi zostać zobaczone, jak zawodzi."""
    en = ("---\nid: X1\nlevel: 3\ntitle: \"A thing\"\n---\n\n## Level\n\n"
          "1,108 bits. Of 96,462 clusters, 41.6 percent; see Q-029 and `life stat`. "
          "~~It was 4.~~ doi 10.1000/abc.1\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n")
    pl = ("---\nid: X1\nlevel: 3\ntitle: \"Rzecz\"\n---\n\n## Poziom\n\n"
          "1108 bitów. Z 96 462 klastrów 41,6 procent; zobacz Q-029 i `life stat`. "
          "~~Było 4.~~ doi 10.1000/abc.1 ąęśćżźłó\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n")
    cases = [
        ("wierne tłumaczenie przechodzi", pl, False),
        ("zmieniona liczba", pl.replace("41,6", "41,7"), True),
        ("zgubione przekreślenie", pl.replace("~~", ""), True),
        ("zmieniony poziom w polach", pl.replace("level: 3", "level: 4"), True),
        ("zgubiony identyfikator", pl.replace("Q-029", "pytanie"), True),
        ("zmieniony DOI", pl.replace("abc.1", "abc.2"), True),
        ("zgubiony wiersz tabeli", pl.replace("| 1 | 2 |\n", ""), True),
        ("przetłumaczony kod", pl.replace("`life stat`", "`life stan`"), True),
        ("numer wersji poza plikiem wersji", pl + "Wersja 9.9.\n", False),
    ]
    bad = 0
    for name, text, should_fail in cases:
        missing, _ = compare(en, text)
        seen = bool(missing)
        mark = "ok  " if seen == should_fail else "ŹLE "
        bad += seen != should_fail
        print("  %s %-34s %s" % (mark, name, "; ".join(missing) or "bez braków"))
    print("Autotest: %d z %d przypadków zgodnie z oczekiwaniem." % (len(cases) - bad, len(cases)))
    return 1 if bad else 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__.strip())
        return 2
    ref, scopes = args[0], [a.replace("\\", "/") for a in args[1:]]
    strict, quiet = "--strict" in argv, "--quiet" in argv

    files = [f for f in git_files(ref)
             if f.endswith(TEXT) and not f.startswith(SKIP)
             and (not scopes or any(f.startswith(s) for s in scopes))]
    untouched, clean, noted, failed, gone = [], [], [], [], []
    for rel in files:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            gone.append(rel)
            continue
        reference = git_show(ref, rel)
        current = atoms.read_text(path).replace("\r\n", "\n")
        if reference == current:
            untouched.append(rel)
            continue
        missing, added = compare(reference, current, rel)
        if missing or (strict and added):
            failed.append((rel, missing, added))
        elif added:
            noted.append((rel, added))
        else:
            clean.append(rel)

    for rel, missing, added in failed:
        print("BŁĄD   %s" % rel)
        for line in missing + (added if strict else []):
            print("         %s" % line)
    if not quiet:
        for rel, added in noted:
            print("uwaga  %s" % rel)
            for line in added:
                print("         %s" % line)
    total = len(files)
    done = len(clean) + len(noted)
    print()
    print("Względem %s: %d plików tekstowych w zakresie." % (ref, total))
    print("  zmienione, bez braków     %d" % done)
    print("    w tym z przybytkiem     %d" % len(noted))
    print("  niezmienione              %d" % len(untouched))
    print("  usunięte albo przeniesione %d" % len(gone))
    print("  z brakami                 %d" % len(failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
