# CV AI architect — definicja projektu (eksport z Claude.ai)

Ten folder to kopia **definicji** Projektu Claude.ai „CV AI architect” (instrukcje + pliki Context/Knowledge), przygotowana pod GitHuba. Zawiera wyłącznie pliki opisujące *jak działa* system (SKILL.md, pliki referencyjne, wspólne zasady i skrypty) — **nie zawiera** żadnych wynikowych CV, master-CV z prawdziwymi danymi kandydata, znalezionych/wybranych ofert pracy ani innych danych osobowych czy roboczych. Te dane pozostają tylko wewnątrz samego Projektu na claude.ai.

## Jak to wgrać z powrotem do Projektu Claude.ai

1. **`SYSTEM_INSTRUCTIONS__WKLEJ_DO_PROJECT_INSTRUCTIONS.md`** — to NIE jest plik kontekstowy. Jego treść (poniżej nagłówka ostrzegawczego w pliku) należy wkleić do pola **„Instrukcje projektu"** w ustawieniach Projektu na claude.ai (Project settings → Instructions), a nie wgrywać jako plik.
2. **Folder `claude/`** — wszystko tutaj odpowiada plikom **Context / Project knowledge** Projektu i powinno zostać wgrane do sekcji „Project knowledge” z zachowaniem tej samej struktury folderów (`claude/00_START.md`, `claude/master-cv/SKILL.md`, `claude/master-cv/references/...`, `claude/offer-search/SKILL.md`, `claude/offer-search/references/process.md`, `claude/tailored-cv/SKILL.md`, `claude/shared/...`).

## Co zostało celowo pominięte (na życzenie użytkownika)

- Wynikowe pliki CV: `Source_CV_EN.html`, `Source_CV_EN_short.html`, `Source_CV_PL.html`, `Source_CV_PL_short.html`, `Wzor_CV.html`.
- Dane ofert i rejestry: `oferty_do_cv.md`, `oferty_znalezione.md`, `oferty_wybrane.md`, `profil_cv.md` (i `_en`), `adresy_przetworzone.md`, zawartość `offer-search/assets/`, `offer-search/docs/`, `offer-search/rejestr/`.
- Głębokie pliki referencyjne uznane za zbyt szczegółowe na ten eksport: `offer-search/references/search-parameters.md`, `rating-reports.md`, `state-files.md`, `rules.md`, `lessons.md`; `tailored-cv/references/*`, `tailored-cv/scripts/*`, `tailored-cv/assets/*`.

## Status

Plik `offer-search/references/process.md` został wyjątkowo wyciągnięty w pełni (z weryfikacją ekran po ekranie) zanim zapadła decyzja o pominięciu głębokich `references/` — zostawiony, bo już gotowy i poprawny.
