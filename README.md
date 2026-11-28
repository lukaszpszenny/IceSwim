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

## Makiety do podmiany na prawdziwe zrzuty

Wszystko, co pokazuje ekrany zegarka, to **MAKIETY** (oznaczone komentarzami `MOCKUP` w HTML i podpisem na stronie):

* `assets/img/screens/<ekran>-<venu|fenix>-<pl|en>.webp` — 10 ekranów × 2 obudowy × 2 języki (źródła SVG: `assets/img/mockups-src/`).
  Ekrany: `start, pool, distance, swim, finish, correct, temp, place, summary, stats`.
* `assets/video/ice-swim-promo-<pl|en>.mp4` + `.jpg` (plakat) — film ~18 s złożony z makiet.
* `assets/img/og-<pl|en>.jpg` — obraz do udostępniania (też z makiet).

Gdy pojawią się prawdziwe zrzuty z symulatora (np. z `/workspace/ice-swim-app/media/`): zapisz je jako 800×800 WebP pod **tymi samymi nazwami**
i usuń napisy „makiety” z `tools/home_*.py` (szukaj „Makiety”/„mockups”), po czym uruchom `python tools/build_pages.py`.
Prawdziwe nagranie z symulatora podmień pod nazwą `ice-swim-promo-*.mp4`.

## Narzędzia (opcjonalne, w `tools/`)

* `build_pages.py` — generuje wszystkie `.html` (PL+EN) z jednego źródła; treść w `tools/home_*.py`, `pages_*.py`; składnia `⟦PL§EN⟧`.
* `mockups.py` — rysuje makiety (SVG → WebP). `brand.py` — ikony, favicon, obraz OG. `make_video.py` — film z makiet (ffmpeg).
* `screenshots.py` — pełne zrzuty do `preview/`. `test_site.py` — test interakcji (Playwright).
  Wymagają `pip install playwright` i Chrome; serwer: `python -m http.server 8765`.

## Do uzupełnienia przed publikacją

1. **Adres sklepu Connect IQ** — przyciski „Connect IQ — wkrótce” (`btn-soon`) w `tools/home_a.py`, `home_c.py`, `pages_a.py`, `common.py` (nagłówek). Po publikacji zamień `<span class="btn btn-soon">` na `<a class="btn" href="…">`.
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
