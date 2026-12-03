# Mechanizm „problem → rozwiązanie" w bulletach doświadczenia

Czytaj, gdy w CV zbiorczym pojawiają się elementy `<em class="prob">` albo gdy piszesz bullety doświadczenia. Mechanizm jest częścią CV zbiorczego; generator CV pod oferty tylko zostawia go lub pomija (`tailored-cv/references/content.md`).

## 1. Format

Bullet z `.kw`:
`<li><span class="kw">Etykieta:</span> <em class="prob">Problem</em>; rozwiązanie z <span class="metric">metryką</span>.</li>`

Linia wcześniejszej roli w bloku zbiorczym:
`<strong>Rola – Firma (lata):</strong> <em class="prob">Problem</em>; rozwiązanie`

Klasa CSS: `.prob { font-style: italic; }`.

## 2. Zasady

1. **Tylko prawdziwy problem, od kandydata.** Nie wymyślaj problemów i nie wyprowadzaj ich z opisu rozwiązania. Punkt, który tylko podaje fakt (zakres, rola, stos, współpraca, użytkownicy), zostaje „Etykieta: rozwiązanie" bez problemu. Klasyfikację „problem czy fakt" robisz sam; pytasz kandydata tylko wtedy, gdy punkt opisuje wyraźne rozwiązanie, a źródła milczą o problemie (pytania zbierz w jedną listę).
2. **Forma.** Fraza **z faktyczną treścią**: nazywa konkretny problem (nie ogólnik typu „Problemy z systemem"), tak by czytelnik, widząc rozwiązanie po średniku, rozumiał, jaki problem rozwiązano. Długość nie jest ograniczona. Fraza rzeczownikowa nazywająca **brak, ograniczenie, trudność, ryzyko lub wymuszenie**; bez czasownika osobowego, bez liczb (metryki zostają w rozwiązaniu), bez dwukropka i kropki wewnątrz, bez powtarzania tego, co mówi rozwiązanie. Pierwsza litera wielka; po średniku rozwiązanie zaczyna się małą literą i trzyma styl zdań (EN czasownik, PL rzeczownik odczasownikowy). Dwa problemy rozdziel przecinkiem.
   - EN: `Undocumented DB structure; analyzed legacy databases…` · `Unavailable desktop application; built an online multi-user application…`
   - PL: `Nieudokumentowana struktura baz danych; analiza starszych baz…` · `Niedostępna aplikacja stacjonarna; budowa aplikacji online…`
   - Źle: czasownik osobowy („…its employee resigned"), neutralna etykieta („Odłączony system francuski"), opis rozwiązania („Własny system na platformie RAD"), liczba w problemie.
3. **Separatorem jest średnik, nie kursywa.** ATS może zgubić formatowanie; tekst ma czytać się poprawnie także bez kursywy.
4. **Jeden problem na punkt, przypisany do właściwego punktu.** Problem opisuje stan przed rozwiązaniem tego punktu; nie przenoś go do punktu o innym zakresie.
5. **Gdzie stoi w CV zbiorczym:** przy każdym punkcie z problemem, także w pozycjach pobocznych, wcześniejszych (linia `<strong>`) i projektach własnych.
   **Nigdy:** summary, pigułki, Key Achievements, tagi, wyróżnienia, kursy, linia Technologies. Średnik w Key Achievements (np. w linii o systemie nieruchomości) jest w oryginalnym tekście i nie jest problemem.
6. **Parytet PL/EN:** ten sam zestaw punktów z `.prob` w obu wersjach (`python3 -I ../../shared/lint_cv.py CV.html --parity DRUGI.html`).
7. **Kontrola:** `lint_cv.py` sprawdza średnik, miejsce po `.kw`/`<strong>`, wielką literę, cyfry, dwukropek, możliwy czasownik osobowy i strefy zakazane (długości frazy nie sprawdza). Po usunięciu fraz problemów widoczny tekst ma być taki jak przed ich dodaniem (różnica tekstu).
