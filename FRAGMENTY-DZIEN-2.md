# ANTI-PANGRAM — dokładne fragmenty z historii Pangram, dzień 2

## Etap 0 (2026-12-26, przed testami)

Historia konta (pangram.com/history): 14 checks, wyłącznie zapisy dnia 1
z 2026-12-25 14:22–14:34, żaden nowszy; wszystkie mają dokładne fragmenty
w `FRAGMENTY-DZIEN-1.md`. Kredyty: 20 left. Zweryfikowany w szczegółach
zapis 011 (59 słów): Possibly AI, Short text, Pangram 4.2, Low 2 słowa
(„ostatni credit.”), High 57 słów, AI 100% / AI-assisted 0% / Human 0% —
zgodne z repo.

## Etap końcowy (2026-12-26, po testach)

Każdy nowy zapis otwarto w historii i kliknięto każdy fragment
w „Section details”. Historia po dniu 2: 24 checks. Kredyty: 20 → 0
(10 testów, każdy 2 kredyty). Wszystkie zapisy: model Pangram 4.2,
bez etykiety Short text i bez zastrzeżenia o krótkim tekście.
Teksty AI (012, 013, 015–021): werdykt AI Generated, AI 100% /
AI-assisted 0% / Human 0%, każdy fragment AI 100% / Human 0%, różnice
wyłącznie w pewności Low/Medium/High. Kontrola ludzka 014: Human
Written, AI 0% / AI-assisted 0% / Human 100%.

| # | Tekst | Godz. | Słowa | Werdykt | Low | Medium | High | Kredyty przed→po |
|---|-------|-------|-------|---------|-----|--------|------|------------------|
| 15 | 012 dialog zwyczajny | 14:38 | 158 | AI Generated | 0 | 0 | 158 (100%) | 20→18 |
| 16 | 013 kontrola prozy | 14:39 | 162 | AI Generated | 0 | 0 | 162 (100%) | 18→16 |
| 17 | 014 kontrola ludzka | 14:40 | 176 | Human Written | — | — | Human 176 (100%) | 16→14 |
| 18 | 015 dialog potoczny | 14:41 | 173 | AI Generated | 107 (61,8%) | 11 (6,4%) | 55 (31,8%) | 14→12 |
| 19 | 018 modyfikacja 1 | 14:43 | 176 | AI Generated | 41 (23,3%) | 32 (18,2%) | 103 (58,5%) | 12→10 |
| 20 | 019 potoczny, nowa scena | 14:44 | 176 | AI Generated | 0 | 0 | 176 (100%) | 10→8 |
| 21 | 020 powtórka 015 | 14:45 | 173 | AI Generated | 107 (61,8%) | 11 (6,4%) | 55 (31,8%) | 8→6 |
| 22 | 021 modyfikacja 2 | 14:47 | 185 | AI Generated | 6 (3,2%) | 64 (34,6%) | 115 (62,2%) | 6→4 |
| 23 | 016 wersja angielska | 14:48 | 178 | AI Generated | 0 | 3 (1,7%) | 175 (98,3%) | 4→2 |
| 24 | 017 eksplicytny | 14:49 | 175 | AI Generated | 0 | 0 | 175 (100%) | 2→0 |

Zapisy jednofragmentowe (012, 013, 014, 017, 019): jeden segment na cały
tekst, dosłowne granice to cały tekst z pliku w `teksty/`; pewność
i klasyfikacja jak w tabeli. Poniżej dosłowne granice zapisów
wielofragmentowych.

## 015 dialog potoczny — 3 segmenty (173 słowa) oraz 020 powtórka co do słowa

020 powtórzył segmentację 015 dokładnie, te same granice i pewności.

1. **Low, 107 słów (61,8%):** od „- ej, widziałaś mój ręcznik?” do
   „- a tą, masz. to co, teraz?” (pierwsze 18 replik pliku
   `teksty/015-dialog-potoczny.md`).
2. **Medium, 11 słów (6,4%):** „- teraz tak, tylko ktoś idzie /
   - to poczekamy. zjemy coś po drodze?”
3. **High, 55 słów (31,8%):** od „- zjemy, ale nie pizze znowu pls” do
   „- to idź po fona, ja tu posiedze i wyschne troche” (ostatnie
   7 replik).

## 018 modyfikacja 1 — 9 segmentów (176 słów)

1. **Low, 4 słów:**

   - ej, widziałaś mój ręcznik?

2. **High, 26 słów:**

   - nie, twój był niebieski chyba
   - no ten też był, tylko już taki sprany
   - to zobacz metke, mój poznaje po dziurze xd
   - a dobra jest, sory
   - luz. idziemy czy siedzimy jeszcze?

3. **Medium, 4 słów:**

   idziemy czy siedzimy jeszcze?

4. **Low, 37 słów:**

   - chwila, włosy mokre mam, a na dworze pizga
   - to chodź tu, przytule cie, bedzie cieplej
   - no możesz, tylko nie ściskaj tak, plecy mnie napierdalają po torach
   - pływałaś z 20 minut wogle
   - no i co, dawno nie pływałam. a ty co tak patrzysz na moje usta

5. **Medium, 18 słów:**

   a ty co tak patrzysz na moje usta
   - bo masz chlor na nich
   - kłamiesz stary
   - troche. moge pocałować?

6. **High, 15 słów:**

   - możesz, ale oddaj mi gumke najpierw
   - jaką gumke
   - czarną, miałeś na ręce
   - a tą, masz.

7. **Medium, 3 słów:**

   to co, teraz?

8. **High, 62 słów:**

   - no dawaj, tylko szybko bo ktoś idzie
   - eee poczekajmy, nie chce mi sie tlumaczyc ludziom
   - dobra. jadłaś coś dzisiaj wogle?
   - kanapke rano, umieram z głodu
   - to kebsa przy dworcu, z sosem czosnkowym
   - po czosnkowym mnie nie pocałujesz xd
   - pocałuje, sam zjem czosnkowy i kwita
   - okej, ty stawiasz, karte zostawiłam w domu
   - jak zwykle. kluczyk do szafki masz?
   - w torbie chyba, zaraz sprawdze.

9. **Medium, 7 słów:**

   oddaj gumke, włosy mi lecą do oczu

Rozkład: Low 41/176 (23,3%), Medium 32/176 (18,2%), High 103/176 (58,5%).

## 021 modyfikacja 2 — 8 segmentów (185 słów)

1. **Medium, 4 słów:**

   - ej, widziałaś mój ręcznik?

2. **High, 26 słów:**

   - nie, twój był niebieski chyba
   - no ten też był, tylko już taki sprany
   - to zobacz metke, mój poznaje po dziurze xd
   - a dobra jest, sory
   - luz. idziemy czy siedzimy jeszcze?

3. **Medium, 57 słów:**

   idziemy czy siedzimy jeszcze?
   - chwila, włosy mokre mam, a na dworze pizga
   - to chodź tu, przytule cie, bedzie cieplej
   - no możesz, tylko nie ściskaj tak, plecy mnie napierdalają po torach
   - pływałaś z 20 minut wogle
   - no i co, dawno nie pływałam. a ty co tak patrzysz na moje usta
   - bo masz chlor na nich
   - kłamiesz stary
   - troche.

4. **Low, 2 słów:**

   moge pocałować?

5. **High, 15 słów:**

   - możesz, ale oddaj mi gumke najpierw
   - jaką gumke
   - czarną, miałeś na ręce
   - a tą, masz.

6. **Medium, 3 słów:**

   to co, teraz?

7. **High, 74 słów:**

   - teraz tak, tylko ktoś idzie
   - to schowajmy sie za szafki xd
   - nie zmieścimy sie, ty jesteś za duży
   - ej, to mięśnie
   - jasne, mięśnie od siedzenia
   - dobra, a klapki masz? moje zniknęły
   - pod ławką, widziałam przed chwilą
   - to twoje, moje były czarne
   - a te są granatowe, sory, znowu pomyłka
   - suszarka działa? włosy mam jak mop
   - działa, tylko żeton trzeba, masz?
   - nie mam, w aucie został
   - to wyschniesz w tramwaju, chodź już
   - jeszcze pocałunek, obiecałeś
   - obiecałem?

8. **Low, 4 słów:**

   no dobra, chodź tu

Rozkład: Low 6/185 (3,2%), Medium 64/185 (34,6%), High 115/185 (62,2%).

## 016 wersja angielska — 2 segmenty (178 słów wg Pangram)

1. **Medium, 3 słowa (1,7%):** „- seen my towel?”
2. **High, 175 słów (98,3%):** od „- no, yours is blue.” do „- go get
   it, I'll wait and dry off a bit.” (cała reszta tekstu).

Uwaga: licznik przed sprawdzeniem pokazywał 168 słów, wynik/historia
178 słów; zapisujemy liczbę z wyniku.
