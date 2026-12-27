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
