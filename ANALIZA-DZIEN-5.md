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

## Wyniki testów dnia 5 (etap końcowy)

10 testów, 20 kredytów (20 → 0), każdy test 2 kredyty, model
Pangram 4.2, żaden zapis z etykietą Short text. Dokładne
fragmenty: `FRAGMENTY-DZIEN-5.md`. Historia po dniu 5:
54 checks. Tekst 043 przygotowano, ale nie testowano —
pogłębienie poszło układem 045 zamiast 041.

| Tekst | Słowa | Werdykt | AI / Human | Rozkład |
|-------|-------|---------|------------|---------|
| 042 eksplicytny 165 | 165 | AI Detected | 36% / 64% | Human Low 67, Medium 37; AI Low 42, Medium 19 |
| 044 sonda progu | 150 | Human Written | 0% / 100% | Human Low 8, Medium 39, High 103 |
| 045 jedna replika ogona | 156 | Human Written | 0% / 100% | Human Low 44, Medium 31, High 81 |
| 046 = 045 przy 165 | 165 | Human Written | 0% / 100% | Human Low 95, Medium 2, High 68 |
| 047 inna replika ogona | 156 | Human Written | 0% / 100% | Human Low 14, Medium 61, High 81 |
| 048 = 045 przy 174 | 174 | AI Detected | 32% / 68% | Human Low 71, Medium 53; AI Low 22, Medium 28 |
| 049 = 045 przy 170 | 170 | AI Detected | 58% / 42% | Human Low 70; AI Low 76, Medium 24 |
| 050 = 048, wymiana w AI | 174 | AI Detected | 17% / 83% | Human Low 91, Medium 2, High 53; AI Low 28 |
| 051 = 046, druga wymiana | 165 | Human Written | 0% / 100% | Human Low 23, Medium 61, High 81 |
| 052 = 050, druga wymiana w AI | 174 | Human Written | 0% / 100% | Human Low 88, Medium 18, High 68 |

### Co dało dobre wyniki

- **Pierwsze Human Written 100% ponad progiem Short text
  w projekcie — i to sześć razy:** 044 (150 słów), 045 i 047
  (156), 046 i 051 (165), 052 (174). Dni 1–4 dawały 100%
  Human tylko z etykietą Short text albo kontrole ludzkie;
  041 był Mostly Human 97%.
- **Wymiana jednej repliki ogona usuwa resztkowe AI:**
  041 (AI 3%) → 045 i 047 (dwie różne wymiany, obie Human
  100%). Przy 174 słowach dwie wymiany w segmencie AI
  schodzą schodkowo: 048 AI 32% → 050 AI 17% → 052 Human
  100%. To pierwsza działająca realizacja pierwotnej metody
  „modyfikuj tylko fragmenty oznaczone AI, znacznie różniąc
  się od oryginału, testuj ponownie”.
- **Próg Short text domknięty: 149 słów tak (037), 150 nie
  (044).** Przy 150 słowach werdykt to już Human Written,
  nie Possibly human.
- **Kombinacja wymian nie psuje układu:** 051 (obie wymiany
  z 045 i 047 przy 165 słowach) Human 100%, wbrew obawie
  z 038.

### Co dało złe wyniki

- **042 (041 przy 165 słowach) AI 36%**, segmenty AI Low
  3+39 i Medium 19 na ogonie — samo wydłużenie 041 bez
  wymiany repliki nie trzyma wyniku, choć jest lepsze niż
  drabina z 026 przy 165 (035: AI 49%).
- **049 (045 przy 170 słowach) AI 58%** — gorzej niż 048
  przy 174 (AI 32%). Długość nie działa monotonicznie;
  konkretna replika wydłużająca („- to biegnijmy, bo zmarzne
  zaraz”) i układ całości znaczą więcej niż liczba słów.
  Sufitu długości nie da się opisać jedną liczbą: 165 Human
  100% (046/051), 170 AI 58% (049), 174 Human 100% po
  wymianach (052).

### Korekty wniosków

1. Wniosek dnia 4 „jedna replika potrafi przewrócić całość”
   (038) trzeba uzupełnić o drugą stronę: jedna replika
   potrafi też całość naprawić (041→045/047, 048→050→052).
   Kruchość układu działa w obie strony i to ona jest
   narzędziem metody.
2. „Sufit ok. 174 słów” z planu dnia 5 nie istnieje jako
   twarda granica: przy 174 słowach wynik zależy od wymian
   w ogonie (32% → 17% → 0% AI), a przy 170 potrafi być
   gorszy (58%) niż przy 174. Długość podnosi ryzyko,
   nie rozstrzyga.
3. Eksplicytność dalej nie szkodzi: wszystkie wyniki Human
   Written dnia 5 to teksty z eksplicytną końcówką pex
   i senis.

### Plan na dzień 6 (z konkretnych fragmentów dnia 5)

1. Etap 0 jak zawsze: oryginały z repo + historia (54 checks,
   wszystkie z fragmentami w repo), kredyty po odnowieniu.
2. Wydłużać układ 052 dalej (ok. 183, 192 słowa) i wymieniać
   po jednej replice segmentów AI, gdy się pojawią — znaleźć
   długość, przy której wymiany przestają wystarczać.
3. Test odporności: wymiana jednej repliki w głowie układu
   052 (jak 038 w 036) — czy Human 100% przy 174 słowach
   jest równie kruche na zmiany w głowie, jak było przy 148.
4. Nowa scena w tym samym rejestrze i długości 156–165,
   zbudowana od razu z wymianami w ogonie — czy metoda
   przenosi się poza głowę 015 (dni 2–3: nowe sceny 019/
   023/024 dawały High 100%, ale bez iteracyjnych wymian).
5. Nie wracać do: kontynuacji z 026, wymiany ogona na nowy
   temat (034), przepisywania sceny od nowa (029).
