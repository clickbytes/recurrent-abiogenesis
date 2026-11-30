# FM-007 — ten sam obiekt, nowy materiał, zachowana funkcja

**Wyniki iteracji, 30 listopada 2026.** Rozwijamy [plan FM-007](FM-007-PLAN.md) i wcześniejszy [audyt K02](reports/k02-single-gel-renewal.md). Plan zapisano po wstępnym wyszukiwaniu, przed reanalizą liczbową. To badanie literatury i danych; nie wykonaliśmy doświadczeń laboratoryjnych. Ustalenia pozostają na gałęzi badawczej.

## Co udało się ustalić

**W sprawdzonych materiałach nadal brakuje połączonego zapisu, w którym jeden naturalny żel zachowuje zmierzoną funkcję po ilościowo wykazanej wymianie jej czynnego materiału. Znaleźliśmy jednak konkretny wzorzec pomiaru wymiany w działającym katalizatorze i przeliczyliśmy jego oryginalne dane.** To wynik ograniczonego przeglądu, nie twierdzenie, że odpowiedniego żelu lub doświadczenia nigdzie nie ma.

Na prostym przykładzie: gąbka może dalej chłonąć wodę, choć wymieniono wodę w jej wnętrzu. Nie dowodzi to wymiany samej gąbki. Może też wymienić większość swojej masy, a nadal działać dzięki małemu, staremu szkieletowi. Musimy zatem śledzić tę część materiału, która rzeczywiście odpowiada za wybraną właściwość.

Źródła, poziomy odczytu, archiwa i nieudane pobrania są w [rejestrze źródeł](SOURCES-FM007.md). [Raport metodologiczny](reports/fm007-linked-renewal.md) rozdziela obserwację wymiany od ustalenia, który materiał wykonuje funkcję.

## Najbliższe przypadki

| Badany układ | Co wnosi do naszego pytania | Co pozostaje nierozstrzygnięte |
| --- | --- | --- |
| Katalizator żelazowo-niklowy, Chung 2020 | Izotopy rozróżniają materiał początkowy i dopływający; jest pomiar aktywności. | Publiczne pomiary składu i aktywności nie mają wspólnych identyfikatorów próbek; nie ustalają udziału starej reszty w funkcji. |
| Syntetyczne mikrożele, Rovers 2024 | Ruch dodatków i selektywne przyleganie komórek. | Śledzono barwniki; wymianę czynnego dodatku cRGD domniemano. |
| Agregat biofilmu, Reichhardt 2025 | Kolejne obrazy jednego agregatu i znakowanie jego macierzy. | Zanik starego koloru może oznaczać utratę znacznika, wybielenie albo ubytek polimeru. |
| Aktywne krople, Nakashima 2021 | Trajektorie pojedynczych rosnących kropli. | Test odzysku fluorescencji dotyczy paska wewnątrz pasywnej kropli; nie ustala wymiany czynnego enzymu. |

Szczegóły: [Chung](SOURCES-FM007.md#c01-chung-2020), [Rovers](SOURCES-FM007.md#s01-rovers-2024), [Reichhardt](SOURCES-FM007.md#n01-reichhardt-2025), [Nakashima](SOURCES-FM007.md#s02-nakashima-2021). Są to różne doświadczenia. Nie łączymy ich w jedną zaobserwowaną historię powstania życia.

## Co policzyliśmy samodzielnie

Odczytaliśmy oryginalny arkusz do ryciny 2 pracy Chung. Każdy punkt izotopowy ma trzy zapisane pomiary, a wykorzystane punkty aktywności Fe–Ni po cztery. Poniżej są **ilorazy średnich grupowych**, bez testów istotności, modelu kinetycznego i twierdzenia o sparowanych egzemplarzach.

| Wielkość po 60 minutach | Nasz wynik | Właściwy mianownik |
| --- | ---: | --- |
| Pozostały sygnał izotopu 56Fe | **26,90%** | Początkowy sygnał 56Fe |
| Udział 57Fe | **72,39%** | Końcowa raportowana suma 56Fe + 57Fe |
| Zachowana suma obu izotopów | **97,33%** | Początkowa raportowana suma |
| Aktywność przy dopływie Fe | **102,74%** | Początkowa aktywność w tym wariancie |
| Aktywność bez dopływu Fe | **13,73%** | Początkowa aktywność kontroli |

[Dane, dokładne komórki i kod](analysis/fm007/README.md). Udział 57Fe w sygnale nie oznacza, że wymieniono dokładnie taki procent całego katalizatora lub jego aktywnych centrów. Skład oznaczano po rozpuszczeniu elektrody; jednostką porównania jest preparat na elektrodzie. Nie mamy historii pojedynczego nanoklastra. Uwzględniliśmy również opublikowaną korektę pracy; dotyczy ona innych rycin.

**Znaczenie wyniku:** potrafimy już wskazać realne dane pokazujące zewnętrzny dopływ rozróżnialnego materiału podczas podtrzymania działania układu. Nie wystarczy to jednak do wykluczenia starej pozostałości jako samodzielnego wyjaśnienia funkcji. Autorzy przedstawiają dodatkowe argumenty za udziałem Fe, w tym zależność aktywności od pokrycia nim powierzchni. Nasze pytanie o maksymalną funkcję selektywnie zachowanej starej części jest węższe niż zwykłe pytanie o udział Fe w katalizie.

### Dlaczego stara pozostałość nadal ma znaczenie

W warunkowym rachunku podzielenie retencji aktywności przez retencję znacznika daje około **3,82**. Gdyby cały efekt nadal pochodził ze starej reszty, średnia funkcja przypadająca na jednostkę tej reszty musiałaby być 3,82 razy większa niż średnia na jednostkę początkowej puli. Mogłyby po prostu przetrwać najbardziej aktywne składniki; nie trzeba zakładać, że każdy z nich stał się lepszy.

To **ilustracja logicznej możliwości**, nie zmierzona aktywność centrum. Zakłada wspólną normalizację, porównywalność różnych grup i proporcjonalność znacznika do właściwego zasobu. Nie mamy podstaw, aby z tego rachunku wyprowadzać nową szybkość reakcji albo wykluczać interpretację autorów. Pokazuje on, jaki dodatkowy pomiar miałby wartość: sprawdzenie, ile funkcji może maksymalnie zapewnić pozostająca ilość starego materiału.

## Co zmienia się w naszym sposobie pracy

Rozdzielamy dwa osiągnięcia. Pierwsze to **wymiana materiału w tym samym działającym obiekcie**. Drugie to mocniejsze ustalenie, że **funkcji nie da się już wyjaśnić starą pozostałością i działaniem otoczenia**. Pierwsze może być prawdziwe także przy częściowej wymianie. Nie wymagamy arbitralnie 100%, nie ustanawiamy też uniwersalnego progu procentowego.

Końcowy pomiar niszczący próbkę może być użyteczny: można najpierw obserwować funkcję obiektu, a potem zmierzyć jego skład. Warunkiem jest zachowanie identyfikatora łączącego oba odczyty. Sam pomiar na innych, podobnie przygotowanych egzemplarzach wymaga osobnego założenia ich porównywalności.

Dopływ energii i materiału nie wyklucza interesującej chemicznej odnowy. Trzeba jednak rozróżnić odzyskanie własnych składników, przechwycenie gotowego polimeru, wytworzenie go z prekursorów oraz dostawę przez komórki. Każda możliwość ma inne znaczenie dla hipotezy o zalążku przed replikacją.

## Jeden kierunek następnej iteracji

**Wybieramy jeden nośnik jednej funkcji i sprawdzamy, czy istnieje archiwum pozwalające powiązać jego wiek z działaniem tego samego obiektu.** Najbliższy mikrożelowy punkt wyjścia to funkcja przylegania zależna od określonego dodatku. Najmocniejszym wzorcem rozróżniania starego i nowego materiału pozostaje analiza izotopowa katalizatora. To komplementarne wzorce metod, nie dwa dowody jednego naturalnego przypadku.

Kolejność prac:

1. **Ustalić, co dokładnie ma działać.** Wybrać np. przyczepność albo utrzymywanie spójności, z jednostką i sposobem pomiaru. Rozmiar i widoczność obiektu zapisujemy oddzielnie.
2. **Sprawdzić dostępność właściwych danych.** Szukać wspólnych identyfikatorów próbek, znacznika na czynnym materiale i kalibracji jego pozostałości. Jeżeli publikacja mierzy tylko pomocniczy barwnik, nie dopasowywać z niego tempa wymiany aktywnego polimeru.
3. **Zbudować wyjaśnienie kontrolne.** Określić zakres funkcji możliwy dzięki staremu materiałowi, adsorpcji z otoczenia i komórkom. Dopiero przekroczenie tak ustalonego zakresu rozdzieli hipotezy.
4. **Jeżeli brak pomiaru jest rzeczywisty, opisać konkretne doświadczenie uzupełniające.** Propozycja obejmuje identyfikację jednego żelu, znakowanie czynnego składnika i powtórzenie tej samej funkcji. Nie deklarujemy, że istniejący arkusz zawiera niezmierzoną zmienną.

Otwarte bazy naturalnych polimerów pomogą wybrać składnik i środowisko: [PANGAEA dla polisacharydów okrzemek](SOURCES-FM007.md#n04-vidal-melgosa-2021) i [dane o degradacji fukoidanów](SOURCES-FM007.md#n05-sichert-2026). Ich obecna jednostka obserwacji nie pozwala zastąpić zapisu historii pojedynczego żelu. Nie przeliczaliśmy ich na siłę jako danych o odnowie.

## Znaczenie dla pierwotnej hipotezy

Badamy warunek, który mógłby wystąpić **przed zauważalnym rozmnażaniem**. Wynik dodatni oznaczałby postęp w rozpoznawaniu mechanizmu utrzymania funkcji. Osobno pozostałyby do zbadania pamięć wcześniejszej historii, nabycie replikacji, rzadkie rozmnażanie, dziedziczenie i niezależne pochodzenie. Brak podziału w danym oknie obserwacji nie rozstrzyga, czy układ nie dzieli się nigdy.

FM-007 nie zmienia rejestru niezależnych początków ani klasyfikacji dowodów na master. [FM-Q10](questions/FM-Q10.md) pozostaje otwarte: mamy znacznie lepsze kontrole i jedno odtwarzalne przeliczenie, ale nadal nie mamy pełnego naturalnego przypadku.
