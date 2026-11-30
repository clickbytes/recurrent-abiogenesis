# Otwarte pytania

**Generowane z `questions/` przez `tools/questions.py`. Nie edytować ręcznie.**

To jest punkt rozgałęzienia: gdzie myślenie się rozwidla, czego każde rozwidlenie potrzebuje, żeby się zamknąć, i co jego zamknięcie odblokuje. Te same rekordy renderują Sekcję 22 manuskryptu.

| Status | Liczba | Znaczenie |
| --- | --- | --- |
| `open` | 19 | pracę można zacząć teraz |
| `proposed` | 6 | postawione, jeszcze nieomówione w manuskrypcie |
| `answered` | 5 | rozstrzygnięte w postawionej formie, zostało zadanie |
| `closed` | 3 | nic nie zostało |

Wykonanych kroków: 35 z 128, w 33 pytaniach.

## Graf zależności

```
Q-001  At what rate do replicon lineages appear and disappear in nature?
  └─ odblokowuje Q-007  Is there any detector that does not assume the answer?
  └─ odblokowuje Q-010  Can a precursor and its product be captured in one series…
Q-029  Czy replikacja warunkowa czyni kategorię zdarzenia początku w tej…
  └─ odblokowuje Q-001  At what rate do replicon lineages appear and disappear in…
  └─ odblokowuje Q-022  Jakie jest w naczyniu zamkniętym tempo, w którym produkt…
Q-030  Czy to, czego nigdy nie zrobiono, powinno być rodzajem rekordu, i…
  └─ odblokowuje Q-001  At what rate do replicon lineages appear and disappear in…
  └─ odblokowuje Q-022  Jakie jest w naczyniu zamkniętym tempo, w którym produkt…
Q-033  Czy mechanizmem Linii 11 jest niezdolność, czy usunięcie: czy…
  └─ odblokowuje Q-026  Jaka jest efektywna ekspozycja każdego kiedykolwiek…
  └─ odblokowuje Q-009  Does the biosphere raise or lower the rate, and can the…
Q-020  Which presences and absences in the public data can be trusted?
  └─ odblokowuje Q-001  At what rate do replicon lineages appear and disappear in…
Q-021  Co naprawdę ustalili Biebricher i Orgel (1973) oraz Wettich i…
  └─ odblokowuje Q-022  Jakie jest w naczyniu zamkniętym tempo, w którym produkt…
Q-022  Jakie jest w naczyniu zamkniętym tempo, w którym produkt staje się…
  └─ odblokowuje Q-023  Czy produkty laboratoryjne mają wspólną, rozpoznawalną…
Q-023  Czy produkty laboratoryjne mają wspólną, rozpoznawalną właściwość?
  └─ odblokowuje Q-024  Czy gęstość sygnatury kompetencji przewiduje, gdzie…
Q-026  Jaka jest efektywna ekspozycja każdego kiedykolwiek przeprowadzonego…
  └─ odblokowuje Q-020  Which presences and absences in the public data can be…
Q-013  Are species boundaries in the simplest organisms set by data or by a…
  └─ odblokowuje Q-001  At what rate do replicon lineages appear and disappear in…
Q-018  Which appearance events survive a change in the definition of a…
  └─ odblokowuje Q-001  At what rate do replicon lineages appear and disappear in…
Q-031  Czy na brzegu jeziora sodowego obserwowanym przez jedno ponowne…
  └─ odblokowuje Q-026  Jaka jest efektywna ekspozycja każdego kiedykolwiek…
Q-032  Czy kiedykolwiek obserwowano pojedynczą cząstkę albo pojedynczy…
  └─ odblokowuje Q-029  Czy replikacja warunkowa czyni kategorię zdarzenia…
Q-028  Czy trzy doniesienia o RNA pojawiającym się bez dodanej matrycy to…
  └─ odblokowuje Q-022  Jakie jest w naczyniu zamkniętym tempo, w którym produkt…
  └─ odblokowuje Q-023  Czy produkty laboratoryjne mają wspólną, rozpoznawalną…

niezależne: Q-004, Q-005, Q-006, Q-008, Q-009, Q-016, Q-019, Q-014, Q-027, Q-002, Q-003, Q-025, Q-011, Q-012, Q-015
```

## Pytania

### [ ] Q-001 · At what rate do replicon lineages appear and disappear in nature?

**open** · wątki T-03, T-11 · odblokowuje Q-007, Q-010 · zablokowane przez Q-017, Q-020

Stan: The design is standard in virome work and the adjacent rates are published. The quantity itself has never been reported — including in the cohort where obelisk-alpha was first found, where persistence was measured and acquisition was not. Datasets: PRJNA398089 (762 runs, 104 donors, 98 with 3 or more dates), PRJEB90671 and PRJEB90631 (33 dates, one station, polyA-selected), PRJEB12234, ERP000118.

Zamyka się, gdy: A fitted appearance rate with an interval, against a measured detection floor — including a rate indistinguishable from zero, which would be the first real upper bound on origination in the present.

- [ ] **The event defined before anything is counted**: first detection, colonisation of a host, activation of material already present, appearance of a variant, or acquisition of a propagation route. These are different events and the model must say which
- [ ] Detection calibrated on positive and negative material (Q-020), without which an appearance and a change in what the method can see are indistinguishable
- [x] Qualifying public series identified with accessions (v2.6)
- [ ] Detection floor measured by matched-matrix spike-in dilution
- [ ] Per-visit catalogue built with the circularity and strand-co-occurrence detector
- [ ] Appearance and loss rates fitted with detection probability as a separate parameter
- [ ] Each appearance tested for a precursor that itself replicated

> ⚠ **Added in version 3.2, and it is a constraint on the model rather than on the data.** Three sampling dates and a fixed similarity threshold do not by themselves identify the parameters of a two-state model, and the quantity being modelled must be fixed first: the presence of one unit is not the same quantity as the number of units, and the two are not interchangeable. Published work on occupancy models also shows…

Pełny rekord: [`questions/Q-001.md`](questions/Q-001.md)

### [ ] Q-029 · Czy replikacja warunkowa czyni kategorię zdarzenia początku w tej pracy niespójną?

**open** · wątki T-11, T-13 · odblokowuje Q-001, Q-022

Zamyka się, gdy: - Stwierdzenie, co odróżnia nabycie kompetencji będące początkiem od takiego, które jest dopuszczeniem istniejącej zdolności, w postaci kryterium, które można zastosować do rekordu, a nie definicji w prozie. To jest przeformułowanie, a zatem decyzja. - Albo czwarta część dodana do testu z Sekcji…

- [ ] Uzyskać Miller, Ingmer i Cohen 1995 w całości i zapisać, co wynik dla 310 bp pokazuje, a czego nie pokazuje
- [x] Test z Sekcji 4.3 zyskuje czwartą część (D-0022)
- [x] Zapisać dla każdego wpisu rejestru, którego z czterech znaczeń słowa *nowy* on sięga (D-0022)
- [ ] Zapisać dla każdego wpisu rejestru, od czego jego replikacja jest warunkowo zależna
- [ ] Ustalić, czy istnieje jakiekolwiek zmierzone tempo pojawiania się warunkowo kompetentnych replikonów, w jednostkach z mianownikiem
- [ ] Podać konsekwencję dla V12 w Suplemencie F, jako decyzję, jeśli zmienia ona pozycję wariantu
- [ ] [decide] Trzecie znaczenie czy czwarte: zob. tabelę powyżej
- [ ] Uzyskać Miller, Ingmer i Cohen 1995 w całości
- [ ] Zapisać, od czego replikacja każdego wpisu jest warunkowo zależna
- [ ] Zbudować zestaw kontroli negatywnych: rzeczy, które przechodzą części od 1 do 3 i o których wiadomo, że nie są początkami

Pełny rekord: [`questions/Q-029.md`](questions/Q-029.md)

### [ ] Q-030 · Czy to, czego nigdy nie zrobiono, powinno być rodzajem rekordu, i czego jeszcze struktura nie utrzymuje?

**open** · wątki T-13 · odblokowuje Q-001, Q-022

Zamyka się, gdy: Decyzja, ponieważ nowy rodzaj jest przeformułowaniem struktury, a nie kawałkiem pracy. Trzy możliwości, z kosztami: | | Nie robić nic | Pola w istniejących rodzajach | Nowy rodzaj `attempts/` | | --- | --- | --- | --- | | Koszt | żaden | mały: sekcja falsyfikatora w przesłankach, treść w wątkach |…

- [ ] [decide] Która z trzech, a jeśli trzecia, to czy `attempts/` jest dla niej właściwą nazwą
- [ ] Falsyfikator dla każdej z 81 przesłanek albo podany powód, dla którego przesłanka go nie potrzebuje
- [ ] Falsyfikator i uzasadnienie statusu dla każdego z 14 wątków; zapisują już, czego dowodzą
- [ ] Jeśli rodzaj zostanie dodany: uzupełnienie wstecz, zaczynając od tuzina pozycji, które już dają się rozpoznać w prozie
- [ ] Jeśli rodzaj zostanie dodany: sprawdzenie, które odrzuca przesłankę o wysokiej pewności opartą na nieukończonej próbie

> ⚠ Luka jest rzeczywista, a środek zaradczy nie jest w oczywisty sposób wart swojego kosztu. Powierzchnia tego projektu rosła szybciej niż jego dowody przez dziesięć wersji: dwadzieścia trzy decyzje, trzydzieści pytań, nic ustalonego. Siódmy rodzaj dodaje powierzchni. Argumentem za nim jest to, że obie straty, którym by zapobiegł, już się zdarzyły i że żadnej nie znaleźliśmy sami.

Pełny rekord: [`questions/Q-030.md`](questions/Q-030.md)

### [ ] Q-033 · Czy mechanizmem Linii 11 jest niezdolność, czy usunięcie: czy początki grzęzną, czy są zjadane, zanim ich zdolność zostanie sprawdzona?

**open** · wątki T-11, T-08 · odblokowuje Q-026, Q-009

Zamyka się, gdy: - Tempo strat dla niepodtrzymywanego kwasu nukleinowego w środowisku, w którym proponuje się początek, przede wszystkim w osadzie, dla którego projekt zapisał, że żadna liczba nie istnieje. - Test, który rozdziela dwa odczytania. Najbardziej obiecujący: przy niezdolności proste układy dziedziczne…

- [ ] Przegląd literatury pod kątem temp strat wolnych kwasów nukleinowych w osadzie i w biologicznie aktywnej wodzie, z zapisanymi zapytaniami
- [ ] Trzy okresy półtrwania uzyskane na poziomie pełnego tekstu; obecnie pochodzą z audytu
- [ ] Liczebność najprostszych replikonów sprawdzona względem lokalnego tempa strat i względem ich własnego obciążenia błędami, jako konkurujących predyktorów
- [ ] [decide] Które odczytanie Linia 11 głosi i do czego służy Sekcja 3, jeśli drugie
- [ ] Pułap *q* wpisany do sformułowania Q-026 o tym, co poszukiwanie może ograniczyć

> ⚠ Oba odczytania są prawdopodobnie po części prawdziwe, a wynik, który mówi tylko tyle, jest niewiele wart. Coś warta byłaby ich względna wielkość w jednym nazwanym środowisku, i dlatego pierwszym krokiem jest tempo strat, a nie argument. Ponadto pułap *q* jest wyliczony z trzech okresów półtrwania dla **rybosomalnego** RNA, które nie jest cząsteczką, o którą chodzi, i znajduje się wewnątrz biologicznie aktywnej…

Pełny rekord: [`questions/Q-033.md`](questions/Q-033.md)

### [ ] Q-020 · Which presences and absences in the public data can be trusted?

**open** · wątki T-06 · odblokowuje Q-001

Stan: **The first task in the programme as of version 3.2 (D-0015).** One deposit is suitable: 41 sequencing runs — 27 RNA-seq, 8 whole-genome and 6 amplicon — covering derivatives of a known obelisk host that the original authors describe as positive and negative, together with medium controls. Nine total-RNA libraries, three of each kind, are enough to begin. Metadata have been checked; no raw reads have been analysed.…

Zamyka się, gdy: A map of the conditions under which a known presence becomes a negative result, and under which a negative control produces an apparent positive, reported per pipeline stage. A finding that every pipeline tested is stable across a stated range is equally useful, since it is what later dynamics…

- [x] Deposit identified and its metadata checked (v3.2)
- [ ] Nine total-RNA libraries analysed through each candidate pipeline
- [ ] Stage at which a known signal is lost, located by read-level dilution
- [ ] Apparent positives in negative controls counted
- [ ] The map written up, including the case where everything proves stable

> ⚠ The derivatives and the preparation variants are not independent instances of an obelisk arising, and the preparation variants differ in working day and fragmentation, so comparing them evaluates whole procedures rather than single factors. Six of the long-read sets are sequenced RT-PCR products rather than native long RNA. Read-level dilution locates a computational failure point; it does not reproduce extraction…

Pełny rekord: [`questions/Q-020.md`](questions/Q-020.md)

### [ ] Q-021 · Co naprawdę ustalili Biebricher i Orgel (1973) oraz Wettich i Biebricher (2001)?

**open** · wątki T-02, T-03 · odblokowuje Q-022

Stan: **Etap 0 rozpoczęto w wersji 3.5 i kosztował on recenzję, która go zgłosiła, jej główne twierdzenie.** Uzyskano oba abstrakty; **żaden pełny tekst nie jest osiągalny z tej maszyny.** Droga otwartego dostępu zawodzi, bo artykuł z 1973 roku jest w PMC, ale poza podzbiorem czytelnym maszynowo, Europe PMC zwraca błąd dla jego pełnego tekstu, zeskanowany PDF jest za kontrolą antybotową, a praca z 2001 roku jest za…

Zamyka się, gdy: Pełne teksty obu prac, przeczytane pod kątem tego, ile pokoleń cząsteczkowych wykazano, jakie kontrole zanieczyszczenia przeprowadzono i jaka była historia materiału wyjściowego.

- [x] Oba abstrakty uzyskane dosłownie (v3.5)
- [ ] Oba pełne teksty uzyskane: **nieosiągalne z tej maszyny**; wymaga sesji przeglądarki albo dostępu instytucjonalnego
- [x] Materiał wyjściowy i warunki reakcji zapisane dla każdej pracy, z abstraktów (v3.5)
- [ ] Pokolenia cząsteczkowe, liczba seryjnych pasaży i całkowite rozcieńczenie zapisane
- [ ] Każde ilościowe ograniczenie resztkowej matrycy w preparacie enzymu zapisane
- [x] Werdykt: **projekt musi wykonać ten pomiar sam.** Jeden produkt jest rzeczywistym wynikiem bez matrycy na enzymie komórkowym (L4); dwa są selekcjami z dostarczonych bibliotek w warunkach niekomórkowych (K1)

> ⚠ Jedno popołudnie czytania bez kosztu materialnego, a stawką jest to, że projekt albo dziedziczy model i pomija trzy etapy, albo dowiaduje się dokładnie, czego brakuje. Każdy z tych wyników go przesuwa; żaden inny tani wynik tego nie potrafi.

Pełny rekord: [`questions/Q-021.md`](questions/Q-021.md)

### [ ] Q-022 · Jakie jest w naczyniu zamkniętym tempo, w którym produkt staje się matrycą dla drugiej rundy?

**open** · wątki T-02, T-11 · odblokowuje Q-023 · zablokowane przez Q-021

Stan: ~~To jest pomiar, który rozwiązuje problem napływu, zamiast go obchodzić. W naczyniu zamkniętym λ napływu jest z definicji zerowe. Byłaby to też pierwsza wartość *p*, jaką ta praca kiedykolwiek miała.~~ **Wszystkie trzy twierdzenia wycofane w wersji 3.6; ten wpis pozostał w sprzeczności z decyzjami podjętymi w tej samej wersji i został poprawiony w 3.7.** Co obowiązuje zamiast tego: - Zamknięcie usuwa napływ **od…

Zamyka się, gdy: Zdarzenia na jednostkę polimerazy na jednostkę puli matryc na godzinę, z polimerazą komórkową i określoną pulą niereplikującego się RNA, **względem zmierzonego tła procesu**, bez którego tempa nie da się zinterpretować (D-0018).

- [x] Na Q-028 odpowiedziano najpierw z literatury: kopiowanie w *trans* jest pokazane dla jednego wariantu jednego układu, a wydłużanie w *trans* dla innego (v3.9)
- [ ] *Cis* i *trans* rozróżnione zwalidowanym odczytem, przed jakąkolwiek pracą nad tempem
- [ ] Jedno zdarzenie zdefiniowane i podane minimalne interesujące tempo: oba oznaczone `[decide]`, żadnego nie da się wyprowadzić z rekordów
- [ ] Tło procesu i opóźnienie wykrycia skalibrowane dla całego przygotowania i odczytu (D-0018)
- [ ] Naczynie, polimeraza i pula matryc określone
- [ ] Tempo z przedziałem albo zmierzone zero z podanym progiem **i podanym tłem**

> ⚠ Zero zdarzeń przy współczesnych enzymach jest rzeczywistym wynikiem negatywnym i musi być podane jako taki. Uzyskane tempo dotyczy użytych enzymów i warunków i nie przenosi się na środowisko naturalne bez członu ekspozycji z Q-026.

Pełny rekord: [`questions/Q-022.md`](questions/Q-022.md)

### [ ] Q-023 · Czy produkty laboratoryjne mają wspólną, rozpoznawalną właściwość?

**open** · wątki T-11, T-12 · odblokowuje Q-024 · zablokowane przez Q-022

Stan: Zgłoszone przez audyt wersji 3.4, który zauważył, że tych pięć zgadza się co do kształtu: zwykła cząsteczka, która robiła coś innego, staje się matrycą w obecności polimerazy obecnej już z innego powodu. Wszystko, co je łączy, da się wyszukać w genomach, i to sprawia, że jest to warte więcej niż szósty okaz. **Od wersji 4.1 zbiór jest uboższy, a użycie jakiegokolwiek wyniku jest warunkowe.** Dwa produkty prac…

Zamyka się, gdy: Wspólna właściwość RQ135, matrycy pochodzącej z transferowego RNA, dwóch produktów prac z 1973 i 2001 roku oraz replikonów wytworzonych z zarodków DNA: długość, klasa strukturalna, chemia końców albo motyw.

- [ ] Pięć produktów zebranych z ich sekwencjami i kontekstem
- [ ] Kandydujące wspólne właściwości przetestowane względem dopasowanego tła
- [ ] Każda sygnatura podana w postaci, którą da się wyszukiwać

> ⚠ Dwa z pięciu opierają się na pracach jeszcze nieuzyskanych (Q-021), a te pełne teksty są nieosiągalne z tej maszyny, więc jest to zablokowane na dostępie autora. Wspólna właściwość pięciu produktów laboratoryjnych może odzwierciedlać warunki laboratorium, a nie cokolwiek ogólnego: hipotezą zerową, którą trzeba wykluczyć, jest ta, którą Suplement E.3 już nazywa, czyli że sekwencję wyznacza środowisko początku.

Pełny rekord: [`questions/Q-023.md`](questions/Q-023.md)

### [ ] Q-026 · Jaka jest efektywna ekspozycja każdego kiedykolwiek przeprowadzonego poszukiwania?

**open** · wątki T-06 · odblokowuje Q-020

Stan: **Bez tego praca nie ma górnej granicy tempa powstawania w żadnym środowisku**: nie słabą granicę, lecz żadną. Sekcja 9.1 podaje wartość Poissona 2,996/E dla zera wykryć, a E nigdy nie zostało przez nikogo podane, tej pracy nie wyłączając. Zgłoszone w wersji 3.4, i jest to pozycja, która odróżnia Etap 3 toru od Sekcji 20: poszukiwanie o nieznanej oczekiwanej wydajności nie może niczego ograniczyć, jakkolwiek się…

Zamyka się, gdy: E w litrolatach albo w równoważnej jednostce dla każdego opublikowanego poszukiwania replikującego się materiału, którego nie da się umiejscowić, w tym dla każdego poszukiwania, które proponuje ta praca.

- [ ] Ekspozycja obliczona dla opublikowanych przeglądów materiału nieprzypisanego
- [ ] Ekspozycja obliczona dla poszukiwań, które proponuje ta praca, zanim zostaną przeprowadzone
- [ ] Wynikająca stąd granica podana albo jej brak podany jako taki

> ⚠ Ekspozycja nie jest objętością: wymaga odpowiedniej frakcji i progu wykrycia, a obie są przedmiotem innych pytań (Q-020, Sekcja 25.1). Ekspozycja obliczona z samej objętości powtórzyłaby błąd argumentu ze skali, który Sekcja 8.1 już przyznaje.

Pełny rekord: [`questions/Q-026.md`](questions/Q-026.md)

### [ ] Q-004 · Does protein-state heredity occur outside cells?

**open** · wątki T-03

Stan: The assay is established for one known agent; the novelty is its use as a discovery screen for unknown self-templating states. This remains the paper's strongest unexplored line.

Zamyka się, gdy: A seeded-amplification screen on environmental samples with serial transfer, against a floor established per matrix.

- [x] Method confirmed mature and already applied to soil and water (v2.3)
- [ ] Floor established per matrix
- [ ] Screen run with serial transfer

> ⚠ Soil matrices inhibit these assays and performance depends on clay and silt content, so the threshold must be recalibrated per texture. Cheaper in water and pore fluid than in sediment.

Pełny rekord: [`questions/Q-004.md`](questions/Q-004.md)

### [ ] Q-005 · How many particles are active but yield no reads?

**open** · wątki T-06

Stan: The method is mature: activity labelling with sorting and sequencing raised the estimate of the translationally active soil fraction to 25 to 70 percent against earlier figures of 0.1 to 2 percent.

Zamyka się, gdy: A count of labelled particles against particles yielding assignable sequence, from data already collected.

- [x] Method located; the paper's standing complaint that none existed withdrawn (v2.3)
- [ ] Re-analysis for labelled particles yielding no assignable reads

> ⚠ Published studies compare activity with read abundance within known taxa. The quantity this line needs is the count that yields no assignable reads at all.

Pełny rekord: [`questions/Q-005.md`](questions/Q-005.md)

### [ ] Q-006 · Would a polymer of the other handedness be detectable at all, and at what abundance?

**open** · wątki T-06

Stan: Open as a measurement, closed as an idea. Cite the proposal and drop any implication of novelty.

Zamyka się, gdy: A spike-in of a defined mirror-image polymer into a real sample, recording the pipeline stage at which it disappears.

- [x] Primary reference for the chiral-detection proposal identified (v2.6)
- [ ] Spike-in through a standard pipeline
- [ ] Chiral measurement on an environmental polymer fraction

> ⚠ The chiral half of this question duplicates a published proposal, which reports no detection and no validated field threshold. The spike-in half appears unreported.

Pełny rekord: [`questions/Q-006.md`](questions/Q-006.md)

### [ ] Q-007 · Is there any detector that does not assume the answer?

**open** · wątki T-06, T-13 · zablokowane przez Q-001

Stan: Answered as a statistic and standing as a warning. Annotation rates run from about 2 to 16 percent depending on method and definition.

Zamyka się, gdy: A detector keyed on a physical property rather than on similarity, with its recall for known entities measured.

- [x] Two classes identified: physical-property detectors and untargeted chemistry (v2.3)
- [ ] Recurring unassigned features in untargeted archives screened for polymer-consistent mass and isotope pattern

> ⚠ **The unassigned fraction of any archive is a reservoir of artefacts before it is a reservoir of unknowns.** One re-analysis raised annotation of a data set from 9 percent to over 50 percent by assigning dark signals to reactions occurring during the measurement itself. This is the nanobacteria lesson in a second discipline.

Pełny rekord: [`questions/Q-007.md`](questions/Q-007.md)

### [ ] Q-008 · Has the rate ever been zero?

**open** · wątki T-05

Stan: A borrowed frame, not a novelty, for the deep past. Untouched for the present.

Zamyka się, gdy: An upper bound on *r* per epoch, and whether any proposed sterilisation interval leaves a detectable signature.

- [x] Established as a live debate in the Hadean-impact literature (v2.3)
- [ ] Bounds per epoch for the occupied Earth
- [ ] The present-day form, where the limiting factor is an occupied biosphere rather than sterilisation

> ⚠ One analysis finds no plausible situation in which the early Earth's habitable zone was fully sterilised, and subsurface habitability is modelled as growing continuously. This removes the cleanest mechanism for a gap.

Pełny rekord: [`questions/Q-008.md`](questions/Q-008.md)

### [ ] Q-009 · Does the biosphere raise or lower the rate, and can the two effects be separated?

**open** · wątki T-05, T-11

Stan: Open, with both factors partly measured and the product unmeasured. The loss side has a gradient: ribosomal RNA half-lives of 5.72, 18.71 and 30.70 hours in natural, diluted and artificial water.

Zamyka się, gdy: A curve of origination and establishment against biological density, measured with one detector across a graded series of settings.

- [x] Supply and loss values located in the primary literature (v2.6)
- [x] One measured gradient of loss against microbial density found (v2.6)
- [ ] The supply side on the same gradient
- [ ] The product measured against density

> ⚠ **The two factors are not separable from their product**: every supply value has a loss value consistent with the same measurement. And if the rate in a lifeless setting is identically zero, no finite supply term describes a route that exists only because the biosphere does — which is the paper's own central claim. The multiplicative form cannot represent it.

Pełny rekord: [`questions/Q-009.md`](questions/Q-009.md)

### [ ] Q-010 · Can a precursor and its product be captured in one series of observations outside a flask?

**open** · wątki T-03, T-11 · zablokowane przez Q-001

Stan: Open. Archived series are the only place it could be met retrospectively.

Zamyka się, gdy: An appearance in a dated series whose precursor is identified in the same material and shown not to have replicated.

- [x] Established as part 2 of the three-part test, met by no natural record (v2.1)
- [ ] Archived series searched for the pairing

> ⚠ This is the same work as Q-001 done twice over, once for rates and once for lineage. It is the only part of the three-part test that no natural record meets.

Pełny rekord: [`questions/Q-010.md`](questions/Q-010.md)

### [ ] Q-016 · What distinguishes an RNA that yields a single product from one that sustains successive generations?

**open** · wątki T-03, T-11

Stan: **The central mechanistic question, and the one this paper would now put first.** Two results point at the host apparatus rather than at the RNA: a bacterial polymerase extends RNA on an RNA template, reportedly without visible inhibition by promoter-bearing DNA; and a plant polymerase is reported to reorganise while copying a viroid, with a host factor mediating the RNA contact, the structural part resting on…

Zamyka się, gdy: A demonstration, for one specified RNA in one specified setting, that products of a first copying become productive templates for a second — distinguished from a continued supply of transcripts from DNA. A negative result that names the stage at which the cycle stops is equally decisive.

- [ ] The stage at which the cycle stops identified for one RNA: template recognition, completion, separation of products, end processing, or re-use
- [ ] Products shown to act as templates, with continued transcription from DNA excluded
- [ ] The result placed against W24, which it tests directly

> ⚠ An increase in the amount of an RNA has several possible causes, and the quantity alone does not separate them. This question replaces a general one — are such beginnings possible — with a specific one that a negative answer also settles: which step forbids them.

Pełny rekord: [`questions/Q-016.md`](questions/Q-016.md)

### [ ] Q-017 · Is an RNA appearing, or is its host?

**open** · wątki T-03, T-06 · zablokowane przez Q-001

Stan: Not asked anywhere in this paper before version 3.2, and it bears directly on every appearance event Q-001 would record. If an RNA depends on a particular microorganism, a rise in its signal may be a rise in that organism. For the entities this paper points at, a host is demonstrated for one obelisk lineage only, so for the rest the absence of host information is itself part of the uncertainty and should be…

Zamyka się, gdy: Paired dynamics of a candidate RNA and its potential host across the same samples, separating three situations: more hosts, more RNA per host, or a new association between them.

- [ ] Candidate RNA and host abundance tracked together where paired data exist
- [ ] The three situations distinguished for at least one event
- [ ] For host-unknown candidates, the uncertainty stated rather than omitted

> ⚠ Each of the three situations leads to a different next study, so collapsing them loses the direction of the work as well as the interpretation.

Pełny rekord: [`questions/Q-017.md`](questions/Q-017.md)

### [ ] Q-019 · Can the pipeline discover the object, or only recover it when given its sequence?

**open** · wątki T-06, T-13

Stan: A method can recover an RNA reliably when handed its exact reference and still fail to flag the same object as a novel candidate. The two abilities are routinely reported as one. This question also carries the stage-by-stage loss record: for each candidate, where it is lost — library preparation, reads, assembly, filtering, interpretation, or comparison across time. A general statement that methods carry biases is…

Zamyka się, gdy: Two separate tests on the same material: recovery of a known target given its reference, and detection of the same object as an unknown candidate with its sequence and family hidden until the result is scored.

- [ ] Recovery test with the reference supplied
- [ ] Discovery test with the reference withheld until scoring
- [ ] A per-stage loss record kept for every candidate

> ⚠ High diagnostic sensitivity is not the same as the ability to discover a new class of object, and this paper's claims about the blind spot of Line 6 need the second, not the first.

Pełny rekord: [`questions/Q-019.md`](questions/Q-019.md)

### [ ] Q-013 · Are species boundaries in the simplest organisms set by data or by a threshold?

**proposed** · wątki T-13 · odblokowuje Q-001

Stan: Proposed in conversation, not yet written into the manuscript. The 90 percent threshold the paper leans on comes from the taxonomy of viroids and was never calibrated for detecting ancestry.

Zamyka się, gdy: A threshold sweep: recompute the cluster counts this paper relies on at several identity cutoffs, and report which conclusions survive. Separately, whether a discontinuity exists in the pairwise identity distribution at all.

- [ ] Threshold sweep over the viroid-like cluster set
- [ ] Gap-or-continuum test for selected groups
- [ ] Cryptic-pair screen against the claims that a form recurs

> ⚠ This cuts both ways and must be reported as such. Morphology under-splits, which strengthens the detectability line but **undermines this paper's own clues that the same forms recur**. Thresholds over-split, which undermines the cluster scatter. Neither direction favours the hypothesis.

Pełny rekord: [`questions/Q-013.md`](questions/Q-013.md)

### [ ] Q-018 · Which appearance events survive a change in the definition of a lineage?

**proposed** · wątki T-11, T-13 · odblokowuje Q-001 · zablokowane przez Q-013

Stan: Raised in version 3.2 as the sharper, event-level form of Q-013. Sequences counted as one lineage at one identity threshold are separate lineages at another, and a change in the length of the assembled region can move the assignment too. If an apparent birth disappears under a small change in the grouping rule, that is information about the stability of the unit of measurement rather than about biology.

Zamyka się, gdy: The same series analysed under several defensible clustering rules, reporting which appearance and loss events persist under all of them.

- [ ] Several defensible lineage definitions specified in advance
- [ ] Appearance and loss events recomputed under each
- [ ] Only the events stable under all of them carried forward

> ⚠ This may matter more than increasing the number of samples analysed, and it is cheaper. It is listed as proposed because it has had no literature pass.

Pełny rekord: [`questions/Q-018.md`](questions/Q-018.md)

### [ ] Q-031 · Czy na brzegu jeziora sodowego obserwowanym przez jedno ponowne zalanie granica tworzy się wokół materii, która już tam była?

**proposed** · wątki T-01, T-02 · odblokowuje Q-026

- [ ] [decide] Czy obserwacja terenowa w ogóle mieści się w zakresie tego projektu; wymaga podróży, sprzętu i sezonu
- [ ] Zaślepiony zestaw kalibracyjny zestawiony, a czułość każdego odczytu przypisana zjawisku, które on wykrywa
- [ ] Lokalne związki tworzące granice i ich stężenie na obserwowanej powierzchni zmierzone, **obie wielkości razem**, zanim stanowisku przypisze się jakąkolwiek szczególną zdolność
- [ ] Jeden epizod ponownego zalania nagrany od chwili sprzed jego rozpoczęcia
- [ ] Odłożony epizod, z modelami prostych procesów dopasowanymi na niezależnych danych

> ⚠ To pytanie dotyczy **granic, a nie dziedziczenia.** Granica tworząca się wokół rozproszonej materii nie jest układem dziedzicznym i powyższa drabina mówi to na każdym szczeblu: dopiero przekazanie różnicy między oddzielnymi jednostkami czyni kandydata, a nawet wtedy to, skąd pochodzi zdolność przekazywania, jest dalszym pytaniem. Przy czterech znaczeniach słowa *nowy* z Sekcji 1.4 nic w tym pytaniu nie sięga…

Pełny rekord: [`questions/Q-031.md`](questions/Q-031.md)

### [ ] Q-032 · Czy kiedykolwiek obserwowano pojedynczą cząstkę albo pojedynczy mikrożel zachowujące aktywność, podczas gdy ich aktywny materiał był wymieniany?

**proposed** · wątki T-02, T-11 · odblokowuje Q-029

Zamyka się, gdy: - Opublikowany szereg czasowy dla pojedynczego obiektu, z aktywnością i składem mierzonymi razem i z wymianą materiału wykazaną, a nie założoną. - Albo zapisany brak takiego szeregu, z zapytaniami użytymi do jego szukania. Każda z tych odpowiedzi ma znaczenie dla Q-029, które pyta, co odróżnia…

- [ ] Przegląd literatury pod kątem aktywności pojedynczej cząstki i pojedynczego mikrożelu śledzonej przez wymianę materiału, z zapisanymi zapytaniami
- [ ] Wynik dla katalizatora kobaltowego uzyskany w całości, a jego twierdzenie podane słowami autorów, a nie z drugiej ręki
- [ ] Dla każdego kandydata: czy wcześniejsza historia przewiduje późniejszą aktywność w warunkach wyrównanych, czy tylko w warunkach, które ją wytworzyły
- [ ] Wynik wpisany do kryterium Q-029 albo brak zapisany wraz z zapytaniami

> ⚠ Oba przytoczone wyżej ustalenia są **z drugiej ręki**: wynik dla kobaltu z raportu innego agenta, a model z audytu gałęzi, którego to repozytorium nadal nie zintegrowało. Niczego w tym pytaniu nie przeczytano tu w całości, a pierwszym krokiem jest to naprawić, a nie na tym budować. Ponadto obiekt, który zachowuje aktywność przez wymianę materiału, jest daleko od twierdzenia pracy. Adsorpcja, powolne uwalnianie,…

Pełny rekord: [`questions/Q-032.md`](questions/Q-032.md)

### [ ] Q-014 · Could origination happen deep in the crust, with slow transport explaining the geography?

**proposed** · wątki T-05, T-07

Stan: Proposed in conversation. Its distinguishing feature is that it supplies a clock: transit time bounds the age of a lineage independently of molecular clocks. It also competes with the designed experiment of Section 20, which looks in biosphere debris rather than in the deep crust, and that fork should be stated rather than hidden.

Zamyka się, gdy: A depth gradient in unplaceable sequence, and a biogeography that follows flow paths rather than chance.

- [ ] Depth gradient tested on existing drilling data
- [ ] Flow-path biogeography tested: the same lineage in sites sharing a path, absent from sites that do not share one
- [ ] Isolation age against divergence from surface relatives

> ⚠ **Continental deep fracture water cannot be the venue**: water isolated for hundreds of millions of years transports nothing, so that part of the deep biosphere is compartmentalised rather than a conveyor. Oceanic crust with ridge-flank circulation is the candidate. The paper's clue about a bacterium identical across three continents is continental and therefore does **not** support this mechanism.

Pełny rekord: [`questions/Q-014.md`](questions/Q-014.md)

### [ ] Q-027 · Ile nierozpoznanych zdarzeń tego rodzaju leży w literaturze enzymologicznej?

**proposed** · wątki T-02, T-13

Stan: Tanie, i sprawdza drugie z trzech wyzwań audytu: że granica między badaniami nad początkami a biologią molekularną jest granicą wydziałów, a nie granicą naturalną. Jeśli polimeraza komórkowa może wytworzyć RNA, które się propaguje, to takie zdarzenia zachodziły na stołach laboratoryjnych, zanim chemia prebiotyczna ustaliła swoje słownictwo, i zostały odłożone do innej szuflady. Dwie prace z Q-021 znaleziono w ten…

Zamyka się, gdy: Przeszukanie prac enzymologicznych pod kątem reakcji, w których RNA stało się matrycą, a autorzy opisali to jako artefakt, zanieczyszczenie albo niewyjaśniony produkt.

- [ ] Terminy wyszukiwania zaprojektowane wokół słów, których użyliby enzymolodzy
- [ ] Kandydujące doniesienia zebrane wraz z tym, co wywnioskowali ich autorzy
- [ ] Liczba podana, także zero

> ⚠ Reakcja opisana jako artefakt zwykle jest artefaktem i to wyszukiwanie zwróci głównie takie. Jego wartość leży w tym, czy jakikolwiek przypadek ma kontrole pozwalające odczytać go inaczej, a garść takich przypadków zamieniłaby drugie wyzwanie ze spekulacji w ustalenie.

Pełny rekord: [`questions/Q-027.md`](questions/Q-027.md)

### [~] Q-028 · Czy trzy doniesienia o RNA pojawiającym się bez dodanej matrycy to jeden mechanizm, mianowicie wydłużanie zagiętego wstecz końca 3' na matrycy wewnątrzcząsteczkowej?

**answered** · wątki T-02, T-11 · odblokowuje Q-022, Q-023 · zablokowane przez Q-021

Zamyka się, gdy: - Każda z trzech przeczytana w pełnym tekście, z dowodami na *cis* i na *trans* zestawionymi osobno dla każdej. - Konkretnie dla 2001: czy autokatalityczna amplifikacja, o której donosi abstrakt, daje się pogodzić z mechanizmem wewnątrzcząsteczkowym, o którym donosi ten sam abstrakt. Jedno i…

- [x] Przeczytać Galls 2025 konkretnie pod kątem doświadczeń cis/trans
- [x] Uzyskać pełny tekst Gholamalipour 2018, wraz z suplementem
- [ ] Uzyskać pełny tekst Wettich 2001; zob. Q-021; nieosiągalny z tej maszyny
- [x] Zestawić w tabeli i zapisać werdykt względem poziomu L4
- [x] Sprawdzić, czy opublikowane próbki pozwalają prześledzić trzeci produkt z Fig. S20C. Pozycja 4 w S5 oznacza różne odniesienia RNA w dniach 1 i 5. Obie biblioteki są zidentyfikowane, ale zapisy zostawiają nierozstrzygnięty fizyczny związek ich naczyń i nie dostarczają żadnego powiązania pojedynczej matrycy z produktem. [Tabele źródłowe i akcesje](https://github.com/clickbytes/recurrent-abiogenesis/blob/master/analysis/jain-s20c-provenance.md)
- [ ] Wznowić śledzenie tego produktu, jeśli nowe dowody powiążą w jednej reakcji pojedynczy prekursor, jego pierwszą osobną nić komplementarną i późniejsze użycie tej nici jako matrycy.
- [ ] Dokończyć sprawdzenie pełnej biblioteki SRR10059936, jeśli dostępny stanie się kompletny plik drugich odczytów; wynik z próby pozostaje osobnym pomiarem
- [ ] Szersze zapytanie, niezamknięte: jakikolwiek przypadek kopiowania w *trans* na materiale, który nie miał wcześniej architektury replikonu

Pełny rekord: [`questions/Q-028.md`](questions/Q-028.md)

### [~] Q-002 · How much of the catalogue has never been tested by sequence?

**answered** · wątki T-13

Stan: Not a new question. This is the dark-taxa subfield's own question and the paper cites it rather than proposing it. The residual is narrow: the rate at which placements are reopened.

Zamyka się, gdy: A count by kingdom and year of description, which the dark-taxa literature already provides.

- [x] Literature located (v2.3)
- [x] Novelty claim withdrawn (v2.3)
- [ ] Reopening rate of placements per year, which nobody appears to report

> ⚠ The most quoted global figure, about 15 percent, traces to one marker at one historical database state and must not be extended to all data types or to the present.

Pełny rekord: [`questions/Q-002.md`](questions/Q-002.md)

### [~] Q-003 · How many predicted protein folds have no sequence-detectable relative?

**answered** · wątki T-06, T-13

Stan: Substantially answered elsewhere: 1,080,862 of 2,597,930 clusters unannotated, or 41.60 percent, against 4.01 percent counted over all entries. Withdrawn as a proposal; the figures become a control.

Zamyka się, gdy: The published clustering applied to this register's own records, with database version and date per record.

- [x] Published clustering located; figures updated to the current release (v2.6)
- [x] Register audited against published searches (v2.6)
- [ ] Applicable searches run and dated for the records where a protein criterion applies

> ⚠ Structural darkness is concentrated in small clusters of short representatives, which is what divergence beyond recognition predicts and not what a separate genealogy at appreciable abundance predicts.

Pełny rekord: [`questions/Q-003.md`](questions/Q-003.md)

### [~] Q-024 · Czy gęstość sygnatury kompetencji przewiduje, gdzie znajduje się replikony?

**answered** · wątki T-06, T-11 · zablokowane przez Q-023

Stan: **Jedyny test w programie, którego napływ nie może naśladować**, i dlatego ma on większe znaczenie, niż sugeruje jego miejsce w kolejce. Przybycie z zewnątrz nie wie nic o składzie sekwencji gospodarza. Jeśli gęstość sygnatur przewiduje, gdzie występują replikony, jest to różnica między hipotezami, a nie kolejny kandydat. Zaproponowane w wersji 3.4 i zależne od tego, czy Q-023 w ogóle da sygnaturę.

Zamyka się, gdy: Test prospektywny: gęstość sygnatur zmierzona w transkryptomach gospodarzy, użyta do przewidzenia, którzy gospodarze niosą replikony, i oceniona względem wyniku.

- [ ] Sygnatura dostępna z Q-023
- [ ] Przewidywanie zarejestrowane przed obejrzeniem wyniku
- [ ] Ocenione względem gospodarzy ze znanymi replikonami i bez nich

> ⚠ Przewidywanie musi zostać zapisane przed spojrzeniem, bo inaczej staje się szukaniem wzorców po fakcie, na którym ten projekt już wcześniej sam się przyłapał. Zakres gospodarzy jest zakłócony przez głębokość próbkowania, więc porównanie wymaga gospodarzy dopasowanych pod względem tego, jak dobrze zostali zsekwencjonowani.

Pełny rekord: [`questions/Q-024.md`](questions/Q-024.md)

### [~] Q-025 · Czy kompetencja jest zyskiwana i tracona w obrębie jednej linii?

**answered** · wątki T-11, T-13

Stan: **Pytanie, które rozstrzyga, czy rejestr jest niewłaściwym narzędziem z powodu głębokiego czy płytkiego.** Jeśli kompetencja jest stanem, w który linia wchodzi i z którego wychodzi, to niezależny początek nie jest właściwością obiektu, rejestr grupuje rzeczy według czegoś, czego żadna z nich nie ma sama z siebie, a D-0016 wynika dla całego projektu, a nie dla jednego słowa. Zgłoszone w wersji 3.4.

Zamyka się, gdy: Jedna linia, u której zaobserwowano nabycie kompetencji replikacyjnej, a później jej utratę, albo odwrotnie, przy tożsamości linii niezależnej od kompetencji.

- [x] Kandydująca linia z kompetencją zmienną w zależności od warunków albo czasu
- [x] Tożsamość linii ustalona niezależnie od kompetencji
- [ ] Zysk i utrata odróżnione od pojawienia się i zniknięcia cząsteczki

> ⚠ Utrata kompetencji i utrata cząsteczki wyglądają w danych sekwencyjnych identycznie, i jest to to samo zlanie, które Q-017 podnosi dla gospodarzy. Kompetencja warunkowa wykazana in vitro jest słabszym dowodem niż taka, której zmienność zaobserwowano w linii, która trwa.

Pełny rekord: [`questions/Q-025.md`](questions/Q-025.md)

### [x] Q-011 · For short replicators, is the number of origins recoverable from sequence at all?

**closed** · wątki T-11, T-12

Stan: **Answered, and it split in two.** The number of roots represented by sampled RNA is recoverable in principle, because the two models differ at every finite branch length, but no test has uniformly high power. The total historical number is formally non-identifiable whatever the data. And origin is establishable retrospectively, so the earlier claim that the question is decidable only prospectively was wrong.

Zamyka się, gdy: Settled by the audit of version 2.6; see D-0008.

- [x] Identifiability of the two models established (v2.6)
- [x] Non-identifiability of the historical total established (v2.6)
- [x] Earlier formulation withdrawn (v2.6)

> ⚠ The ban on counting survives and is permanent: no count of records, clusters or first detections estimates the number of origins, whatever the sampling effort.

Pełny rekord: [`questions/Q-011.md`](questions/Q-011.md)

### [x] Q-012 · How precise is the primary literature about what it claims?

**closed** · wątki T-14

Stan: **Answered against the paper.** Fifteen of thirty separate material from capacity, and the earliest paper in the dispute gave a numerical contamination control. Imprecision does not explain a half-century dispute.

Zamyka się, gdy: Thirty primary papers coded on three dimensions.

- [x] Thirty papers coded (v2.6)
- [x] Strong form of Line 14 withdrawn (v2.6)

> ⚠ Across the thirty, **none** claims origination from matter that was never alive, and seventeen claim a propagation unit formed from pre-existing material. That is the clearest available statement of where the boldest strength stands, and it comes from the literature rather than from us.

Pełny rekord: [`questions/Q-012.md`](questions/Q-012.md)

### [x] Q-015 · Does the number of distinct architectures saturate while sequence families keep growing?

**closed** · wątki T-12

Stan: **Closed against the proposal in version 3.4, by the audit that raised it.** The prediction was that frequent beginnings in a small set of attractors make the number of architectures saturate while sequence families keep growing, and that a single old origin makes both grow together. It does not discriminate: **structural conservation under sequence divergence produces the same curve.** One origin whose descendants…

Zamyka się, gdy: Accumulation curves for architecture against sequence family, over increasing metatranscriptome sampling.

- [x] Architecture classes defined independently of sequence — the premise, and it is where the prediction fails
- [x] Accumulation curves plotted for both — withdrawn: the two hypotheses predict the same curve
- [x] The positive pattern of a laboratory-born replicator applied to catalogued entities — moved to Q-023, where it is about a signature rather than a count
- [x] The environment-signature prediction tested on obelisks from three habitats — moved to Q-024, which is prospective and cannot be mimicked by influx

> ⚠ Convergence is demonstrated only at the scale of tens of nucleotides. An obelisk is about a thousand, thirty times above the demonstrated range, so the claim that whole architectures recur needs a threshold nobody has measured.

Pełny rekord: [`questions/Q-015.md`](questions/Q-015.md)
