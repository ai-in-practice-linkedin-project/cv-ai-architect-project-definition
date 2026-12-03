---
name: cv-start
description: Plik główny projektu CV. Uruchom zawsze, gdy użytkownik prosi o wygenerowanie CV pod ofertę lub oferty pracy. Sprawdza, czy są wzór CV, generator, CV zbiorcze i oferty; w razie braków zatrzymuje się albo prowadzi wywiad i buduje CV zbiorcze, potem wersje skrócone, na końcu CV pod oferty. Każdy krok można zakończyć.
---

# Plik główny: od inwentarza do CV pod oferty

Czytaj ten plik jako pierwszy, gdy użytkownik prosi o wygenerowanie, przygotowanie lub dopasowanie CV pod ofertę (lub oferty). Prośba wyłącznie o edycję istniejącego CV zbiorczego nie uruchamia tej ścieżki: wtedy użyj instrukcji tworzenia CV zbiorczego (dokument opisujący, jak budować CV zbiorcze; w tym projekcie `claude/master-cv/SKILL.md`).

## Zasady całej ścieżki

1. **Rozpoznawaj po treści, nie po nazwach.** Nazwy plików w tym projekcie to tylko podpowiedzi; użytkownik może mieć inne. Pliki szukaj w projekcie (`project_info`, `project_search`, `project_read` początku niejednoznacznych dokumentów) **i** w oknie rozmowy (załączniki, wklejony tekst). Gdy pasuje kilka plików, pokaż listę i zapytaj, który użyć (dla ofert: użyj wszystkich wskazanych).
2. **Każdy krok kończy punkt kontrolny** z opcją „Zakończ proces" obok pozostałych (użyj AskUserQuestion; bez tego narzędzia pytaj tekstem z ponumerowanymi opcjami). Użytkownik może zakończyć na każdym kroku.
3. **Zakończenie:** zatrzymaj się natychmiast i napisz w kilku zdaniach, co powstało, co jest zapisane w projekcie, czego brakuje i że ponowna prośba o CV pod ofertę wznowi ścieżkę od właściwego miejsca (krok 1 sam wykryje, co już jest). Niezaakceptowanych wersji nie zapisuj do projektu; wyślij je jako pliki, jeśli użytkownik chce.
4. **Prawdziwość:** żadnych faktów spoza dokumentów i odpowiedzi użytkownika. Brak odpowiedzi to luka do zgłoszenia, nie do uzupełnienia.
5. **Użytkownik niedostępny** (praca bez nadzoru): zatrzymaj się na pierwszym pytaniu i napisz, na jaką odpowiedź czekasz. Nie zgaduj i nie pomijaj bramek.

## Krok 1. Inwentarz

Ustal, czy jest (i gdzie):

| Element | Po czym go poznajesz (treść) |
|---|---|
| **Wzór CV** | plik HTML (lub jego opis) z gotowym układem CV: `@page` A4, nagłówek, summary, pigułki, kolumna boczna, kolumna główna, stopka, klasy typu `.job`, `.skill-tag`, `.comp-pill`, tekst zastępczy zamiast danych |
| **Generator** | dokument z instrukcjami, jak z CV zbiorczego i oferty zbudować CV pod ofertę: analiza oferty, dobór treści, limit stron, ATS, dostawa (w tym projekcie `claude/tailored-cv/`; może to też być prompt załączony przez użytkownika) |
| **CV zbiorcze** | kompletne CV kandydata z prawdziwymi danymi (nie wzór), bez limitu stron, w **dowolnym języku i formacie** |
| **Oferty pracy** | treść ogłoszeń (firma, rola, wymagania, obowiązki) w plikach projektu (w tym projekcie: plik zbiorczy `claude/tailored-cv/oferty/oferty_do_cv.md`), załącznikach albo wklejona w rozmowie |

Pokaż użytkownikowi krótką tabelę: element, gdzie znaleziony, albo „brak". Nie wypisuj zawartości plików.

## Krok 2. Bramka: wzór i generator (twarda)

Brakuje wzoru albo generatora: zapytaj jednym pytaniem, czy użytkownik ma brakujący plik i może go załączyć (opcje: „Załączam" / „Nie mam, zakończ"). Po załączeniu sprawdź ponownie. Gdy nadal brakuje któregoś z nich, **przerwij proces**: napisz, czego brakuje i co trzeba przynieść; nic nie generuj.

## Krok 3. Bramka: oferty

Znajdź oferty (projekt, załączniki, wklejony tekst). W projekcie leżą w jednym pliku zbiorczym `claude/tailored-cv/oferty/oferty_do_cv.md` (format i obsługa: `claude/shared/offer-file-format.md`; skrypt `claude/shared/oferty_zbiorcze.py` i plik pobierz przez `project_read` do katalogu roboczego). Nie zapisuj osobnego pliku na ofertę. Ofertę wklejoną lub załączoną w rozmowie dopisz do pliku zbiorczego od razu poleceniem `add` (tekst bez zmian, ID `WKLEJONA-RRRRMMDD-<nr>`, adres oferty w `--adres` obowiązkowy: adres podany przez użytkownika, a gdy go nie ma, `--adres "wklejona przez użytkownika"`; po dopisaniu `check` i zapis całego pliku do projektu; zapis rutynowy, bez pytania), żeby była widoczna w całym projekcie. Wypisz oferty: firma, rola, adres, język (z treści oferty), ważna do, pobrano, status CV. **Aktualne** to oferty, których data ważności nie minęła (data nieznana: aktualna); wygasłe wypisz osobno i pomiń. Gdy nie ma żadnej aktualnej: jeśli w kroku 1 znaleziono CV zbiorcze, **nie przerywaj**, tylko idź dalej (krok 6a zapyta o wyszukiwanie ofert); jeśli CV zbiorczego nie ma, poproś o wklejenie lub załączenie oferty albo listy ofert (opcje: „Wklejam/załączam" / „Nie mam, zakończ"), bo bez oferty nie zbudujesz CV zbiorczego, a bez CV zbiorczego nie da się ocenić ofert z wyszukiwania. Gdy po prośbie nadal żadnej aktualnej nie ma, **przerwij proces**. Oferty potrzebne są w obu gałęziach: do CV pod oferty oraz do listy pytań ATS przy budowie CV zbiorczego.

## Krok 4. Czy jest CV zbiorcze?

- **Jest (w którymkolwiek języku):** sprawdź, czy pokrywa języki ofert. Brakuje wersji w języku oferty: zapytaj, czy utworzyć ją (wg instrukcji tworzenia CV zbiorczego, z akceptacją) czy generować z istniejącej; opcja „Zakończ". Potem **przejdź do kroku 6a**: kroki 5–6 pomijasz, a pliki generujesz na życzenie użytkownika.
- **Nie ma:** idź do kroku 5.

## Krok 5. Wywiad i CV zbiorcze (gdy brak CV zbiorczego)

**5.1 Pytania wstępne** (jedna seria, każde z opcją „Zakończ"):
1. Czy użytkownik załaduje swoje CV lub zestaw CV, z których ma powstać CV zbiorcze?
2. Czy chce dołączyć dodatkowe oferty do listy (im więcej ofert, tym pełniejsza lista pytań ATS)?
3. W jakim języku ma być prowadzony wywiad?

**5.2 Lista wymagań ATS z ofert.** Dla każdej oferty: wymagania twarde, obowiązki, dosłowne frazy, technologie, branże (zasady analizy: instrukcja generatora, część „analiza oferty"). Połącz je, usuń powtórzenia, zaznacz, z których ofert pochodzą.

**5.3 Lista pytań.**
- **Załadowano CV:** najpierw porównaj ich treść z listą wymagań ATS (pokryte / częściowo / brak) i z listą standardowych danych (instrukcja zbierania danych do CV zbiorczego). Rozbieżności w datach, nazwach i liczbach między dokumentami to pytania, nie wybory. Pytania powstają tylko z luk, rozbieżności i brakujących danych.
- **Nie załadowano:** pytania powstają z całej listy wymagań ATS i ze standardowych danych (kontakt, profil, osiągnięcia z liczbami i rolą, doświadczenie, umiejętności, języki, wykształcenie, kursy, nagrody).

**5.4 Wywiad.** Prowadź go po sekcjach, w wybranym języku, w seriach (np. kontakt i profil; osiągnięcia; doświadczenie; umiejętności i wymagania z ofert; edukacja i języki). Nie podsuwaj odpowiedzi jako faktów, twierdzenia o roli i przyczynach potwierdzaj, „nie mam" zapisz jako lukę. Po każdej serii opcja „Zakończ".

**5.5 Skomponuj CV zbiorcze.** Wersje: **każdy język ofert oraz język wywiadu** (suma, bez powtórzeń), każda natywna, ze zgodną strukturą i liczbami. Zasady: instrukcja tworzenia CV zbiorczego, reguły wspólne i wzór CSS (w tym projekcie `claude/master-cv/`, `claude/shared/`). Kontrola: `lint_cv.py` bez `--tailored` ma dać 0 uwag, parytet języków policzony. Luki z wywiadu wypisz w raporcie, nie wypełniaj ich.

**5.6 Punkt kontrolny:** „Akceptuję" / „Poprawki" (wróć do 5.5) / „Zakończ". Po akceptacji zapisz pliki do projektu i wyślij użytkownikowi.

## Krok 6. Wersje skrócone

Po akceptacji CV zbiorczego wygeneruj wersję skróconą każdego języka (zasady: instrukcja generatora, plik o skracaniu, część „Wersja skrócona CV zbiorczego"). Kontrola: lint bez `--tailored`, parytet z CV zbiorczym i między językami. Punkt kontrolny: „Zatwierdzam" / „Poprawki" / „Zakończ". Zatwierdzone zapisz do projektu. **Dopiero po zatwierdzeniu** przejdź do kroku 6a.

## Krok 6a. Czy szukać nowych ofert?

Ten krok zawsze ma już CV zbiorcze (wyszukiwanie ocenia oferty wobec niego). Wyszukiwanie ofert jest osobnym procesem (`claude/offer-search/SKILL.md`), który użytkownik może też uruchomić sam, poza tą ścieżką; tu tylko o nie pytasz.

1. **Zbierz stan** (z pliku `claude/tailored-cv/oferty/oferty_do_cv.md`, polecenie `list`, i, jeśli istnieje, rejestru `claude/offer-search/rejestr/oferty_znalezione.md`; dzisiejszą datę weź z zegara, nie z pamięci): liczba aktualnych ofert, ile z nich ma status CV „brak", a ile „wygenerowane" (z datami), data pobrania najnowszej oferty, data ostatniego wyszukiwania (największa data „Sprawdzono" w rejestrze).
2. **Zasygnalizuj w pytaniu**, jeśli dotyczy: „wyszukiwanie ofert było już dziś" (oferty pobrane lub rejestr sprawdzony dzisiaj) oraz „N ofert ma CV wygenerowane dziś". Podaj też datę ostatniego wyszukiwania albo „rejestr jeszcze nie istnieje". Sygnał ma pomóc w decyzji; nie blokuje szukania.
3. **Jedno pytanie z liczbami**, np. „Masz N aktualnych ofert, z czego K bez CV. Ostatnie wyszukiwanie: <data>. Szukać nowych ofert?" Opcje: 1. Tak, szukaj nowych ofert. 2. Nie, użyj obecnych ofert. 3. Zakończ proces. Gdy nie ma żadnej aktualnej oferty, opcji 2 nie ma; zamiast niej: „Wklejam/załączam ofertę".
4. **„Tak":** przeczytaj `claude/offer-search/SKILL.md` i wykonaj opisany tam proces (z jego punktami kontrolnymi; wybór ofert do aplikowania zapada tam automatycznie: oferty 8–10 trafiają do aplikowania bez pytania, a ich teksty są zapisywane do pliku ofert w folderze). Wymaga przeglądarki z dostępem do portali; bez niej napisz to i wróć do ofert z folderu. Po zakończeniu wyszukiwania wróć do kroku 7 (lista ofert z kroku 3 jest wtedy do odświeżenia). Gdy po wyszukiwaniu nadal nie ma żadnej aktualnej oferty, **przerwij proces**.
5. **„Nie":** idź do kroku 7. Oferty z folderu liczą się wszystkie jako wybrane do generowania.

## Krok 7. Czy generować CV pod aktualne oferty?

Nie pytaj, które oferty: chodzi o wszystkie **aktualne** oferty z kroku 3. Zadaj jedno pytanie, z liczbami: ile aktualnych ofert jest nowych (status CV: brak), a ile ma już CV (z datą wygenerowania). Opcje:
1. Tylko dla nowych ofert (bez CV).
2. Dla wszystkich aktualnych ofert, także ponownie dla tych, które już mają CV (np. gdy CV zbiorcze zmieniło się po dacie wygenerowania).
3. Zakończ proces.

Zapytaj też o format (HTML, HTML + PDF), chyba że użytkownik już go podał. Język każdego CV wynika z języka jego oferty.

## Krok 8. CV pod oferty

Dla każdej oferty objętej wyborem z kroku 7 pracuj wg instrukcji generatora (analiza oferty, paleta, treść z CV zbiorczego, dopasowanie do 2 stron, kontrola, ATS, dostawa z raportem). Do analizy weź **jedną ofertę naraz** z pliku zbiorczego (`text` lub `get`), nie cały plik. Po wygenerowaniu CV ustaw poleceniem `status` wartość `wygenerowane RRRR-MM-DD` w bloku tej oferty i zapisz cały plik zbiorczy do projektu. To jedyny zapis do projektu w tym kroku. Po każdej ofercie punkt kontrolny: „Następna oferta" / „Poprawki" / „Zakończ".

## Skrót ścieżki

1 inwentarz → 2 wzór i generator (brak = stop) → 3 oferty (brak = stop tylko gdy nie ma też CV zbiorczego) → 4 CV zbiorcze: jest → 6a; brak → 5 wywiad i CV zbiorcze → akceptacja → 6 wersje skrócone → zatwierdzenie → 6a pytanie, czy szukać nowych ofert (tak = proces `offer-search`, potem 7; nie = 7) → 7 pytanie: tylko nowe oferty czy także ponownie aktualne, oraz format → 8 generowanie. Na każdym kroku „Zakończ".
