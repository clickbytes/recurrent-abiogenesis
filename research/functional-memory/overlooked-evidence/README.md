# Archeologia danych i klasyfikacji — FM-003

**Cel:** znaleźć materiał nadający się do ponownego badania funkcji, nie automatycznie ogłaszać błędy klasyfikacji ani nowe organizmy. Brak identyfikacji może wynikać z jakości obrazu, braku wzorca, nieadekwatnej metody, rozkładu lub artefaktu.

## Zasoby startowe

| ID | Zasób i dostęp | Pierwsza praca | Ograniczenia |
| --- | --- | --- | --- |
| D01 | [WHOI/IFCB guide](https://whoigit.github.io/whoi-plankton/) i [IFCB dashboard](https://ifcb-data.whoi.edu/) | Sprawdzić rozmiary, wersje, dostęp do zbioru obrazów, klasy unknown2, detritus, detritus_clear, fiber, mix, bad; dobrać znane kontrole. | Przewodnik klas nie jest samym pełnym zbiorem; liczba obrazów i dostęp do 3,5 mln+ z rozmowy wymagają przypięcia do konkretnej wersji. Zakres optyki nie pozwala zakładać obserwacji cząstek nanometrowych K01. |
| D02 | [IODP Expedition 357](https://publications.iodp.org/proceedings/357/357title.html), [summary](https://doi.org/10.14379/iodp.proc.357.101.2017) | Zidentyfikować obrazy i mapy żył, szczelin, rdzeni oraz powiązane dane chemiczne; ekspedycja pozyskała około 57 m rdzeni. | Utrwalone próbki i zdjęcia są migawkami, nie przebiegiem rozwoju; dostęp do fizycznych próbek podlega zasadom repozytorium i nie został uzyskany. |
| D03 | [Matreux 2024](https://doi.org/10.1038/s41586-024-07193-7), dane i kod wskazane przy publikacji | Pobrać wersję danych o separacji i zatężaniu; odtworzyć efekt oraz niepewności, zestawić ze stratami i progiem FM-A. | Modelowe szczeliny; nie pomiar naturalnej abiogenezy. |
| D04 | [ChemOrigins](https://chemorigins.bact.wisc.edu/), [pinned data](https://github.com/brunocuevas/chemorigins-data/tree/a08a1bf72ef8ddd22ea0bb993bd75724fb27f769) | Uzupełnić warunki dla małego źródłowo uzasadnionego modułu; wykorzystać audyty FM-001/002. | Graf reakcji nie wystarcza; brak wpisu nie jest chemiczną niemożliwością. |
| D05 | [PANGAEA](https://www.pangaea.de/) | Odnaleźć konkretne zbiory o chemii wody i minerałów, próbkach osadów i środowiskach hydrotermalnych, następnie zapisać DOI i identyfikatory próbek. | Portal, nie wyselekcjonowany zbiór; nie pobrano jeszcze konkretnych rekordów. |
| D06 | [Wu 2016](https://doi.org/10.1038/srep28817) | Najpierw pełny tekst, suplementy, źródłowe dane i kwerenda cytowań. | Sprawdzono fragmenty wyników i metodyki, nie odzyskano tabel surowych pomiarów; nie wykazano odnowy funkcji. |

## Hasła i obszary szukania

unknown particles, unclassified objects, unidentified structures, detritus, abiotic aggregates, unassigned peaks, artifacts, biomorphs, mineral-organic particles, colloids, chemical gardens, self-assembly, history dependence, functional memory, autocatalysis, adsorption, nucleation, phase separation, templating, chemical heredity, nanoparticle growth, serial filtration, vesicle selection.

Przeszukiwać źródła z chemii koloidów, mineralogii, geochemii, mikroskopii, oceanografii, chemii układów, astrobiologii i badań pochodzenia życia. Dla każdej kwerendy: baza, data, dokładne słowa, zakres lat i język, reguła włączenia/wyłączenia, deduplikacja, liczba wyników i etap odczytu. Nie wnioskować o nowości projektu z braku wyniku w pojedynczej wyszukiwarce.

## Ślepy pilotaż obrazów (plan, nie wykonano)

Po potwierdzeniu dostępności i optyki wybrać wstępnie 200 obrazów z każdej z pięciu wcześniej zdefiniowanych klas: dwa typy niepewnych/odpadów, materiał niebiologiczny, znany obiekt biologiczny i piąta klasa kontrolna dopasowana do urządzenia. Propozycja pięciu klas i 1000 obrazów to budżet pilotażu, nie obliczona moc statystyczna. Ostateczne klasy i liczebności należy zamrozić przed oceną, po sprawdzeniu dostępności; unikać zmiany kryteriów po wynikach.

1. Zapisać identyfikatory próbek, urządzenie, ustawienia, rozdzielczość, pole widzenia, progi wyzwolenia, zakres wykrywalnych rozmiarów i przygotowanie materiału.
2. Losować w ramach klas z ustalonym seedem; zachować identyfikatory rejsu, czasu, próbki i partii. Nie dzielić powiązanych obrazów tej samej próbki między zbiory uczenia i testu.
3. Ukryć klasy przed oceną (oryginalne etykiety zachować w osobnej tabeli). Ustalić kryteria morfologiczne przed przeglądem: rozmiar, kształt, granice, powtarzalność, możliwy artefakt; użyć znanych kontroli i oceny niepewności. Nie nadawać etykiety „życie” na podstawie obrazu.
4. W razie stosowania grupowania algorytmicznego zamrozić metodę i walidować na odrębnych próbkach. Raportować błędy przypisania i klasę nierozstrzygniętą, nie ranking biologicznej niezwykłości.
5. Odsłonić etykiety i porównać wyniki. Powtarzalny obiekt rozpoznawany w różnych niezależnych próbkach uzasadnia sprawdzenie danych o składzie i czasie; nie dowodzi powstawania nowego życia.
6. Jeśli nie ma danych dynamicznych, zapisać nierozstrzygalność funkcji i pochodzenia, zamiast wnioskować je z obrazu. Jeżeli aparatura nie obejmuje rozmiarów poszukiwanych obiektów, zamknąć to zastosowanie i szukać odpowiednich archiwów.

### Format zapisu każdej obserwacji

ID | dataset/version | sample/event | original_label | blind_label | detector/size_range | image_or_signal_ref | conventional_explanation | unresolved_reason | available_time_series/composition | proposed_test | source_read_level | status.

Przechowywać wyniki dodatnie, zwykłe wyjaśnienia i wszystkie wykluczenia. Nie zbierać wyłącznie podejrzanych przykładów. Nie zastępować źródłowej dokumentacji obrazami ilustracyjnymi z wyszukiwarki.

## Stan obecny i kolejne działania

Rejestr otwarty; nie wykonano pobierania zbiorów, oznaczania obrazów, digitalizacji wykresów ani wniosku o próbki w FM-003. Priorytet: D06/K01 oraz D03/K06; D01 jest osobnym pilotażem na skalę optyczną, D02/D05 pomagają wybrać próbki i powiązać je z warunkami naturalnymi. D04 pozostaje zasobem mechanistycznym.

Zob. [kandydaci](../candidates/README.md), [eksperymenty](../experiments/README.md), [rejestr źródeł](../SOURCES-FM003.md).