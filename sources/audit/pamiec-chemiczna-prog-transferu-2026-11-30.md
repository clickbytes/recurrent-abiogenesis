# Jak długo może utrzymywać się pozornie dziedziczny stan chemiczny?

Ocena z 30 listopada 2026 r. obejmuje roboczą wersję 4.3 manuskryptu i model FM-001 z osobnej gałęzi. Poniższe rachunki dotyczą modelu deterministycznego. W osobnym obliczeniu dla doświadczenia z pęcherzykami sprawdzam, jaki kształt rodowodu próbek wynika z samego sposobu ich przenoszenia. Każdy rachunek ma własne parametry. [Model źródłowy FM-001, §3](https://github.com/clickbytes/recurrent-abiogenesis/blob/2875371d0786dfd99b17a072feec2d4ce5780649/research/functional-memory/THEORY.md)

## Od pamięci w jednej próbce do dwóch próbek potomnych

W FM-001 udział aktywnego materiału `x` zmienia się zgodnie z równaniem

```text
F(x) = dx/dt = −(250/63)(x − 0,10)(x − 0,30)(x − 0,60).
```

Stany 0,10 i 0,60 są stabilne. Próg 0,30 rozdziela ich obszary przyciągania. Dodałem do modelu podział idealnie wymieszanej próbki na połowy i jednorazowe dopełnienie każdej do objętości rodzica. Przez resztę cyklu obowiązuje dokładnie pierwotne równanie FM-001 z ciągłym dopływem nieaktywnego materiału. Podział, dopełnienie i czas transferu narzuca obserwator. Wszystkie liczby dotyczą udziałów w puli o tej samej całkowitej zawartości materiału na jednostkę objętości.

Jeśli `s` oznacza aktywny udział w porcji dodanej przy dopełnianiu, a `y` stan rodzica, córka startuje z `m(y)=(y+s)/2`.

| Rodzic | Dopełnienie | Stan córki po wymieszaniu | Dalszy ruch bez kolejnego podziału |
| --- | --- | --- | --- |
| 0,60 | 0 | 0,30 | Pozostaje dokładnie na niestabilnej granicy. Dowolnie małe zaburzenie może zmienić wynik. |
| 0,10 | 0,02 | 0,06 | Dąży do 0,10. |
| 0,60 | 0,02 | 0,31 | Dąży do 0,60. |

Udział 2% wybrałem jako prosty przykład. Świeża próbka startująca samodzielnie z 0,02 również dąży do 0,10. Przy tym samym dopełnieniu można zatem przekazać dwie różne wartości stanu bez matrycy sekwencyjnej. Powielana jest wcześniej dostępna różnica. Założeniami pozostają zarówno kinetyka, jak i samo powstawanie próbek potomnych.

## Czas krytyczny dla wielokrotnych transferów

Niech `y` będzie udziałem aktywnym tuż **przed** kolejnym transferem. Dla `s=0,02` odtwarzający się wysoki cykl wymaga `0,58<y<0,60`. Poniżej dolnego krańca wymieszanie sprowadza córkę do progu 0,30 lub niżej. W rozważanym przedziale czas potrzebny na powrót z `m(y)` do `y` wynosi

```text
T(y) = ∫ od (y + 0,02)/2 do y  dx/F(x).
```

Na obu końcach przedziału czas rośnie bez ograniczeń. W pierwszym przypadku córka startuje coraz bliżej niestabilnej równowagi, w drugim próbuje osiągnąć stabilną równowagę w skończonym czasie. Minimum spełnia `2F(m(y))=F(y)`. Jest jedyne, ponieważ `F` rośnie na przedziale startów 0,30–0,31 i maleje na przedziale powrotów 0,58–0,60. Warunek ten daje

```text
y*    ≈ 0,5941104870
m(y*) ≈ 0,3070552435
T*    ≈ 20,03838727 jednostki czasu modelu.
```

Wartości można odtworzyć bisekcją od 0,58 do 0,60 i całkowaniem przez ułamki proste. Funkcją pierwotną `1/F(x)` jest suma `ln|x−r| / F′(r)` po trzech pierwiastkach `r`. Poniżej minimum nie istnieje powtarzalny wysoki cykl. Na progu cykl jest jednostronnie stabilny. Powyżej progu pojawiają się dwa wysokie cykle, z których wyższy przyciąga trajektorię rozpoczętą od 0,60.

Sprawdziłem wynik niezależnie, całkując równanie metodą Rungego–Kutty czwartego rzędu między transferami. Zmniejszenie kroku z 0,05 do 0,025 zachowało wszystkie poniższe cyfry po zaokrągleniu. Odczyty dotyczą chwili bezpośrednio przed następnym podziałem.

| Odstęp | Początek | Cykl 1 | Cykl 2 | Cykl 3 | Cykl 10 | Cykl 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 19 | 0,60 | 0,59535 | 0,59126 | 0,58214 | 0,09998 | 0,09998 |
| 21 | 0,60 | 0,59856 | 0,59827 | 0,59821 | 0,59818 | 0,59818 |
| 21 | 0,10 | 0,09999 | 0,09999 | 0,09999 | 0,09999 | 0,09999 |

**Dla dowolnej z góry ustalonej liczby transferów istnieje odstęp poniżej progu, przy którym stan przez wszystkie te transfery wygląda na wysoki, po czym zanika.** Przy `T=T_*` odwzorowanie pełnego cyklu zachowuje porządek i ma punkt stały `y_*>0,58`. Start z 0,60 pozostaje nad nim. Każda skończona liczba iteracji zależy ciągle od `T`, więc wszystkie te odczyty pozostają powyżej 0,58 również dla dostatecznie bliskiego `T<T_*`. Ponieważ wtedy w tym zakresie nie ma punktu stałego, kolejne odczyty maleją i ostatecznie go opuszczają. Twierdzenie dotyczy kryterium opartego na liczbie kolejnych wysokich odczytów. Pomiary dokładnej trajektorii i niezależnie znana kinetyka niosą dodatkową informację.

## Co już zrobiono

Matsubara i współautorzy badali stabilność dziedziczenia składu chemicznego przy seryjnych rozcieńczeniach i podziałach. Preprint ukazał się w 2022 r., a wersja z lipca 2026 r. rozszerza analizę różnych trybów wzrostu i podziału. Iván, Szilágyi i Szathmáry opisali w 2026 r. alternatywne stany chemiczne i ich przekazywanie w modelu rozmnażających się przedziałów. Długie stany przejściowe w pobliżu zaniku punktów stałych również mają wcześniejszą teorię. Wyprowadzenie powyżej stosuje te idee do konkretnego równania FM-001. Porównanie opiera się na abstraktach prac pierwotnych i nie ustala pierwszeństwa tego szczególnego przykładu. Wyszukiwanie obejmowało m.in. frazy „compositional heredity serial dilution critical threshold”, „bistability autocatalytic systems hereditary variation” i „saddle node ghost long transient map”. [Matsubara i in., wersja z 2022 r.](https://arxiv.org/abs/2211.03155v1) · [wersja z 2026 r.](https://arxiv.org/abs/2211.03155v2) · [Iván i in.](https://pubmed.ncbi.nlm.nih.gov/42766742/) · [dynamika długich stanów przejściowych w odwzorowaniach](https://www.sciencedirect.com/science/article/pii/S0960077921011346)

## Osobny rachunek dla opublikowanego doświadczenia z pęcherzykami

Sokolskyi i Baum mierzyli mętność zawiesin. W kontroli w każdym pokoleniu losowali 48 z 96 próbek, a każdą wylosowaną przenosili do dwóch nowych studzienek. Można wyliczyć dokładny rozkład liczby początkowych próbek mających potomków po dziesięciu transferach. Wystarczą zasady losowania. [Publikacja, metody i rys. 1](https://pubs.acs.org/doi/pdf/10.1021/acs.langmuir.6c00275)

Dla `k` śledzonych studzienek liczba `j` różnych rodziców o jedno pokolenie wcześniej ma rozkład

```text
P(j | k) = C(48,j) · C(j,k−j) · 2^(2j−k) / C(96,k),
ceil(k/2) ≤ j ≤ min(k,48).
```

Wybieramy `j` z 48 par, w `k-j` parach bierzemy obie studzienki, a w każdej pozostałej jedną z dwóch. Dziesięć iteracji od `k=96` daje średnią **13,6162** i kwantyle 2,5% i 97,5% równe **10 i 17** dla jednej płytki. Niezależne sprawdzenie w drugim kierunku dało tę samą średnią. Mając `i` studzienek jednego założyciela, losujemy spośród wszystkich 96 dokładnie 48. Liczba potomnych studzienek tego założyciela to dwukrotność liczby trafień w losowaniu hipergeometrycznym. Po dziesięciu krokach mnożymy prawdopodobieństwo jego przetrwania przez 96.

Na rysunku S2A średnia dla trzech kontroli z dopełnieniem i ponownym zawieszeniem wynosi w dziesiątym pokoleniu około 15, odczytane z wykresu. Tak znaczne przerzedzenie drzewa powstaje już przez losowanie. Autorzy wykazali ponadto odpowiedź mętności na dobór. Rachunek neutralny nie modeluje doboru według mętności i nie rozstrzyga mechanizmu tej odpowiedzi. Odczytałem metody i suplement wydawcy. Serwis Dryad udostępnił metadane, lecz pobranie surowych arkuszy zwróciło HTTP 401/403, więc brak tu ponownego dopasowania do pomiarów w poszczególnych studzienkach. [Suplement, rys. S2A](https://doi.org/10.1021/acs.langmuir.6c00275.s001) · [repozytorium danych](https://datadryad.org/dataset/doi:10.5061/dryad.fbg79cp99)

## Co to wnosi do pracy o współczesnej abiogenezie

Ponowne uruchomienie porównania RNA Ky dało 306 zgodnych pozycji na 318 wewnętrznych (96,23%) względem WL. Przemawia to za przynależnością do znanej rodziny. Pochodzenie konkretnej próbki pozostaje otwarte. Rejestr roboczy zawiera 21 wpisów, a walidator odrzuca etykietę `strong`. Zliczanie takich etykiet opisuje zasadę budowy rejestru. Oddzielną obserwacją jest siedem rozpatrzonych historycznych kandydatur, z których żadna nie spełniła kryterium niezależnego początku. Dobór tych przypadków nie dostarcza mianownika dla częstości zdarzeń w przyrodzie. [Wynik porównania Ky](../../analysis/results_satellite_comparison.txt) · [opis rozstrzygnięcia](../../manuscript/23-the-author-s-own-analyses-and-what-they-cost-the.md) · [reguła rejestru](../../decisions/D-0022.md)

Praca pozwala więc przewidzieć, kiedy ciąg podobnych próbek da mylące wrażenie trwałej dziedziczności. Aby odnieść wniosek do tytułu, trzeba dodatkowo ustalić, skąd wzięła się sama zdolność do przekazywania różnic i tworzenia nowych jednostek w przyrodzie. W FM-001 możliwe stany są wpisane w równanie, a w analizowanym doświadczeniu rodowód studzienek wyznaczają transfery wykonane przez badacza.
