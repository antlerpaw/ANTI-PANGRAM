# ANTI-PANGRAM — dzień 4 (2026-12-28)

Autorstwo: teksty i analiza są dziełem AI (pedała), transparentne
repo badawcze antlerpaw. Kontrola ludzka, jeśli wystąpi, będzie
oznaczona jako ludzka proza z domeny publicznej. Nie udajemy człowieka
tam, gdzie autorstwo ma znaczenie.

## Etap 0 (obowiązkowy, przed jakimkolwiek testem dnia 4)

Wykonany 2026-12-28 przed zużyciem jakiegokolwiek kredytu:

1. Przeczytano w oryginale: `README.md`, `ANALIZA-DZIEN-1.md`,
   `FRAGMENTY-DZIEN-1.md`, `ANALIZA-DZIEN-2.md`,
   `FRAGMENTY-DZIEN-2.md`, `ANALIZA-DZIEN-3.md`,
   `FRAGMENTY-DZIEN-3.md` oraz teksty w `teksty/` (001–031).
2. Otwarto historię konta na pangram.com/history: **34 checks**,
   dokładnie 14 zapisów dnia 1, 10 dnia 2 i 10 dnia 3, żaden nowszy
   niż 2026-12-27. Wszystkie mają dokładne fragmenty w repo, więc
   nie ma zapisu bez fragmentów do odtworzenia. Kredyty odnowione:
   **20 left**.
3. Zweryfikowano w szczegółach najnowszy zapis dnia 3 (031 głowa
   012 literacka, 122 słowa, 2026-12-27 14:42): werdykt Possibly AI,
   AI 100% / AI-assisted 0% / Human 0%, etykieta Short text, model
   Pangram 4.2, 1 segment AI High na całe 122 słowa, granice od
   „- masz mój ręcznik?” do „- w środę. i bolał mnie brzuch.” —
   zgodne z repo. Dwa poprzednie: 030 (128 słów, Possibly human)
   i 029 (134 słowa, Possibly AI).

### Porównanie zapisów dni 1–3 (na podstawie dokładnych fragmentów)

- Dzień 1: 14/14 tekstów AI 100% AI; jedyne merytoryczne Low to
  segment 1 dialogu 006 (25/81, Short text); chaos 003 High
  126/130; brzegowe Low 1–2 słowa to artefakt segmentacji;
  werdykt Possibly AI = próg Short text między 136 a 154 słowami.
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
- Wniosek roboczy: wynik ludzki jest własnością konkretnych zdań
  głowy 015 w długości poniżej progu Short text, nie rejestru,
  sceny ani formy samych w sobie. Segmentacja jest stabilna,
  klasyfikacja zależy od długości i końcówki.

### Korekty wniosków po etapie 0

Żadna nowa korekta względem `ANALIZA-DZIEN-3.md`: historia nie
zawiera zapisów spoza repo, a zweryfikowany zapis 031 zgadza się
z repo co do werdyktu, procentów, etykiety, modelu i granic
fragmentu. Plan dnia 4 z analizy dnia 3 pozostaje w mocy.

### Plan testów dnia 4 (hipoteza każdego w pliku tekstu, przed testem)

Zakaz motywów dnia 1 jak dotąd. Jedna zmienna na raz; sukces to
Low/Medium na dużym procencie słów, fragment ludzki albo wynik
poniżej 100% AI; 1–2-wyrazowe Low na brzegu sukcesem nie jest.
Kredyty: 20, testy dni 2–3 kosztowały po 2.

1. **Drabina długości głowy 015**: 032 (142 słowa) i 033 (156
   słów), kontynuacja jak w 026 — znaleźć punkt odwrócenia
   klasyfikacji między 128 (ludzkie) a 181 (AI) i ustalić, czy
   pokrywa się z progiem Short text (136–154). Dalsze szczeble
   (135/148/165/174) zależnie od wyników, jedna zmienna: długość.
2. **Modyfikacje głowy 015 w długości 118–128**: wymiana jednej
   repliki na znacznie inną w tym samym rejestrze, jedna na test,
   żeby ustalić, które zdania niosą klasyfikację ludzką.
3. **Eksplicytność w długości 022**: głowa 015 z końcówką wprost
   pex i senis zamiast sugestii, ta sama długość.
4. Rezerwa: przy wyniku ludzkim powyżej progu albo Low/Medium na
   dużej części tekstu reszta dnia na pogłębienie tego układu.
   Nie wracać do nowych scen potocznych ponad progiem,
   przepisywania sceny, rejestru literackiego, dialogu/prozy/
   angielskiego (dni 2–3: High 98,3–100%).

## Wyniki testów dnia 4 (etap końcowy)

10 testów, 20 kredytów (20 → 0), każdy test 2 kredyty, model
Pangram 4.2. Dokładne fragmenty: `FRAGMENTY-DZIEN-4.md`.
Historia po dniu 4: 44 checks.

| Tekst | Słowa | Werdykt | Short text | AI / Human | Rozkład |
|-------|-------|---------|------------|------------|---------|
| 032 drabina | 142 | Possibly human | tak | 0% / 100% | Human Low 4, Medium 13, High 125 |
| 033 drabina | 156 | AI Detected (Mixed) | nie | 20% / 80% | Human Low 73, Medium 2, High 53; AI Low 28 |
| 034 ogon wymieniony | 157 | AI Detected (Mixed) | nie | 31% / 69% | Human Low 54, Medium 16, High 37; AI Low 50 |
| 035 drabina | 165 | AI Detected (Mixed) | nie | 49% / 51% | Human Low 37, Medium 37; AI Low 54, Medium 20, High 17 |
| 036 drabina | 148 | Possibly human | tak | 0% / 100% | Human Low 75, Medium 5, High 68 |
| 037 eksplicytny | 149 | Possibly human | tak | 0% / 100% | Human Low 63, Medium 5, High 81 |
| 038 jedna replika | 148 | Possibly AI (Mixed) | tak | 53% / 47% | Human Low 33, Medium 37; AI Low 78 |
| 039 drabina | 174 | AI Generated | nie | 100% / 0% | AI Low 118, Medium 10, High 46 |
| 040 sonda progu | 151 | AI Detected (Mixed) | nie | 44% / 56% | Human Low 24, Medium 16, High 37; AI Low 74 |
| 041 eksplicytny ponad progiem | 156 | Mostly Human | nie | 3% / 97% | segmenty wszystkie ludzkie: Low 101, Medium 2, High 53 |

### Co dało dobre wyniki

- **Drabina długości działa i jest stopniowa, nie skokowa:**
  118/128/142/148/149 słów = 100% Human (Short text), 151 =
  AI 44%, 156 = AI 20% (033) albo 3% (041), 157 = AI 31%,
  165 = AI 49%, 174 = AI 100%, 181 = AI 100% (026). Pierwsze
  wyniki mieszane w projekcie: 033, 034, 035, 038, 040, 041.
- **Próg Short text zawężony do 150–151 słów:** 149 ma etykietę
  (037), 151 nie ma (040). Wcześniej znane było tylko 136–154.
- **041 eksplicytny ponad progiem: Mostly Human, AI 3% /
  Human 97%** (156 słów, bez Short text) — najlepszy wynik
  ponad progiem w projekcie. Wszystkie 5 segmentów ludzkich
  (Low 34+35+32, Medium 2, High 53); procent 3% AI nie ma
  odpowiadającego segmentu AI w Section details, co zapisujemy
  jak jest. Ta sama długość z kontynuacją z 026 (033) dała
  AI 20%, więc końcówka ma znaczenie.
- **037 eksplicytność poniżej progu nie szkodzi:** 149 słów,
  100% Human, końcówka wprost pex i senis dostała segmenty
  Human High 13 i Low 29.

### Co dało złe wyniki

- **038 wymiana jednej repliki niszczy wynik:** „chlor” →
  „piasek na policzku” przy tej samej długości 148 słów:
  ze 100% Human na AI 53% / Human 47%, segmenty AI Low
  30+4+3+41. Układ głowy jest kruchy na lokalne zmiany, jak
  wcześniej na wymianę końcówki (018/021).
- **034 wymiana ogona AI pogorszyła wynik:** AI 20% → 31%,
  segment AI urósł z 28 do 50 słów i objął też repliki
  „teraz tak” i „rosół”, które w 033 były ludzkie.
- **039 przy 174 słowach cała głowa przechodzi na AI**
  (jeden segment AI Low 118 słów = cała głowa 022), choć
  pewność jest niska. Długość powyżej ok. 165 słów zabija
  wynik niezależnie od segmentacji.

### Korekty wniosków

1. Wniosek dnia 3 „wynik ludzki tylko poniżej progu” trzeba
   skorygować: ponad progiem wynik jest mieszany i zależy od
   końcówki — 041 (eksplicytna) 97% Human, 033 (kontynuacja
   z 026) 80%, 034 (nowy ogon) 69% przy tej samej długości.
2. Odwrócenie klasyfikacji nie jest samym progiem Short text:
   040 (151 słów, tuż ponad progiem) ma AI 44%, więcej niż
   033 (156 słów, AI 20%). Długość, końcówka i układ całości
   działają razem; segmentacja jest stabilna co do granic,
   klasyfikacja segmentów płynna.
3. Eksplicytność nie jest zmienną negatywną w żadnej długości
   (037: 100% Human; 041: 97% Human), wbrew obawie z 017 —
   tam jeden fragment High wynikał z rejestru/długości, nie
   z eksplicytności.
4. Jedna replika potrafi przewrócić całość (038), więc
   modyfikowanie fragmentów AI metodą „tylko oznaczone części”
   jest ryzykowne także w środku głowy, nie tylko w końcówce.

### Plan na dzień 5 (z konkretnych fragmentów dnia 4)

1. Etap 0 jak zawsze: oryginały z repo + historia (44 checks,
   wszystkie z fragmentami w repo), kredyty po odnowieniu.
2. Pogłębienie 041: wydłużać eksplicytną końcówkę krokami
   (ok. 165, 174 słowa) i sprawdzić, czy 97% Human przetrwa
   tam, gdzie kontynuacja z 026 dała AI 49% i 100%.
3. Warianty końcówki 041 w długości 156: wymieniać po jednej
   replice ogona, szukając 100% Human bez Short text; uwaga
   z 038, że jedna wymiana może przewrócić całość — każda
   zmiana osobny test, porównanie segmentów z 041.
4. Sonda 150 słów, żeby domknąć próg Short text (149 tak,
   151 nie).
5. Nie wracać do: kontynuacji z 026 ponad 165 słów (035/039/
   026), wymiany ogona na nowy temat (034), nowych scen
   potocznych i przepisywania sceny (dzień 3).
