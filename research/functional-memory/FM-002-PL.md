# FM-002 — przed replikacją: pełna polska synteza wyników

**30 listopada 2026 r. Materiał roboczy; badanie teoretyczne i reanaliza danych, bez recenzji naukowej.**

Ten dokument zachowuje merytoryczną treść polskiej syntezy przekazanej w rozmowie po zakończeniu FM-002. Odsyłacze z interfejsu rozmowy zastąpiono trwałymi DOI i ścieżkami w repozytorium. Pełny raport techniczny, kod i dane zostały zapisane w [commicie ed27b25](https://github.com/clickbytes/recurrent-abiogenesis/commit/ed27b25cde2f66a4e577237566c74143f4ef0aef). Niniejszy zapis nie wprowadza nowej iteracji obliczeń ani nowego wyniku empirycznego.

## Najważniejszy wynik

**Kierunek „szukajmy etapu poprzedzającego replikację” ma konkretne uzasadnienie badawcze. Znaleziono eksperymentalny przykład przejścia między organizacją niereplikującą a replikatorem, a nowe obliczenia wskazują, gdzie takie przejście może się zatrzymać.**

Najmocniejsza obecnie wersja tej gałęzi hipotezy brzmi:

> Wcześniejsza organizacja chemiczna może zmienić warunki powstania i utrzymania się replikacji. Kolejnym przejściem, wymagającym osobnego wyjaśnienia, jest przekazywanie nabytych różnic funkcjonalnych.

To rozwija oryginalną tezę. Nadal nie mamy podstaw, by uznać te wyniki za dowód współczesnej, powtarzającej się abiogenezy. Mamy jednak znacznie lepiej określony mechanizm, którego można szukać, modelować i próbować obalić.

Iteracja FM-002 obejmuje przegląd źródeł pierwotnych, audyt udostępnionych modeli, ponowne przeliczenie danych eksperymentalnych oraz własne analizy matematyczne i symulacje. [Pełny raport techniczny](FM-002.md), [rejestr źródeł i poziomu lektury](SOURCES-FM002.md) oraz [kod i dane](analysis/fm002/README.md) zachowują dokładne założenia i ograniczenia.

## 1. Co dokładnie powinniśmy teraz próbować wyjaśnić

Badanie wyraźnie rozdzieliło trzy problemy, które łatwo pomylić:

| Przejście | Pytanie badawcze | Co jeszcze nie wystarcza |
| --- | --- | --- |
| **Powstanie zalążka** | Skąd bierze się pierwszy składnik lub układ umożliwiający samopowielanie? | Pokazanie wzrostu po dostarczeniu gotowego zalążka. |
| **Utrzymanie się układu** | Czy odnawianie składników wygrywa z rozpadem, rozcieńczaniem i utratą materiału? | Krótki wzrost liczebności albo poprawny bilans reakcji. |
| **Przekazywanie różnic** | Czy nowa funkcja lub organizacja może przechodzić dalej jako rozpoznawalny wariant? | Wielokrotne odtwarzanie tego samego stanu pod wpływem środowiska. |

To pozwala precyzyjniej ująć intuicję o „kiełku”.

Taki prekursor **nie musi od początku kopiować genomu ani mieć gotowej dziedziczności**, żeby zasługiwać na badanie. Może zatrzymywać katalizatory, koncentrować substraty, organizować powierzchnię albo zmieniać dostępność reakcji. Następnie może uzyskać zdolność powielania pewnej organizacji.

Jednocześnie sama zmiana składu nie oznacza jeszcze ewolucji darwinowskiej. Do tego potrzebujemy dziedziczonych różnic oraz odmiennego powodzenia ich nosicieli. Dlatego na wcześniejszym etapie lepiej mówić o **przemianach chemicznych, powstawaniu funkcji i selekcji trwałości**, a dopiero po wykazaniu odpowiedniej transmisji — o dziedzicznej zmienności.

Nie musimy więc rozstrzygać na początku, czy prekursor „już żyje”. Możemy wymagać rygorystycznego wykazania kolejnych zdolności. To proponowana podstawa dalszego researchu, zgodna z rozróżnieniami [FM-001](THEORY.md).

## 2. Najbliższy eksperymentalny odpowiednik tej intuicji

### Organizacja niereplikująca może poprzedzać replikator w tej samej chemii

Najbardziej bezpośredni trop pochodzi z pracy **Jin i współautorów z 2024 roku**.

Z jednego zaprojektowanego budulca powstają tam dwie różne organizacje:

- zwinięta struktura złożona z **15 jednostek**, czyli foldamer;
- **sześcioczłonowe pierścienie**, które tworzą włókna zdolne do samopowielania.

Foldamer może pojawić się wcześniej. W odpowiednich warunkach jego zasób materiału zostaje następnie wykorzystany podczas powstawania replikatora. Zmiany pH, mieszanie oraz układ z dodanym fotokwasem pozwalają przełączać dominującą organizację. Proces może być odwracalny. Źródło: [Jin et al., JACS 2024, DOI 10.1021/jacs.4c09114](https://doi.org/10.1021/jacs.4c09114).

**Dlaczego to jest istotne:** replikacja nie musi być właściwością każdego początkowego składnika. Może stać się właściwością organizacji, która powstaje później.

Zakres tego wyniku jest jednak precyzyjny. Pokazuje on przekształcanie puli materiału pomiędzy różnymi strukturami. Nie wykazano, że wcześniejszy foldamer przekazuje replikatorowi swoją tożsamość, informację albo korzystną funkcję. Mógł być po prostu rezerwuarem materiału.

To prowadzi do pytania dla naszej hipotezy:

> Czy wcześniejsza organizacja zwiększa szansę pierwszego skutecznego ustanowienia replikatora, gdy późniejsze warunki i dostępne zasoby są porównywalne?

Ta praca daje też ważną korektę pojęcia „progresu”: **większa struktura nie musi być bardziej zdolna do replikacji**. W tym układzie mniejszy oligomer jest replikatorem, a dostarczanie energii może sprzyjać stanowi niereplikującemu. Nie ma podstaw do przyjęcia jednej osi postępu mierzonej wielkością, energią czy czasem.

### Minerał może przenosić skutki wcześniejszego środowiska

Drugi mocny trop pochodzi z pracy **de Jonga i współautorów z 2025 roku**.

Autorzy pokazali, że wcześniejszy kontakt minerału z katalizatorami zmienia późniejszy przebieg reakcji formozowej — sieci reakcji prowadzących od formaldehydu do mieszaniny związków cukrowych. Powierzchnia zatrzymuje materiał katalityczny i może później wspierać reakcje bez ponownego dodania katalizatora do roztworu. Nadal dostarczano jednak reagenty i cukier inicjujący reakcję. Źródło: [de Jong et al., DOI 10.1002/anie.202504659](https://doi.org/10.1002/anie.202504659).

To rzeczywisty **efekt historii chemicznej**. Nie jest jeszcze samoodnawiającą się pamięcią ani dziedzicznością: istotną rolę odgrywa zatrzymany katalizator.

Wartość tego wyniku dla naszego programu polega na czymś konkretnym: **warunki potrzebne prekursorowi nie muszą wystąpić wszystkie jednocześnie**.

Możliwy scenariusz badawczy wygląda tak: powierzchnia w jednym środowisku gromadzi pewne składniki, a później, po zmianie warunków, wykorzystuje je w innej chemii. Wówczas przedmiotem poszukiwań staje się także historia mikrośrodowiska.

Osobna praca **Vinogradoff i współautorów z 2024 roku** pokazała wspomagane przez oliwin powstawanie aldehydu glikolowego z formaldehydu, bez początkowego dostarczenia aldehydu glikolowego. To szczególnie ważne, ponieważ dotyczy właśnie trudnego etapu inicjacji. Nie można jednak automatycznie połączyć warunków tych dwóch eksperymentów w jeden działający scenariusz. Źródło: [Vinogradoff et al., DOI 10.1016/j.epsl.2023.118558](https://doi.org/10.1016/j.epsl.2023.118558).

## 3. Najważniejsza reanaliza bazy reakcji: jedna pominięta reakcja zmienia obraz możliwego przejścia

Zbadano dane z pracy **Peng, Linderoth i Baum z 2022 roku** dotyczącej hierarchii układów autokatalitycznych aktywowanych przez zalążek. Autorzy udostępnili sieć reakcji oraz przykłady bilansów pozwalających na odnawianie jej składników. Sami rozróżniają własności strukturalne sieci od jej rzeczywistej kinetyki. Źródło: [Peng et al., DOI 10.1371/journal.pcbi.1010498](https://doi.org/10.1371/journal.pcbi.1010498).

Przeprowadzono niezależną rekonstrukcję z tabel źródłowych. Wyniki naszej analizy:

| Sprawdzenie | Wynik |
| --- | ---: |
| Reakcje kierunkowe | **717** |
| Nazwane elementy sieci | **277** |
| Dostępność przy samym zestawie wejściowym autorów | **5 elementów, 0 uruchomionych reakcji** |
| Po dodaniu rodnika hydroksylowego | **96 elementów, 220 reakcji** |
| Po kolejnym zasianiu aldehydem glikolowym | **14 dodatkowych elementów i 35 dodatkowych reakcji** |
| Sprawdzone opublikowane przykłady dodatniego bilansu produkcji składników wewnętrznych | **40 z 40 poprawnych** |

Ważne rozróżnienie: występujący tu zapis `OH` oznacza **rodnik hydroksylowy**, a nie jon wodorotlenkowy. Również liczba elementów sieci obejmuje jej oznaczone nośniki energii, więc nie należy jej przedstawiać jako liczby samych związków chemicznych.

Nie powtórzono całej optymalizacji autorów. Odtworzono dostępność reakcji i sprawdzono wszystkie 40 dostarczonych przykładów bilansu.

### Co zmieniło ponowne spojrzenie na pominięty etap?

W źródłowym modelu pominięto bezpośrednią reakcję prowadzącą od dwóch cząsteczek formaldehydu do aldehydu glikolowego:

$$
2\,\mathrm{H_2CO}\rightarrow\mathrm{C_2H_4O_2}.
$$

Przeprowadzono analizę wrażliwości, dodając wyłącznie ten jeden hipotetyczny wpis do sieci.

**Wynik: po uruchomieniu pierwszego poziomu drugi poziom staje się dostępny bez zewnętrznego dostarczenia jego zalążka.** Odzyskujemy dokładnie te same 14 dodatkowych elementów i 35 reakcji, plus nowo dodaną reakcję.

To wynik dotyczący struktury sieci. Nie przypisano tej reakcji szybkości ani nie wykazano, że w realnym środowisku zachodzi dostatecznie często.

Znaczenie dla researchu jest jednak duże. Pytanie:

> Czy ten poziom potrzebuje zalążka dostarczonego z zewnątrz?

może zmienić się w:

> Czy bardzo rzadka reakcja zdąży wytworzyć zalążek, zanim skończy się lokalna możliwość jego utrzymania?

To miejsce, w którym dostępne bazy warto ponownie analizować. **Brak reakcji w tabeli, nieznana szybkość i praktycznie pomijalna szybkość to trzy różne sytuacje.**

### Dlaczego nie można po prostu uruchomić tej bazy jako realistycznej symulacji?

W pliku danych wszystkie **717 pozycji kolumny `Dummy_rate_const` mają wartość `0.01`**. Są to wartości zastępcze, nie pomierzone stałe kinetyczne.

Sieć jest więc użyteczna do zadawania pytań o możliwości strukturalne. Nie wystarcza do obliczenia, czy określony układ utrzyma się przez minutę, rok albo milion lat.

Pełne wyniki i warunki tej reanalizy są w [audycie sieci autokatalitycznych](reports/autocatalytic_transition.md), a wartości w [zapisie wyników](analysis/fm002/sdas/results.json).

## 4. Nowy wynik matematyczny: poprawna sieć autokatalityczna może nie rozwinąć się z bardzo małego zalążka

To najważniejszy wynik teoretyczny tej iteracji.

Dla pierwszego poziomu opisanej sieci wyprowadzono następującą zależność:

**Jeżeli zastosujemy kinetykę działania mas, utrzymamy stałą dostępność wskazanych zasobów, nie dodamy innych źródeł składników i każdy składnik wewnętrzny będzie podlegał dodatniej utracie, stan bez składników wewnętrznych jest lokalnie stabilny.**

Mówiąc prościej: istnieje okolica bardzo małych stężeń, z której układ wraca w stronę zaniku. Sam fakt, że można zapisać korzystny bilans całej sieci, nie gwarantuje rozwoju z dowolnie małego zasiania.

Wynik nie zależy od wybrania konkretnego zestawu dodatnich szybkości reakcji. Wynika ze struktury reakcji przy bardzo małych stężeniach:

- tylko **36 z 220 reakcji** może wnosić efekt pierwszego rzędu względem składników wewnętrznych;
- pozostałe **184** wymagają spotkania co najmniej dwóch takich składników;
- w odpowiednich zamkniętych częściach sieci reakcje pierwszego rzędu nie zapewniają namnażania przewyższającego straty.

Dokładny dowód i sprawdzenie struktury są zapisane w [raporcie](reports/autocatalytic_transition.md). Powtórzono analizę także przy traktowaniu wody jako stale dostępnego zasobu; wniosek o lokalnej stabilności przy dodatnich stratach pozostał prawdziwy.

**Zakres tego twierdzenia trzeba zachować bardzo dokładnie.** Nie dowodzi ono, że układ zawsze wygasa. Nie wyklucza:

- przejściowego wzrostu;
- utrzymującego się stanu przy większym zasianiu;
- skutecznej koncentracji na powierzchni;
- działania w ograniczonej objętości;
- innego dopływu reagentów lub energii.

Nie wyznacza też minimalnej dawki zalążka. Pojedyncza cząsteczka w małej objętości odpowiada skończonemu stężeniu, więc nie wolno utożsamiać jej automatycznie z matematycznym „nieskończenie małym” zaburzeniem.

**Dla naszego brancha konsekwencja jest konkretna: warto badać mechanizmy koncentracji, zatrzymywania i lokalnego zasilania, które pozwalają pokonać ten próg.** Mogą one okazać się istotniejszą funkcją wcześniejszego „kiełka” niż samo wytwarzanie kolejnych rodzajów cząsteczek.

## 5. Własne symulacje: szybki wzrost po zasianiu może ukrywać bardzo trudne powstanie zalążka

Niezależnie zaimplementowano mały model chemiczny opisany przez **Liu i Sumptera w 2018 roku**. Model pozwala badać zbiorowe samopowielanie sieci bez pojedynczej cząsteczki, która sama wykonuje cały proces kopiowania. To sztuczna chemia z zadanymi energiami i szybkościami, więc jej czasy nie są czasami oszacowanymi dla środowiska naturalnego. Źródło: [Liu & Sumpter, DOI 10.1074/jbc.RA118.003795](https://doi.org/10.1074/jbc.RA118.003795).

### Wzrost po zasianiu

Wykonano **32 niezależne realizacje stochastyczne** tej samej chemii, z tym samym stanem początkowym. Łącznie zasymulowano **693 295 zdarzeń reakcyjnych**.

Przy początkowej jednej cząsteczce badanego składnika jego końcowa liczebność miała medianę około **2726**.

To potwierdza możliwość amplifikacji w przyjętych warunkach. Model nie zawiera jednak dziedziczonych wariantów, więc nie są to „32 historie ewolucyjne”.

### Powstanie pierwszego zalążka

Przy parametrach odpowiadających analizowanemu przykładowi:

| Wielkość | Wynik modelowy |
| --- | ---: |
| Okno obserwacji wzrostu po zasianiu | $2\times10^{-7}$ sekundy |
| Średni czas oczekiwania na pierwszą inicjację z kanału o wysokiej barierze | około **14,8 godziny** |
| Szansa inicjacji w powyższym krótkim oknie | około **$3{,}75\times10^{-12}$** |

Ta ogromna różnica jest skutkiem przyjętych barier energetycznych. Nie mówi, ile trwa abiogeneza. Pokazuje natomiast, dlaczego **spektakularny wzrost układu po zasianiu może niewiele mówić o częstości jego spontanicznego pojawienia się**.

### Straty mogą uniemożliwić utrzymanie bardziej rozbudowanego cyklu

Następnie zbadano uproszczony cykl: kilka kolejnych reakcji, po których następuje rozdzielenie na dwa nowe zalążki. Na każdym etapie materiał może zostać utracony.

Jeśli cykl wymaga $m$ kolejnych etapów o szybkości $a$, końcowego rozszczepienia o szybkości $b$, a utrata zachodzi z szybkością $d$, to prawdopodobieństwo ukończenia jednego cyklu przed utratą wynosi:

$$
p=\left(\frac{a}{a+d}\right)^m\frac{b}{b+d}.
$$

W tej wersji modelu średnia liczba nowych zalążków wynosi $2p$. Trwałe utrzymanie w przybliżeniu procesu rozgałęziającego wymaga **$2p>1$**.

Przy tych samych szybkościach poszczególnych etapów i $b/a=1001{,}001$:

| Liczba etapów przed rozszczepieniem | Graniczny stosunek strat do szybkości etapu | Szansa utrzymania przy $d/a=0{,}1$ |
| --- | ---: | ---: |
| 2 | około **0,414** | około **79%** |
| 12 | około **0,0595** | **0%** |

Dłuższy cykl toleruje w tym porównaniu około **siedmiokrotnie mniejsze względne straty**.

To nie oznacza, że złożoność nie może rosnąć. Oznacza, że dodatkowe etapy muszą przynosić korzyść wystarczającą do pokrycia ich kosztu kinetycznego — na przykład przez lepsze zatrzymywanie składników, szybsze reakcje albo skuteczniejsze zasilanie.

Sprawdzono te zależności w **90 000 realizacji procesu rozgałęziającego**. Pojawił się też ważny wynik dla interpretacji obserwacji: w przypadku krytycznym prawdopodobieństwo trwałego przetrwania jest zerowe, ale prawdopodobieństwo osiągnięcia progu 64 aktywnych linii wynosi **1/64, czyli 1,5625%**.

Zatem nawet wyraźny przejściowy rozrost nie musi oznaczać ustanowienia trwałego układu. Obliczenia dotyczą modelu z nieograniczonymi zasobami i niezależnymi liniami; nie są obietnicą nieskończonego przetrwania w rzeczywistym naczyniu.

Szczegóły, założenia i audyt oryginalnego kodu: [analiza modelu Liu–Sumptera](reports/liu_audit.md), [wyniki](analysis/fm002/liu_results.json).

## 6. Nowa funkcja musi przynosić korzyść swojemu nosicielowi

Trzeci mocny trop eksperymentalny dotyczy tego, co dzieje się **po pojawieniu się replikacji**.

W pracy **Liu i współautorów z 2025 roku** badano syntetyczne replikatory różniące się zdolnością aktywowania dostarczonego fotokatalizatora. Powstające dzięki temu produkty wspierają wytwarzanie prekursorów replikacji. Kontrole odnoszą się również do lokalnego wykorzystania tych produktów przez wytwarzające je włókna. Źródło: [Liu et al., DOI 10.1038/s41929-025-01409-3](https://doi.org/10.1038/s41929-025-01409-3).

To pomaga postawić konkretne pytanie:

> Czy nowa funkcja poprawia przyszłość organizacji, która ją wykonuje, czy jej produkty po prostu odpływają do otoczenia?

### Co przeliczono

Pobrano końcowe tabele źródłowe i ponownie obliczono odpowiednie stosunki z pól pików, zamiast przepisywać gotowe kolumny wynikowe.

| Odczyt | Warunek z fotokatalizatorem — średnia | Kontrola — średnia | Iloraz średnich |
| --- | ---: | ---: | ---: |
| Rysunek 4e, stosunek heksamerów do trimerów; 6 powtórzeń na grupę | **1,235** | **0,502** | **2,46** |
| Rysunek 5e, stosunek dwóch określonych odmian heksamerów; 3 powtórzenia na grupę | **0,463** | **0,239** | **1,94** |

W każdym z tych dwóch zbiorów wszystkie wartości warunku badanego przewyższają wszystkie wartości kontroli.

**Są to wskaźniki wzbogacenia składu.** Nie należy ich przedstawiać jako 2,46- lub 1,94-krotnego wzrostu szybkości replikacji, a tym bardziej prawdopodobieństwa powstania życia. Nie przetwarzano ponownie surowych chromatogramów. Małe liczby powtórzeń oraz niezweryfikowana niezależność partii ograniczają moc dalszych wniosków statystycznych.

Nasza interpretacja mechanistyczna jest następująca: lokalne zatrzymywanie korzyści może łączyć funkcję z powodzeniem jej nosiciela. Błona komórkowa nie musi być pierwszym możliwym sposobem takiego powiązania. Można badać powierzchnie, włókna i kondensaty.

### Model tego eksperymentu ma ważną granicę zastosowania

Zarchiwizowany model autorów pomija nukleację i zaczyna z obecnymi replikatorami. Używa między innymi udziału:

$$
h_i=\frac{H_i}{\sum_j H_j}.
$$

Nasz audyt wykazał, że gdy zmniejszymy wszystkie liczebności replikatorów nawet bilion razy, pewne współczynniki zależne od tych udziałów pozostają niezmienione. Przy dokładnym zerze otrzymujemy $0/0$.

Model może więc służyć określonemu pytaniu o skład populacji, ale **nie odpowiada na pytanie o przejście od zera replikatorów do pierwszego replikatora**. To ograniczenie ekstrapolacji nie unieważnia eksperymentu. Zostało sprawdzone algebraicznie w udostępnionym kodzie, bez uruchamiania MATLAB-a. Źródło kodu: [Zenodo 15104674](https://doi.org/10.5281/zenodo.15104674).

Dane, obliczenia i ograniczenia: [raport o eksperymentalnych przejściach](reports/empirical_bridge.md), [wyniki reanalizy](analysis/fm002/empirical_results.json).

## 7. Mamy już konkretny kandydat do modelowania inicjacji

Znaleziono także nowszą pracę **Kan i współautorów z 2026 roku**, dotyczącą mechanizmu reakcji formozowej, z publicznie dostępnym modelem mikrokinetycznym. Autorzy wyznaczają mechanizmy i bariery metodami obliczeniowymi. Są to podstawy do budowy modelu, a nie komplet zmierzonych szybkości środowiskowych. Źródło: [Kan et al., DOI 10.1021/jacsau.5c01359](https://doi.org/10.1021/jacsau.5c01359).

Przeanalizowano dokładną wersję wejścia zawierającą **28 reakcji odwracalnych i 28 składników**. Sprawdzono bilans węgla wszystkich etapów.

Istotny szczegół: przykładowa symulacja zaczyna z dodanym aldehydem glikolowym, lecz pierwsze trzy reakcje modelu zawierają także drogę jego powstania z prostszych reagentów. Samo usunięcie początkowego zalążka nie usuwa więc kanału inicjacji.

Wyprowadzono dla tej małej części modelu prawdopodobieństwo, że aktywowany intermediat doprowadzi do pierwszego produktu, zanim wróci do wcześniejszego stanu. Przy zadanych w źródle parametrach większość prób jest nieskuteczna.

Co ważniejsze dla wyboru następnego kroku: zmiana bariery jednego etapu o **±2 kcal/mol** zmienia obliczony, ważony powodzeniem strumień prób inicjacji około **21,5-krotnie** w odpowiednią stronę. Przesuwano równocześnie barierę reakcji w przód i wstecz, zachowując różnicę energii pomiędzy stanami.

To analiza wrażliwości, nie przedział niepewności eksperymentalnej. Pokazuje jednak, dlaczego niewielka zmiana środowiska katalitycznego może mieć znaczenie dla inicjacji — i dlaczego bez sprawdzenia barier nie wolno przypisywać sieci jednej „częstości powstawania”.

Pozostała też konkretna kwestia do wyjaśnienia: plik wejściowy używa **55°C**, a fragment metod artykułu podaje **65°C**, przy czym wykres profili energetycznych odnosi się do 55°C. Nie rozstrzygano tej rozbieżności arbitralnie. Nie powtarzano pełnych obliczeń kwantowych, dynamiki molekularnej ani oryginalnej integracji w Rust.

Dokładne parametry, źródła i ograniczenia: [wyniki audytu mikrokinetyki](analysis/fm002/microkinetics/results.json), [pełny raport FM-002](FM-002.md).

## 8. Dwa kierunki, które teraz mają najlepsze oparcie

### Kierunek A: jak wcześniejsza organizacja umożliwia powstanie i utrzymanie zalążka

**To jest pierwszy wybór do następnej iteracji teoretycznej.**

Łączy trzy niezależne przesłanki:

- mineralna powierzchnia może zachowywać skutki wcześniejszych warunków;
- istnieją konkretne chemiczne drogi inicjacji;
- straty i rozcieńczenie mogą uniemożliwić rozwój pomimo korzystnej struktury sieci.

Pytanie powinno brzmieć:

> Czy historia powierzchni, koncentracja albo zatrzymanie katalizatora zwiększają szansę ustanowienia nowego modułu regeneracyjnego przy jawnie uwzględnionych stratach?

Model powinien oddzielać dwa czynniki:

$$
\text{częstość skutecznych ustanowień}
\approx
\text{częstość powstawania zalążków}
\times
\text{szansa utrzymania zalążka}.
$$

To przybliżenie jest właściwe dla rzadkich, w przybliżeniu niezależnych prób w odpowiednio ustalonych warunkach. W skończonym oknie obserwacji potrzebujemy jeszcze czasu rozwoju i wykrycia.

Najważniejsze będzie dobre porównanie kontrolne. Powinniśmy zestawić różne historie chemiczne przy porównywalnych całkowitych zasobach i takim samym późniejszym wymuszaniu środowiskowym. Nie wolno jednak „wyrównać” całego stanu mikroskopowego, ponieważ właśnie w nim musi być fizycznie zapisana pamięć.

Jeżeli całą przewagę wyjaśni dłuższe zatrzymanie materiału, będzie to użyteczny wynik. Zawęzi mocniejszą hipotezę o odnawianej pamięci, ale może wskazać realny mechanizm sprzyjający inicjacji.

**Wynik, który rzeczywiście posunie nas dalej:** określony moduł chemiczny, jawny zakres parametrów oraz obliczona różnica szans pierwszego ustanowienia między historiami. Równie wartościowy będzie dobrze uzasadniony brak takiej różnicy lub brak wykonalnego zakresu.

### Kierunek B: jak nabyta funkcja staje się lokalnie korzystna i dziedziczna

Ten kierunek jest trudniejszy, lecz bardziej rozstrzygający dla przejścia ku ewolucji.

Punkt wyjścia stanowią przełączanie organizacji foldamer–replikator oraz eksperymenty z lokalnym wykorzystaniem produktów katalizy.

Pytanie:

> Kiedy nowa funkcja zwiększa powodzenie organizacji, która ją wykonuje, i czy różnica ta może być przekazana kolejnym jednostkom?

Model musi mieć:

- zdefiniowany stan bez replikatorów;
- jawne powstawanie pierwszych struktur;
- bezwzględne ilości materiału;
- wymianę produktów z otoczeniem i straty;
- przynajmniej dwa rozróżnialne warianty organizacji;
- fizyczny mechanizm ich przenoszenia.

Istotne będzie porównanie układów o tej samej całkowitej produktywności, lecz różnym stopniu lokalnego zatrzymywania korzyści.

Następnie trzeba sprawdzić, czy wariant zachowuje swoją funkcję po przeniesieniu, kiedy ograniczymy wyjaśnienia przez bierne przeniesienie starego materiału i przez wspólne wymuszanie środowiskowe.

Nasze obliczenia pokazały, dlaczego to potrzebne: w analizowanym prostym cyklu różne stany początkowe dochodzą do tego samego składu. Układ potrafi namnażać materiał, ale nie zachowuje alternatywnych tożsamości kompozycyjnych.

**Wynik rozstrzygający dla tego kierunku:** wykazanie nabytej różnicy funkcjonalnej, jej wpływu na propagację oraz zachowania tej różnicy podczas kolejnych transferów. Samo wpisanie dziedziczności do reguł modelu nie będzie jej wyjaśnieniem; wyprowadzenie jej z jawnych mechanizmów fizycznych już może nim być.

Oba kierunki i ich warunki zatrzymania lub zawężenia pozostają zapisane w [QUESTIONS.md](QUESTIONS.md). Nie zamykają niezakończonych pytań wcześniejszego programu.

## 9. Które dane warto dalej wydobywać i przeliczać

Po tej iteracji priorytety są następujące:

| Zasób | Najbardziej wartościowa dalsza praca |
| --- | --- |
| **Sieć SDAS i jej źródła reakcji** | Przypisać warunki i dowody do reakcji inicjujących; rozdzielić reakcje nieznane, pominięte, powolne i aktywowane tylko w określonym środowisku. |
| **ChemOrigins** | Użyć anotacji jako indeksu do źródeł i odtworzyć zgodność temperatury, pH, fazy, stężeń, katalizatorów oraz czasu dla jednego małego modułu. |
| **Modele kinetyczne formozy** | Uzgodnić pochodzenie barier, temperatury, odwracalność i zasoby utrzymywane zewnętrznie, zanim połączymy moduły. |
| **Dane selekcji replikatorów** | Zachować identyfikację niezależnych przygotowań i odróżniać zmianę składu od szybkości wzrostu oraz powstania pierwszej struktury. |
| **Dane o małych rybozymach** | Sprawdzić odporność konkretnej funkcji kopiowania na zmiany sekwencji i błędy, bez utożsamiania testu pojedynczej aktywności z pełną replikacją. |

Ostatni punkt ma interesujący przykład: **QT45**, rybozym o długości 45 nukleotydów opisany w 2026 roku, potrafi katalizować syntezę własnej sekwencji i nici komplementarnej w odpowiednich warunkach. Raportowane wydajności około **0,2% po 72 dniach**, przygotowane substraty i laboratoryjna selekcja pokazują jednak, że sama niewielka długość nie rozwiązuje problemu podtrzymującej się replikacji. Publiczne dane są dobrym kolejnym zasobem, ale nie przeanalizowano całego archiwum sekwencjonowania. Źródło: [Gianni et al., DOI 10.1126/science.adt2760](https://doi.org/10.1126/science.adt2760).

## Co zostało dostarczone i jak mocny jest wynik

W FM-002 na branchu zapisano:

- [syntezę techniczną FM-002](FM-002.md);
- trzy szczegółowe audyty: [sieci autokatalitycznej](reports/autocatalytic_transition.md), [modelu Liu–Sumptera](reports/liu_audit.md) i [eksperymentalnych przejść](reports/empirical_bridge.md);
- [cztery odtwarzalne moduły obliczeniowe](analysis/fm002/README.md);
- analizowane tabele źródłowe, identyfikatory wersji i sumy kontrolne;
- rozpisane pytania **FM-A** i **FM-B**, z warunkami powodzenia oraz wynikami, które je zawężą;
- [rejestr poziomu przeczytania źródeł, braków dostępu i niewykonanych analiz](SOURCES-FM002.md).

Wszystkie cztery moduły odtworzyły zapisane wyniki. Przeszedł również `python build.py --check`. Weryfikacja po zapisie commitu `ed27b25` potwierdziła zgodność 39 zmienionych lub dodanych plików oraz zachowanie pozostałych plików wcześniejszego brancha. Jest to zapis walidacji tamtej iteracji; obecny dokument jedynie archiwizuje jej polską syntezę. Szczegóły: [VALIDATION.md](analysis/fm002/VALIDATION.md).

**Najbardziej obiecującym brakującym ogniwem jest obecnie mechanizm, dzięki któremu wcześniejsza organizacja chemiczna zwiększa szansę powstania i przetrwania replikacji, a następnie wiąże nową funkcję z przekazywalną tożsamością układu.**

Pierwszą część możemy już badać na konkretnych reakcjach, powierzchniach i modelach strat. Druga pozostaje trudniejszym sprawdzianem. Dlatego jako następny krok teoretyczny przyjęto **FM-A: mały, źródłowo uzasadniony model inicjacji i utrzymania zalążka**, z FM-B jako dalszym testem, czy uzyskana organizacja rzeczywiście otwiera drogę do dziedzicznej zmienności.
