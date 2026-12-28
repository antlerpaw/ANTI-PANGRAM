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
