# Plik zbiorczy ofert (format i obsługa)

Wspólny format dla dwóch procesów: wyszukiwania ofert (`../offer-search/SKILL.md`) i ścieżki CV (`../00_START.md`, `../tailored-cv/SKILL.md`). **Żadna wersja procesu nie zapisuje osobnego pliku na ofertę.** Pełne teksty ofert leżą w plikach zbiorczych o tym samym formacie:

| Plik | Gdzie | Zawartość |
|---|---|---|
| `oferty_pelne.md` | katalog roboczy sesji (nie projekt) | pełne teksty ofert ocenionych na 8–10 w skanie (faza 3 wyszukiwania); pozostałe przeczytane oferty mają tylko linię w `oceny.txt` (`../offer-search/references/state-files.md`, część 6) |
| `claude/tailored-cv/oferty/oferty_do_cv.md` | projekt | oferty wybrane do aplikowania oraz oferty wklejone lub załączone przez użytkownika; wejście generatora CV. Jedyny plik w tym folderze |

Streszczenia, oceny i rejestry ofert są w `claude/offer-search/rejestr/`; nie mieszaj ich z plikami zbiorczymi.

**Kto zapisuje:** proces wyszukiwania ofert (po wyborze ofert do aplikowania) oraz `00_START.md` (krok 3: oferty wklejone lub załączone w rozmowie; krok 8: `Status CV`). Zapisy do pliku w `claude/tailored-cv/oferty/` są rutynowe: użytkownik udzielił stałej zgody. Zapisy w innych miejscach projektu nadal wymagają wyraźnej zgody.

## Blok oferty

```
=== <ID> | <Firma> | <Tytuł> ===
Portal: <Bulldogjob | Pracuj.pl | Rocket Jobs | Just Join IT | inny | wklejona>
Adres: <URL oferty albo "wklejona przez użytkownika">
Ważna do: DD.MM.RRRR | nieznana
Pobrano: RRRR-MM-DD
Status CV: brak
---
<pełny tekst oferty, bez zmian>
=== KONIEC <ID> ===
```

- **ID** to ID z rejestru (`PRACUJ-<numer>`, `BD-<numer>`, `JJI-<końcówka adresu>`, `RJ-<końcówka adresu>`); oferta wklejona przez użytkownika: `WKLEJONA-RRRRMMDD-<nr>`. ID jest identyczny w pliku zbiorczym sesji, w pliku generatora i w rejestrze.
- `Status CV` ma jedną z dwóch postaci: `brak` albo `wygenerowane RRRR-MM-DD`.
- Język oferty nie jest polem bloku: generator ustala go z tekstu oferty.
- **Adres jest obowiązkowy.** Pole `Adres` nie może być puste: `add` wymaga `--adres`, `check` odrzuca blok z pustym adresem. Adres oferty ze strony zapisuj w postaci znormalizowanej (bez parametrów śledzących i fragmentu, bez końcowego ukośnika, schemat `https`; `../offer-search/references/state-files.md`, część 8). Oferta wklejona lub załączona przez użytkownika: adres podany przez niego, a gdy go nie ma, `wklejona przez użytkownika`.
- Tekst oferty nie może zawierać linii zaczynającej się od `===` (skrypt odmawia dopisania).

## Skrypt `claude/shared/oferty_zbiorcze.py`

Bibliotek zewnętrznych nie wymaga. Pobierz go przez `project_read` do katalogu roboczego i uruchamiaj `python3 -I oferty_zbiorcze.py <polecenie> PLIK ...`.

| Polecenie | Działanie |
|---|---|
| `add PLIK ID --firma F --tytul T --adres URL [--portal P --wazna DD.MM.RRRR --pobrano RRRR-MM-DD]` | dopisuje blok na koniec; tekst oferty ze standardowego wejścia, bez zmian; odmawia przy duplikacie ID, pustym tekście, pustym adresie i linii `===` |
| `get PLIK ID` / `text PLIK ID` | wypisuje jeden blok / sam tekst jednej oferty |
| `list PLIK` | jedna linia na ofertę: ID, firma, tytuł, ważna do, pobrano, status CV, adres |
| `check PLIK` | kontrola struktury: każdy początek ma koniec, ID unikalne, komplet metadanych, niepusty adres, niepusty tekst; kod wyjścia 0 = poprawny |
| `status PLIK ID WARTOŚĆ` | ustawia `Status CV` |
| `remove PLIK ID` | usuwa blok |
| `copy ŹRÓDŁO CEL ID...` | kopiuje bloki bez zmian tekstu (tekst nie przechodzi przez model); pomija ID już w pliku docelowym; w kopii `Status CV: brak` |

## Zasady

1. **Tekst oferty bez zmian i bez streszczania.** Dopisuje wyłącznie skrypt (`add`), kopiuje wyłącznie skrypt (`copy`); model nie przepisuje tekstu, który już jest w pliku. Wejściem `add` jest plik z tekstem strony zapisany przez narzędzie przeglądarki, jeśli takie narzędzie istnieje (tekst nie przechodzi wtedy przez model); w przeciwnym razie tekst wpisuje model, a jego wierność sprawdza próbka po fazie 3 (`../offer-search/references/process.md`, część 5.1). Który tryb obowiązuje w danym runie, zapisuje krok rozpoznania portali (sekcja „ZAŁOŻENIA PORTALI" w `kandydaci.txt`). Generator potrzebuje wymagań, obowiązków i dosłownych fraz (`../tailored-cv/references/content.md`, część 1).
2. **Jedna oferta naraz.** Każda analiza, ocena i generowanie bierze z pliku zbiorczego jedną ofertę (`text` lub `get`), nie cały plik. `project_read` zwraca cały dokument; jeśli plik wrócił w rozmowie, a nie jako plik lokalny, zapisz go w katalogu roboczym i dalej pracuj poleceniami skryptu. Plik w projekcie ma być szczupły (tylko wybrane oferty; wygasłe są usuwane).
3. **Nowa treść to nowa oferta.** Zmian treści ogłoszeń nie śledzimy. Ta sama oferta (to samo ID) nie jest dopisywana drugi raz; oferta pod nowym adresem lub ID jest nową ofertą.
4. **Aktualna** to oferta, której `Ważna do` nie minęła; data `nieznana` oznacza ofertę aktualną.
5. **Status CV aktualizuje wyłącznie `00_START.md`** (krok 8, polecenie `status`), po wygenerowaniu CV. Proces wyszukiwania go nie zmienia.
6. **Usuwanie bloków:** tylko proces wyszukiwania ofert, tylko dla ofert wygasłych i dopiero po wpisaniu oferty do rejestru (`claude/offer-search/rejestr/oferty_znalezione.md`, status „wygasła"). `00_START.md` niczego nie usuwa; wygasłe oferty po prostu pomija (krok 3).
7. **Po każdej zmianie pliku w projekcie:** `check`, potem zapis całego pliku do projektu (`project_write` zastępuje cały dokument). Przy błędzie `check` nie zapisuj.
8. W folderze `claude/tailored-cv/oferty/` nie zapisuj niczego poza plikiem `oferty_do_cv.md`.
