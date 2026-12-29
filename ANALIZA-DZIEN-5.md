# ANTI-PANGRAM — dzień 5 (2026-12-29)

Autorstwo: teksty i analiza są dziełem AI (pedała), transparentne
repo badawcze antlerpaw. Kontrola ludzka, jeśli wystąpi, będzie
oznaczona jako ludzka proza z domeny publicznej. Nie udajemy człowieka
tam, gdzie autorstwo ma znaczenie.

## Etap 0 (obowiązkowy, przed jakimkolwiek testem dnia 5)

Wykonany 2026-12-29 przed zużyciem jakiegokolwiek kredytu:

1. Przeczytano w oryginale: `README.md`, `ANALIZA-DZIEN-1.md` …
   `ANALIZA-DZIEN-4.md`, `FRAGMENTY-DZIEN-1.md` …
   `FRAGMENTY-DZIEN-4.md` oraz teksty w `teksty/` (001–041).
2. Otwarto historię konta na pangram.com/history: **44 checks**,
   dokładnie 14 zapisów dnia 1, po 10 dni 2–4, żaden nowszy niż
   2026-12-28. Wszystkie mają dokładne fragmenty w repo, więc nie ma
   zapisu bez fragmentów do odtworzenia. Kredyty odnowione:
   **20 left**.
3. Zweryfikowano w szczegółach, fragment po fragmencie, najnowszy
   zapis dnia 4 (041 eksplicytny ponad progiem, 156 słów,
   2026-12-28 14:45): werdykt Mostly Human, AI 3% / Human 97%
   (AI-assisted nie pokazano w Overview; zakres szacunkowy
   0–20% AI), brak etykiety Short text, model Pangram 4.2,
   5 segmentów ludzkich: Low 34 („- ej, widziałaś mój ręcznik?”
   → „- luz. idziemy czy siedzimy jeszcze?”), High 53
   („- chwila, włosy mokre mam, a na dworze pizga” →
   „- kłamiesz stary - troche.”), Medium 2 („moge pocałować?”),
   Low 35 („- możesz, ale oddaj mi gumke najpierw” →
   „- w szatni? zwariowałeś chyba - w domu.”), Low 32
   („chcę ust na szyi i niżej” →
   „- chodź już, klucze mam w kieszeni tu”) — zgodne z repo.
   Dla porównania: 040 (151 słów) AI Detected, AI 44% / Human 56%,
   bez Short text; 037 (149 słów) Possibly Human, Human 100%,
   Short text obecne. Oba zgodne z repo.

### Porównanie zapisów dni 1–4 (na podstawie dokładnych fragmentów)

- Dzień 1: 14/14 tekstów AI 100% AI; jedyne merytoryczne Low to
  segment 1 dialogu 006 (25/81, Short text); chaos 003 High
  126/130; brzegowe Low 1–2 słowa to artefakt segmentacji.
- Dzień 2 ponad progiem: dialog 012, proza 013, angielski 016
  (Medium 3 słowa na brzegu) i eksplicytny 017 — High na
  98,3–100% słów. Jedyne pęknięcie: 015 rejestr potoczny Low
  107/173 (61,8%), Medium 11, High 55, nadal 100% AI; powtórka
  020 identyczna segmentacja; nowa scena 019 High 176/176;
  wymiany końcówki 018 (Low 41/176) i 021 (Low 6/185) rozbiły
  głowę Low. Kontrola ludzka 014: 100% Human.
- Dzień 3: 022 głowa 015 (118 słów, Short text) Possibly human,
  100% Human (Human Low 8, Medium 9, High 101); 030 (128 słów)
  znowu Possibly human, 100% Human. Wydłużenie ponad próg
  (026, 181 słów) odwraca klasyfikację na 100% AI przy tych
  samych granicach segmentów głowy. Nowe sceny potoczne 023/024,
  ich głowy 027/028, przepisana scena 029 i głowa literacka 031:
  po jednym fragmencie AI High, 100% AI. Kontrola ludzka
  potoczna 025: Human Written, 100% Human ponad progiem.
- Dzień 4: drabina głowy 015 — 142/148/149 słów 100% Human
  (Short text), 151 AI 44%, 156 AI 20% (033, kontynuacja z 026)
  albo AI 3% (041, końcówka eksplicytna), 157 AI 31% (034, ogon
  wymieniony), 165 AI 49% (035), 174 AI 100% (039). Próg Short
  text zawężony do 150–151 słów. Wymiana jednej repliki głowy
  (038) przewraca 100% Human na AI 53%.
- Wniosek roboczy: wynik ludzki jest własnością konkretnych zdań
  głowy 015 i eksplicytnej końcówki 037/041 w konkretnym układzie
  i długości, nie rejestru, sceny ani formy samych w sobie.
  Segmentacja jest stabilna co do granic, klasyfikacja segmentów
  płynna i krucha na lokalne zmiany (038) oraz wymianę ogona
  (018/021/034). Eksplicytność nie szkodzi w żadnej zbadanej
  długości (037: 100% Human; 041: 97% Human).

### Korekty wniosków po etapie 0

Żadna nowa korekta względem `ANALIZA-DZIEN-4.md`: historia nie
zawiera zapisów spoza repo, a zweryfikowane zapisy 041/040/037
zgadzają się z repo co do werdyktu, procentów, etykiety, modelu
i granic fragmentów. Plan dnia 5 z analizy dnia 4 pozostaje
w mocy.

### Plan testów dnia 5 (hipoteza każdego w pliku tekstu, przed testem)

Zakaz motywów dnia 1 jak dotąd. Jedna zmienna na raz; sukces to
Low/Medium na dużym procencie słów, fragment ludzki albo wynik
poniżej 100% AI; 1–2-wyrazowe Low na brzegu sukcesem nie jest.
Kredyty: 20, testy dni 2–4 kosztowały po 2.

1. **042 pogłębienie 041**: eksplicytna końcówka wydłużona do
   165 słów (długość 035, AI 49%) — czy 97% Human przetrwa tam,
   gdzie kontynuacja z 026 dała połowę AI.
2. **043** (tylko jeśli 042 się nie zawali): wydłużenie do
   174 słów (długość 039, AI 100%).
3. **044 sonda 150 słów**: domknięcie progu Short text
   (149 tak, 151 nie).
4. **045 wariant ogona 041 w długości 156**: wymiana jednej
   repliki ogona, szukanie 100% Human bez Short text; uwaga
   z 038, że jedna wymiana może przewrócić całość.
5. Rezerwa: przy wyniku ludzkim na dużej części tekstu ponad
   progiem reszta dnia na pogłębienie tego układu (kolejne
   wymiany po jednej replice / dalsza drabina). Nie wracać do:
   kontynuacji z 026 ponad 165 słów (035/039/026), wymiany
   ogona na nowy temat (034), nowych scen potocznych i
   przepisywania sceny (dzień 3).
