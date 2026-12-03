---
name: offer-search
description: Wyszukiwanie, przesiew i ocena ofert pracy na czterech portalach (Bulldogjob, Pracuj.pl, Rocket Jobs, Just Join IT) wobec CV zbiorczego kandydata, z rejestrem ofert znalezionych i wybranych. Użyj, gdy użytkownik prosi o znalezienie, zebranie, sprawdzenie lub ocenę ofert pracy albo o odświeżenie listy ofert. Wynik to raporty ofert 8–10, 6–7, odrzuconych i kompletności oraz pełne teksty ofert wybranych do aplikowania w pliku zbiorczym generatora. Generowanie CV pod oferty robi 00_START.md.
---

# Wyszukiwanie i ocena ofert pracy

Proces zbiera aktualne oferty z internetu, ocenia je wobec faktów z CV zbiorczego, prowadzi rejestr ofert i przygotowuje oferty wybrane do aplikowania. **Kończy się na wpisaniu wybranych ofert do pliku ofert generatora.** CV pod oferty powstają osobno: `../00_START.md` (ścieżka), `../tailored-cv/SKILL.md` (generator).

**Czytaj leniwie.** Na starcie tylko ten plik. Resztę pobieraj w fazie, która jej używa, każdy plik raz w runie: faza 0–1 `references/process.md` (część danej fazy), faza 2 `references/search-parameters.md` i `references/state-files.md`, faza 3 `references/rating-reports.md` i `references/rules.md`, faza 4 dokończenie `rating-reports.md`. `references/lessons.md`, `docs/*` i `assets/oferty_obsluzone.md` to archiwum: tylko na prośbę lub przy teście kontrolnym. CV zbiorcze czytaj tylko gdy brak migawki profilu, użytkownik zgłosił zmianę albo CV zbudowano w tej sesji. Portali nie rozpoznawaj od zera: wystarczy tani test z `search-parameters.md`, część 4.

**Wejście:** migawka profilu `rejestr/profil_cv.md` (CV zbiorcze kandydata znajdowane po treści i czytane tylko w trzech przypadkach powyżej; tylko do odczytu), parametry z `references/search-parameters.md`, rejestry z poprzednich runów (`rejestr/`), przeglądarka z dostępem do portali.

**Gdzie proces zapisuje w projekcie** (zapisy rutynowe, stała zgoda użytkownika, tylko tu):
- `claude/offer-search/rejestr/`: `oferty_znalezione.md` (wszystkie znalezione i ocenione oferty, każda z adresem) i `oferty_wybrane.md` (wybrane do aplikowania, z adresem), `profil_cv.md` (migawka profilu z CV zbiorczego, wobec którego oceniono oferty; jest też profilem do oceny, gdy CV zbiorcze nie były czytane od nowa) i `adresy_przetworzone.md` (same adresy wszystkich przetworzonych ofert, do szybkiego odrzucania ofert już widzianych; powstaje z rejestru, nie jest edytowany ręcznie);
- `claude/tailored-cv/oferty/oferty_do_cv.md`: jeden plik zbiorczy z pełnymi tekstami ofert wybranych, wejście dla generatora CV (format i skrypt: `../shared/offer-file-format.md`, `../shared/oferty_zbiorcze.py`). Żadna wersja procesu nie zapisuje osobnego pliku na ofertę.

Nigdzie indziej w projekcie proces niczego nie zapisuje bez wyraźnej zgody. Raporty i pliki robocze wysyła użytkownikowi jako pliki. **Pełne teksty ofert ocenionych na 8-10** zapisuje wyłącznie w katalogu roboczym sesji, w jednym pliku zbiorczym (`oferty_pelne.md`), nie w projekcie; do projektu trafiają tylko oferty wybrane.

**Czego ten proces nie robi:** nie zmienia CV zbiorczych ani innych istniejących dokumentów projektu, nie generuje CV, nie składa aplikacji, nie zakłada kont, nie loguje się za użytkownika, nie rozwiązuje CAPTCHA, nie akceptuje regulaminów.

## Pliki

| Plik | Do czego |
|---|---|
| `references/process.md` | fazy 0–5: co robić w każdym kroku, wynik, punkty kontrolne, przegląd ponowny po zmianie CV zbiorczego, kolejny run (czytaj tylko część danej fazy) |
| `references/search-parameters.md` | parametry (portale, umowa, tryb, poziom), rodziny ról, słowa kluczowe, wskazówki techniczne portali, narzędzia (faza 2) |
| `references/rating-reports.md` | pola odczytu, ocena 1–10 (wagi, limit 7), kategorie powodu, ważność, duplikaty, formaty czterech raportów (fazy 3–4) |
| `references/state-files.md` | pliki stanu runu (`00_stan.md`, `kandydaci.txt`, `oceny.txt`) i rejestry w projekcie |
| `references/rules.md` | wypracowane zasady autora: tryb pracy, wyszukiwanie, ocena, przekazanie do CV (przed fazą 2, części 2–3) |
| `references/lessons.md` | **archiwum**: wnioski z pierwszego runu, znane luki metody, test kontrolny; czytaj tylko przy teście kontrolnym lub na prośbę |
| `assets/oferty_obsluzone.md` | oferty z poprzedniej rundy; zalążek rejestru do czasu jego pierwszego zapisu (potem archiwum) |
| `docs/*` | **archiwum** opisów runów i konceptów; poza ścieżką runu |
| `../shared/offer-file-format.md` | format pliku zbiorczego ofert (sesja i `claude/tailored-cv/oferty/oferty_do_cv.md`) i obsługa skryptem |
| `../shared/oferty_zbiorcze.py` | skrypt: dopisanie, odczyt jednej oferty, kontrola, status, usunięcie, kopiowanie |
| `../shared/common-rules.md` | prawdziwość, styl, terminologia (przy CV; tu przy raportach tylko część 1) |

## Przebieg (skrót)

| Faza | Co | Wynik |
|---|---|---|
| 0 | Przygotowanie: ścieżki CV zbiorczego znalezione po treści (treści nie czytaj bez warunku z początku tego pliku), rejestry, data z zegara, przeglądarka, sprzątanie wygasłych plików ofert | `00_stan.md` |
| 1 | Profil dopasowania: kopia migawki `profil_cv.md`; z CV zbiorczych tylko gdy brak migawki, zmianę zgłosił użytkownik albo CV zbudowano w tej sesji (wtedy porównanie z migawką) | `profil_dopasowania.md` |
| 2 | Etap 1: założenia portali z `search-parameters.md` po tanim teście (rozpoznanie od nowa tylko portalu, który test odrzucił), przesiew list ofert na czterech portalach, adres przy każdym kandydacie | `kandydaci.txt` |
| 3 | Etap 2: jeden pełny odczyt każdego kandydata, ważność ze strony, ocena 1–10 z żywego tekstu (także wymagany język), tekst ofert 8–10 do pliku zbiorczego; **przegląd ponowny** ofert z rejestru, gdy CV zbiorcze się zmieniło | `oceny.txt`, `oferty_pelne.md` |
| 4 | Raporty, zapis rejestru, migawki profilu (tylko gdy się zmienił), jedna lista pytań i informacji, automatyczny wybór ofert 8–10 do aplikowania | cztery raporty, rejestr |
| 5 | Wybrane oferty: bloki w pliku ofert generatora, rejestr `oferty_wybrane.md` | `claude/tailored-cv/oferty/oferty_do_cv.md` |

Szczegóły i punkty kontrolne: `references/process.md`.

## Zasady twarde (pełny zestaw: `references/rules.md`)

- **Prawda:** oceniaj wyłącznie wobec faktów z profilu (migawka lub aktualne CV zbiorcze). Wymaganie bez pokrycia to luka w raporcie, nie powód do dopisywania czegokolwiek.
- **CV zbiorcze znajdź po treści, nie po nazwie pliku** (jak w `../00_START.md`), w projekcie i w rozmowie. Zapisz w `00_stan.md`, który plik przyjęto i czy będzie czytany od nowa. **Treść CV zbiorczych czytaj tylko w trzech przypadkach** (brak migawki, zgłoszenie zmiany przez użytkownika, CV zbudowane w tej sesji); w pozostałych profilem jest migawka `rejestr/profil_cv.md`. Zmianę CV zbiorczego wykrywaj porównaniem profilu z zapisaną migawką po ponownym odczycie, nie datą dokumentu (`created_at` w projekcie to data utworzenia, nie ostatniej zmiany).
- **Oferty i listy czytaj na żywo w wbudowanej przeglądarce aplikacji Claude**, jako tekst. Wyszukiwarka internetowa (WebSearch) i pobieranie stron (WebFetch) są zakazane w całym procesie, także do szukania kandydatów: zwracają stare, wygasłe snapshoty. Zewnętrzne przeglądarki (np. Chrome) są zabronione. Bez wbudowanej przeglądarki powiedz to i zatrzymaj fazy 2–3.
- **Dwa etapy:** przesiew list, potem pełny odczyt. Ocena powstaje po jednym pełnym odczycie, z żywego tekstu strony; ocena z fragmentu listy to słabszy dowód (grupa B).
- **Ważność z metadanych strony oferty**, nie z odliczania na liście. Oferta wygasła ma status „wygasła".
- **Oferty z rejestru nie są oceniane od nowa bez powodu** (tylko ważność; nowa treść to nowa oferta). Powodem jest zmiana CV zbiorczego: wtedy przegląd ponowny, także ofert odrzuconych z powodu luki.
- **Adres przy każdej ofercie:** wszędzie, gdzie zapisujesz coś o konkretnej ofercie (kandydaci, linie ocen, pliki ofert, rejestry, raporty), zapisuj jej adres (URL); oferty znane rozpoznajesz po znormalizowanym adresie. Wyjątek: odrzucenia jednoznaczne z pól listy (poziom, tryb i miejsce, USA) są tylko w licznikach (`references/rules.md`, 2.11).
- **Stan trzymaj w plikach**, nie w pamięci rozmowy; po każdej fazie zapisz wynik i dopiero idź dalej.
- **Nie twierdź, że coś sprawdziłeś, jeśli nie uruchomiłeś sprawdzenia.** Liczby w raportach wynikają z policzenia w plikach.
- **Nie aplikuj.** Logowanie na portalach wykonuje użytkownik.

## Punkty kontrolne

Każdy krok kończy punkt kontrolny z opcją „Zakończ proces" (jak w `../00_START.md`; użyj AskUserQuestion, a bez niego ponumerowanych opcji w tekście). Po fazach 0–4 to komunikat statusowy bez czekania (praca trwa, użytkownik może przerwać w każdej chwili); po fazie 4 oferty 8–10 idą do aplikowania automatycznie, bez pytania o wybór (duplikaty wg reguły z `references/process.md`, część 7.2), a oferty 6–7 użytkownik może dodać po runie na prośbę. Praca bez nadzoru: nie czekaj, wybierz najbardziej konserwatywną interpretację (mniej, nie więcej), zapisz założenia na początku raportu; decyzji nieodwracalnych nie podejmuj.

## Jak używać

W rozmowie w Projekcie napisz np. „znajdź oferty pracy", „odśwież listę ofert" albo „oceń te oferty" (z załączonymi ofertami). Jeśli CV zbiorcze zmieniło się od ostatniego runu, napisz o tym w prośbie; inaczej proces użyje zapisanej migawki profilu. Wynik: cztery raporty jako pliki, jedna lista pytań i informacji, a teksty ofert 8–10 (wybranych automatycznie do aplikowania) w pliku ofert generatora. Oferty 6–7 można dodać po runie na prośbę (otwierane na żywo pod adresem z rejestru). CV pod te oferty powstają po prośbie o CV (`../00_START.md`, krok 7 zapyta tylko, czy generować dla nowych, czy też ponownie dla aktualnych).

Proces można uruchomić samodzielnie (jak wyżej) albo z `../00_START.md`, krok 6a: ścieżka CV pyta wtedy, czy szukać nowych ofert, i sygnalizuje, że wyszukiwanie lub CV były już dziś. Po fazie 5 wróć wtedy do kroku 7 `../00_START.md`.
