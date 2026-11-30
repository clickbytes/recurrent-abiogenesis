# FM-004 — Funkcjonowanie bez zaobserwowanego namnażania

**30 listopada 2026 — wyniki teoretyczne, audyt tekstów źródłowych i plan dalszych pomiarów.** Kontynuacja [FM-004 planu](FM-004-PLAN.md), [FM-003](FM-003-PL.md), [FM-002](FM-002-PL.md). Nie dowód współczesnej abiogenezy.

## Wniosek

Wcześniejsza organizacja chemiczna, rzadkie zdarzenia namnażania i przejścia zależne od warunków można badać w jednym programie, lecz trzeba liczyć różne zdarzenia osobno. Najważniejszy nowy wynik teoretyczny: średni udział sprzyjających warunków nie wystarcza do ustalenia szansy wykrycia. Wspólne, rzadko zmieniające się środowisko może sprawić, że nawet duża liczba obserwowanych jednostek daje niewiele niezależnych okazji. Z kolei przy tworzeniu nowych zalążków liczy się kolejność okien środowiskowych.

## 1. Co mierzymy

Cztery odrębne właściwości: F — podtrzymywanie określonej funkcji; N — odnowa materiału tworzącego jej organizację; P — pierwsza osobna jednostka zdolna do funkcji; H — przekazywanie odróżnialnej zmienności. Dodatkowo rozdzielamy A — nabycie/odzyskanie/aktywację kompetencji i O — niezależne pochodzenie. Funkcję mierzymy na zdefiniowanym układzie lub powierzchni, niekoniecznie osobniku; namnażanie na udokumentowanej jednostce; powstanie dziedzicznego systemu na ekspozycji w odpowiednim środowisku. Nie wstawiamy zera za brak danych. Pełne definicje, mianowniki, metadane, kontrole i kryteria osłabienia w [measurement-and-falsifiers.md](measurement-and-falsifiers.md).

## 2. Wynik obliczeń: rzadkie kopiowanie już obecnej jednostki

Przykład, nie dane przyrodnicze: 100 stale obecnych rodziców przez 30 dni, tempo 0.01 aktu kopiowania na sprzyjający dzień każdego rodzica, skuteczność wykrycia 0.8. Przy znanym udziale sprzyjających warunków f=1, 0.1, 0.01 szansa zera wykrytych zdarzeń to odpowiednio 3.78e-11, 0.090718, 0.786628. Przy f=0 nie uzyskujemy ograniczenia tempa w sprzyjających warunkach. Przy f=.01 i pozostałych założeniach 95% szansa wykrycia wymaga około 374.5 dnia, nie dowolnie określonego 'długiego czasu'. Wniosek: raportować rzeczywiste jednostko-dni zagrożone zdarzeniem i q, nie tylko czas kalendarzowy.

Ważniejszy wynik: jeśli sprzyjające warunki są losowe i wspólne, trzeba uśrednić prawdopodobieństwo braku zdarzenia po historiach środowiska. Gdy średnio sprzyjają przez 10% czasu, dwustanowy model ze średnim tempem zmian alpha+beta=.1/dzień i stacjonarnym f=.1 daje około 70.24% szansy zera wykrytych zdarzeń, zamiast 9.07% dla znanej, równomiernie rozłożonej ekspozycji. Niezależne bramki dla wszystkich jednostek dają 10.16%. 50 000 symulowanych historii wspólnej bramki dało 70.488% (błąd standardowy około .2045 punktu procentowego). To sprawdzenie modelu, nie 50 000 doświadczeń chemicznych.

## 3. Wynik obliczeń: powstanie nowej jednostki to inny proces

Zalążki mogą powstawać z intensywnością lambda, ustanawiać się z intensywnością k lub zanikać z intensywnością d. Zdefiniowany pierwszy sukces odróżnić od namnażania istniejącego rodzica. Odtworzono nieidentyfikowalność przykładu z dodatkowego audytu: dwa różne zestawy parametrów dają identyczną krzywą bez zasiewu, lecz różne prawdopodobieństwo sukcesu pojedynczego dodanego zalążka. Warunek porównywalności: ten sam przebieg środowiskowy, niezależność i brak wpływu zasiewu na innych; nie dzielić bezkrytycznie marginalnych mieszanin wspólnej bramki.

W nowym przykładzie 30 dni, trzy dni sprzyjające, stałe powstawanie i straty: szansa wykrycia pierwszego ustanowienia w początkowo pustym środowisku wynosi 10.54%, gdy okno jest na początku, i 62.54%, gdy jest na końcu. Zalążki mogą gromadzić się przed późnym oknem. Natomiast pojedynczy już obecny rodzic z ryzykiem zaniku kopiuje z większą szansą w oknie wczesnym (2.20% vs .57%). Bez utraty, dla stałej liczby rodziców, kolejność znanej ekspozycji nie zmienia P(0). To pokazuje, dlaczego same pomiary późnej próbki nie odróżnią powstania, utrzymania i rzadkiej replikacji.

Dokładne równania, warunki, kod i dane syntetyczne: [model](analysis/fm004/README.md), [wyniki](analysis/fm004/results.json). Kod wykonano z 11 kontrolami analitycznymi i jedną kontrolą Monte Carlo.

## 4. Audyt minerałów i DHA

Ten sam związek (DHA) występuje jako produkt doświadczenia Vinogradoff i jako dostarczany inicjator w standardowym doświadczeniu de Jonga. Z przekazanego SI audytu: 90, 12.8 i 25.6 µM po 2,7,45 dniach. W standardowym układzie de Jonga 35 mM. Przeliczone ilorazy 389, 2734, 1367. Przy zachowaniu całej ilości 90 nmol z 1 mL próbki dwudniowej można uzyskać co najwyżej około 2.57 µL roztworu o 35 mM, jeśli nie powstaje dodatkowe DHA. To warunek bilansu, nie potwierdzony proces zatężania ani minimalna skuteczna dawka.

Główne publikacje różnią się również początkowym formaldehydem, minerałami, jonami, sposobem odnawiania substratów, czasem i metodą pomiaru. Oliwin nie jest wymieniony w dziewięciu minerałach drugiej pracy. Pierwsze doświadczenie używa nominalnie 80 °C, anoksycznej wody i osobnych próbek czasowych; końcowe pH FO bliskie obojętnemu, w drugim podawane zasadowe reagenty. Ostateczne warunki drugiej procedury wymagają SI. Matreux pokazuje mechanizm selektywnego zatężania, ale względne wzbogacenie nie jest absolutnym stężeniem DHA.

Werdykt: **trop konkretny, połączenie chemiczne niepotwierdzone.** Nie udało się odzyskać obu suplementów; wartości z S1 nadal cytujemy jako przekazany audyt, a nie niezależnie odczytane. Brakująca obserwacja: historia powierzchni przy źródłowo dostępnym DHA i dopasowanych innych warunkach, oddzielona od pasywnej retencji katalizatora. Szczegóły [audyt minerałów](reports/mineral_bridge_fm004.md).

## 5. K01 — cząstki mineralno-organiczne

Przeanalizowano tekst główny Wu 2016, wyniki, metody i podpisy rycin 1–7. Dziewięć cykli filtracji i inkubacji dotyczy tej samej wody, nie dziewięciu pokoleń ani niezależnych prób. Filtry mają nominalnie 220/450 nm; obserwowane później obiekty 20–800 nm. Nie ma gwarancji usunięcia wszystkich drobnych zalążków. DLS mierzy względne jednostki cząstek, nie śledzi potomstwa. NaCl i sposób przygotowania zmieniają wyniki, wykazano niebiologiczne fazy mineralne; zdjęcia podobne do podziału wykonano po przygotowaniu (m.in. autoklawowaniu i zamrożeniu w Fig 7). Proteiny mogą być związanym materiałem pochodzącym z biosfery. Autorzy wprost omawiają błędną interpretację nanobakterii; problem podobieństwa do życia nie został przez nich przeoczony.

K01 ma zatem największą wartość jako **kontrola zwykłej chemii, która wygląda jak życie**, oraz potencjalne podłoże testu niezmierzonej funkcji. Nie podwyższamy jego statusu do kandydata na niezależne życie. Nie wykluczamy funkcji, której nie zmierzono. Dane potrzebne do dalszej analizy: surowe przebiegi DLS i kalibracja, identyfikatory niezależnych prób, retencja po filtracji, bilans składników, śledzenie struktury i funkcji; S1/S2 nieotwarte. Nie wykonano pełnego audytu cytowań ani digitalizacji obrazów. Szczegóły [K01](reports/k01_audit_fm004.md).

## 6. Wynik, który osłabi każdy kierunek

Jeżeli powierzchnia działa wyłącznie dzięki zachowanemu katalizatorowi — pamięć środowiska, nie dowód odnowy organizacji. Jeżeli cząstka rośnie wskutek wytrącania/adsorpcji — nie dowód potomstwa. Jeżeli foldamer tylko dostarcza materiał już ustanowionemu replikatorowi — nie dowód sprzyjania pierwszej inicjacji. Jeżeli kompetencja pochodzi z wcześniej działającego układu — odzyskanie lub aktywacja, nie niezależne narodziny. Jeżeli zero zdarzeń przy odpowiednio skalibrowanej ekspozycji wyklucza określone minimalne tempo — odrzucić ten warunek, nie stwierdzać 'nigdy nie replikuje się'. [Pełna karta porównań i reguły](measurement-and-falsifiers.md).

## 7. Co dalej, bez rozmywania projektu

- FM-A: ograniczyć się do jednego wykonalnego modułu mineralnego (DHA i historia powierzchni). Odzyskać suplementy, odzyskać zakres niskich dawek i warunków; jeśli brak pomiaru, zapisać dokładnie lukę. Rozróżnić przejście materiału i ustanowienie jednostki.
- FM-C: K01 jako kontrola morfologii; pozyskać źródłowe dane i test nieoptycznej funkcji, nie szukać biologii w obrazie. Wspólny cykl w jednej wodzie nie jest niezależną ekspozycją. K06 jako osobny mechanizm koncentracji, nie zamknięta ścieżka.
- FM-B: zachować rozróżnienie nukleacji, wzrostu i transmisji; znane układy warunkowe jako kalibracja, nie nowe początki. Następne badanie rozstrzyga historię i przyczynę, a nie dodaje więcej luźnych kandydatów.

Status: FM-Q14 (definicje) i FM-Q15 (zdefiniowane modele) wykonane teoretycznie; FM-Q17 (prospektywne rozróżnienia) zaprojektowane, nie wykonane testy; FM-Q16 i FM-Q09 zaawansowane, ale nie zamknięte z powodu danych/SI. Nie zmieniono głównej hipotezy, nie oszacowano naturalnego tempa niezależnych początków. [Rejestr źródeł](SOURCES-FM004.md) podaje ograniczenia. W tym kroku nie uruchamiano walidatora głównego manuskryptu ani FM-002. Wszystkie nowe liczby modelowe są syntetyczne, a rachunki DHA warunkowe na przekazanych liczbach.
