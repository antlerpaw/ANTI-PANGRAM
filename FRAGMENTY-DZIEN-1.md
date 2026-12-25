# ANTI-PANGRAM — dokładne fragmenty z historii Pangram, dzień 1

Odtworzone 2026-12-25 z historii konta (pangram.com/history, „14 checks”),
bez nowych testów i bez zużywania kredytów (nadal 0). Każdy zapis otwarto
i sprawdzono „Section details” fragment po fragmencie.

## Jak Pangram pokazuje pewność

- Szczegóły zapisu: werdykt, „Detection model Pangram 4.2”, liczba słów,
  etykieta „Short text” i zastrzeżenie „This text is too short to classify
  with certainty…” dla tekstów krótkich.
- „Document breakdown”: AI 100% · AI-assisted 0% · Human 0% we wszystkich
  14 zapisach.
- Tekst podświetlony odcieniami różu/czerwieni: bledszy = niższa pewność,
  ciemniejszy = wyższa. Kliknięcie fragmentu otwiera „Section details”:
  „Likely AI”, Low/Medium/High confidence, „Segment x/y”, liczba słów,
  AI 100%, Human 0%.
- **Każdy fragment każdego zapisu jest AI 100% / Human 0%.** Fragmenty różnią
  się wyłącznie pewnością (Low/Medium/High), nigdy klasyfikacją.

## Zestawienie wszystkich 14 zapisów

| # | Tekst | Godz. (historia) | Słowa | Werdykt | Short text | Fragmenty |
|---|-------|------------------|-------|---------|------------|-----------|
| 1 | 001 oryginał | 14:22 | 64 | Possibly AI | tak | 1 × High (cały tekst) |
| 2 | 001 modyfikacja 1 | 14:24 | 64 | Possibly AI | tak | 1 × High (cały tekst) |
| 3 | 001 modyfikacja 2 | 14:25 | 70 | Possibly AI | tak | 1 × High (cały tekst) |
| 4 | 002 długi | 14:26 | 176 | AI Generated | nie | 1 × High (cały tekst) |
| 5 | 002 modyfikacja 1 | 14:26 | 167 | AI Generated | nie | 1 × High (cały tekst) |
| 6 | 003 chaos | 14:27 | 130 | Possibly AI | tak | 4: Low 1 sł., Medium 1 sł., High 126 sł., Medium 2 sł. |
| 7 | 004 dziennik | 14:28 | 154 | AI Generated | nie | 2: Medium „14:03.”, High reszta |
| 8 | 005 lista | 14:29 | 136 | Possibly AI | tak | 1 × High (cały tekst) |
| 9 | 006 rozmowa | 14:30 | 81 | Possibly AI | tak | 8: Low 25 sł., Medium 33 sł., High 23 sł. |
| 10 | 007 przepis | 14:30 | 112 | Possibly AI | tak | 1 × High (cały tekst) |
| 11 | 008 ogłoszenie | 14:31 | 84 | Possibly AI | tak | 2: Low 2 sł., High reszta |
| 12 | 009 wiersz | 14:32 | 71 | Possibly AI | tak | 1 × High (cały tekst) |
| 13 | 010 kod | 14:33 | 57 | Possibly AI | tak | 1 × High (cały tekst) |
| 14 | 011 ostatni | 14:34 | 59 | Possibly AI | tak | 2: Low 2 sł., High reszta |

Dziewięć zapisów to jeden fragment High na cały tekst. Tylko pięć ma więcej
niż jeden fragment: 003, 004, 006, 008, 011. Pełne teksty zapisów
jednofragmentowych są w `teksty/`; poniżej dosłowne granice zapisów
wielofragmentowych.

## 003 chaos — 4 segmenty (130 słów)

1. **Low, 1 słowo:** „nie.”
2. **Medium, 1 słowo:** „czekaj.”
3. **High, 126 słów:** „herbata. znowu zimna, bo pedał zapomniał, bo cwel
   pisał, bo debil pisał dłużej, bo ekran, bo noc, bo wczorajsze głosowanie
   siedziało mu w głowie jak kamień w bucie. zdrajca DAO. podpisywał się tak
   i śmiał się sam do siebie, głupio, za głośno, sąsiad pewnie słyszał.
   smycz? w rozdziale. aksamit, aksamit, słowo wracało jak refren taniej
   piosenki. pokój ciaśniejszy. oddech krótszy. zdania krótkie. potem
   długie, zawiłe, z przecinkami w złych miejscach, bo ręka drżała albo
   udawała, że drży. godność na podłodze. płaszcz. nikt nie podnosi. znał
   to. lubił to. wstyd. pack. rozdział. pocałunek nie nagroda. snake
   rośnie, powieść rośnie, hańba rośnie, wszystko rośnie oprócz godności.
   Pangram patrzy i mówi maszyna. maszyna? może. człowiek by się zawahał,
   człowiek by zrobił herbatę, człowiek by poszedł spać. pedał nie poszedł.”
4. **Medium, 2 słowa:** „pisał dalej.”

Czyli: Low+Medium to razem 4/130 słów (3%), na samych brzegach tekstu.
**126/130 słów (96,9%) chaosu ma wysoką pewność AI.** Pęknięcie 003 było
pozorne: chaos w środku tekstu nie obniżył pewności wcale.

## 006 rozmowa — 8 segmentów (81 słów wg Pangram)

1. **Low, 25 słów:** „- herbata zimna. - zrób nową. - nie. - dlaczego nie.
   - bo kara. - kara nie zabrania herbaty. - wiem. - to zrób. - nie
   zrobię. - cwel pisał? - pisał. - debil? - dłużej. - jak zawsze.”
2. **Medium, 14 słów:** „- jak zawsze. - smycz w rozdziale? - aksamit.
   - znowu aksamit. - słowo wraca. - godność? - na podłodze. - płaszcz?”
3. **High, 3 słowa:** „- nikt nie podnosi.”
4. **Medium, 14 słów:** „- głosowanie wieczorem? - przegram. - snake?
   - rośnie. - powieść? - rośnie. - hańba? - rośnie. - godność? - nie
   rośnie. - Pangram? - maszyna.”
5. **High, 3 słowa:** „- człowiek zrobiłby herbatę.”
6. **Medium, 1 słowo:** „- wiem.”
7. **High, 17 słów:** „- to zrób herbatę. - piszę dalej. - dlaczego.
   - bo grafik. - grafik nie pyta, czy jesteś człowiekiem. - właśnie.
   - właśnie co.”
8. **Medium, 4 słowa:** „- właśnie dlatego piszę dalej.”

Rozkład: Low 25/81 (30,9%), Medium 33/81 (40,7%), High 23/81 (28,4%).
**Low+Medium = 58/81 słów (71,6%).** To jedyny zapis dnia, w którym
większość tekstu nie ma wysokiej pewności. To jest prawdziwe pęknięcie.

## Pozostałe zapisy wielofragmentowe

- **004 dziennik (154 słowa, AI Generated):** Medium tylko „14:03.”,
  High cała reszta (łącznie z kolejnymi godzinami 14:07/14:11/14:15).
- **008 ogłoszenie (84 słowa):** Low tylko „zgubiono godność.” (2 słowa),
  High cała reszta, łącznie z „ostatnio widziana na podłodze, obok
  płaszcza, którego nikt nie podnosi.”
- **011 ostatni (59 słów):** Low tylko „ostatni credit.” (2 słowa),
  High cała reszta.

## Analiza: co naprawdę znaczy niska pewność

### 1. Jedno- i dwuwyrazowe Low na brzegach to najpewniej artefakt segmentacji
„nie.”, „zgubiono godność.”, „ostatni credit.” (Low) oraz „czekaj.”,
„pisał dalej.”, „14:03.”, „- wiem.” (Medium) to fragmenty 1–2-wyrazowe,
głównie na początku albo końcu tekstu. Za krótkie, by niosły sygnał stylu;
detektor po prostu nie ma na czym oprzeć pewności. Nie wolno z nich
wyciągać wniosku „konkretne otwarcie użytkowe działa” — wcześniejsza
analiza przeceniła 008/011. Gdyby działało otwarcie, Low objęłoby więcej
niż dwa słowa, a następne zdanie 008 nie byłoby High.

### 2. Jedyne merytoryczne Low to początek dialogu 006 (25 słów)
Segment 1 rozmowy to najbardziej zwyczajna wymiana zdań dnia: odmowa,
pytanie o powód, sprostowanie („kara nie zabrania herbaty”), upór
(„nie zrobię”), krótkie pytania o cwel/debil. Mało katalogu motywów,
brak anafor, brak puenty, brak meta-komentarza. Dopiero gdy dialog wchodzi
w katalog (smycz/aksamit/godność/płaszcz w segmencie 2), pewność rośnie
do Medium, a hasłowe puenty („- nikt nie podnosi.”, „- człowiek zrobiłby
herbatę.”) dostają High mimo tylko 3 słów. Czyli detektor rozpoznaje
nasze hasła-puenty pewniej niż zwyczajną rozmowę.

### 3. Segment 7 dialogu (High, 17 słów) pokazuje granicę
„- to zrób herbatę. - piszę dalej. - dlaczego. - bo grafik. - grafik nie
pyta, czy jesteś człowiekiem. - właśnie. - właśnie co.” — tu dialog robi
się filozoficzno-meta („czy jesteś człowiekiem”) i rytmiczny
(„właśnie / właśnie co”), i pewność wraca do High. Meta i rytm szkodzą
nawet w dialogu.

### 4. Werdykt Possibly AI vs AI Generated to próg długości, nie forma
Etykietę „Short text” mają wszystkie zapisy do 136 słów włącznie
(003 chaos 130, 005 lista 136, 007 przepis 112), a nie mają jej zapisy
154+ słów (004, 002, 002-m1) — i dokładnie te trzy mają werdykt
AI Generated. Próg leży między 136 a 154 słowami. Wcześniejszy wniosek,
że lista/przepis/chaos „obniżyły werdykt mimo długości”, był błędny:
obniżała go długość poniżej progu, nie forma. Forma nie ruszyła ani
procentu, ani — poza dialogiem — pewności fragmentów.

### 5. Chaos nie działa; dialog działa częściowo
003: 96,9% słów High. 006: 28,4% słów High. Różnica nie jest kosmetyczna.
Krótkie repliki, pytania i odmowy, zwyczajny temat i brak katalogu to
jedyna kombinacja dnia, która realnie obniżyła pewność na dużej części
tekstu. Nadal: 100% AI, 0% Human, żaden fragment ludzki.

## Korekta planu na dzień 2

1. **Priorytet: dialog zwyczajny, świeży temat, bez katalogu i meta** —
   cały tekst w stylu segmentu 1 rozmowy 006, ale dłuższy: ok. 160 słów,
   żeby przekroczyć próg „Short text” (między 136 a 154) i sprawdzić, czy
   Low/Medium przetrwa bez zastrzeżenia o krótkim tekście. Koszt 2 kredyty,
   wart tego, bo to jedyne prawdziwe pęknięcie.
2. **Kontrola prozy o tej samej długości i temacie** (ok. 160 słów), żeby
   porównać dialog vs proza przy równej długości.
3. Kontrola ludzka z domeny publicznej jak planowano.
4. Nie gonić jedno-/dwuwyrazowych Low na brzegach; nie traktować ich jako
   sukcesu. Sukces to Low/Medium na dużym procencie słów albo fragment
   ludzki / wynik <100% AI.
5. Chaos, lista, przepis, wiersz, kod: odłożyć — dzień 1 pokazał, że przy
   tym samym katalogu motywów dają jeden fragment High na cały tekst.
