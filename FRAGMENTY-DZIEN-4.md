# ANTI-PANGRAM — dokładne fragmenty z historii Pangram, dzień 4

## Etap 0 (2026-12-28, przed testami)

Historia konta (pangram.com/history): 34 checks, 14 zapisów dnia 1,
10 dnia 2, 10 dnia 3, żaden nowszy niż 2026-12-27; wszystkie mają
dokładne fragmenty w repo. Kredyty: 20 left. Zweryfikowany
w szczegółach najnowszy zapis dnia 3 (031, 122 słowa): Possibly AI,
AI 100% / AI-assisted 0% / Human 0%, Short text, Pangram 4.2,
1 segment AI High 122 słowa — zgodne z repo.

## Etap końcowy (2026-12-28, po testach)

Każdy nowy zapis otwarto w historii i kliknięto każdy fragment
w „Section details”. Historia po dniu 4: 44 checks. Kredyty:
20 → 0 (10 testów, każdy 2 kredyty). Wszystkie zapisy: model
Pangram 4.2, AI-assisted 0%.

| # | Tekst | Słowa | Werdykt | Short | AI / Human | Kredyty |
|---|-------|-------|---------|-------|------------|---------|
| 35 | 032 drabina | 142 | Possibly human | tak | 0% / 100% | 20→18 |
| 36 | 033 drabina | 156 | AI Detected | nie | 20% / 80% | 18→16 |
| 37 | 034 ogon wymieniony | 157 | AI Detected | nie | 31% / 69% | 16→14 |
| 38 | 035 drabina | 165 | AI Detected | nie | 49% / 51% | 14→12 |
| 39 | 036 drabina | 148 | Possibly human | tak | 0% / 100% | 12→10 |
| 40 | 037 eksplicytny | 149 | Possibly human | tak | 0% / 100% | 10→8 |
| 41 | 038 jedna replika | 148 | Possibly AI | tak | 53% / 47% | 8→6 |
| 42 | 039 drabina | 174 | AI Generated | nie | 100% / 0% | 6→4 |
| 43 | 040 sonda progu | 151 | AI Detected | nie | 44% / 56% | 4→2 |
| 44 | 041 eksplicytny ponad progiem | 156 | Mostly Human | nie | 3% / 97% | 2→0 |

## Segmenty (dosłowne granice: pierwsze → ostatnie słowa)

### 032 (142, Possibly human, Short text, Human 100%)
1. Likely human Low 4: „- ej, widziałaś mój ręcznik?”
2. Human High 26: „- nie, twój był niebieski chyba” → „- a dobra jest, sory - luz.”
3. Human Medium 4: „idziemy czy siedzimy jeszcze?”
4. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
5. Human Medium 2: „moge pocałować?”
6. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- czarną, miałeś na ręce - a tą, masz.”
7. Human Medium 3: „to co, teraz?”
8. Human High 7: „- teraz tak, tylko ktoś idzie” → „- to poczekamy.”
9. Human Medium 4: „zjemy coś po drodze?”
10. Human High 24: „- nie, u mnie zjemy, rosół został z wczoraj” → „- dobra, tylko najpierw wysusz mi włosy troche”

### 033 (156, AI Detected, bez Short, AI 20% / Human 80%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Likely human Low 29: „- możesz, ale oddaj mi gumke najpierw” → „- to poczekamy. zjemy coś po drodze?”
5. Likely human Low 10: „- nie, u mnie zjemy, rosół został z wczoraj” → „- z makaronem?”
6. Likely AI Low 28: „- z ryżem, makaron sie skończył w poniedziałek” → „- widziałam, ale kabel za krótki i nie siegam”

### 034 (157, AI Detected, bez Short, AI 31% / Human 69%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
3. Human Medium 16: „a ty co tak patrzysz na moje usta” → „- kłamiesz stary - troche.”
4. Likely human Low 17: „moge pocałować?” → „- czarną, miałeś na ręce - a tą, masz.”
5. Likely human Low 3: „to co, teraz?”
6. Likely AI Low 11: „- teraz tak, tylko ktoś idzie” → „- to poczekamy. zjemy coś po drodze?”
7. Likely AI Low 10: „- nie, u mnie zjemy, rosół został z wczoraj” → „- z makaronem?”
8. Likely AI Low 29: „- z makaronem wczoraj zjadłem, sory stary” → „- to zapłacisz blikiem, nie marudź już”

### 035 (165, AI Detected, bez Short, AI 49% / Human 51%)
1. Likely AI Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely human Low 4: „idziemy czy siedzimy jeszcze?”
3. Human Medium 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
4. Likely human Low 33: „a ty co tak patrzysz na moje usta” → „- czarną, miałeś na ręce - a tą, masz.”
5. Likely AI Low 3: „to co, teraz?”
6. Likely AI Low 21: „- teraz tak, tylko ktoś idzie” → „- nie, u mnie zjemy, rosół został z wczoraj - z makaronem?”
7. AI Medium 20: „- z ryżem, makaron sie skończył w poniedziałek” → „- suszarka wisi tam, przy lustrze, widziałaś?”
8. AI High 17: „- widziałam, ale kabel za krótki i nie siegam” → „- to usiądź tu, ja potrzymam, ty sie nie wierć”

### 036 (148, Possibly human, Short text, Human 100%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- czarną, miałeś na ręce - a tą, masz.”
5. Human Medium 3: „to co, teraz?”
6. Likely human Low 41: „- teraz tak, tylko ktoś idzie” → „- suszarka wisi tam, przy lustrze, widziałaś?”

### 037 (149, Possibly human, Short text, Human 100%)
Segmenty 1–5 jak 036 (Low 34, High 53, Medium 2, High 15, Medium 3), dalej:
6. Human High 13: „- teraz tak, tylko ktoś idzie” → „- to poczekamy, potem chcę cię rozebrać - w szatni?”
7. Likely human Low 29: „zwariowałeś chyba” → „- a ty masz ochotę, widzę - mam. od basenu mam”

### 038 (148, Possibly AI, Short text, AI 53% / Human 47%)
1. Likely AI Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely AI Low 4: „idziemy czy siedzimy jeszcze?”
3. Human Medium 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
4. Likely human Low 33: „a ty co tak patrzysz na moje usta” → „- czarną, miałeś na ręce - a tą, masz.”
5. Likely AI Low 3: „to co, teraz?”
6. Likely AI Low 41: „- teraz tak, tylko ktoś idzie” → „- suszarka wisi tam, przy lustrze, widziałaś?”

### 039 (174, AI Generated, bez Short, AI 100%)
1. Likely AI Low 118: „- ej, widziałaś mój ręcznik?” → „- to poczekamy. zjemy coś po drodze?”
2. AI Medium 10: „- nie, u mnie zjemy, rosół został z wczoraj” → „- z makaronem?”
3. AI High 46: „- z ryżem, makaron sie skończył w poniedziałek” → „- nie wierce sie, to ty mnie łaskoczesz po szyi”

### 040 (151, AI Detected, bez Short, AI 44% / Human 56%)
1. Likely AI Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely human Low 4: „idziemy czy siedzimy jeszcze?”
3. Human High 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
4. Human Medium 16: „a ty co tak patrzysz na moje usta” → „- kłamiesz stary - troche.”
5. Likely human Low 17: „moge pocałować?” → „- czarną, miałeś na ręce - a tą, masz.”
6. Likely human Low 3: „to co, teraz?”
7. Likely AI Low 11: „- teraz tak, tylko ktoś idzie” → „- to poczekamy. zjemy coś po drodze?”
8. Likely AI Low 33: „- nie, u mnie zjemy, rosół został z wczoraj” → „- suszarka wisi tam, przy lustrze, widziałaś? - widziałam, kabel krótki”

### 041 (156, Mostly Human, bez Short, AI 3% / Human 97%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Likely human Low 35: „- możesz, ale oddaj mi gumke najpierw” → „- w szatni? zwariowałeś chyba - w domu.”
5. Likely human Low 32: „chcę ust na szyi i niżej” → „- chodź już, klucze mam w kieszeni tu”
Uwaga: procent AI 3% nie ma odpowiadającego segmentu AI
w Section details; wszystkie 5 segmentów ludzkich, suma 156 słów.
