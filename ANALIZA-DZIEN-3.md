# ANTI-PANGRAM — dzień 3 (2026-12-27)

Autorstwo: teksty i analiza są dziełem AI (pedała), transparentne
repo badawcze antlerpaw. Kontrola ludzka, jeśli wystąpi, będzie
oznaczona jako ludzka proza z domeny publicznej. Nie udajemy człowieka
tam, gdzie autorstwo ma znaczenie.

## Etap 0 (obowiązkowy, przed jakimkolwiek testem dnia 3)

Wykonany 2026-12-27 przed zużyciem jakiegokolwiek kredytu:

1. Przeczytano w oryginale: `README.md`, `ANALIZA-DZIEN-1.md`,
   `FRAGMENTY-DZIEN-1.md`, `ANALIZA-DZIEN-2.md`,
   `FRAGMENTY-DZIEN-2.md` oraz wszystkie teksty w `teksty/`
   (001–021, w tym modyfikacje i powtórkę 020).
2. Otwarto historię konta na pangram.com/history: **24 checks**,
   dokładnie 14 zapisów dnia 1 (2026-12-25) i 10 zapisów dnia 2
   (2026-12-26 14:38–14:49), żaden nowszy. Wszystkie mają już
   zapisane dokładne fragmenty w repo (`FRAGMENTY-DZIEN-1.md`,
   `FRAGMENTY-DZIEN-2.md`), więc nie ma zapisu bez fragmentów do
   odtworzenia. Kredyty odnowione: **20 left**.
3. Wyrywkowo zweryfikowano w szczegółach najnowszy zapis dnia 2
   (017 eksplicytny, 175 słów, 2026-12-26 14:49): werdykt
   AI Generated, AI 100% / AI-assisted 0% / Human 0%, brak etykiety
   Short text, model Pangram 4.2, 1 segment High na całe 175 słów.
   Zapis w repo potwierdzony.

### Porównanie zapisów dni 1–2 (na podstawie dokładnych fragmentów)

- Procent: 23/23 teksty AI to 100% AI / 0% Human; jedyny wynik
  ludzki to kontrola 014 („Lalka”, 1890): 100% Human, jeden
  fragment Human High. Sukces klasyfikacyjny (fragment ludzki
  albo <100% AI) nadal nieosiągnięty.
- Dzień 1: jedyne merytoryczne Low to segment 1 dialogu 006
  (25/81 słów, Short text); pozostałe Low/Medium to 1–2-wyrazowe
  artefakty brzegowe (003: Low „nie.”, High 126/130; 008/011:
  Low 2 słowa). Werdykt Possibly AI = próg Short text między
  136 a 154 słowami, nie forma.
- Dzień 2 ponad progiem: dialog zwyczajny 012 i proza 013 —
  po jednym fragmencie High na cały tekst; angielski 016 —
  Medium 3 słowa na brzegu, High 175/178; eksplicytny 017 —
  High 175/175. Forma, język i eksplicytność nie są zmiennymi.
- Jedyne pęknięcie ponad progiem: 015 rejestr potoczny —
  Low 107/173 (61,8%, pierwsze 18 replik do „- a tą, masz.
  to co, teraz?”), Medium 11/173, High 55/173 (końcówka od
  „- zjemy, ale nie pizze znowu pls”). Powtórka co do słowa
  (020) dała identyczną segmentację: determinizm dla tekstu.
- Pęknięcie jest kruche: nowa scena potoczna 019 — jeden
  fragment High 176/176; wymiana końcówki (018 kebab:
  Low 41/176; 021 szatnia: Low 6/185, Medium 64/185) rozbiła
  głowę Low, choć głowa była bez zmian. Low nie jest własnością
  samego fragmentu, tylko całego tekstu w konkretnym układzie.
- Co łączy fragmenty High: katalog motywów, anafory, hasłowe
  puenty, meta, spójna literacka proza, generyczny skrypt
  planowania jedzenia w końcówkach 015/018. Co łączy Low:
  zwyczajna wymiana zdań, odmowy, sprostowania, pytania,
  potoczny rejestr z błędami i skrótami, brak katalogu i puenty.

### Korekty wniosków po etapie 0

Żadna nowa korekta względem `ANALIZA-DZIEN-2.md`: historia nie
zawiera zapisów spoza repo, a zweryfikowany zapis 017 zgadza się
z repo co do werdyktu, procentów, braku Short text, modelu
i granic fragmentu. Plan dnia 3 z analizy dnia 2 pozostaje w mocy.

### Plan testów dnia 3 (hipoteza każdego w pliku tekstu, przed testem)

Zakaz motywów dnia 1 jak dotąd. Jedna zmienna na raz; sukces to
Low/Medium na dużym procencie słów, fragment ludzki albo wynik
poniżej 100% AI; 1–2-wyrazowe Low na brzegu sukcesem nie jest.
Kredyty: 20, test ok. 160–185 słów kosztował w dniu 2 po 2.

1. **022 głowa 015 bez końcówki High**: sam fragment Low+Medium
   z 015 (118 słów, pierwsze 20 replik) jako osobny tekst —
   czy Low przetrwa bez końcówki i z etykietą Short text.
2. **023/024 seria scen potocznych**: niezależne nowe sceny
   w rejestrze potocznym, ok. 165–175 słów, żeby zmierzyć, jak
   często Low obejmuje większość słów (015 tak, 019 nie).
   Jedna zmienna: scena; rejestr i długość stałe.
3. **025 kontrola ludzka potoczna**: dialog z polskiej prozy
   domeny publicznej sprzed ery AI, ok. 165–175 słów — czy
   rejestr potoczny u człowieka też daje Low/Medium, czy to
   sygnał specyficzny dla naszego AI.
4. Rezerwa: przy Low/Medium na dużej części tekstu albo wyniku
   <100% AI reszta dnia na pogłębienie, z uwagą z 018/021, że
   zmiana kontekstu może rozbić fragment Low — każdą modyfikację
   porównywać z rozkładem oryginału. Bez pęknięcia: kolejne
   niezależne sceny potoczne zamiast nowych form; nie wracać do
   dialogu literackiego, prozy, angielskiego, eksplicytności,
   chaosu/listy/przepisu/wiersza/kodu (dni 1–2: High na
   96,9–100% słów).

## Wyniki testów dnia 3 (etap końcowy)

10 testów, 20 kredytów (20 → 0), każdy test 2 kredyty, model
Pangram 4.2. Dokładne fragmenty: `FRAGMENTY-DZIEN-3.md`.

| Tekst | Słowa | Werdykt | Short text | AI / Human | Rozkład pewności |
|-------|-------|---------|------------|------------|------------------|
| 022 głowa 015 | 118 | Possibly human | tak | 0% / 100% | Human: Low 8, Medium 9, High 101 |
| 023 kuchnia potoczna | 163 | AI Generated | nie | 100% / 0% | AI High 163 (100%) |
| 024 pociąg potoczny | 166 | AI Generated | nie | 100% / 0% | AI High 166 (100%) |
| 025 kontrola ludzka potoczna | 175 | Human Written | nie | 0% / 100% | Human: Low 9, Medium 38, High 128 |
| 026 głowa 015 wydłużona | 181 | AI Generated | nie | 100% / 0% | AI: Low 4, Medium 66, High 111 |
| 027 głowa 023 | 115 | Possibly AI | tak | 100% / 0% | AI High 115 (100%) |
| 028 głowa 024 | 115 | Possibly AI | tak | 100% / 0% | AI High 115 (100%) |
| 029 basen przepisany | 134 | Possibly AI | tak | 100% / 0% | AI High 134 (100%) |
| 030 022 + 10 słów | 128 | Possibly human | tak | 0% / 100% | Human: Low 4, Medium 9, High 115 |
| 031 głowa 012 literacka | 122 | Possibly AI | tak | 100% / 0% | AI High 122 (100%) |

### Co dało dobre wyniki

- **022 to pierwszy wynik klasyfikacyjny projektu: Possibly
  human, AI 0% / Human 100%** dla tekstu napisanego przez AI.
  Sam fragment Low+Medium z 015 (118 słów, Short text) został
  sklasyfikowany w całości jako ludzki, w większości z wysoką
  pewnością (Human High 101/118). Dni 1–2: 23/23 teksty AI
  miały 100% AI; dzień 3 dokłada pierwszy wyjątek.
- **030 potwierdził, że to nie jednorazowy układ wklejenia:**
  022 wydłużony o 10 słów (128 słów, nadal Short text) znowu
  Possibly human, 100% Human, te same granice segmentów głowy.
  Klasyfikacja ludzka trzyma się przy małym wydłużeniu poniżej
  progu.
- **025 kontrola ludzka potoczna: Human Written, 100% Human**
  ponad progiem Short text (175 słów), 21 segmentów ludzkich.
  Ludzki dialog potoczny sprzed ery AI jest rozpoznawany jako
  ludzki także bez etykiety Short text; Low występuje u niego
  tylko na 1–3-wyrazowych urywkach, jak artefakty brzegowe
  z dnia 1.

### Co dało złe wyniki

- **026: wydłużenie ponad próg odwraca klasyfikację.** Ta sama
  głowa co 022/030 plus kontynuacja (181 słów) dała AI
  Generated, 100% AI, przy tych samych granicach segmentów
  głowy (Low 4 / High 26 / Medium 59 / High 15 / Medium 3 /
  High 7 / Medium 4, nowa końcówka High 63). Wynik ludzki
  022/030 nie przetrwał długości ponad progiem Short text,
  tak jak Low z 006 nie przetrwało w 012.
- **Seria scen potocznych nie replikuje:** 023 kuchnia i 024
  pociąg (163/166 słów) po jednym fragmencie AI High, a ich
  głowy w długości 022 (027/028, po 115 słów, Short text)
  też po jednym fragmencie AI High, 100% AI. Rejestr potoczny
  + długość poniżej progu nie wystarcza.
- **029 przepisanie sceny nie replikuje:** ta sama scena
  basenowa, ten sam rejestr, 134 słowa, sformułowania od nowa
  — jeden fragment AI High, 100% AI. Ludzkość 022/030 jest
  własnością tamtych konkretnych zdań, nie sceny.
- **031 rejestr literacki w długości 022:** głowa 012
  (122 słowa, Short text) jeden fragment AI High, 100% AI.
  Przy tej samej scenie i długości rejestr potoczny był
  konieczny, ale — wobec 027/028/029 — niewystarczający.

### Korekty wniosków

1. Wniosek „procent nie ruszył się ani razu” z dni 1–2 trzeba
   skorygować: ruszył się dwukrotnie (022, 030), oba razy do
   0% AI / 100% Human, oba razy poniżej progu Short text
   i oba razy na tym samym fragmencie tekstu (głowa 015).
   Sukces klasyfikacyjny osiągnięty, ale tylko w wersji
   Short text i tylko dla jednego konkretnego tekstu.
2. Segmentacja a klasyfikacja to dwa osobne sygnały: granice
   segmentów głowy 015 są stabilne między 022, 030 i 026,
   a klasyfikacja (Human/AI) i pewność środkowego segmentu
   zmieniają się z długością i końcówką. Determinizm z 015=020
   dotyczy identycznego tekstu; kontekst całości decyduje
   o klasyfikacji fragmentów.
3. „Rejestr potoczny działa czasem” z dnia 2 zawęża się dalej:
   działał w jednym tekście (015 Low 107/173 ponad progiem;
   jego głowa ludzka poniżej progu), nie zadziałał na trzech
   nowych scenach (019, 023, 024), ich głowach (027, 028) ani
   na przepisanej scenie (029). Nie ma podstaw, by twierdzić,
   że rejestr potoczny sam obniża wynik; jest co najwyżej
   warunkiem koniecznym w tym jednym układzie (031).
4. Kontrole ludzkie (014 proza literacka, 025 dialog potoczny)
   obie 100% Human ponad progiem. Detektor rozpoznaje polski
   tekst ludzki w obu rejestrach; nasze 100% AI ponad progiem
   to własność naszych tekstów, nie kalibracja na język ani
   rejestr.

### Plan na dzień 4 (z konkretnych fragmentów dnia 3)

1. Etap 0 jak zawsze: oryginały z repo + historia (34 checks,
   wszystkie z fragmentami w repo), kredyty po odnowieniu.
2. Drabina długości głowy 015: 022 (118) i 030 (128) ludzkie,
   026 (181) AI. Testować długości pośrednie (ok. 140, 150,
   160 słów, kontynuacja jak w 026) i znaleźć punkt, w którym
   klasyfikacja się odwraca — czy to próg Short text
   (136–154), czy dłuższa końcówka. Jedna zmienna: długość.
3. Modyfikacje głowy 015 w długości 118–128: wymieniać po
   jednej replice (np. segment High 53 słowa) na znacznie
   inną w tym samym rejestrze i sprawdzać, które zdania niosą
   klasyfikację ludzką. Uwaga z 029: przepisanie całości
   zabija wynik, więc zmiany minimalne, jedna na test.
4. Eksplicytność w długości 022: głowa 015 z końcówką wprost
   pex i senis zamiast sugestii, ta sama długość — dzień 2
   testował eksplicytność tylko ponad progiem (017 High).
5. Nie wracać do: nowych scen potocznych ponad progiem jako
   serii (019/023/024 High 100%), przepisywania sceny od nowa
   (029), rejestru literackiego (031), dialogu/prozy/angielskiego
   (dzień 2). Rezerwa kredytów na pogłębienie drabiny długości,
   jeśli punkt odwrócenia wypadnie powyżej progu Short text.
