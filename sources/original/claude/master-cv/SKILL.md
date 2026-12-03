---
name: master-cv
description: Tworzenie i aktualizowanie CV zbiorczych (źródłowych) kandydata w HTML, po jednym na język (PL i EN). Pełna, prawdziwa baza faktów bez limitu stron, z której później powstają CV pod konkretne oferty. Użyj, gdy trzeba zbudować CV zbiorcze od zera, dopisać lub poprawić fakty, zmienić strukturę albo wyrównać PL i EN. Nie służy do dopasowywania CV do oferty (do tego jest tailored-cv).
---

# CV zbiorcze (źródłowe)

CV zbiorcze to jedyne źródło prawdy o kandydacie. Generator CV pod oferty (`tailored-cv/SKILL.md`) bierze z niego wszystkie fakty, nazwy i terminologię. Dlatego to CV ma być **kompletne i dokładne**, a nie krótkie.

**Pliki wyjściowe:** `claude/Source_CV_PL.html` i `claude/Source_CV_EN.html` w Projekcie.

**Czego ten proces nie robi:** nie dopasowuje treści do oferty, nie skraca, nie liczy ATS, nie zmienia palety, nie dzieli pozycji na „Main Achievements" i „Inne zadania", nie wyróżnia tagów. Limitu stron, długości tekstów ani liczby elementów **nie ma**.

## Pliki

| Plik | Do czego |
|---|---|
| `references/data-gathering.md` | co zebrać od kandydata i jak pytać |
| `references/problem-solution.md` | mechanizm „problem → rozwiązanie" w bulletach |
| `../shared/common-rules.md` | prawdziwość, styl zdań, terminologia, struktura bulletu (obowiązuje oba procesy) |
| `../shared/consent-clause.md` | klauzula w stopce |
| `../shared/lint_cv.py` | kontrola automatyczna |
| wzór designu (`Wzor_CV.html`) | CSS i struktura HTML do skopiowania 1:1 |

## Przebieg

1. **Przeczytaj aktualne wersje** obu CV zbiorczych z Projektu (mogły zmienić się od ostatniej rozmowy; nigdy nie edytuj z pamięci). Edycja w Projekcie to odczyt całego pliku i zapis całego pliku w to samo miejsce.
2. **Zbierz i zweryfikuj dane** wg `references/data-gathering.md`. Najpierw wyczerp załączone źródła (stare CV, LinkedIn, listy motywacyjne, notatki), pytaj tylko o brakujące i sprzeczne. Pytania grupuj w jedną listę.
3. **Zapisz treść** wg zasad poniżej i `../shared/common-rules.md`.
4. **Wyrównaj PL i EN:** ta sama struktura, te same punkty i liczby; każdą wersję pisz natywnie, nie słowo w słowo. Zmiana w jednym języku obejmuje drugi.
5. **Skontroluj** (poniżej), zapisz do Projektu, dostarcz pliki.

Praca bez nadzoru (użytkownik niedostępny, pytanie zablokowałoby pracę): wybierz najbardziej konserwatywną interpretację (mniej, nie więcej), napisz na początku odpowiedzi, jakie założenia przyjęto, i oznacz miejsca do potwierdzenia. Nieodwracalnych decyzji nie podejmuj: przygotuj materiał i zatrzymaj się.

## Zasady CV zbiorczego

**Wzór designu.** Skopiuj blok `<style>` i strukturę HTML wzoru 1:1 (łącznie z paletą). Nie zmieniaj fontów, marginesów ani `@page`. Wzór jest zapisany pod CV pod ofertę: bierzesz z niego CSS, szkielet i układ sekcji, a komentarze o limitach (summary do 5 linijek, Key Achievements 3–5 linii), tagi `highlight` i podział na „Main Achievements and Projects" / „Inne zadania" dotyczą tylko CV pod ofertę i w CV zbiorczym ich nie stosujesz. Układ: pasek instrukcji druku (tylko na ekranie) → header → summary → pasek 5 pigułek → Key Achievements → body (sidebar + kolumna główna) → stopka. Bez ikon i emoji, bez stylów inline, bez nieużywanych klas, `<html lang>` zgodne z językiem pliku.

**Summary.** Bez zaimków osobowych i bez metryk; zdanie otwierające: rola, lata doświadczenia, staż na ostatnim stanowisku wg faktycznego tytułu. Najpierw doświadczenie zawodowe, potem projekty własne i kursy. W tekście ciągłym bez długich myślników. Długość bez limitu.

**Pigułki (5).** Etykieta + podpis (2–3 frazy rozdzielone `·`), bez ikon i bez metryk.

**Key Achievements.** Wszystkie osiągnięcia kandydata, każde w linii `▸ <span class="metric">metryka</span> — opis z własną rolą`; metryka w liczbie. Dla każdej liczby ustal, co mierzy, w jakim okresie, dla jakiego zakresu, względem czego i jaka była rola kandydata. Podstawy wyliczenia (względem czego, na podstawie czego) ustalasz do rozmowy, ale **nie wpisujesz ich do CV** (`../shared/common-rules.md`, część 4). Metryki powtarzają się też w bulletach doświadczenia (to źródło pełnej informacji). Key Achievements nie mają części „problem".

**Sidebar.** Jedna sekcja Skills (PL: „Umiejętności") ze wszystkimi grupami tagów, potem Courses & Certifications, Honors & Awards, Languages, Education. Każdy tag raz, w grupie tematycznej, bez tagów wyróżnionych (`highlight`: nie ma oferty). Kolejność w grupie: praktyka zawodowa, narzędzia z projektów własnych i kursów, na końcu „(conceptual)" / „(theory)". Nazwa grupy opisuje zawartość i nie jest identyczna z pierwszym tagiem. Honors od najnowszych, nazwy dokładnie jak w źródle danego języka, zapis „Nazwa, firma (rok): za co". Languages: słowa lub skala wskazana przez kandydata (nie zawyżaj). Education od najnowszego ukończonego, program wymiany po stopniu, w trakcie którego się odbył.

**Experience.**
- Pozycje odwrotnie chronologicznie, potem blok zbiorczy wcześniejszych ról (jedna linia na rolę: `<strong>Stanowisko – Firma (lata):</strong> zakres`).
- Projekty własne w osobnej sekcji po całym doświadczeniu zawodowym, ze statusem w toku / zakończony.
- Pozycje główne mają pełną listę bulletów bez podziału na podnagłówki „Main Achievements" i „Inne zadania" (powstaje dopiero w CV pod ofertę). Dozwolony jest `li.group-head` jako nagłówek grupy bulletów.
- Dla każdej pozycji: stanowisko, firma, miasto, daty (MM.RRRR–MM.RRRR, datę zakończenia potwierdź, nie zakładaj „present"), forma współpracy, tryb pracy i miejsce, jeśli różni się od siedziby firmy.
- Struktura bulletu, ostatnia linia „Technologies" i styl: `../shared/common-rules.md`.

**Problem → rozwiązanie.** Przy każdym punkcie, który naprawdę ma problem (także w rolach pobocznych, wcześniejszych i projektach własnych); zasady w `references/problem-solution.md`. Punkt, który podaje sam fakt, zostaje „Etykieta: rozwiązanie".

**Język.** Każda wersja natywna. Nie mieszaj języków poza wyjątkami: klauzula zgody; tag roli w nagłówku w zapisie źródłowym; terminy techniczne i nazwy własne zapisane po angielsku; oryginalne tytuły kursów.

**Stopka.** Pełna klauzula: `../shared/consent-clause.md`.

## Kontrola przed oddaniem i po każdej edycji

1. **Parser HTML:** wszystkie znaczniki sparowane.
2. **`python3 -I ../shared/lint_cv.py CV.html --parity DRUGI.html`** (bez `--tailored`): struktura, parytet PL/EN, forma fraz problemu, strefy zakazane dla `.prob`. Skrypt zgłasza, Ty decydujesz.
3. **Różnica tekstu widocznego** przed i po zmianie: zmiana formy nie może zmienić treści; zmiana treści ma być dokładnie tą, o którą prosił użytkownik. Zmiany spoza polecenia opisz i zapytaj.
4. **Parytet policzony:** liczba tagów, grup, sekcji, bulletów, pozycji, metryk i `class="prob"` taka sama w PL i EN.
5. **Render do PDF** (Chromium, `media: print`, tło włączone) tylko po to, by sprawdzić, że nic nie jest ucięte, a nagłówki pozycji nie zostają same na dole strony. Liczba stron jest dowolna.

## Co CV zbiorcze gwarantuje generatorowi CV pod oferty

Fakty prawdziwe i kompletne; nazwy własne i terminologia ustalone osobno dla PL i EN; każdy punkt z etykietą `.kw` z dwukropkiem; metryki w `.metric`; problemy w `<em class="prob">` tuż po etykiecie, zakończone średnikiem; linia „Technologies" spójna z tagami; oznaczenia rzetelności przy technologiach teoretycznych; identyczna struktura PL i EN.
