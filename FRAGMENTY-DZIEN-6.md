# ANTI-PANGRAM — dokładne fragmenty z historii Pangram, dzień 6

## Etap 0 (2026-12-30, przed testami)

Historia konta (pangram.com/history): 54 checks, 14 zapisów dnia 1,
po 10 dni 2–5, żaden nowszy niż 2026-12-29; wszystkie mają dokładne
fragmenty w repo. Kredyty: 20 left. Zweryfikowany w szczegółach,
fragment po fragmencie, najnowszy zapis dnia 5 (052, 174 słowa,
2026-12-29 14:45): Human Written, AI 0% / AI-assisted 0% /
Human 100%, bez Short text, Pangram 4.2, segmenty ludzkie Low 34,
High 53, Medium 2, High 15, Medium 16, Low 54 o granicach jak
w `FRAGMENTY-DZIEN-5.md` — zgodne z repo.

## Etap końcowy (2026-12-30, po testach)

Każdy nowy zapis otwarto w historii i kliknięto każdy fragment
w „Section details”. Historia po dniu 6: 64 checks. Kredyty:
20 → 0 (10 testów, każdy 2 kredyty). Wszystkie zapisy: model
Pangram 4.2, bez etykiety Short text, AI-assisted 0%.
Kolejność testów: 053, 055, 057, 058, 059, 060, 054, 056, 061, 062
(054 i 056 przygotowano wcześniej, testowano po pogłębieniu).

| # | Tekst | Słowa | Werdykt | AI / Human | Kredyty |
|---|-------|-------|---------|------------|---------|
| 55 | 053 = 052 + 9 słów | 183 | AI Detected | 62% / 38% | 20→18 |
| 56 | 055 wymiana ogona | 183 | Mostly Human | 3% / 97% | 18→16 |
| 57 | 057 druga wymiana | 183 | Human Written | 0% / 100% | 16→14 |
| 58 | 058 = 057 + 9 słów | 192 | AI Detected | 64% / 36% | 14→12 |
| 59 | 059 wymiana ogona | 192 | AI Detected | 53% / 47% | 12→10 |
| 60 | 060 druga wymiana | 192 | AI Detected | 52% / 48% | 10→8 |
| 61 | 054 głowa chlor→piasek | 174 | AI Detected | 20% / 80% | 8→6 |
| 62 | 056 nowa scena tramwaj | 177 | AI Generated | 100% / 0% | 6→4 |
| 63 | 061 wymiana w nowej scenie | 177 | AI Generated | 100% / 0% | 4→2 |
| 64 | 062 wymiana głowy przy 192 | 192 | AI Generated | 100% / 0% | 2→0 |

## Segmenty (dosłowne granice: pierwsze → ostatnie słowa)

### 053 (183, AI Detected, AI 62% / Human 38%)
1. Likely AI Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Likely human Low 70: „- chwila, włosy mokre mam, a na dworze pizga” → „- a tą, masz.”
3. Likely AI Low 3: „to co, teraz?” (segment AI 61%)
4. Likely AI Low 39: „- teraz tak, tylko ktoś idzie” → „- mam.”
5. AI High 37: „od basenu mam” → „- poczekaj, buty mi sie rozwiązują znowu, serio nie uciekaj”

### 055 (183, Mostly Human, AI 3% / Human 97%, zakres 0–20% AI)
1. Likely human Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.” (segment AI 4%)
2. Likely human Low 4: „idziemy czy siedzimy jeszcze?”
3. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
4. Human Medium 17: „moge pocałować?” → „- a tą, masz.”
5. Likely human Low 42: „to co, teraz?” → „- mam.”
6. Likely human Low 37: „od basenu mam” → „- stój, sznurówka mi sie rozwiązała, zaczekaj chwileczkę prosze cie” (segment AI 10%)

### 057 (183, Human Written, Human 100%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
5. Human Medium 3: „to co, teraz?”
6. Human High 13: „- teraz tak, tylko ktoś idzie” → „- w szatni?”
7. Human Medium 4: „zwariowałeś chyba” → „- w domu.”
8. Likely human Low 59: „chcę ust na szyi i niżej” → „- stój, sznurówka mi sie rozwiązała, zaczekaj chwileczkę prosze cie”

### 058 (192, AI Detected, AI 64% / Human 36%)
1. Likely AI Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Likely human Low 70: „- chwila, włosy mokre mam, a na dworze pizga” → „- a tą, masz.”
3. Likely AI Low 3: „to co, teraz?” (segment AI 91%)
4. Likely AI Low 39: „- teraz tak, tylko ktoś idzie” → „- mam.”
5. AI High 46: „od basenu mam” → „- dobra, już idę, tylko nie ciągnij mnie tak mocno”

### 059 (192, AI Detected, AI 53% / Human 47%)
1. Likely AI Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely AI Low 4: „idziemy czy siedzimy jeszcze?”
3. Likely human Low 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
4. Human High 16: „a ty co tak patrzysz na moje usta” → „- kłamiesz stary - troche.”
5. Likely human Low 33: „moge pocałować?” → „- w szatni?”
6. Likely human Low 4: „zwariowałeś chyba” → „- w domu.”
7. Likely AI Low 68: „chcę ust na szyi i niżej” → „- okej, idę już, puść rękę bo mnie boli serio”

### 060 (192, AI Detected, AI 52% / Human 48%)
1. Likely AI Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely AI Low 4: „idziemy czy siedzimy jeszcze?”
3. Human Medium 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
4. Human High 16: „a ty co tak patrzysz na moje usta” → „- kłamiesz stary - troche.”
5. Human Medium 2: „moge pocałować?”
6. Likely human Low 31: „- możesz, ale oddaj mi gumke najpierw” → „- w szatni?”
7. Likely human Low 4: „zwariowałeś chyba” → „- w domu.”
8. Likely AI Low 68: „chcę ust na szyi i niżej” → „- okej, idę już, puść rękę bo mnie boli serio”

### 054 (174, AI Detected, AI 20% / Human 80%)
1. Likely AI Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely AI Low 4: „idziemy czy siedzimy jeszcze?”
3. Human Medium 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
4. Human High 16: „a ty co tak patrzysz na moje usta” (z repliką „- bo masz piasek na policzku”) → „- kłamiesz stary - troche.”
5. Human Medium 2: „moge pocałować?”
6. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
7. Human Medium 3: „to co, teraz?”
8. Human High 13: „- teraz tak, tylko ktoś idzie” → „- w szatni?”
9. Human Medium 4: „zwariowałeś chyba” → „- w domu.”
10. Likely human Low 50: „chcę ust na szyi i niżej” → „- biegnij, dogonie cie i tak”

### 056 (177, AI Generated, AI 100%)
1. AI High 177: „- parasol ci sie wygiął cały xd” → „- biegnę, tylko parasol trzymaj, ten zepsuty”

### 061 (177, AI Generated, AI 100%)
1. AI High 177: „- parasol ci sie wygiął cały xd” → „- lecę, weź moją torbę, jest ciężka”

### 062 (192, AI Generated, AI 100%)
1. Likely AI Low 34: „- kurde, ręcznik mi zniknął” → „- luz. idziemy czy siedzimy jeszcze?”
2. Likely AI Low 70: „- chwila, włosy mokre mam, a na dworze pizga” → „- a tą, masz.”
3. Likely AI Low 42: „to co, teraz?” → „- mam.”
4. AI High 46: „od basenu mam” → „- okej, idę już, puść rękę bo mnie boli serio”
