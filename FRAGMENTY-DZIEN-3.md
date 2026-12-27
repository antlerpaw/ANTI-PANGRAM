# ANTI-PANGRAM — dokładne fragmenty z historii Pangram, dzień 3

## Etap 0 (2026-12-27, przed testami)

Historia konta (pangram.com/history): 24 checks, 14 zapisów dnia 1
z 2026-12-25 i 10 zapisów dnia 2 z 2026-12-26 14:38–14:49, żaden
nowszy; wszystkie mają dokładne fragmenty w `FRAGMENTY-DZIEN-1.md`
i `FRAGMENTY-DZIEN-2.md`. Kredyty: 20 left. Zweryfikowany
w szczegółach najnowszy zapis dnia 2 (017 eksplicytny, 175 słów,
2026-12-26 14:49): AI Generated, AI 100% / AI-assisted 0% /
Human 0%, brak etykiety Short text, Pangram 4.2, 1 segment High
175 słów — zgodne z repo.

## Etap końcowy (2026-12-27, po testach)

Każdy nowy zapis otwarto w historii i kliknięto każdy fragment
w „Section details”. Historia po dniu 3: 34 checks. Kredyty:
20 → 0 (10 testów, każdy 2 kredyty). Wszystkie zapisy: model
Pangram 4.2. Testy wykonano w trzech seriach ok. 14:29–14:43 CET.

| # | Tekst | Słowa | Werdykt | Short text | AI / AI-assisted / Human | Low | Medium | High | Kredyty przed→po |
|---|-------|-------|---------|------------|--------------------------|-----|--------|------|------------------|
| 25 | 022 głowa 015 | 118 | Possibly human | tak | 0% / 0% / 100% | Human 8 | Human 9 | Human 101 | 20→18 |
| 26 | 023 potoczny kuchnia | 163 | AI Generated | nie | 100% / 0% / 0% | 0 | 0 | AI 163 (100%) | 18→16 |
| 27 | 024 potoczny pociąg | 166 | AI Generated | nie | 100% / 0% / 0% | 0 | 0 | AI 166 (100%) | 16→14 |
| 28 | 025 kontrola ludzka potoczna | 175 | Human Written | nie | 0% / 0% / 100% | Human 9 | Human 38 | Human 128 | 14→12 |
| 29 | 026 głowa 015 wydłużona | 181 | AI Generated | nie | 100% / 0% / 0% | AI 4 | AI 66 | AI 111 | 12→10 |
| 30 | 027 głowa 023 | 115 | Possibly AI | tak | 100% / 0% / 0% | 0 | 0 | AI 115 (100%) | 10→8 |
| 31 | 028 głowa 024 | 115 | Possibly AI | tak | 100% / 0% / 0% | 0 | 0 | AI 115 (100%) | 8→6 |
| 32 | 029 basen przepisany | 134 | Possibly AI | tak | 100% / 0% / 0% | 0 | 0 | AI 134 (100%) | 6→4 |
| 33 | 030 022 + 10 słów | 128 | Possibly human | tak | 0% / 0% / 100% | Human 4 | Human 9 | Human 115 | 4→2 |
| 34 | 031 głowa 012 literacka | 122 | Possibly AI | tak | 100% / 0% / 0% | 0 | 0 | AI 122 (100%) | 2→0 |

Zapisy jednofragmentowe (023, 024, 027, 028, 029, 031): jeden
segment AI High na cały tekst, dosłowne granice to cały tekst
z pliku w `teksty/`. Poniżej dosłowne granice zapisów
wielofragmentowych.

## 022 głowa 015 — 9 segmentów, wszystkie ludzkie (118 słów)

Werdykt Possibly human, AI 0% / AI-assisted 0% / Human 100%,
etykieta Short text.

1. **Likely human, Low, 4 słowa:** „- ej, widziałaś mój ręcznik?”
2. **Human, High, 26 słów:** od „- nie, twój był niebieski chyba”
   do „- a dobra jest, sory - luz.”
3. **Human, Medium, 4 słowa:** „idziemy czy siedzimy jeszcze?”
4. **Human, High, 53 słowa:** od „- chwila, włosy mokre mam, a na
   dworze pizga” do „- kłamiesz stary - troche.”
5. **Human, Medium, 2 słowa:** „moge pocałować?”
6. **Human, High, 15 słów:** od „- możesz, ale oddaj mi gumke
   najpierw” do „- a tą, masz.”
7. **Human, Medium, 3 słowa:** „to co, teraz?”
8. **Human, High, 7 słów:** „- teraz tak, tylko ktoś idzie
   - to poczekamy.”
9. **Likely human, Low, 4 słowa:** „zjemy coś po drodze?”

Rozkład: Low 8/118 (6,8%), Medium 9/118 (7,6%), High 101/118
(85,6%), całość sklasyfikowana jako ludzka.

## 030, 022 + 10 słów — 8 segmentów, wszystkie ludzkie (128 słów)

Werdykt Possibly human, AI 0% / AI-assisted 0% / Human 100%,
etykieta Short text. Segmenty 1–7 identyczne jak w 022 (Low 4,
High 26, Medium 4, High 53, Medium 2, High 15, Medium 3);
segment 8 to **Human, High, 21 słów:** od „- teraz tak, tylko
ktoś idzie” do „- z makaronem?” (w 022 ten ogon był High 7
+ Low 4). Rozkład: Low 4/128, Medium 9/128, High 115/128.

## 026 głowa 015 wydłużona — 8 segmentów AI (181 słów)

Werdykt AI Generated, AI 100% / Human 0%, bez Short text.
Granice segmentów głowy te same co w 022/030, klasyfikacja
odwrócona na AI:

1. **Likely AI, Low, 4 słowa:** „- ej, widziałaś mój ręcznik?”
2. **AI, High, 26 słów:** od „- nie, twój był niebieski chyba”
   do „- a dobra jest, sory - luz.”
3. **AI, Medium, 59 słów:** od „idziemy czy siedzimy jeszcze?”
   do „- troche. moge pocałować?” (w 022: Medium 4 + High 53
   + Medium 2, ludzkie).
4. **AI, High, 15 słów:** od „- możesz, ale oddaj mi gumke
   najpierw” do „- a tą, masz.”
5. **AI, Medium, 3 słowa:** „to co, teraz?”
6. **AI, High, 7 słów:** „- teraz tak, tylko ktoś idzie
   - to poczekamy.”
7. **AI, Medium, 4 słowa:** „zjemy coś po drodze?”
8. **AI, High, 63 słowa:** nowa kontynuacja od „- nie, u mnie
   zjemy, rosół został z wczoraj” do „- wiem, dlatego nie
   uciekam”.

Rozkład: Low 4/181 (2,2%), Medium 66/181 (36,5%),
High 111/181 (61,3%).

## 025 kontrola ludzka potoczna — 21 segmentów ludzkich (175 słów)

Werdykt Human Written, AI 0% / Human 100%, bez Short text.
Rozkład: Low 9/175, Medium 38/175, High 128/175. Segmenty
High: 37 słów (od „skaranie Boże z tym tłomokiem” do „to
pościągaj kołdry”), 51 słów (od „Pościągałam kołdry” do „od
pierwszego pójdę sobie”), 9, 6, 6, 4, 5 i 10 słów; Low tylko
na krótkich urywkach („Jak palisz?”, „Co? jak?”, „O!”, „co?”,
„Ja mu powiem.”). Pełne granice każdego segmentu odtworzono
z „Section details”; tekst źródłowy w
`teksty/025-kontrola-ludzka-potoczna.md`.
