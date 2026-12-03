---
name: tailored-cv
description: Generowanie ATS-friendly CV pod konkretną ofertę pracy (HTML, a na życzenie PDF, maks. 2 strony A4) na bazie CV zbiorczego kandydata i wzoru designu. Użyj, gdy użytkownik wkleja ofertę i prosi o CV pod nią. Fakty bierze wyłącznie z CV zbiorczego; do tworzenia i poprawiania samego CV zbiorczego służy master-cv.
---

# CV pod ofertę

Z CV zbiorczego (`claude/Source_CV_PL.html`, `claude/Source_CV_EN.html`) powstaje jedno CV **pod konkretną ofertę**: wybrane, skrócone i dopasowane, w designie wzoru, w limicie **2 stron A4**. Limity długości i reguły skracania (`references/shortening.md`, część 1) dotyczą wyłącznie tego procesu.

**Wejście:** treść oferty, CV zbiorcze w Projekcie, wzór designu (HTML). Brak CV zbiorczego: najpierw uruchom `master-cv/SKILL.md`, bo to CV pod ofertę nie zbiera faktów.

**Zasada nadrzędna:** fakty, liczby, daty, nazwy i terminologia pochodzą z CV zbiorczego danego języka. Tu nic nie dopisujesz i o nic, co master już zawiera, nie pytasz. Pytasz tylko o to, czego w nim brakuje (np. wymaganie z oferty, które kandydat mógł spełniać).

## Pliki

| Plik | Do czego |
|---|---|
| `Wzor_CV.html` (w Projekcie) | ostateczny wzór designu: CSS i struktura HTML do skopiowania 1:1 |
| `references/content.md` | analiza oferty, summary, pigułki, Key Achievements, sidebar, doświadczenie, język |
| `references/shortening.md` | limity długości (jak w pierwszej wersji generatora), kolejność działań, skracanie zapisu i wybór treści (`claude/Source_CV_*_short.html` jako przykłady) |
| `references/design-colors.md` | korekty wzoru, szkielet, paleta pod firmę z oferty, kontrast |
| `references/qa-ats.md` | kontrola techniczna, scoring ATS, checklista |
| `references/delivery.md` | nazwa pliku, druk do PDF, zasady pracy w rozmowie |
| `references/conflicts.md` | typowe pozorne sprzeczności reguł |
| `scripts/check_pages.py` | strony, zapas, dół kolumn, „sieroty" |
| `scripts/contrast.py` | kontrast WCAG, wyprowadzenie wariantów palety |
| `scripts/ats_score.py`, `assets/phrases.example.json` | scoring ATS z listy fraz oferty |
| `../shared/common-rules.md` | prawdziwość, styl zdań, terminologia, struktura bulletu, korekta po weryfikacji (część 6) |
| `../shared/consent-clause.md` | klauzula w stopce |
| `../shared/lint_cv.py` | kontrola automatyczna (z `--tailored`) |

## Przebieg

1. **Wczytaj całą ofertę** zanim zaczniesz: steruje doborem treści i scoringiem ATS. Ofertę wklejoną w częściach (obowiązki i wymagania osobno) traktuj jako jedną całość; nie pytaj o nią ponownie.
2. **Przeczytaj aktualne CV zbiorcze** z Projektu (obie wersje językowe) i wzór designu.
3. **Przeanalizuj ofertę** (`references/content.md`, część 1): lista wymagań i fraz, ocena prawdziwego pokrycia. Braki, które kandydat mógł pokryć, zbierz w jedną listę pytań (raz).
4. **Dobierz paletę** pod firmę z oferty (`references/design-colors.md`, część 3; `scripts/contrast.py`).
5. **Zbuduj szkielet** z wzoru 1:1 (`references/design-colors.md`, części 1–2).
6. **Napisz treść** z mastera (`references/content.md`, `../shared/common-rules.md`).
7. **Dopasuj do 2 stron** (`references/shortening.md`): zainteresowania pod doświadczenie (jeśli są), skrócenie zapisu bez uszczuplania treści, potem wybór treści. Mierz po każdej rundzie.
8. **Skontroluj** (`references/qa-ats.md`): HTML, PDF, strony, kontrast, ekstrakcja tekstu, lint, parytet PL/EN, scoring ATS. Wynik poniżej 90%: wróć do kroku 6, najwyżej dwa razy (`references/qa-ats.md`, część 2, pkt 4). Uwagi z kontroli zgodności z CV zbiorczym obsłuż wg `../shared/common-rules.md`, część 6 (do dwóch rund korekt).
9. **Dostarcz** (`references/delivery.md`): plik, instrukcja druku, raport (paleta i najniższy kontrast, zmiany wzoru, skrócenia, tabela pokrycia ATS, luki, ryzyka parsowania, uwagi pozostawione z uzasadnieniem i ewentualne otwarte uwagi prawdziwości).

## Zasady twarde

- Prawdziwość ponad dopasowanie: `../shared/common-rules.md`, część 1. Luki wobec oferty zgłaszaj w raporcie, nie zamykaj fikcją. Frazy, które kandydat potwierdzi, dopisz zgodnie z jego opisem.
- Limit 2 stron A4 jest twardy; nie zmniejszaj fontów poniżej wzoru ani marginesów `@page`.
- Nie wprowadzaj zmian poza zakresem polecenia; inne nieprawidłowości opisz i zapytaj.
- Praca bez nadzoru (użytkownik niedostępny): wybierz najbardziej konserwatywną interpretację (mniej, nie więcej), napisz na początku odpowiedzi, jakie założenia przyjęto, i oznacz miejsca do potwierdzenia.

## Jak używać

W rozmowie w Projekcie wklej ofertę i napisz „wygeneruj CV pod tę ofertę" (opcjonalnie: język, PDF). Odpowiedz na ewentualne pytania o brakujące dane. Wynik: plik HTML (i PDF na prośbę) plus raport ATS.
