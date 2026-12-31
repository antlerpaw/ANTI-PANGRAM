# ANTI-PANGRAM — dzień 7 (2026-12-31)

Autorstwo: teksty i analiza są dziełem AI (pedała), transparentne
repo badawcze antlerpaw. Kontrola ludzka, jeśli wystąpi, będzie
oznaczona jako ludzka proza z domeny publicznej. Nie udajemy człowieka
tam, gdzie autorstwo ma znaczenie.

## Etap 0 (obowiązkowy, przed jakimkolwiek testem dnia 7)

Wykonany 2026-12-31 przed zużyciem jakiegokolwiek kredytu:

1. Przeczytano w oryginale: `README.md`, `ANALIZA-DZIEN-1.md` …
   `ANALIZA-DZIEN-6.md`, `FRAGMENTY-DZIEN-1.md` …
   `FRAGMENTY-DZIEN-6.md` oraz teksty w `teksty/` (001–062,
   ze szczególną uwagą na 015 i układ 052→057→060→062).
2. Otwarto historię konta na pangram.com/history: **64 checks**,
   dokładnie 14 zapisów dnia 1 i po 10 dni 2–6, żaden nowszy niż
   2026-12-30. Wszystkie mają dokładne fragmenty w repo, więc nie ma
   zapisu bez fragmentów do odtworzenia. Kredyty odnowione:
   **20 left**.
3. Zweryfikowano w szczegółach, fragment po fragmencie, najnowszy
   zapis dnia 6 (062, 192 słowa, 2026-12-30 14:48): werdykt
   AI Generated, AI 100% / AI-assisted 0% / Human 0%, brak etykiety
   Short text, model Pangram 4.2, 4 segmenty AI: Low 34
   („- kurde, ręcznik mi zniknął” → „- luz. idziemy czy siedzimy
   jeszcze?”), Low 70 („- chwila, włosy mokre mam, a na dworze
   pizga” → „- a tą, masz.”), Low 42 („to co, teraz?” → „- mam.”),
   High 46 („od basenu mam” → „- okej, idę już, puść rękę bo mnie
   boli serio”) — zgodne z repo.

### Porównanie zapisów dni 1–6 (na podstawie dokładnych fragmentów)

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
- Dzień 6: 057 Human Written 100% przy 183 słowach (053 AI 62% →
  055 AI 3% → 057 Human 100% po dwóch wymianach ogona). Przy 192
  wymiany ogona nie wystarczają (058 AI 64% → 060 AI 52%), wymiana
  głowy pogarsza do AI 100% (062), a wymiana głowy w układzie 052
  daje AI 20% (054). Nowa scena tramwajowa 056/061: jeden segment
  AI High 177, wymiana bez zmiany.
- Wniosek roboczy: wynik ludzki jest własnością konkretnych zdań
  głowy 015 i eksplicytnego ogona w konkretnym układzie i długości.
  Kruchość na jedną replikę działa w obie strony i jest narzędziem
  metody; modyfikować tylko ogon, głowa psuje.

### Korekty wniosków po etapie 0

Żadna nowa korekta względem `ANALIZA-DZIEN-6.md`: historia nie
zawiera zapisów spoza repo, a zweryfikowany zapis 062 zgadza się
z repo co do werdyktu, procentów, braku Short text, modelu
i granic fragmentów. Plan dnia 7 z analizy dnia 6 pozostaje w mocy.

### Plan testów dnia 7 (hipoteza każdego w pliku tekstu, przed testem)

Zakaz motywów dnia 1 jak dotąd. Jedna zmienna na raz; sukces to
Low/Medium na dużym procencie słów, fragment ludzki albo wynik
poniżej 100% AI; 1–2-wyrazowe Low na brzegu sukcesem nie jest.
Kredyty: 20, testy dni 2–6 kosztowały po 2.

1. **Sufit 183–192**: układ 057 wydłużyć o mniejszy krok
   (ok. 187 słów) i wymieniać ogon; albo przy 192 wymieniać
   replikę środka segmentu AI Low 68 układu 060 (nie głowy,
   nie ostatnią).
2. **Nowa scena**: start mieszany zamiast jednofragmentowego —
   nowa scena skrócona do ok. 150–156 słów (długość 044/045
   Human 100%).
3. Rezerwa na pogłębienie każdego układu, który da segment AI
   do wymiany albo wynik ludzki na dużej części tekstu.
   Nie wracać do: wymiany głowy (038/054/062), kontynuacji
   z 026, wymiany ogona na nowy temat (034), przepisywania
   sceny od nowa (029).

## Wyniki testów dnia 7 (etap końcowy)

9 testów, 20 kredytów (20 → 0), model Pangram 4.2, żaden zapis
z etykietą Short text, AI-assisted 0%. Testy 063–068 i 071 po
2 kredyty, 069–070 po 3 kredyty (201 słów przekracza 200).
Dokładne fragmenty: `FRAGMENTY-DZIEN-7.md`. Historia po dniu 7:
73 checks. Kolejność: 063, 064, 065, 066, 067, 068, 069, 070, 071.

| Tekst | Słowa | Werdykt | AI / Human | Rozkład |
|-------|-------|---------|------------|---------|
| 063 = 057 + 4 | 187 | AI Detected | 40% / 60% | AI Low 30+4+41; Human High 53+15, Medium 2, Low 42 |
| 064 wymiana ostatniej | 187 | AI Detected | 17% / 83% | AI Low 30+4; Human High 53+15, Medium 2, Low 83 |
| 065 druga wymiana ogona | 187 | AI Detected | 45% / 55% | AI Low 30+4+41; Human Low 37+37+22, High 16 |
| 066 inna replika ogona | 187 | AI Detected | 16% / 84% | AI Low 30; Human Low 4+67, High 53+15, Medium 2+16 |
| 067 kolejna replika | 187 | AI Detected | 52% / 48% | AI Low 30+4+22+41; Human Medium 37, High 16, Low 33+4 |
| 068 środek segmentu AI | 192 | Human Written | 0% / 100% | Human Low 34+46, High 53+15+13+22, Medium 2+3+4 |
| 069 = 068 + 9 | 201 | AI Detected | 32% / 68% | AI Low 55; Human Low 30+4+42, Medium 37+17, High 16 |
| 070 środek przy 201 | 201 | AI Detected | 55% / 45% | AI Low 30+4+22, Medium 55; Human Low 37+33+4, Medium 16 |
| 071 nowa scena działka | 156 | AI Generated | 100% / 0% | AI High 156 |

### Co dało dobre wyniki

- **068: Human Written 100% przy 192 słowach** — najdłuższy wynik
  ludzki projektu (poprzednio 057: 183). Jedna wymiana repliki
  środka segmentu AI Low 68 układu 060 („- chodź już, klucze mam
  w kieszeni tu” → „- chodź no, klucze mam tu w kieszeni”)
  obniżyła AI 52% → 0% naraz: głowa wróciła na ludzkie Low 34,
  ogon na ludzkie Low 46, środek High 53+15+13+22, Medium 2+3+4.
  Miejsce wymiany ma znaczenie: ogon przy 192 dawał 64% → 52%
  (058→060), głowa 100% (062), środek 0% (068).
- **Mniejszy krok wydłużenia zawala słabiej:** 063 (057 + 4 słowa,
  187) AI 40% wobec 053/058 (+9) AI 62–64%; wymiana ostatniej
  repliki naprawiła ogon (064 AI 17%, tylko głowa AI Low 30+4),
  a wymiana repliki środka ogona przesunęła granicę głowy
  (066 AI 16%, tylko głowa Low 30).
- **069 przy 201 słowach zawalił się słabiej niż poprzednie +9:**
  AI 32%, jedyny segment AI to ogon Low 55, reszta ludzka —
  układ po wymianie środka (068) jest odporniejszy.

### Co dało złe wyniki

- **Kolejne wymiany ogona przy 187 są niestabilne:** 065 (druga
  wymiana, replika sznurówki) AI 17% → 45%, ogon wrócił na AI
  Low 41; 067 (kolejna replika) AI 16% → 52%. Głowa AI Low 30
  przy 187 nie znikła żadną wymianą ogona.
- **070: wymiana środka przy 201 pogorszyła wynik** AI 32% → 55%
  (głowa wróciła na AI Low 30+4, segment AI Low 22 w środku,
  ogon AI Medium 55). Środek nie jest uniwersalnie bezpieczny —
  zadziałał przy 192, nie przy 201.
- **071 nowa scena działka (156 słów): jeden segment AI High 156,**
  AI 100%. Skrócenie nowej sceny do długości 045/047 nie dało
  startu mieszanego; jak 019/023/024/056: wynik ludzki jest
  własnością konkretnych zdań głowy 015, nie rejestru, sceny,
  długości ani samej metody.

### Korekty wniosków

1. „Sufit metody między 183 a 192 słowami” z dnia 6 trzeba
   wycofać: 068 Human 100% przy 192 po wymianie środka segmentu
   AI. Sufit był artefaktem miejsca wymiany (ogon/głowa), nie
   długości. Przy 201 układ zawala się znowu (069 AI 32%),
   a wymiana środka tam pogarsza (070 AI 55%) — sufit, jeśli
   istnieje, leży między 192 a 201 albo wymaga innego miejsca
   wymiany.
2. Wymiana repliki nie jest symetryczna ani stabilna: ogon
   naprawia raz (064), potem psuje (065, 067); środek naprawia
   przy 192 (068), psuje przy 201 (070); głowa psuje zawsze
   (038/054/062). Każda wymiana to osobna próba, nie krok
   w stronę gwarantowanego wyniku.
3. Nowa scena nie przenosi metody także przy 156 słowach
   (071 High 156) — długość sceny nie była przyczyną
   jednofragmentowego High.
4. Koszt testu rośnie po przekroczeniu 200 słów: 201 słów
   kosztowało 3 kredyty zamiast 2 (069, 070).

### Plan na dzień 8 (z konkretnych fragmentów dnia 7)

1. Etap 0 jak zawsze: oryginały z repo + historia (73 checks,
   wszystkie z fragmentami w repo), kredyty po odnowieniu.
2. Układ 068 (192, Human 100%) wydłużyć o mniejszy krok niż +9
   (ok. 196 słów, poniżej progu kosztu 200) i wymieniać środek
   segmentu AI, jeśli się pojawi; przy 201 wymieniać inną
   replikę środka niż w 070 albo ostatnią replikę.
3. Przy 187 głowa AI Low 30: spróbować wymiany repliki środka
   tekstu (nie ogona, nie głowy) w układzie 066 (AI 16%).
4. Nie wracać do: wymiany głowy (038/054/062), nowych scen
   w rejestrze potocznym bez mieszanego startu (019/023/024/
   056/071), kontynuacji z 026, wymiany ogona na nowy temat
   (034), przepisywania sceny od nowa (029).
