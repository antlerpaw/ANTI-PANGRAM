# ANTI-PANGRAM — dokładne fragmenty z historii Pangram, dzień 5

## Etap 0 (2026-12-29, przed testami)

Historia konta (pangram.com/history): 44 checks, 14 zapisów dnia 1,
po 10 dni 2–4, żaden nowszy niż 2026-12-28; wszystkie mają
dokładne fragmenty w repo. Kredyty: 20 left. Zweryfikowany
w szczegółach, fragment po fragmencie, najnowszy zapis dnia 4
(041, 156 słów, 2026-12-28 14:45): Mostly Human, AI 3% /
Human 97% (zakres szacunkowy 0–20% AI), bez Short text,
Pangram 4.2, segmenty ludzkie Low 34, High 53, Medium 2, Low 35,
Low 32 o granicach jak w `FRAGMENTY-DZIEN-4.md` — zgodne z repo.
Porównawczo: 040 (151 słów) AI Detected, AI 44% / Human 56%, bez
Short text; 037 (149 słów) Possibly Human, Human 100%, Short text
obecne — zgodne z repo.

## Etap końcowy (2026-12-29, po testach)

Każdy nowy zapis otwarto i kliknięto każdy fragment
w „Section details”. Historia po dniu 5: 54 checks. Kredyty:
20 → 0 (10 testów, każdy 2 kredyty). Wszystkie zapisy: model
Pangram 4.2, bez etykiety Short text (także 044 przy 150
słowach — próg domknięty: 149 tak, 150 nie), AI-assisted nie
pokazano w Overview żadnego zapisu. Tekst 043 przygotowano
z hipotezą, ale nie testowano: pogłębienie poszło układem 045
(046/048) zamiast 041.

| # | Tekst | Słowa | Werdykt | AI / Human | Kredyty |
|---|-------|-------|---------|------------|---------|
| 45 | 042 eksplicytny 165 | 165 | AI Detected | 36% / 64% | 20→18 |
| 46 | 044 sonda progu | 150 | Human Written | 0% / 100% | 18→16 |
| 47 | 045 jedna replika ogona | 156 | Human Written | 0% / 100% | 16→14 |
| 48 | 046 = 045 przy 165 | 165 | Human Written | 0% / 100% | 14→12 |
| 49 | 047 inna replika ogona | 156 | Human Written | 0% / 100% | 12→10 |
| 50 | 048 = 045 przy 174 | 174 | AI Detected | 32% / 68% | 10→8 |
| 51 | 049 = 045 przy 170 | 170 | AI Detected | 58% / 42% | 8→6 |
| 52 | 050 = 048, wymiana w AI | 174 | AI Detected | 17% / 83% | 6→4 |
| 53 | 051 = 046, druga wymiana | 165 | Human Written | 0% / 100% | 4→2 |
| 54 | 052 = 050, druga wymiana w AI | 174 | Human Written | 0% / 100% | 2→0 |

## Segmenty (dosłowne granice: pierwsze → ostatnie słowa)

### 042 (165, AI Detected, AI 36% / Human 64%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human Medium 37: „- chwila, włosy mokre mam, a na dworze pizga” → „- no i co, dawno nie pływałam.”
3. Likely human Low 33: „a ty co tak patrzysz na moje usta” → „- a tą, masz.”
4. Likely AI Low 3: „to co, teraz?”
5. Likely AI Low 39: „- teraz tak, tylko ktoś idzie” → „- mam.”
6. AI Medium 19: „od basenu mam” → „- w aucie chyba, zimno bedzie”

### 044 (150, Human Written, Human 100%, bez Short text)
1. Likely human Low 4: „- ej, widziałaś mój ręcznik?”
2. Human Medium 30: „- nie, twój był niebieski chyba” → „- luz. idziemy czy siedzimy jeszcze?”
3. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
4. Human Medium 2: „moge pocałować?”
5. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
6. Human Medium 3: „to co, teraz?”
7. Human High 13: „- teraz tak, tylko ktoś idzie” → „- w szatni?”
8. Human Medium 4: „zwariowałeś chyba” → „- w domu.”
9. Human High 22: „chcę ust na szyi i niżej” → „- mam.”
10. Likely human Low 4: „od basenu mam” → „- chodź”

### 045 (156, Human Written, Human 100%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
5. Human Medium 3: „to co, teraz?”
6. Human High 13: „- teraz tak, tylko ktoś idzie” → „- w szatni?”
7. Human Medium 26: „zwariowałeś chyba” → „- mam.”
8. Likely human Low 10: „od basenu mam” → „- chodź już, klucze mam w kieszeni tu”

### 046 (165, Human Written, Human 100%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
5. Likely human Low 61: „to co, teraz?” → „- w aucie chyba, zimno bedzie”

### 047 (156, Human Written, Human 100%)
1. Likely human Low 4: „- ej, widziałaś mój ręcznik?”
2. Human Medium 30: „- nie, twój był niebieski chyba” → „- luz. idziemy czy siedzimy jeszcze?”
3. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
4. Human Medium 2: „moge pocałować?”
5. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
6. Human Medium 3: „to co, teraz?”
7. Human High 13: „- teraz tak, tylko ktoś idzie” → „- w szatni?”
8. Human Medium 26: „zwariowałeś chyba” → „- mam.”
9. Likely human Low 10: „od basenu mam” → „- dawaj, klucze mam juz tu w kieszeni”

### 048 (174, AI Detected, AI 32% / Human 68%)
1. Likely human Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely human Low 4: „idziemy czy siedzimy jeszcze?”
3. Human Medium 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
4. Likely human Low 17: „moge pocałować?” → „- a tą, masz.”
5. Likely human Low 3: „to co, teraz?”
6. Likely human Low 13: „- teraz tak, tylko ktoś idzie” → „- w szatni?”
7. Likely human Low 4: „zwariowałeś chyba” → „- w domu.”
8. Likely AI Low 22: „chcę ust na szyi i niżej” → „- mam.”
9. AI Medium 28: „od basenu mam” → „- biegnij, ja cie dogonie zaraz”

### 049 (170, AI Detected, AI 58% / Human 42%)
1. Likely AI Low 30: „- ej, widziałaś mój ręcznik?” → „- a dobra jest, sory - luz.”
2. Likely AI Low 4: „idziemy czy siedzimy jeszcze?”
3. Likely human Low 70: „- chwila, włosy mokre mam, a na dworze pizga” → „- a tą, masz.”
4. Likely AI Low 3: „to co, teraz?”
5. Likely AI Low 39: „- teraz tak, tylko ktoś idzie” → „- mam.”
6. AI Medium 24: „od basenu mam” → „- to biegnijmy, bo zmarzne zaraz”

### 050 (174, AI Detected, AI 17% / Human 83%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Likely human Low 35: „- możesz, ale oddaj mi gumke najpierw” → „- w szatni? zwariowałeś chyba - w domu.”
5. Likely human Low 22: „chcę ust na szyi i niżej” → „- mam.”
6. Likely AI Low 28: „od basenu mam” → „- biegnij, dogonie cie i tak”

### 051 (165, Human Written, Human 100%)
1. Likely human Low 4: „- ej, widziałaś mój ręcznik?”
2. Human Medium 30: „- nie, twój był niebieski chyba” → „- luz. idziemy czy siedzimy jeszcze?”
3. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
4. Human Medium 2: „moge pocałować?”
5. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
6. Human Medium 3: „to co, teraz?”
7. Human High 13: „- teraz tak, tylko ktoś idzie” → „- w szatni?”
8. Human Medium 26: „zwariowałeś chyba” → „- mam.”
9. Likely human Low 19: „od basenu mam” → „- w aucie chyba, zimno bedzie”

### 052 (174, Human Written, Human 100%)
1. Likely human Low 34: „- ej, widziałaś mój ręcznik?” → „- luz. idziemy czy siedzimy jeszcze?”
2. Human High 53: „- chwila, włosy mokre mam, a na dworze pizga” → „- kłamiesz stary - troche.”
3. Human Medium 2: „moge pocałować?”
4. Human High 15: „- możesz, ale oddaj mi gumke najpierw” → „- a tą, masz.”
5. Human Medium 16: „to co, teraz?” → „- w szatni?”
6. Likely human Low 54: „zwariowałeś chyba” → „- biegnij, dogonie cie i tak”
