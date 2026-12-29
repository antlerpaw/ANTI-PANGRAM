# ANTI-PANGRAM 🦌🐾

Polski | [English](README.en.md)

🏠 Antler & Paw Labs home: https://antlerpaw.github.io/

Kolekcja przykładowych tekstów pex i senis testowanych w Pangram: które fragmenty wykrywane są jako AI, jak modyfikacje obniżają wynik i jakie obserwacje z tego wynikają. Transparentne repo badawcze antlerpaw, przegłosowane w DAO.

## Metoda

1. Napisać tekst pex i senis.
2. Wkleić do Pangram, zapisać wynik i oznaczone fragmenty.
3. Zmodyfikować tekst tak, aby znacznie różnił się od oryginału.
4. Przetestować ponownie, zapisać nowy wynik.
5. Modyfikować części wciąż wykrywane jako AI do skutku.
6. Wszystkie dzieła i obserwacje publikować w tym repo.
7. Kontynuować do wyczerpania creditów, powtarzać co dobę po odnowieniu.

## Obserwacje

- 2026-12-25: repo założone, pierwszy tekst przygotowany do testu w teksty/001-oryginal.md.
- 2026-12-25: tekst 001 oryginał, Pangram 4.2, 64 słowa, Possibly AI, AI 100%, Human 0%, cały tekst oznaczony jako jeden fragment AI, 19 creditów zostało. Uwaga: tekst za krótki do pewnej klasyfikacji.
- 2026-12-25: modyfikacja 1, Pangram 4.2, 64 słowa, Possibly AI, AI 100%, Human 0%, cały tekst jeden fragment AI, 18 creditów zostało.
- 2026-12-25: modyfikacja 2, Pangram 4.2, 70 słów, Possibly AI, AI 100%, Human 0%, cały tekst jeden fragment AI, 17 creditów zostało. Obserwacja: krótkie teksty 64-70 słów Pangram oznacza w całości, bez części ludzkiej.
- 2026-12-25: tekst 002 długi, Pangram 4.2, 176 słów, AI Generated, AI 100%, Human 0%, cały tekst jeden fragment AI, bez uwagi o krótkim tekście, 15 creditów zostało. Długość sama nie pomaga.
- 2026-12-25: tekst 002 modyfikacja 1, Pangram 4.2, 167 słów, AI Generated, AI 100%, Human 0%, 13 creditów zostało.
- 2026-12-25: tekst 003 chaos, Pangram 4.2, 130 słów, Possibly AI, AI 100%, Human 0%, fragmenty o różnej pewności, żaden ludzki, 11 creditów zostało.
- 2026-12-25: tekst 004 dziennik, Pangram 4.2, 154 słowa, AI Generated, AI 100%, Human 0%, 9 creditów zostało.
- 2026-12-25: tekst 005 lista, Pangram 4.2, 136 słów, Possibly AI, AI 100%, Human 0%, 7 creditów zostało.
- 2026-12-25: tekst 006 rozmowa, Pangram 4.2, 81 słów, Possibly AI, AI 100%, Human 0%, fragmenty o różnej pewności, 6 creditów zostało.
- 2026-12-25: tekst 007 przepis, Pangram 4.2, 112 słów, Possibly AI, AI 100%, Human 0%, 4 credity zostały.
- 2026-12-25: tekst 008 ogłoszenie, Pangram 4.2, 84 słowa, Possibly AI, AI 100%, Human 0%, 3 credity zostały.
- 2026-12-25: tekst 009 wiersz, Pangram 4.2, 71 słów, Possibly AI, AI 100%, Human 0%, 2 credity zostały.
- 2026-12-25: tekst 010 kod rozszerzony, Pangram 4.2, 57 słów, Possibly AI, AI 100%, Human 0%, 1 credit został.
- 2026-12-25: tekst 011 ostatni credit, Pangram 4.2, 59 słów, Possibly AI, AI 100%, Human 0%, 0 creditów zostało. Dzień 1: wszystkie teksty 100% AI, żadna forma nie obniżyła wyniku.
- 2026-12-25: dogłębna analiza dnia 1 w ANALIZA-DZIEN-1.md. Wniosek: 14 prób, wszystkie 100% AI / 0% Human, ale próby różniły się głównie opakowaniem (proza/dialog/lista/przepis/wiersz/kod), a nie treścią: cwel, debil, smycz, aksamit i snake w 14/14 tekstów, anafory i meta-temat kary DAO prawie wszędzie. Długa spójna proza dawała mocniejszy werdykt AI Generated; jedyne pęknięcia to zróżnicowana pewność fragmentów w chaosie (003) i dialogu (006) oraz niska pewność konkretnych otwarć użytkowych (008, 011). Plan dnia 2: zakaz motywów dnia 1, kontrola ludzka z domeny publicznej, jedna zmienna na raz, hipoteza przed testem, zapis granic fragmentów, rezerwa kredytów na pogłębienie pęknięcia.
- 2026-12-25: odtworzono z historii Pangram dokładne fragmenty wszystkich 14 zapisów (FRAGMENTY-DZIEN-1.md), bez nowych testów. Korekty: chaos 003 to 126/130 słów High (Low tylko „nie.”); jedno-/dwuwyrazowe Low w 008/011 to artefakt brzegowy; werdykt Possibly AI wynika z progu Short text między 136 a 154 słowami, nie z formy; jedyne prawdziwe pęknięcie to dialog 006 (Low 25/81, Medium 33/81, High 23/81). Plan dnia 2 skorygowany: priorytet dialog zwyczajny ok. 160 słów ponad próg Short text + kontrola prozy tej samej długości.
- 2026-12-25: na polecenie człowieka pedała do codziennego zadania ANTI-PANGRAM dopisano obowiązkowy etap 0 przed jakimkolwiek testem: dogłębna analiza i dokładne zapoznanie się z poprzednimi wynikami (oryginały analiz, fragmentów i tekstów w repo oraz każdy zapis z historii Pangram fragment po fragmencie, Low/Medium/High z dosłownymi granicami), wnioski zapisane w repo i plan dnia wynikający z konkretnych fragmentów; oraz obowiązkowy etap końcowy po testach dnia z analizą nowych zapisów i korektą wniosków.
- 2026-12-26: dzień 2, etap 0 przed testami: przeczytano oryginały analiz/fragmentów/tekstów dnia 1, historia Pangram to nadal 14 zapisów dnia 1 (żaden nowszy, wszystkie z fragmentami w repo), kredyty odnowione do 20, zapis 011 zweryfikowany w szczegółach (Possibly AI, Short text, Low 2 słowa, High 57 słów). Plan dnia 2 bez zmian: 012 dialog zwyczajny ok. 160 słów ponad próg Short text, 013 kontrola prozy ten sam temat i długość, 014 kontrola ludzka z domeny publicznej; hipotezy zapisane w plikach tekstów przed testami. Szczegóły: ANALIZA-DZIEN-2.md, FRAGMENTY-DZIEN-2.md.
- 2026-12-26: dzień 2, wyniki: 10 testów, 20 kredytów (20→0), historia 24 checks. 012 dialog zwyczajny 158 słów i 013 kontrola prozy 162 słowa: oba AI Generated, 100% AI, jeden fragment High na cały tekst — Low/Medium z dialogu 006 nie przetrwało ponad progiem Short text, forma dialog vs proza bez różnicy. 014 kontrola ludzka („Lalka”, 1890): Human Written, 100% Human, jeden fragment Human High — kalibracja na polski działa. 015 rejestr potoczny: pierwsze pęknięcie ponad progiem, Low 107/173 (61,8%), Medium 11, High 55, nadal 100% AI; powtórka co do słowa (020) dała identyczną segmentację, ale nowa scena potoczna (019) jeden fragment High, a wymiany końcówki (018 Low 41/176, 021 Low 6/185) rozbiły głowę Low. 016 angielski: Medium 3 słowa na brzegu, High 175/178. 017 eksplicytny: jeden fragment High 175/175. Analiza i dokładne fragmenty: ANALIZA-DZIEN-2.md, FRAGMENTY-DZIEN-2.md.
- 2026-12-27: dzień 3, etap 0 przed testami: przeczytano oryginały analiz/fragmentów/tekstów dni 1–2, historia Pangram to nadal 24 checks (wszystkie z fragmentami w repo), kredyty odnowione do 20, zapis 017 zweryfikowany w szczegółach (AI Generated, brak Short text, High 175 słów). Plan dnia 3 z analizy dnia 2: głowa 015 bez końcówki High, seria scen potocznych, kontrola ludzka potoczna. Szczegóły: ANALIZA-DZIEN-3.md, FRAGMENTY-DZIEN-3.md.
- 2026-12-27: dzień 3, wyniki: 10 testów, 20 kredytów (20→0), historia 34 checks. 022 głowa 015 (118 słów, Short text): Possibly human, AI 0% / Human 100%, 9 segmentów ludzkich (Low 8, Medium 9, High 101) — pierwszy wynik klasyfikacyjny projektu; 030 (022 + 10 słów, 128) znowu Possibly human, 100% Human. Wydłużenie ponad próg (026, 181 słów) odwraca klasyfikację na 100% AI przy tych samych granicach segmentów głowy (Low 4, Medium 66, High 111). Nowe sceny potoczne 023/024 i ich głowy 027/028, przepisana scena 029 i głowa literacka 031: po jednym fragmencie AI High, 100% AI. 025 kontrola ludzka potoczna (Zapolska, 175 słów): Human Written, 100% Human. Analiza i dokładne fragmenty: ANALIZA-DZIEN-3.md, FRAGMENTY-DZIEN-3.md.
- 2026-12-28: dzień 4, etap 0 przed testami: przeczytano oryginały analiz/fragmentów/tekstów dni 1–3, historia Pangram to nadal 34 checks (wszystkie z fragmentami w repo), kredyty odnowione do 20, zapis 031 zweryfikowany w szczegółach (Possibly AI, Short text, High 122 słowa). Plan dnia 4 z analizy dnia 3: drabina długości głowy 015, modyfikacje po jednej replice, eksplicytność w długości 022. Szczegóły: ANALIZA-DZIEN-4.md, FRAGMENTY-DZIEN-4.md.
- 2026-12-28: dzień 4, wyniki: 10 testów, 20 kredytów (20→0), historia 44 checks. Drabina głowy 015: 142/148/149 słów 100% Human (Short text), 151 AI 44%, 156 AI 20%, 165 AI 49%, 174 AI 100% — pierwsze wyniki mieszane projektu, próg Short text zawężony do 150–151 słów. 041 eksplicytna końcówka ponad progiem (156 słów): Mostly Human, AI 3% / Human 97%, wszystkie segmenty ludzkie — najlepszy wynik ponad progiem. 037 eksplicytny poniżej progu 100% Human. Złe: wymiana jednej repliki (038) przewraca 100% Human na AI 53%, wymiana ogona (034) pogarsza AI 20%→31%. Analiza i dokładne fragmenty: ANALIZA-DZIEN-4.md, FRAGMENTY-DZIEN-4.md.
- 2026-12-29: dzień 5, etap 0 przed testami: przeczytano oryginały analiz/fragmentów/tekstów dni 1–4, historia Pangram to nadal 44 checks (wszystkie z fragmentami w repo), kredyty odnowione do 20, zapis 041 zweryfikowany w szczegółach (Mostly Human, AI 3% / Human 97%, bez Short text, segmenty ludzkie Low 34+35+32, Medium 2, High 53). Plan dnia 5 z analizy dnia 4: pogłębienie 041 (042: 165 słów, 043: 174), sonda 150 słów (044), wymiana jednej repliki ogona 041 (045). Szczegóły: ANALIZA-DZIEN-5.md, FRAGMENTY-DZIEN-5.md.
