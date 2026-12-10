# Ice Swim — strona www

Statyczna strona aplikacji **Ice Swim** (Garmin Connect IQ, pływanie lodowe) autorstwa Łukasza Pszenny.
Wzorowana na stronie Cold Dip ([lukaszpszenny.github.io/ColdDip](https://lukaszpszenny.github.io/ColdDip/)), ale z własną
tożsamością (lodowy błękit, motyw torów pływackich i kryształu lodu).
**Bez buildu** — otwórz `index.html` albo wystaw katalog dowolnym hostingiem statycznym.

## Języki i strony

| Strona | PL (główny) | EN |
|---|---|---|
| Strona główna | `/` (`index.html`) | `/en/` |
| Wsparcie i kontakt | `/wsparcie.html` | `/en/support.html` |
| Polityka prywatności | `/prywatnosc.html` | `/en/privacy.html` |
| Poradnik: dystanse ICP i kategorie IWSA | `/poradnik/dystanse-icp-i-kategorie-iwsa.html` | `/en/guides/icp-distances-and-iwsa-categories.html` |
| Poradnik: GPS w wodzie i korekta dystansu | `/poradnik/gps-w-wodzie-i-korekta-dystansu.html` | `/en/guides/gps-in-water-and-distance-correction.html` |
| 404 | `/404.html` | — |

Wszystkie linki są względne, więc strona działa zarówno na domenie głównej, jak i jako projekt GitHub Pages (`użytkownik.github.io/IceSwim/`).
Wyboru języka nie zapisujemy w przeglądarce — strona nie używa ciasteczek, localStorage ani trackerów.

## Zrzuty ekranu aplikacji

Ekrany zegarka na stronie to **prawdziwe zrzuty ekranu aplikacji** (Ice Swim 1.0.0, Venu 2 Plus i fēnix 7, przykładowe dane, interfejs po polsku — strona EN używa tych samych zrzutów):

* `assets/img/screens/<ekran>-<venu|fenix>.webp` — 15 ekranów × 2 obudowy (Venu 2 Plus 416 px, fēnix 7 260 px), okrągła maska alfa.
  Generuje je `tools/real_screens.py` ze źródeł `/workspace/ice-swim-app/media/{venu2plus,fenix7}/NN_*.png`.
  Ekrany: `home, rodzaj, dystans, temperatura, bezpieczenstwo, plywanie, ostrzezenie75, limit, koniec, korekta, zapis, pb, historia, statystyki, ow`.
* `assets/video/ice-swim-promo-<pl|en>.mp4` + `.jpg` (plakat) — film ~20 s ze zrzutów (`tools/make_video.py`, ffmpeg, ~0,4 MB).
* `assets/img/og-<pl|en>.jpg` — obraz do udostępniania (`tools/brand.py`).

Aplikacja: Ice Swim 1.0.0 (Free + Pro 4,99 USD, KiezelPay). Aplikacja jest w Connect IQ Store od 9.12.2026, a od 10.12.2026 `storeUrl` w `assets/js/config.js` wskazuje na https://apps.garmin.com/apps/e45fbc53-3df4-4989-8a03-32d0640432e2 — strona pokazuje przyciski „Pobierz z Connect IQ Store” (wpisane też na stałe w HTML, działają bez JavaScriptu). Gdyby `storeUrl` znów był pusty, zamiast przycisku wróciłaby neutralna plakietka „Szukaj Ice Swim w Connect IQ Store”.

## Przełączniki i funkcje pod telefony

`assets/js/config.js` — jedno miejsce na adres sklepu Connect IQ, GoatCounter, Supabase i blok „Postaw kawę” (domyślnie wszystko wyłączone). Opis, SQL i lista decyzji: `docs/KONFIGURACJA.md`.
`assets/js/extras.js` — przycisk sklepu i link do aplikacji Connect IQ, kod QR na komputerze (`assets/js/qr.js`, Nayuki, MIT), pasek „pobierz” na telefonie, zwijanie długich sekcji, formularz „Napisz do mnie”, kopiowanie, udostępnianie, pętla wideo w hero, opcjonalny licznik.
Materiały dla klubów: `tools/make_share.py` (plakat A4 z QR + grafika 4:5), pętla hero: `tools/make_loop.py`.

## Narzędzia (opcjonalne, w `tools/`)

* `build_pages.py` — generuje wszystkie `.html` (PL+EN) z jednego źródła; treść w `tools/home_*.py`, `pages_*.py`; składnia `⟦PL§EN⟧`.
* `real_screens.py` — zrzuty ekranu → okrągłe WebP. `brand.py` — ikony, favicon, obraz OG. `make_video.py` — film ze zrzutów (ffmpeg).
* `screenshots.py` — pełne zrzuty do `preview/`; `screenshots_mobile.py` — zrzuty nowych elementów na telefonie i QR na komputerze. `test_site.py` (+ `test_mobile_features.py`) — test interakcji i funkcji pod telefony (Playwright).
  Wymagają `pip install playwright` i Chrome; serwer: `python -m http.server 8765`.

## Do uzupełnienia przed publikacją

1. ~~**Adres sklepu Connect IQ**~~ — zrobione 10.12.2026: `storeUrl` ustawiony, a przyciski w `tools/common.py` (`store_btns`) mają adres sklepu w HTML.
2. **Adres strony** — w `tools/common.py` stała `SITE` (`https://lukaszpszenny.github.io/IceSwim/` to założenie, że repo nazywa się `IceSwim`). Po zmianie uruchom `build_pages.py` (aktualizuje canonical, hreflang, OG, `sitemap.xml`, `robots.txt`).
3. **Kontakt** — `lukasz.pszenny@gmail.com` (ten sam adres jest publicznie na stronie Cold Dip). Zmień w `common.py` (`EMAIL`).
4. **Polityka prywatności** — robocza; autor powinien ją przejrzeć (opisuje brak serwera/konta, dane w Garmin Connect i brak trackerów na stronie).
5. Usuń katalog `preview/` (zrzuty robocze; jest w `.gitignore` i zablokowany w `robots.txt`).
6. Nie ma opinii, liczby użytkowników, ceny ani linku do sklepu — dodaj dopiero, gdy będą prawdziwe.

## Publikacja na GitHub Pages

1. Utwórz repozytorium (np. `IceSwim`) na koncie `lukaszpszenny` i wypchnij ten katalog jako korzeń repo
   (`git remote add origin https://github.com/lukaszpszenny/IceSwim.git && git push -u origin main`).
2. Repo → **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `/ (root)`**.
3. Po minucie strona jest pod `https://lukaszpszenny.github.io/IceSwim/`. Plik `.nojekyll` jest już w repo.
4. Własna domena (opcjonalnie): dodaj plik `CNAME` z nazwą domeny i ustaw DNS; potem zmień `SITE` i przebuduj.
5. Opcjonalnie dodaj stronę w Google Search Console i wyślij `sitemap.xml`.

## Źródła treści

Specyfikacja aplikacji (`spec.md`), regulamin ICP 2026/27 ([icp.org.pl/zasady](https://www.icp.org.pl/zasady)),
zasady IWSA ([iwsa.me](https://iwsa.me/winter-swimming-world-championship/rules/)). Ice Swim nie jest oficjalnym narzędziem ani partnerem ICP, IWSA ani Garmin.
