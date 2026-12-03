# Decyzje metodologiczne

Każda z tych decyzji zmienia wynik projektu i każda jest do obrony na
prezentacji. Żadna nie jest domyślna „bo tak się robi" — warunki tego
projektu (mniejszy zbiór 5-HT₇, zadanie prospektywne) zmieniają część
typowych wyborów.

Format: zapisz wybór, datę i **jedno zdanie uzasadnienia**. Jeśli uzasadnienie
nie daje się napisać w jednym zdaniu, decyzja nie jest jeszcze podjęta.

Kolejność nie jest dowolna. **D1 i D2 zależą od liczb z Kroku 1** (ile danych
faktycznie jest), więc pierwsze pobranie danych wyprzedza te decyzje.

---

## D0. Co właściwie jest pożądanym profilem farmakologicznym? ⚠ najważniejsza

Projekt ma ocenić 30 związków pod kątem użyteczności w PTSD. Żeby je uszeregować,
musisz powiedzieć, co znaczy "lepszy".

- Wysokie powinowactwo do 5-HT₇, D₂ nieistotne?
- Wysokie do obu (profil dualny)?
- Wysokie do 5-HT₇ przy niskim do D₂ (selektywność)?
- Odwrotnie?

To nie jest decyzja techniczna i nie wynika z danych. Antagonizm 5-HT₇ ma
literaturę w kontekście snu REM, wygaszania śladu lękowego i działania
przeciwdepresyjnego; rola D₂ w PTSD jest słabiej ugruntowana, a wysokie
powinowactwo do D₂ może być obciążeniem (objawy pozapiramidowe), nie zaletą.

**Dopóki tego nie ustalisz, `src/screen.py:rank()` nie ma zdefiniowanego
kryterium i ranking 30 związków nie ma sensu.**

Pytania sprawdzające, zanim uznasz to za zamknięte:
- Czy 2–3 związki wiodące zostały wybrane przez kogoś wcześniej na podstawie
  jakiegoś założonego profilu? Jeśli tak, jakiego? Czy model ma ten wybór
  potwierdzić, czy sprawdzić niezależnie?
- Czy przewidujesz powinowactwo (Ki, binding) czy aktywność funkcjonalną
  (agonizm/antagonizm)? ChEMBL Ki daje **tylko powinowactwo**. Model nie
  powie ci, czy związek jest agonistą czy antagonistą 5-HT₇, a dla PTSD to
  jest różnica kierunkowa. Trzeba to napisać w limitacjach.

**Wybór:** **profil dualny** — wysokie powinowactwo do obu receptorów
(D₂ i 5-HT₇). Ustawienie wstępne, do zrewidowania.
**Data:** 2026-12-03
**Uzasadnienie:** decyzja robocza, żeby odblokować kryterium rankingu;
nie jest jeszcze poparta literaturą.
**Źródła:** _(do uzupełnienia)_

Co to oznacza w kodzie: `config.RANK_CRITERION = "dual"`, a
`screen.rank()` szereguje po obu predykcjach jednocześnie (konkretna
funkcja scoringowa jest do wyboru — patrz TODO w `src/screen.py`).

⚠ Dwie rzeczy, które trzeba domknąć, zanim to przestanie być „póki co":

1. **Czym w profilu dualnym jest „wysokie"?** Dwie predykcje trzeba złożyć
   w jedną liczbę i to nie jest neutralne. Minimum z dwóch pKi (związek jest
   tak dobry, jak jego słabszy receptor) daje inny ranking niż średnia
   (dopuszcza nierównowagę) i niż suma. Minimum jest zwykle uczciwsze dla
   profilu dualnego, bo nie nagradza związku bardzo mocnego na jednym
   receptorze i słabego na drugim.
2. **Czy wysokie powinowactwo do D₂ jest celem, czy obciążeniem?** To jest
   właściwe pytanie farmakologiczne pod spodem. Antagonizm 5-HT₇ ma
   literaturę w kontekście snu REM, wygaszania śladu lękowego i działania
   przeciwdepresyjnego. Rola D₂ w PTSD jest słabiej ugruntowana, a wysokie
   powinowactwo do D₂ wiąże się z ryzykiem objawów pozapiramidowych.
   Jeśli po przeglądzie literatury wyjdzie, że D₂ jest liability, decyzja
   zmienia się na `selective_5ht7` i ranking się odwraca dla części związków.
   Zanotuj, dlaczego zostajesz przy profilu dualnym (np. bo 2-3 związki
   wiodące zostały zaprojektowane jako dualne) — albo zmień wybór.

---

## D1. Endpoint: dwa modele pKi, jeden model ΔpKi, czy klasyfikacja?

Zależy od liczby związków w zbiorze overlap (Krok 1).

| Wariant | Kiedy sensowny | Koszt |
|---|---|---|
| dwa osobne modele regresji pKi (D₂, 5-HT₇) | zawsze; każdy receptor uczy się na swoim pełnym zbiorze | różnica dwóch niezależnych predykcji ma większy błąd niż każda z nich, a atrybucje liczone z tej różnicy są wyraźnie mniej stabilne |
| jeden model na ΔpKi | tylko gdy overlap jest duży (`config.MIN_OVERLAP_FOR_DELTA = 500`) | traci wszystkie związki zmierzone na jednym receptorze |
| klasyfikacja aktywny/nieaktywny | gdy danych jest mało i regresja nie wychodzi | traci rozdzielczość; ranking 30 związków staje się grubszy |

Poprzedni projekt robił wszystkie trzy, bo ICH PORÓWNANIE było celem. Tutaj
wybierz jedno. Jeśli overlap wyjdzie duży, modelowanie bezpośrednie ΔpKi daje
najstabilniejsze wyjaśnienia — ale tylko jeśli D0 mówi, że interesuje cię
selektywność.

**Liczba związków w overlapie (Krok 1):** _____
**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D2. Ki only, czy dopuszczamy IC50?

Poprzedni projekt: Ki only, bo przy odejmowaniu dwóch pKi mieszanie formatów
oznaczeń wprowadza systematyczne przesunięcie nieodróżnialne od prawdziwej
selektywności (Kalliokoski et al., PLoS ONE 2013).

Ten argument jest najsilniejszy przy ΔpKi. Jeśli wybierzesz dwa osobne modele,
słabnie — ale nie znika, bo IC50 zależy od stężenia radioligandu i warunków
oznaczenia.

Jeśli 5-HT₇ ma za mało rekordów Ki, warianty są: (a) zostać przy Ki i przyjąć
mały zbiór, (b) dopuścić IC50 z jawną kolumną `assay_type` i sprawdzić, czy
model nie uczy się typu oznaczenia zamiast chemii.

**Liczba rekordów Ki dla 5-HT₇ (Krok 1):** _____ **Dla D₂:** _____
**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D3. Próg aktywności

`config.ACTIVITY_THRESHOLD_PKI = 7.0` (Ki ≈ 100 nM) to konwencja. Używany do
raportowania ("ile z 30 związków jest przewidzianych jako aktywne") i do
klasyfikacji, gdyby D1 na nią wypadło.

Sprawdź rozkład pKi we własnych danych, zanim to zostawisz. Jeśli mediana jest
grubo powyżej 7, próg nie rozdziela niczego.

**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D4. Reprezentacja molekularna

Odziedziczone: ECFP4 (Morgan radius 2), 2048 bitów + 9 deskryptorów
fizykochemicznych. To rozsądny domyślny wybór i standard w QSAR.

Pytanie nie jest "czy to dobre", a "czy wiesz, dlaczego to wybrałeś". Warianty
warte godziny sprawdzenia: counts zamiast bitów, ECFP6, FCFP (farmakoforowe),
pełny zestaw ~200 deskryptorów RDKit.

Jeśli testujesz warianty — to osobny, zaplanowany eksperyment z zapisanym
wynikiem, a nie podmiana stałej w trakcie pracy nad modelem.

**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D5. Jak mierzymy niepewność predykcji?

Konieczne, bo wskazujesz 2–3 konkretne cząsteczki, nie średnią po zbiorze.

| Wariant | Co daje | Co kosztuje |
|---|---|---|
| split conformal prediction (`mapie`, `crepes`) | skalibrowany przedział z gwarancją pokrycia, bez założeń o rozkładzie | oddajesz część danych na kalibrację |
| rozrzut predykcji drzew w RF | darmowe | **nie jest** skalibrowanym przedziałem; to miara niezgody modelu i tak trzeba to nazwać |
| ensemble różnych seedów | jak wyżej, stabilniejsze | kilkukrotny koszt treningu |

Conformal pozwala napisać "pKi = 8.1 [6.9, 9.3] przy 90% pokryciu" zamiast
"pKi = 8.1". To mocniejszy wynik. Przy małym zbiorze 5-HT₇ policz najpierw,
ile związków zostanie po oddaniu ~100 na kalibrację.

Przy tym samym punkcie: próg domeny stosowalności
(`config.AD_TANIMOTO_THRESHOLD = 0.40`). Uczciwiej wyznaczyć go z rozkładu
podobieństw leave-one-out we własnym zbiorze treningowym
(`applicability.ad_threshold_from_training()`) niż wpisać wartość z literatury.

**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D6. Split

Odziedziczone: scaffoldowy 70/15/15 po scaffoldach Murcko. Słusznie — split
losowy przy seriach analogów z ChEMBL daje R² zawyżone i bezwartościowe.

Pytanie dodatkowe, specyficzne dla zadania prospektywnego: czy sprawdzasz, że
30 nowych związków nie dzieli scaffoldów ze zbiorem treningowym? Jeśli dzielą,
predykcja jest interpolacją (dobrze), ale ocena na zbiorze testowym
przeszacowuje to, jak model radzi sobie z nowymi scaffoldami.

**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D7. Format zapisu danych pośrednich

Poprzednio: jeden `data.pkl` przez pickle. Proste i zgodne ze starym kodem, ale
pickle nie jest przenośny między wersjami pandas/numpy — po aktualizacji
środowiska plik może przestać się odczytywać.

Alternatywa: parquet na ramki + JSON na indeksy splitów.

**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D8. Tuning: na czym wybierasz hiperparametry?

Poprzednio: Optuna na pojedynczym zbiorze walidacyjnym, ~2 700 związków
w overlapie.

Przy mniejszym zbiorze 5-HT₇ pojedynczy val będzie szumny i tuning nauczy się
walidacji. CV scaffoldowa (`utils.scaffold_kfold`) jest k razy droższa, ale
prawdopodobnie tu konieczna. Policz: ile związków będzie w zbiorze
walidacyjnym 5-HT₇ przy 15%?

**Liczba związków w val dla 5-HT₇:** _____
**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D9. Jak daleko idziesz z wyjaśnialnością?

Minimum obowiązkowe: SHAP (TreeSHAP dla drzew, GradientSHAP dla MLP),
mapowanie bit → fragment, kontrola zgodności między metodami.

Do rozważenia:
- **stabilność między seedami** — zalecane. Jeśli ranking atrybucji nie jest
  powtarzalny między przebiegami, mapa fragmentów związku wiodącego jest
  w dużej części szumem i nie wolno jej przedstawiać jako wniosku. 5 seedów,
  raportuj średnie Kendall τ i SD.
- entropia atrybucji (czy wyjaśnienia są skupione na kilku fragmentach, czy
  rozmyte po całej cząsteczce) — opcjonalnie
- **benchmark odzyskiwania farmakoforów** — sprawdzenie, czy model wskazuje
  fragmenty, które chemik uznałby za odpowiedzialne za powinowactwo. Wymaga
  zebrania z literatury wzorców SMARTS dla 5-HT₇ i listy ligandów
  referencyjnych. To dni pracy literaturowej. Decyzja: robisz, czy zostajesz
  przy jakościowej analizie 2–3 związków wiodących?

**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## D10. Jak definiujesz "pewność" w tabeli wyników?

`applicability.applicability_report()` ma kolumnę `confidence`. Reguła musi być
jawna i zapisana — np. "wysoka = max Tanimoto ≥ próg AND szerokość przedziału
≤ 1.5 jednostki pKi AND wszystkie deskryptory w zakresie treningowym".

"Ocena ekspercka" nie jest do obrony.

**Wybór:** _(do uzupełnienia)_ **Data:** · **Uzasadnienie:**

---

## Pytania otwarte do wyjaśnienia na początku

1. **Skąd pochodzą te 30 związków?** Zsyntetyzowane w zespole, z bazy
   wirtualnej, z literatury, wygenerowane? To determinuje, czy kontrola wycieku
   ma szansę coś znaleźć i jak szeroko trzeba sprawdzać domenę stosowalności.
2. **Czy są dla nich jakiekolwiek dane eksperymentalne?** Choćby dla jednego —
   to jedyny sposób na faktyczną walidację prospektywną, a nie tylko na
   wiarygodnie wyglądającą tabelę.
3. **Czym 2–3 związki wiodące różnią się od pozostałych 27?** Czy to wybór
   z góry (i model ma go potwierdzić), czy wynik, który model ma odtworzyć?
   Jeśli pierwsze, trzeba pilnować, żeby analiza nie została podciągnięta
   pod oczekiwany wniosek.
4. **Powinowactwo czy funkcja?** Patrz D0.
5. **Jaki jest termin i format oddania?** Prezentacja na SKN, praca pisemna,
   abstrakt konferencyjny? Od tego zależy, ile z opcjonalnych elementów
   (benchmark farmakoforowy, MMP, warianty deskryptorów) warto robić.
