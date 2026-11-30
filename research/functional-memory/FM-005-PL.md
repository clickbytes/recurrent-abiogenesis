# FM-005 — Przetrwanie bez namnażania

2026-11-30. Kontynuacja FM-004. Wyniki teoretyczne i audyt wybranych źródeł; nie odkrycie nowego życia. Główna gałąź w chwili odczytu: e4aabeb383c400388aa7d482857bc7d04cb8b109; jej aktualny abstrakt zachowuje rozróżnienie między aktywacją kompetencji a niezależnym pochodzeniem. Nie zmieniono master.

## Najważniejsze ustalenie

Próg utrzymania organizacji może być niższy niż próg jej powstania. Chen, Sommer i Harmon (PNAS 2026, DOI 10.1073/pnas.2524346123) już opisali taki teoretyczny mechanizm dla kropli z polimeryzacją zasilaną chemicznie. Nie przypisujemy sobie odkrycia tej idei. Nowa analiza bada skończoną liczbę aktywnych składników i skutki rzadkiego podziału, jawnie narzuconego w modelu.

Trzeba rozdzielić: (a) bierne zachowanie starego materiału, (b) ciągłą odnowę funkcji, (c) zatrzymanie i późniejsze wznowienie działania, (d) powstanie kolejnej odrębnej funkcjonalnej jednostki, (e) dziedziczenie różnych stanów. Nie nazywamy układu bez obserwowanej replikacji życiem na podstawie a–c. Powielanie składnika wewnętrznego nie jest tym samym co podział całej jednostki, a model odnowy zakłada już autokatalityczny mechanizm. Bez jego wyjaśnienia nie wykazujemy nabycia kompetencji ani pochodzenia.

## Wynik 1: odnowa i przetrwanie

Przy 24 umownych miejscach na składniki, 12 początkowych aktywnych jednostkach, progu funkcji 4, szybkości odnowy .3/dzień i utraty .1/dzień przez 100 dni bez podziału:
- funkcja na końcu 99.87496%, nieprzerwanie 98.49186%; oczekiwana liczba aktywnych składników 15.403;
- średnia liczba pierwotnych aktywnych składników .000544799; dolne ograniczenie prawdopodobieństwa funkcji na końcu i braku tych pierwotnych składników 99.82048%;
- bez odnowy i przy tych samych stratach funkcja na końcu praktycznie zero (2.10e-15).

Ważna kontrola: bez odnowy można dopasować to samo prawdopodobieństwo funkcji na końcu, wystarczy zmniejszyć tempo utraty do .00340776/dzień. Wtedy cały aktywny materiał pozostaje stary. Sama trwałość nie dowodzi odnowy; potrzeba śledzenia materiału właściwego dla funkcji. Model skończony bez nowego zasiewu i z dodatnimi stratami nie gwarantuje nieskończonego istnienia.

## Wynik 2: podział może prowadzić do utraty funkcji

Model rozdziela aktywne składniki losowo pomiędzy dwie jednostki w krótkim oknie. Podział i dopływ świeżego materiału narzucono, a nie wyprowadzono fizycznie. Przy takim samym progu funkcji 4 i liczbie miejsc 24 obliczono asymptotyczny mnożnik średniej liczebności na cykl (rho):

| Odnowa w oczekiwaniu | 10 dni | 30 dni | 100 dni |
| --- | ---: | ---: | ---: |
| .05/dzień | .840 | .245 | .00481 |
| .10/dzień | 1.087 | .668 | .140 |
| .20/dzień | 1.377 | 1.366 | 1.297 |
| .30/dzień | 1.468 | 1.483 | 1.483 |

Poniżej 1, w przyjętym modelu niezależnych linii, populacja wymiera; powyżej 1 może przetrwać, ale nie musi. Przy aOff=.05 i 10 dniach pierwsza dobrze zaopatrzona jednostka daje średnio 1.199 zdolnych do funkcji jednostek w pierwszym cyklu, mimo że rho=.840. Wzrost w pierwszym cyklu nie dowodzi zatem utrzymania linii. Przy aOff=.3, 100 dniach i pSplit=.5 rho=1.483; przy pSplit=.05 nadal 1.048. Bez podziału rho=.99918 i żadnego powielania całych jednostek. Przy m=4, N=8 rho=.506, N=12 rho=1.042, N=24 rho=1.483. Im mniej zasobów do podziału, tym większe ryzyko utraty zdolności w potomnej jednostce. To ilustracja kosztu, nie uniwersalne prawo rozmiaru.

Kod, wyniki, dokładne równania i założenia: [analysis/fm005](analysis/fm005/README.md). 10 000 niezależnych symulowanych ścieżek (ustalony seed), 11 kontroli, dokładne numeryczne rozwiązanie łańcucha stanów i przedziały ilorazowe dla rho. Wszystkie czasy i szybkości modelowe są syntetyczne. Nie modelujemy chemicznie skalibrowanego modułu DHA, nie przewidujemy przyrodniczych czasów replikacji. Nie przeprowadzono nowych eksperymentów.

## Wynik 3: istniejące eksperymenty wyznaczają mocniejsze kontrole

- Tena-Solsona et al. 2018: krople osłaniały produkty reakcji przed rozpadem; po uzupełnieniu paliwa promień rósł, liczba w określonym doświadczeniu nie. Jest to mechanizm selekcji trwałości, nie rozmnażanie.
- Krople aktywne 2020: faktyczne odrywanie się fragmentów może towarzyszyć rozpadowi; część fragmentów zanika po dziesiątkach sekund. Obraz podziału nie wystarcza do wykazania nowej działającej jednostki.
- Machatzke et al. 2026: dostarczone, krótkie niereplikujące DNA modyfikuje zachowanie i trwałość kropli peptydowo-RNA. G-rich może pozostawiać trwałą uwięzioną strukturę, która rośnie po ponownym dostarczeniu paliwa; nie dowodzi odnowy nośnika informacji. A-rich może skracać trwałość. Nie oznacza to kierunkowego progresu. Najciekawszy nowy trop eksperymentalny do reanalizy funkcji przed dziedziczeniem.
- Coacervate 2021: pięć cykli odżywiania i mechanicznego rozdzielania stanowi kontrolę narzuconego podziału; nie wykazuje samorzutnego pochodzenia mechanizmu.

Dla Machatzke niezależnie przeliczyliśmy częstości zaproponowanej reguły sekwencji 30-merów przy nominalnie niezależnych pozycjach. W bibliotece równomiernej 0.02136% spełnia regułę, a w bibliotece 76% A — 33.44%; same co najmniej 20 A kolejno — 1.405% tej drugiej. Odtworzenie rachunku autorów, nie ponowny odczyt sekwencjonowania. Nie oznacza, że te odsetki mają sprawdzoną aktywność. Publiczny XLSX i archiwum kodu nie zostały odzyskane; dane SRA wskazano, nie pobrano.

[Pełny audyt źródeł i granic](reports/maintenance_sources_fm005.md).

## Konsekwencja dla hipotezy i kierunki

Najważniejsze pytanie brzmi nie „czy zalążek istnieje długo”, ale „czy zachowuje funkcję po wymianie składnika odpowiedzialnego za funkcję, czy potrafi wznowić działanie po niedoborze i czy jego potomna jednostka również to potrafi”. Rozszerzamy E21–E25, nie definiujemy życia na nowo.

Priorytet kolejnej iteracji: uzyskać XLSX i metadane Machatzke, rozróżnić czas utraty materiału od czasu utraty funkcji i ocenzurowane krzywe OD, porównać dopasowaną retencję oraz odnowę. Zbadać K02 mikrożele jako naturalny analog, nie przypisywać im cech syntetycznych kropli. Zachować FM-Q16 (DHA), FM-Q09 (K01) i wcześniejsze luki: nowe źródło ich nie zamyka. Dla fizycznego podziału testować nie sam fakt fragmentacji, lecz kolejną funkcjonalną jednostkę i dalsze cykle. FM-B wymaga alternatywnych przekazywalnych stanów i pochodzenia, nie samego mnożnika rho. Ostateczny cel projektu — niezależna geneza w naturze — pozostaje niespełniony.

Wyniki osłabiające: jeśli pasywna retencja wyjaśnia funkcję, nie deklarować odnowy; jeśli fragmenty zanikają, nie deklarować propagacji; jeśli nowy stan jedynie aktywuje lub przywraca odziedziczony mechanizm, nie liczyć niezależnego początku. Jeśli model nie działa bez narzuconego dzielenia, brakujące ogniwo jest nadal otwarte. Odróżniać zewnętrzne zasilanie (dozwolone) od zewnętrznego zapewniania właściwości, której powstanie próbujemy wyjaśnić.
