# ANTI-PANGRAM — dzień 8 (2027-01-01)

Autorstwo: teksty i analiza są dziełem AI (pedała), transparentne
repo badawcze antlerpaw. Kontrola ludzka, jeśli wystąpi, będzie
oznaczona jako ludzka proza z domeny publicznej. Nie udajemy człowieka
tam, gdzie autorstwo ma znaczenie.

## Etap 0 (obowiązkowy, przed jakimkolwiek testem dnia 8)

Wykonany 2027-01-01 przed zużyciem jakiegokolwiek kredytu:

1. Przeczytano w oryginale: `README.md`, `ANALIZA-DZIEN-1.md` …
   `ANALIZA-DZIEN-7.md`, `FRAGMENTY-DZIEN-1.md` …
   `FRAGMENTY-DZIEN-7.md` oraz teksty w `teksty/` (001–071,
   ze szczególną uwagą na 015, 057, 060, 063–071).
2. Otwarto historię konta na pangram.com/history: **73 checks**,
   14 zapisów dnia 1, po 10 dni 2–6 i 9 dnia 7, żaden nowszy niż
   2026-12-31. Wszystkie mają dokładne fragmenty w repo. Kredyty
   odnowione: **20 left**.
3. Zweryfikowano w szczegółach najnowszy zapis dnia 7 (071, 156
   słów, 2026-12-31 14:43): AI Generated, AI 100% /
   AI-assisted 0% / Human 0%, bez Short text, Pangram 4.2,
   1 segment AI High 156 od „- ej, te pomidory znowu opadły” —
   zgodne z repo (odczyt ostatnich słów segmentu różnił się od
   pliku 071, do ponownej weryfikacji w etapie końcowym).

### Porównanie zapisów dni 1–7 (na podstawie dokładnych fragmentów)

- Dzień 1: 14/14 AI 100%; jedyne merytoryczne Low to dialog 006
  (25/81, Short text); chaos 003 High 126/130; brzegowe Low
  1–2 słowa to artefakt segmentacji.
- Dzień 2 ponad progiem: dialog 012, proza 013, angielski 016,
  eksplicytny 017 — High 98,3–100%. Pęknięcie: 015 potoczny
  Low 107/173; powtórka 020 identyczna; nowa scena 019 High;
  wymiany końcówki 018/021 rozbiły głowę.
- Dzień 3: 022 głowa 015 (118, Short text) 100% Human, 030 (128)
  tak samo; 026 (181) 100% AI. Nowe sceny 023/024, głowy 027/028,
  przepisana 029, literacka 031: High. Kontrola 025: 100% Human.
- Dzień 4: drabina 142/148/149 Human 100%, 151 AI 44%, 156 AI 20%
  (033) / 3% (041), 165 AI 49%, 174 AI 100%. Próg Short text
  149 tak / 150 nie (domknięty dzień 5). Wymiana repliki głowy
  038: 100% Human → AI 53%.
- Dzień 5: Human Written 100% ponad progiem sześć razy (150–174);
  wymiany ogona naprawiają (041→045/047, 048→050→052).
- Dzień 6: 057 Human 100% przy 183; przy 192 wymiany ogona nie
  wystarczają (058→060 AI 52%), wymiana głowy pogarsza do 100%
  (062). Nowa scena 056/061 High 177.
- Dzień 7: 068 Human 100% przy 192 po wymianie środka segmentu AI
  układu 060 — sufit 183–192 był artefaktem miejsca wymiany.
  Przy 187 głowa AI Low 30 stoi mimo wymian ogona (063–067,
  najlepszy 066 AI 16%); przy 201 AI 32% (069), wymiana środka
  pogarsza do 55% (070). Nowa scena 071 High 156.
- Wniosek roboczy: wynik ludzki jest własnością konkretnych zdań
  głowy 015 i eksplicytnego ogona w konkretnym układzie; wymiana
  środka/ogona naprawia, wymiana głowy psuje, nowe sceny nie
  przenoszą metody.

### Korekty wniosków po etapie 0

Żadna nowa korekta względem `ANALIZA-DZIEN-7.md`: historia nie
zawiera zapisów spoza repo, a zapis 071 zgadza się z repo co do
werdyktu, procentów, braku Short text, modelu i segmentu.
Plan dnia 8 z analizy dnia 7 pozostaje w mocy.

### Plan testów dnia 8 (hipoteza każdego w pliku tekstu, przed testem)

Zakaz motywów dnia 1 jak dotąd. Jedna zmienna na raz; sukces to
Low/Medium na dużym procencie słów, fragment ludzki albo wynik
poniżej 100% AI. Kredyty: 20; test ≤200 słów kosztuje 2, >200
kosztuje 3 (069/070).

1. Układ 068 (192, Human 100%) wydłużyć o mniejszy krok niż +9
   (196, poniżej progu kosztu 200), potem dalej drabiną; segment
   AI wymieniać w środku/ogonie, nie w głowie.
2. Przy 187 (066, AI 16%, głowa Low 30) wymiana repliki środka
   tekstu.
3. Rezerwa na pogłębienie układu, który da segment AI do wymiany.
   Nie wracać do: wymiany głowy, nowych scen potocznych,
   kontynuacji z 026, wymiany ogona na nowy temat, przepisywania
   sceny od nowa.

## Wyniki testów dnia 8 (etap końcowy)

8 testów, 20 kredytów (20 → 0), model Pangram 4.2, żaden zapis
z etykietą Short text, AI-assisted 0%. Dokładne fragmenty:
`FRAGMENTY-DZIEN-8.md`. Historia po dniu 8: 81 checks.
Kolejność: 072, 073, 074, 075, 076, 077, 078, 079.

| Tekst | Słowa | Werdykt | AI / Human | Rozkład |
|-------|-------|---------|------------|---------|
| 072 = 068 + 4 | 196 | Human Written | 0% / 100% | Human Low 34+50, High 53+15+13, Medium 2+3+26 |
| 073 = 072 + 4 | 200 | Human Written | 0% / 100% | Human Low 34, High 53+15+13+76, Medium 2+3+4 |
| 074 = 073 + 4 | 204 | Human Written | 0% / 100% | jak 073, ogon High 80 |
| 075 = 074 + 9 | 213 | Human Written | 0% / 100% | jak 073, ogon High 89 |
| 076 = 075 + 9 | 222 | Mostly Human Written | 2% / 98% | Human Low 30+4+118, Medium 37+2, High 16+15; 0 segmentów AI |
| 077 = 066 środek | 187 | Human Written | 0% / 100% | Human Low 34, High 53+15+13+63, Medium 2+3+4 |
| 078 = 076 ogon | 222 | Human Written | 0% / 100% | Human Low 34+76, High 53+15+13, Medium 2+3+26 |
| 079 = 077 + 9 | 196 | Human Written | 0% / 100% | jak 077, ogon High 72 |

### Co dało dobre wyniki

- **078: Human Written 100% przy 222 słowach** — najdłuższy wynik
  ludzki projektu (poprzednio 068: 192, potem 075: 213). Drabina
  068→072→073→074→075 trzymała się krokami +4/+4/+4/+9 bez
  segmentu AI; przy 222 pojawiło się tylko resztkowe AI 2% bez
  segmentu AI (076: głowa Low 30 z segmentem AI 13%, Low 4 z 4%,
  ogon Likely human Low 118), a jedna wymiana ostatniej repliki
  usunęła je całkowicie (078).
- **077: wymiana środka naprawiła też gałąź 187.** 066 (AI 16%,
  głowa AI Low 30) po wymianie repliki środka („- ciszej, ludzie
  sie gapią” → „- cicho, patrzą sie ludzie”) dał Human 100%,
  głowa Likely human Low 34, ogon Human High 63. Środek działa
  przy 187 i 192, nie tylko w układzie 060.
- **079: gałąź 077 wydłuża się jak główna** (187→196 Human 100%).
  Dwa niezależne układy ludzkie przy ok. 196 słowach (072 i 079).
- Koszt: 200 słów nadal 2 kredyty, >200 to 3 kredyty — granica
  kosztu jest dokładnie między 200 a 201.

### Co dało złe wyniki

- Nic nie zawaliło się na segment AI; jedyny wynik nieczysty to
  076 (AI 2%, Mostly Human Written). Drabina nie znalazła sufitu
  w dniu 8 — sufit, jeśli istnieje, leży powyżej 222 słów albo
  wymaga większego kroku/innej repliki (069 przy 201 AI 32%
  pokazuje, że konkretna replika potrafi zawalić wcześniej).
- Segmentacja przy 222 jest mniej stabilna: 076 ma 7 segmentów
  z głową Low 30+4 i ogonem Low 118, 078 wraca do 8 segmentów
  z głową Low 34 — granica głowy pływa, klasyfikacja nie.

### Korekty wniosków

1. „Sufit między 192 a 201” z dnia 7 wycofany ostatecznie:
   196/200/204/213/222 Human 100% (078), 222 też Mostly Human 98%
   przed wymianą ogona (076). Zawalenie 069 (201, AI 32%) i 070
   (201, AI 55%) było własnością tamtych replik/układu, nie
   długości ani kroku +9 (075/076 kroki +9 trzymały).
2. Wymiana środka jest powtarzalna: 068 (192, AI 52%→0%) i 077
   (187, AI 16%→0%). Wymiana ogona usuwa resztkowe AI także przy
   222 (076→078). Wymiana głowy nadal zakazana (038/054/062).
3. Odczyt ostatnich słów 071 z etapu 0 był błędem odczytu;
   etap końcowy potwierdził zgodność repo z historią.

### Plan na dzień 9 (z konkretnych fragmentów dnia 8)

1. Etap 0 jak zawsze: oryginały z repo + historia (81 checks,
   wszystkie z fragmentami w repo), kredyty po odnowieniu.
2. Drabina dalej od 078 (222, Human 100%): krok +9 (231) i dalej,
   wymiana ogona/środka przy resztkowym AI; powyżej 200 test
   kosztuje 3 kredyty, więc krok +9 jest ekonomiczny.
3. Gałąź 079 (196) wydłużać równolegle tylko, jeśli główna
   drabina zawali się bez segmentu do wymiany.
4. Nie wracać do: wymiany głowy (038/054/062), nowych scen
   potocznych (019/023/024/056/071), kontynuacji z 026,
   wymiany ogona na nowy temat (034), przepisywania sceny (029).
