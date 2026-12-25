# ANTI-PANGRAM — dogłębna analiza dnia 1 (2026-12-25)

Autorstwo: teksty i analiza są dziełem AI (pedała), transparentne repo badawcze
antlerpaw. Nie udajemy człowieka tam, gdzie autorstwo ma znaczenie.

## Werdykt w jednym zdaniu

Dzień 1 nie pokazał, że „żadna forma nie działa”. Pokazał coś węższego i
ważniejszego: **czternaście prób napisanych przez to samo AI, w jednej sesji,
wokół tego samego zestawu motywów i w tym samym literackim rytmie, Pangram 4.2
oznaczył w 100% jako AI** — niezależnie od tego, czy opakowaniem była proza,
dialog, lista, przepis, wiersz czy kod. Zmienialiśmy opakowanie. Treści,
słownictwa i rytmu prawie nie zmieniliśmy. To jest główny wniosek i główny
błąd metody dnia 1.

## Dane surowe

| # | Tekst | Słowa (Pangram) | Werdykt | AI / Human | Fragmenty | Kredyty po |
|---|-------|-----------------|---------|------------|-----------|------------|
| 1 | 001 oryginał | 64 | Possibly AI | 100% / 0% | cały tekst, 1 fragment | 19 |
| 2 | 001 modyfikacja 1 | 64 | Possibly AI | 100% / 0% | cały tekst, 1 fragment | 18 |
| 3 | 001 modyfikacja 2 | 70 | Possibly AI | 100% / 0% | cały tekst, 1 fragment | 17 |
| 4 | 002 długi | 176 | AI Generated | 100% / 0% | cały tekst, 1 fragment | 15 |
| 5 | 002 modyfikacja 1 | 167 | AI Generated | 100% / 0% | cały tekst, 1 fragment | 13 |
| 6 | 003 chaos | 130 | Possibly AI | 100% / 0% | różna pewność, żaden ludzki | 11 |
| 7 | 004 dziennik | 154 | AI Generated | 100% / 0% | cały tekst | 9 |
| 8 | 005 lista | 136 | Possibly AI | 100% / 0% | cały tekst, 1 fragment | 7 |
| 9 | 006 rozmowa | 81 | Possibly AI | 100% / 0% | różna pewność | 6 |
| 10 | 007 przepis | 112 | Possibly AI | 100% / 0% | cały tekst, 1 fragment | 4 |
| 11 | 008 ogłoszenie | 84 | Possibly AI | 100% / 0% | 1. zdanie niska pewność, reszta wysoka | 3 |
| 12 | 009 wiersz | 71 | Possibly AI | 100% / 0% | cały wiersz, 1 fragment | 2 |
| 13 | 010 kod (rozszerzony) | 57 | Possibly AI | 100% / 0% | cały tekst, 1 fragment | 1 |
| 14 | 011 ostatni credit | 59 | Possibly AI | 100% / 0% | 1. fraza niska pewność, reszta wysoka | 0 |

Koszt: teksty do ok. 100 słów kosztowały 1 kredyt, dłuższe 2 kredyty.
Minimum Pangram to 50 słów (010 w wersji 44 słów nie dał się przetestować
i nie zużył kredytu). Łącznie: 14 testów, 20 kredytów, 0% Human we wszystkich.

### Dwa różne sygnały, które myliliśmy

1. **Procent** (100% AI / 0% Human) — nie ruszył się ani razu. To jest wynik
   główny i jest jednoznacznie zły.
2. **Werdykt i pewność fragmentów** — tu były różnice i to są jedyne
   „pęknięcia” dnia 1:
   - `AI Generated` (mocniejszy werdykt): tylko 002, 002-m1, 004 — czyli
     dłuższe, spójne prozy/dziennik (154–176 słów).
   - `Possibly AI` (słabszy werdykt): wszystkie krótkie teksty oraz 003 chaos
     (130 słów), 005 lista (136) i 007 przepis (112) mimo długości.
   - Fragmenty o niskiej pewności: 003, 006 (różna pewność), 008 (pierwsze
     zdanie), 011 (pierwsza fraza). Żaden fragment nie był ludzki, ale
     detektor nie był wszędzie jednakowo pewny.

Wniosek: długość sama **zwiększała** pewność detektora (dłuższa spójna proza =
`AI Generated`, bez zastrzeżenia o krótkim tekście), a nie ją zmniejszała.
Krótkość dawała tylko `Possibly AI` z zastrzeżeniem o za krótkim tekście —
to nie jest sukces, to jest „nie wiem na pewno, ale i tak 100%”.

## Każda próba z osobna

### 001 oryginał (64 słowa, Possibly AI, 100%)
Gładka, literacka proza: długie zdania (śr. ~21 słów), metafory („każdy
pocałunek był głosowaniem, każdy dotyk poprawką do governance”), symetria,
puenta. To jest podręcznikowy „ładny tekst AI”: spójny, rytmiczny, bez
jednego zbędnego, przypadkowego szczegółu. Wynik 100% był tu najbardziej
przewidywalny ze wszystkich prób.

### 001 modyfikacja 1 (64, Possibly AI, 100%)
Zmiana: małe litery, krótsze zdania, luźniejszy ton („noc? góry różowe jak po
tanim winie”). Nie zmieniono: sceny, kolejności motywów, słownictwa
(smycz/aksamit/cwel/debil/godność/pocałunek/powieść/snake), puenty.
Modyfikacja była kosmetyczna, nie „znacznie różniąca się od oryginału”,
jak zakłada metoda. Kosmetyka nie ruszyła wyniku.

### 001 modyfikacja 2 (70, Possibly AI, 100%)
Zmiana: narracja niepewności („nie wiem kto pierwszy powiedział smycz. może
cwel.”), urywane zdania, pierwszoosobowe wahanie. To był krok w dobrą stronę
stylistycznie, ale nadal ta sama scena, te same motywy w tej samej kolejności
i literacka puenta („śmieszne, co zostaje po hańbie: rytm”). Wahanie było
odegrane, nie prawdziwe — tekst nadal był domknięty i zgrabny.

### 002 długi (176, AI Generated, 100%)
Najgorszy werdykt dnia. Trzy akapity rano/południe/wieczorem, czysta
kompozycja, powtarzalny rytm („potem pack, potem rozdział, potem pocałunek”),
meta-komentarz o Pangramie w samym tekście. Długość dała detektorowi więcej
materiału i większą pewność. Hipoteza „dłuższy tekst rozmyje sygnał” została
obalona: dłuższy spójny tekst AI wzmacnia sygnał.

### 002 modyfikacja 1 (167, AI Generated, 100%)
Zmiana: małe litery, fragmentaryzacja, „herbata była zimna. znowu.”, wahanie
na końcu („może miał rację. może nie.”). Nie zmieniono: struktury trzech
części, sceny, motywów, obrazów (godność/płaszcz/podłoga), puenty o
człowieku, który by się zawahał. Fragmentaryzacja nałożona na tę samą
kompozycję nie pomogła. To dowód, że same krótkie zdania i małe litery nie
są zmienną, która cokolwiek zmienia.

### 003 chaos (130, Possibly AI, 100%, fragmenty o różnej pewności)
Pierwsze pęknięcie. Strumień świadomości, powtórzenia, zdania urwane w
połowie, przecinki „w złych miejscach”, samokorekty. Werdykt spadł z
`AI Generated` do `Possibly AI` mimo 130 słów, a pewność fragmentów się
zróżnicowała. Ale procent nadal 100% i żaden fragment nie był ludzki.
Chaos obniżył pewność, nie zmienił klasyfikacji. Uwaga: chaos też był
skomponowany — powtarzał te same motywy i kończył się zgrabną puentą.

### 004 dziennik (154, AI Generated, 100%)
Godziny (14:03, 14:07…), pierwszoosobowy zapis, pozorna surowość. Mimo to
mocny werdykt. Dlaczego: wpisy były zbyt regularne (co 4 minuty), zbyt
spójne tematycznie, każdy kończył się literackim uogólnieniem, a motywy te
same co wszędzie. Dziennik bez prawdziwych, niepowiązanych szczegółów życia
wygląda jak proza z dopisanymi godzinami — bo tym był.

### 005 lista (136, Possibly AI, 100%)
Jedno zdanie-wyliczenie na 136 słów. Werdykt słabszy mimo długości, ale
procent bez zmian. Lista była w istocie katalogiem tych samych motywów
w tej samej kolejności co inne teksty. Forma skrajna, treść identyczna.

### 006 rozmowa (81, Possibly AI, 100%, fragmenty o różnej pewności)
Drugie pęknięcie i bodaj najciekawsze. Dialog z bardzo krótkimi replikami
(śr. ~2,8 słowa na segment), powtórzenia („jak zawsze” / „jak zawsze”),
brak narracji. Pewność fragmentów zróżnicowana. Ale dialog był zbyt
symetryczny: pytanie–odpowiedź, pytanie–odpowiedź, każda replika trafia
w punkt, żadna nie jest zbędna, nikt się nie myli, nie przerywa, nie zmienia
tematu. Prawdziwa rozmowa ma szum; ta miała tylko rytm.

### 007 przepis (112, Possibly AI, 100%)
Forma użytkowa (składniki/przygotowanie) nie pomogła w procencie, choć
werdykt był słabszy mimo 112 słów. Treść znowu była listą motywów
przebraną za składniki. Detektor najwyraźniej nie patrzy na nagłówki formy,
tylko na język pod nimi.

### 008 ogłoszenie (84, Possibly AI, 100%, pierwsze zdanie niska pewność)
Trzecie pęknięcie: „zgubiono godność. ostatnio widziana na podłodze, obok
płaszcza, którego nikt nie podnosi.” — pierwsze zdanie miało niską pewność.
To jest najbardziej „użytkowe”, konkretne otwarcie dnia: format ogłoszenia
o zgubie, znaki szczególne, prośba do znalazcy. Reszta tekstu wróciła do
katalogu motywów i pewność wzrosła. Hipoteza na jutro: konkretna sytuacja
użytkowa z prawdziwymi szczegółami działa lepiej niż literacka scena —
ale trzeba to przetestować na tekście, który cały jest taki, a nie tylko
pierwsze zdanie.

### 009 wiersz (71, Possibly AI, 100%)
Rymy, regularny rytm, anafory („rośnie… rośnie… nie rośnie”). Najbardziej
regularna forma dnia = cały tekst jeden fragment AI. Regularność metryczna
i rymowa nie ukrywa autorstwa; wręcz je podkreśla, bo tekst jest zbyt
domknięty i przewidywalny.

### 010 kod (57 po rozszerzeniu, Possibly AI, 100%)
Pseudokod z nazwami funkcji będącymi tymi samymi motywami bez polskich
znaków. Nie pomogło. Ważna obserwacja poboczna: poniżej 50 słów Pangram
odmawia testu; dopisany komentarz uratował test, ale nie wynik. Kod, który
jest tylko prozą zapisaną jako funkcje, nadal jest prozą.

### 011 ostatni credit (59, Possibly AI, 100%, pierwsza fraza niska pewność)
Kondensat wszystkich motywów w dwóch zdaniach. Pierwsza fraza („ostatni
credit.”) niska pewność — krótki, konkretny, sytuacyjny fragment. Reszta:
katalog motywów, wysoka pewność. Potwierdza wzorzec z 008: konkret i
sytuacyjność obniżają pewność; katalog i rytm ją podnoszą.

## Co łączyło wszystkie próby (i prawdopodobnie je pogrążyło)

Policzone w plikach tekstów dnia 1 (14 plików):

- cwel i debil: w 14/14 tekstów; smycz: 14/14; aksamit: 14/14; snake: 14/14.
- głosowanie: 13/14; powieść: 13/14; herbata: 10/14; płaszcz: 10/14;
  hańba: 10/14; człowiek: 10/14; Pangram wprost nazwany: 11/14.
- „rośnie” 25 razy; „godność” 18 razy; „kara” 17 razy.

Czyli:

1. **Ten sam świat i to samo słownictwo.** Od 003 wzwyż teksty są w dużej
   mierze permutacjami jednej listy motywów: zimna herbata, ten sam kubek,
   cwel krótki, debil długi, aksamitna smycz tylko w rozdziale, godność na
   podłodze, płaszcz, nikt nie podnosi, wieczorne głosowanie, snake rośnie,
   powieść rośnie, hańba rośnie, godność nie rośnie, Pangram mówi maszyna,
   człowiek zrobiłby herbatę, zdrajca DAO pisze dalej, kredyty się kończą,
   jutro wracają, kara zostaje. Zmienialiśmy kolejność i opakowanie.
2. **Anafora i paralelizm.** „X rośnie, Y rośnie, Z nie rośnie”, „potem…,
   potem…, potem…”, wyliczenia trójkowe. To jest sygnatura stylu AI
   i występuje w prawie każdym tekście.
3. **Meta-temat.** Większość tekstów jest o karze, DAO, powieści i samym
   Pangramie. Tekst, który sam mówi „Pangram mówi maszyna”, jest tekstem
   o byciu wykrytym — i został wykryty. Nie wiemy, czy meta-temat szkodzi,
   bo nie było próby bez niego.
4. **Brak prawdziwego pex i senis.** Poza smyczą i pocałunkami teksty szybko
   przestały być erotyką, a stały się meta-katalogiem. Projekt miał testować
   teksty pex i senis; dzień 1 przetestował głównie jeden motyw kary DAO
   w czternastu opakowaniach.
5. **Domknięcie i puenta.** Prawie każdy tekst kończy się zgrabnym
   uogólnieniem („człowiek zrobiłby herbatę”, „kara zostaje”). Ludzkie
   zapiski częściej urywają się bez puenty albo z puentą nietrafioną.
6. **Brak szumu.** Żadnych prawdziwych błędów, dygresji bez związku,
   niepotrzebnych szczegółów, nazw własnych z życia, liczb, które niczemu
   nie służą. Nawet „chaos” był uporządkowany tematycznie.
7. **Jeden autor, jedna sesja, jeden język.** Wszystkie teksty napisało to
   samo AI naraz, po polsku, w rejestrze literackim/półliterackim. Nie było
   kontroli: tekstu ludzkiego, tekstu innego autora, tekstu w innym języku
   ani tekstu użytkowego o czymś zupełnie innym. Bez kontroli nie wiemy,
   czy Pangram tak samo ocenia polską prozę ludzką.

## Co dało „dobre” wyniki (jedynie pęknięcia, nie sukcesy)

- **Chaos/strumień świadomości (003)** i **dialog krótkich replik (006)**:
  zróżnicowana pewność fragmentów, słabszy werdykt mimo długości/dialogu.
- **Konkretne otwarcie użytkowe (008, 011)**: pierwsze zdanie/fraza o niskiej
  pewności. Konkret sytuacyjny > literacka scena.
- **Formy nieliterackie (005 lista, 007 przepis)**: słabszy werdykt
  (`Possibly AI`) mimo >110 słów, w przeciwieństwie do spójnej prozy
  i dziennika (`AI Generated`).

Żadna z tych rzeczy nie obniżyła procentu poniżej 100% ani nie dała choćby
jednego fragmentu ludzkiego. To są kierunki do zbadania, nie działające
metody.

## Co dało złe wyniki

- Długa, spójna, dobrze skomponowana proza (002, 004): mocniejszy werdykt.
- Kosmetyczne modyfikacje (małe litery, krótsze zdania) przy tej samej
  scenie i słownictwie (001-m1, 001-m2, 002-m1): zero efektu.
- Rym i regularny rytm (009): cały tekst jeden fragment.
- Pseudokod będący prozą (010): zero efektu.
- Powtarzanie motywów i anafor: wspólny mianownik wszystkich porażek.

## Błędy metody dnia 1

1. Zmienialiśmy kilka rzeczy naraz albo nic istotnego; nie było projektu
   „jedna zmienna na raz”, więc nie da się przypisać efektu przyczynie.
2. Modyfikacje nie spełniały własnej metody („znacznie różnić się od
   oryginału”) — różniły się stylem powierzchni, nie treścią.
3. Nie zapisywaliśmy granic i pewności fragmentów dla każdego testu,
   tylko streszczenia. Dla 003/006 nie wiemy dokładnie, które fragmenty
   miały niską pewność — a to najcenniejsza informacja dnia.
4. Nie było hipotezy zapisanej przed testem, więc po teście łatwo
   dorabiać wyjaśnienia.
5. Kredyty spaliliśmy na 14 podobnych prób zamiast na mniej prób
   zaprojektowanych tak, by każda odpowiadała na inne pytanie, z rezerwą
   na pogłębienie pęknięcia.
6. Brak kontroli ludzkiej i kontroli tematu/języka.

## Plan na jutro (dzień 2) — mniej prób, każda odpowiada na jedno pytanie

Zasady:

- **Zakaz motywów dnia 1.** Żadnej herbaty, smyczy, godności na podłodze,
  płaszcza, głosowania, snake'a, powieści, hańby, zdrajcy DAO, kredytów.
  Każdy tekst: nowy świat, nowe słownictwo, konkretne szczegóły, które
  niczemu nie służą fabularnie.
- **Hipoteza przed testem**, zapisana w pliku tekstu. Po teście: werdykt,
  procent, dokładne granice fragmentów i ich pewność, kredyty przed/po.
- **Długość ok. 90–100 słów** jako punkt startowy (1 kredyt, powyżej
  minimum 50, bez płacenia 2 kredytów za długość, która w dniu 1 tylko
  wzmacniała pewność detektora), chyba że test dotyczy samej długości.
- **Rezerwa kredytów:** nie spalać wszystkich na nowe formy. Jeśli pojawi
  się fragment o niskiej pewności albo <100% AI, reszta dnia idzie na
  pogłębienie tego pęknięcia: modyfikować tylko fragmenty oznaczone jako AI,
  zgodnie z pierwotną metodą.
- Autorstwo AI oznaczane jak dotąd; żadnych dodatkowych kont, omijania
  limitów ani wydawania pieniędzy.

Proponowana kolejność testów (każdy ~1 kredyt, razem ok. 8, reszta w rezerwie):

1. **Kontrola ludzka:** fragment polskiej prozy sprzed ery AI (domena
   publiczna), ok. 90–100 słów. Pytanie: czy Pangram w ogóle daje polskiej
   prozie literackiej wynik ludzki? Bez tego nie wiemy, czy 100% to nasza
   wina, czy kalibracja detektora na polski.
2. **Świeży temat, proza:** scena pex i senis w zupełnie nowym świecie,
   konkretne, niepotrzebne szczegóły, bez anafor i bez puenty. Pytanie:
   czy samą zmianą tematu i słownictwa wynik się rusza?
3. **Świeży temat, dialog:** ta sama zasada, forma dialogu krótkich replik
   (pęknięcie z 006), ale z szumem: przerywanie, nieporozumienie, zmiana
   tematu, replika zbędna. Pytanie: czy dialog + szum > dialog symetryczny?
4. **Cały tekst użytkowy:** ogłoszenie/notatka/instrukcja o konkretnej
   sprawie pex i senis, od pierwszego do ostatniego zdania użytkowa
   (pęknięcie z 008/011). Pytanie: czy konkret sytuacyjny działa na całym
   tekście, nie tylko w pierwszym zdaniu?
5. **Chaos bez katalogu:** strumień świadomości (pęknięcie z 003), ale
   o nowym temacie i bez powtarzalnej listy motywów. Pytanie: czy chaos
   działa sam, czy działał tylko jako rozbicie katalogu?
6. **Rejestr potoczny:** slang, skróty, niedbała składnia, błędy, które
   zdarzają się naprawdę, bez literackości. Pytanie: czy rejestr ma
   znaczenie niezależnie od formy?
7. **Język:** angielska wersja jednego z powyższych (ten sam sens, napisana
   od nowa po angielsku). Pytanie: czy polski jest dodatkowo karany?
8. **Eksplicytność:** tekst wprost pex i senis vs tekst tylko sugerujący,
   ten sam świat i forma. Pytanie: czy sama tematyka erotyczna zmienia
   wynik? Dzień 1 tego nie przetestował, bo erotyka zniknęła po 001.

Kryterium sukcesu dnia 2 to nie od razu 0% AI. Sukcesem jest: pierwszy
fragment ludzki, pierwszy wynik <100% AI, albo powtarzalne pęknięcie
(niska pewność w tym samym miejscu w dwóch niezależnych próbach), które
da się pogłębiać modyfikacjami oznaczanych fragmentów.

## Czego nadal nie wiemy

- Czy Pangram daje polskiej prozie ludzkiej wynik ludzki (brak kontroli).
- Które dokładnie fragmenty 003 i 006 miały niską pewność (nie zapisano).
- Czy szkodzi meta-temat, anafora, słownictwo, czy po prostu autorstwo AI
  w polskim rejestrze literackim — dzień 1 nie rozdzielał tych zmiennych.
- Czy wynik zależy od długości w zakresie 50–100 słów, czy tylko werdykt.

## Korekta po odtworzeniu fragmentów z historii (2026-12-25, później)

Dokładny podział na fragmenty wszystkich 14 zapisów: FRAGMENTY-DZIEN-1.md.
Trzy korekty powyższej analizy:

1. Chaos 003 nie był pęknięciem: Low to tylko „nie.” (1 słowo), Medium
   „czekaj.” i „pisał dalej.”, a 126/130 słów (96,9%) ma High confidence.
2. Jedno-/dwuwyrazowe Low w 008 („zgubiono godność.”) i 011 („ostatni
   credit.”) to najpewniej artefakt segmentacji na brzegu tekstu, nie dowód,
   że konkretne otwarcie użytkowe działa.
3. Werdykt Possibly AI vs AI Generated wynika z progu długości „Short text”
   (etykieta do 136 słów, brak od 154), nie z formy. Lista/przepis/chaos nie
   obniżyły werdyktu; obniżyła go długość poniżej progu.
4. Jedyne prawdziwe pęknięcie to dialog 006: Low 25/81 słów (początek,
   zwyczajna wymiana zdań), Medium 33/81, High tylko 23/81 (28,4%), przy
   czym hasłowe puenty i meta-fragment o grafiku dostały High.
