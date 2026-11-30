# Słownik terminów

Jeden termin angielski ma tu jeden odpowiednik polski (decyzja D-0025, punkt 5). Słownik obowiązuje przy tłumaczeniu wersji `en-final` i przy pisaniu nowej treści. Zmiana odpowiednika jest zmianą w tym pliku i we wszystkich miejscach użycia naraz.

Odpowiedniki wybrano według tego, czego już używa polski materiał w repozytorium: dossier autora, audyty w `sources/audit/`, polskie raporty toru pamięci funkcjonalnej i plan integracji. Tam, gdzie materiał wahał się między dwoma słowami, wybrano częstsze i zapisano powód.

## Rodzaje rekordów i struktura

| Angielski | Polski | Uwaga |
| --- | --- | --- |
| record (dowolnego rodzaju) | rekord | |
| clue, claim | przesłanka | katalog `claims/` i wartość `kind: clue` zostają |
| thread | wątek | rekord `T-NN` |
| Line 1 … Line 14 | Linia 1 … Linia 14 | numerowana linia argumentu w manuskrypcie; wątek jest jej rekordem |
| conjecture, what-if | przypuszczenie | |
| register | rejestr | |
| register record | wpis rejestru | „wpis", gdy kontekst jest jasny |
| entity | obiekt | jedno słowo dla rejestru i dla indeksu; „byt" nie jest używany |
| decision | decyzja | |
| question | pytanie | |
| the companion | dokument towarzyszący | |
| the brief | brief | nazwa pliku `build/BRIEF.md` |
| pass | przebieg | jedna zamknięta porcja pracy |
| gate | bramka | miejsce, w którym decyduje autor |
| audit | audyt | |

## Dowody i ich ocena

| Angielski | Polski | Uwaga |
| --- | --- | --- |
| evidentiary level | poziom dowodowy | 1–4 i N |
| reading level | poziom odczytu | częstszy w materiale niż „poziom lektury" |
| full text / abstract / search extract / secondary | pełny tekst / abstrakt / wyciąg z wyszukiwania / źródło wtórne | wartości pola `readinglevel` zostają po angielsku |
| certainty | pewność | |
| discriminating power | moc rozróżniająca | |
| grade, to regrade | ocena, zmiana oceny | |
| strength (S1, S2, S3) | siła | |
| kill criterion | kryterium odrzucenia | |
| falsifier | falsyfikator | |
| negative control | kontrola ujemna | |
| check (walidatora) | sprawdzenie | nie „kontrola", bo to słowo jest zajęte przez kontrolę doświadczalną |
| validator | walidator | |
| struck through and dated | przekreślone i datowane | |
| which direction it cut: for / against / neutral / mixed | kierunek zmiany: za / przeciw / neutralna / mieszana | w tabelach historii wartości zostają po angielsku do czasu zmiany narzędzi |
| closed case | sprawa zamknięta | |
| candidate | kandydat | |

## Przedmiot pracy

| Angielski | Polski | Uwaga |
| --- | --- | --- |
| origin (zdarzenie) | początek | „niezależny początek" |
| origination | powstanie, powstawanie | proces albo tempo |
| descent, provenance | pochodzenie | skąd coś się wywodzi |
| ancestry | rodowód | „rodowód zdolności do replikacji" |
| lineage | linia | linia rodowa; nie mylić z Linią N, pisaną wielką literą |
| heredity | dziedziczenie | częstsze w materiale niż „dziedziczność" |
| hereditary system | układ dziedziczny | |
| heritable state | stan dziedziczny | |
| replication | replikacja | |
| capacity to replicate | zdolność do replikacji | |
| replication competence | kompetencja replikacyjna | stan względem otoczenia, nie własność cząsteczki (D-0016) |
| acquisition (of competence) | nabycie (kompetencji) | |
| replicator | replikator | słowo wycofane jako rzeczownik w twierdzeniach pracy (D-0016); zostaje w cytatach i w opisie wycofania |
| replicon | replikon | |
| unit of propagation | jednostka propagacji | |
| precursor | prekursor | |
| template | matryca | |
| template-free | bez matrycy | |
| in cis / in trans | w cis / w trans | |
| the four meanings of *new* | cztery znaczenia słowa „nowy" | |
| abiogenesis in the strong sense | abiogeneza w sensie mocnym | |
| open-ended evolution, evolution without limit | ewolucja bez ograniczenia | |
| error threshold | próg błędu | |
| variant (of the hypothesis) | wariant | V1–V12 |
| stage | etap | |

## Pomiar i wnioskowanie

| Angielski | Polski | Uwaga |
| --- | --- | --- |
| rate | tempo | |
| upper bound, bound | górna granica, granica | częstsze w materiale niż „ograniczenie górne" |
| effective exposure | efektywna ekspozycja | |
| detection probability | prawdopodobieństwo wykrycia | |
| influx | napływ | |
| arrival | przybycie | pojedyncze zdarzenie; „napływ" to strumień |
| removal | usunięcie | |
| persistence | trwałość | |
| turnover | wymiana (materiału) | |
| half-life | okres półtrwania | |
| sampling interval | odstęp pobierania | |
| denominator | mianownik | |
| null result | wynik zerowy | |
| identifiability | identyfikowalność | |
| confound | czynnik zakłócający | |
| setting | środowisko | „closed vessel" to „naczynie zamknięte" |

## Zapis

- Liczby: przecinek dziesiętny; spacja jako separator tysięcy od pięciu cyfr (`2942`, ale `96 462`). Kropka zostaje w identyfikatorach, wersjach, DOI, polach rekordów, danych i kodzie.
- Cudzysłowy „polskie"; cytat ze źródła angielskiego zostaje w oryginale, w cudzysłowie.
- Nazwy sekcji manuskryptu: „Sekcja 4.3", „Suplement H", „Linia 11".
- Wersje: „wersja 3.6" w zdaniu, `v3.6` jako tag.
- Nagłówki sekcji w rekordach tłumaczy jedna mapa w `tools/atoms.py`, zgodna z tym słownikiem.
