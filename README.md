# Szymon CV Generator v6 - Recruiter Universal

Lokalny generator CV w Pythonie: dane w YAML, wygląd w HTML/CSS, eksport do HTML i PDF.

Ta wersja jest zrobiona pod możliwie szerokie użycie komercyjne: IT Support, Junior IT Specialist, Helpdesk, Junior Admin, Junior Technical Specialist oraz role z elementami automatyzacji.

## Najważniejsze zmiany w v6

- Profil zawodowy jest bardziej uniwersalny: support + rozwiązywanie problemów technicznych + automatyzacja procesów.
- Treść jest mniej „pod jedną niszę”, a bardziej pod szeroką rodzinę stanowisk IT.
- Doświadczenie w szpitalu mocniej pokazuje realną automatyzację OCR jako część pracy zawodowej.
- Market Edge Finder jest opisany językiem zrozumiałym dla HR: automatyzacja testów, analiza danych, logi, raporty, CLI, Python, OpenAI API, C#.
- Zostają 3 warianty wyglądu: `corporate`, `modern-it`, `minimal-premium`.

## Rekomendacja

Do masowego aplikowania najpierw używaj:

- `output/Szymon_Guja_CV_PL_MODERN_IT.pdf` - główna wersja PL
- `output/Szymon_Guja_CV_EN_MODERN_IT.pdf` - główna wersja EN

Do bardziej formalnych miejsc używaj:

- `output/Szymon_Guja_CV_PL_CORPORATE.pdf`
- `output/Szymon_Guja_CV_EN_CORPORATE.pdf`

## Co jest w środku

- `data/szymon_pl.yml` - treść CV po polsku
- `data/szymon_en.yml` - treść CV po angielsku
- `templates/cv.html` - wspólny szablon HTML
- `static/profile.png` - zdjęcie do CV
- `static/themes/` - 3 warianty wyglądu
- `build.py` - generator HTML/PDF
- `build_all.bat` - szybkie generowanie na Windowsie
- `output/` - gotowe CV po wygenerowaniu

## Instalacja na Windowsie

W terminalu w folderze projektu:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Generowanie wszystkiego

```powershell
.venv\Scripts\python.exe build.py --lang all --theme all
```

Albo kliknij/uruchom:

```bat
build_all.bat
```

Wyniki będą w folderze `output`:

- `Szymon_Guja_CV_PL_CORPORATE.pdf`
- `Szymon_Guja_CV_EN_CORPORATE.pdf`
- `Szymon_Guja_CV_PL_MODERN_IT.pdf`
- `Szymon_Guja_CV_EN_MODERN_IT.pdf`
- `Szymon_Guja_CV_PL_MINIMAL_PREMIUM.pdf`
- `Szymon_Guja_CV_EN_MINIMAL_PREMIUM.pdf`

## Generowanie konkretnej wersji

```powershell
.venv\Scripts\python.exe build.py --lang pl --theme modern-it
.venv\Scripts\python.exe build.py --lang en --theme modern-it
.venv\Scripts\python.exe build.py --lang pl --theme corporate
```

## Bez PDF, tylko HTML

Gdyby WeasyPrint robił problemy na Windowsie:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-basic.txt
.venv\Scripts\python.exe build.py --lang all --theme all --no-pdf
```

Potem otwórz plik HTML w przeglądarce i użyj `Ctrl + P -> Zapisz jako PDF`.

## Zdjęcie

Zdjęcie jest w `static/profile.png`. Żeby je podmienić, wrzuć nowe pod tą samą nazwą albo zmień pole `photo` w plikach YAML.

## Zmiana treści

Najczęściej edytujesz tylko:

- `data/szymon_pl.yml`
- `data/szymon_en.yml`

Nie musisz ruszać HTML/CSS, chyba że chcesz zmieniać wygląd.


## v7 changes

- Top title changed to `IT Engineer`.
- Removed the small `CV` badge from the top-right corner.
- English level changed to `English — B2/C1`; Polish removed from languages.
- English experience role changed from `IT Clerk` to `IT Support Engineer`.
- Added interests section.
- RODO / recruitment consent is displayed in the footer.


## v8 update

Education has been moved from the sidebar to the main column directly under Projects and Automations, so the Computer Science degree is more visible while keeping the CV universal for IT support, junior IT, automation and technical roles.
