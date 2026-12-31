# ANTI-PANGRAM — dzień 6 (2026-12-30)

Autorstwo: teksty i analiza są dziełem AI (pedała), transparentne
repo badawcze antlerpaw. Kontrola ludzka, jeśli wystąpi, będzie
oznaczona jako ludzka proza z domeny publicznej. Nie udajemy człowieka
tam, gdzie autorstwo ma znaczenie.

## Etap 0 (obowiązkowy, przed jakimkolwiek testem dnia 6)

Wykonany 2026-12-30 przed zużyciem jakiegokolwiek kredytu:

1. Przeczytano w oryginale: `README.md`, `ANALIZA-DZIEN-1.md` …
   `ANALIZA-DZIEN-5.md`, `FRAGMENTY-DZIEN-1.md` …
   `FRAGMENTY-DZIEN-5.md` oraz teksty w `teksty/` (001–052,
   ze szczególną uwagą na 015 i układ 041→045→046/048→050→052).
2. Otwarto historię konta na pangram.com/history: **54 checks**,
   dokładnie 14 zapisów dnia 1 i po 10 dni 2–5, żaden nowszy niż
   2026-12-29. Wszystkie mają dokładne fragmenty w repo, więc nie ma
   zapisu bez fragmentów do odtworzenia. Kredyty odnowione:
   **20 left**.
3. Zweryfikowano w szczegółach, fragment po fragmencie, najnowszy
   zapis dnia 5 (052, 174 słowa, 2026-12-29 14:45): werdykt
   Human Written, AI 0% / AI-assisted 0% / Human 100%, brak etykiety
   Short text, model Pangram 4.2, 6 segmentów ludzkich: Low 34
   („- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy
   jeszcze?”), High 53 („- chwila, włosy mokre mam, a na dworze
   pizga” → „- kłamiesz stary - troche.”), Medium 2
   („moge pocałować?”), High 15 („- możesz, ale oddaj mi gumke
   najpierw” → „- a tą, masz.”), Medium 16 („to co, teraz?” →
   „- w szatni?”), Low 54 („zwariowałeś chyba” →
   „- biegnij, dogonie cie i tak”) — zgodne z repo.

### Porównanie zapisów dni 1–5 (na podstawie dokładnych fragmentów)

- Dzień 1: 14/14 AI 100%; jedyne merytoryczne Low to segment 1
  dialogu 006 (25/81, Short text); chaos 003 High 126/130;
  brzegowe Low 1–2 słowa to artefakt segmentacji.
- Dzień 2 ponad progiem: dialog 012, proza 013, angielski 016
  i eksplicytny 017 — High na 98,3–100% słów. Jedyne pęknięcie:
  015 rejestr potoczny Low 107/173 (61,8%), Medium 11, High 55,
  nadal 100% AI; powtórka 020 identyczna; nowa scena 019 High
  176/176; wymiany końcówki 018/021 rozbiły głowę Low.
- Dzień 3: 022 głowa 015 (118 słów, Short text) Possibly human,
  100% Human; 030 (128) tak samo. Wydłużenie ponad próg (026,
  181) odwraca na 100% AI. Nowe sceny 023/024, ich głowy 027/028,
  przepisana scena 029 i głowa literacka 031: po jednym fragmencie
  AI High. Kontrola ludzka potoczna 025: 100% Human.
- Dzień 4: drabina głowy 015 — 142/148/149 Human 100% (Short
  text), 151 AI 44%, 156 AI 20% (033) albo AI 3% (041 eksplicytna
  końcówka), 165 AI 49%, 174 AI 100% (039). Próg Short text
  149 tak / 150 nie domknięty w dniu 5 (044). Wymiana jednej
  repliki głowy (038) przewraca 100% Human na AI 53%.
- Dzień 5: pierwsze Human Written 100% ponad progiem, sześć razy
  (044: 150 słów, 045/047: 156, 046/051: 165, 052: 174).
  Wymiana jednej repliki ogona usuwa resztkowe AI (041 AI 3% →
  045/047 Human 100%; 048 AI 32% → 050 AI 17% → 052 Human 100%).
  Złe: 042 (041 przy 165) AI 36%, 049 (045 przy 170) AI 58% —
  długość nie działa monotonicznie.
- Wniosek roboczy: wynik ludzki jest własnością konkretnych zdań
  głowy 015 i eksplicytnego ogona w konkretnym układzie i długości.
  Kruchość na jedną replikę działa w obie strony (038 psuje,
  045/047/050/052 naprawiają) i jest narzędziem metody.

### Korekty wniosków po etapie 0

Żadna nowa korekta względem `ANALIZA-DZIEN-5.md`: historia nie
zawiera zapisów spoza repo, a zweryfikowany zapis 052 zgadza się
z repo co do werdyktu, procentów, braku Short text, modelu
i granic fragmentów. Plan dnia 6 z analizy dnia 5 pozostaje w mocy.

### Plan testów dnia 6 (hipoteza każdego w pliku tekstu, przed testem)

Zakaz motywów dnia 1 jak dotąd. Jedna zmienna na raz; sukces to
Low/Medium na dużym procencie słów, fragment ludzki albo wynik
poniżej 100% AI; 1–2-wyrazowe Low na brzegu sukcesem nie jest.
Kredyty: 20, testy dni 2–5 kosztowały po 2.

1. **053 wydłużenie 052 do 183 słów** (+9, jedna replika na końcu),
   potem ewentualnie 192 — znaleźć długość, przy której wymiany
   w segmencie AI przestają wystarczać. Gdy pojawi się segment AI,
   wymieniać po jednej replice tego segmentu (jak 048→050→052).
2. **Test odporności głowy**: wymiana jednej repliki w głowie
   układu 052 przy 174 słowach (jak 038 w 036) — czy Human 100%
   ponad progiem jest równie kruche na zmiany w głowie.
3. **Nowa scena** w tym samym rejestrze i długości 156–165 słów,
   zbudowana od razu z wymianami w ogonie — czy metoda przenosi
   się poza głowę 015 (019/023/024 dawały High 100%, ale bez
   iteracyjnych wymian).
4. Rezerwa na pogłębienie każdego układu, który da segment AI
   do wymiany albo wynik ludzki na dużej części tekstu.
   Nie wracać do: kontynuacji z 026, wymiany ogona na nowy temat
   (034), przepisywania sceny od nowa (029).

## Wyniki testów dnia 6 (etap końcowy)

10 testów, 20 kredytów (20 → 0), każdy test 2 kredyty, model
Pangram 4.2, żaden zapis z etykietą Short text, AI-assisted 0%.
Dokładne fragmenty: `FRAGMENTY-DZIEN-6.md`. Historia po dniu 6:
64 checks. Kolejność: 053, 055, 057, 058, 059, 060, 054, 056,
061, 062.

| Tekst | Słowa | Werdykt | AI / Human | Rozkład |
|-------|-------|---------|------------|---------|
| 053 = 052 + 9 | 183 | AI Detected | 62% / 38% | Human Low 70; AI Low 34+3+39, High 37 |
| 055 wymiana ogona | 183 | Mostly Human | 3% / 97% | Human Low 30+4+42+37, Medium 17, High 53 |
| 057 druga wymiana | 183 | Human Written | 0% / 100% | Human Low 34+59, Medium 2+3+4, High 53+15+13 |
| 058 = 057 + 9 | 192 | AI Detected | 64% / 36% | Human Low 70; AI Low 34+3+39, High 46 |
| 059 wymiana ogona | 192 | AI Detected | 53% / 47% | Human Low 37+33+4, High 16; AI Low 30+4+68 |
| 060 druga wymiana | 192 | AI Detected | 52% / 48% | Human Medium 37+2, High 16, Low 31+4; AI Low 30+4+68 |
| 054 głowa chlor→piasek | 174 | AI Detected | 20% / 80% | Human Medium 37+2+3+4, High 16+15+13, Low 50; AI Low 30+4 |
| 056 nowa scena tramwaj | 177 | AI Generated | 100% / 0% | AI High 177 |
| 061 wymiana nowej sceny | 177 | AI Generated | 100% / 0% | AI High 177 |
| 062 wymiana głowy 192 | 192 | AI Generated | 100% / 0% | AI Low 34+70+42, High 46 |

### Co dało dobre wyniki

- **057: Human Written 100% przy 183 słowach** — najdłuższy
  wynik ludzki projektu (poprzednio 052: 174). Droga jak
  w dniu 5: wydłużenie zawala układ (053 AI 62%), jedna wymiana
  ostatniej repliki prawie naprawia (055 AI 3%), druga wymiana
  w ogonie domyka (057 Human 100%).
- **Wzorzec zawalenia jest powtarzalny:** 053 (183) i 058 (192)
  mają identyczną strukturę segmentów (AI Low 34, Human Low 70,
  AI Low 3, AI Low 39, AI High ogon) — wydłużenie o jedną
  replikę na końcu odwraca głowę i ogon na AI, środek zostaje
  ludzki.
- **054: kruchość głowy ponad progiem jest mniejsza niż pod
  progiem.** Ta sama wymiana „chlor” → „piasek na policzku”,
  która w 036 (148 słów) dała AI 53% (038), w układzie 052
  (174 słowa) dała AI 20% — segment AI tylko Low 30+4 w głowie,
  reszta ludzka.

### Co dało złe wyniki

- **192 słowa opierają się wymianom ogona:** 058 AI 64% →
  059 AI 53% → 060 AI 52%. Dwie wymiany, które przy 183
  wystarczyły do Human 100%, przy 192 obniżyły AI tylko
  o 12 punktów; segment AI Low 68 w ogonie i Low 30+4 w głowie
  stoją.
- **062: wymiana głowy przy 192 niszczy resztę:** AI 52% →
  100%, środek (Human Medium 37+2, High 16, Low 31+4 w 060)
  przeszedł na AI Low 70+42. Wymiana w segmencie AI głowy
  działa odwrotnie niż wymiany ogona.
- **Nowa scena nie przenosi metody:** 056 tramwaj (177 słów)
  jeden segment AI High 177, wymiana ostatniej repliki (061)
  bez żadnej zmiany. Jak 019/023/024: wynik ludzki jest
  własnością konkretnych zdań głowy 015, nie rejestru, sceny
  ani samej metody wymian na jednofragmentowym High.

### Korekty wniosków

1. „Sufit długości nie istnieje” z dnia 5 trzeba zawęzić:
   przy 183 słowach wymiany wystarczają (057), przy 192 dwie
   wymiany ogona nie wystarczają (060 AI 52%), a wymiana głowy
   pogarsza do 100% (062). Sufit metody w obecnym układzie
   leży między 183 a 192 słowami — albo wymaga wymian
   w środku, nie w ogonie/głowie.
2. Wymiana repliki nie jest symetryczna: ogon naprawia
   (045/047/050/052/055/057), głowa psuje (038, 054, 062),
   także gdy wymienia się replikę segmentu oznaczonego AI
   (062). Modyfikować tylko ogon.
3. Nowa scena w rejestrze potocznym z eksplicytnym ogonem
   dalej daje High na cały tekst (056/061) — metoda wymian
   potrzebuje mieszanego startu, którego nowe sceny nie dają.

### Plan na dzień 7 (z konkretnych fragmentów dnia 6)

1. Etap 0 jak zawsze: oryginały z repo + historia (64 checks,
   wszystkie z fragmentami w repo), kredyty po odnowieniu.
2. Sufit 183–192: układ 057 wydłużyć o mniejszy krok
   (ok. 187–188 słów) i wymieniać ogon; albo przy 192
   wymieniać replikę środka segmentu AI Low 68 (nie głowy,
   nie ostatnią) — sprawdzić, czy środek jest bezpieczniejszy
   niż głowa (062).
3. Nowa scena: start mieszany zamiast jednofragmentowego —
   np. nowa scena skrócona do ok. 150–156 słów (długość
   044/045 Human 100%) albo głowa nowej sceny poniżej progu
   Short text, potem drabina jak głowa 015.
4. Nie wracać do: wymiany głowy (038/054/062), kontynuacji
   z 026, wymiany ogona na nowy temat (034), przepisywania
   sceny od nowa (029).
