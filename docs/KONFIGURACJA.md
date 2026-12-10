# Konfiguracja Ice Swim — co wymaga Twojej decyzji lub konta

Wszystkie przełączniki są w **`assets/js/config.js`** (jeden obiekt `ICESWIM_CONFIG`). Zmieniasz wartość, odświeżasz stronę — HTML się nie zmienia.
Licznik GoatCounter (`iceswim`) jest włączony. Poza nim strona nie robi żądań poza własnym hostingiem (sprawdza to `tools/test_site.py`).

| Klucz | Domyślnie | Co włącza | Czego potrzeba |
|---|---|---|---|
| `storeUrl` | `""` | Przyciski „Pobierz z Connect IQ Store” zamiast neutralnych plakietek „Szukaj Ice Swim w Connect IQ Store” (nagłówek, hero, kontakt, pasek na telefonie, poradniki, wsparcie). Na telefonie link idzie na `https://apps.garmin.com/apps/<UUID>` (bez prefiksu języka → otwiera się od razu w aplikacji Connect IQ Store, w języku użytkownika). Na komputerze: link z prefiksem `pl-PL`/`en-US`, kod QR „otwórz na telefonie”, przycisk „Kopiuj link”. | Prawdziwy adres aplikacji po publikacji: wklej cały adres ze sklepu albo samo `<UUID>`. |
| `goatcounterCode` | `iceswim` | Licznik GoatCounter (bez ciasteczek) + zdarzenia kliknięć `klik-…` (sklep, mail, kopiowanie, język, formularz, galeria, wideo…). Wizyta idzie ze ścieżką strony (`/IceSwim/…`), więc w panelu widać ją osobno od stron Cold Dip. Stopka sama zmienia zdanie o prywatności. | Konto https://iceswim.goatcounter.com (kod `iceswim`, **nie** `colddip`). |
| `notifyUrl`, `notifyKey` | `""` | Formularz „Napisz do mnie” zapisuje zgłoszenia w Supabase zamiast otwierać maila. | Własny projekt Supabase i tabela `iceswim_notify` (SQL: `docs/supabase-iceswim-notify.sql`); `notifyKey` to **publiczny** klucz publishable/anon (RLS = tylko INSERT). |
| `showSupport`, `supportUrl` | `false`, `""` | Blok „Postaw kawę”. | Link do płatności (Buy Me a Coffee / PayPal) — czy w ogóle chcesz ten blok? |

Bez `notifyUrl`/`notifyKey` formularz nadal działa: otwiera program pocztowy z gotową wiadomością (nic nie jest wysyłane przez stronę).

## Decyzje, które zostawiam Tobie
1. **Adres strony.** Plakat A4 i grafiki dla klubów mają zaszyty kod QR/adres `https://lukaszpszenny.github.io/IceSwim/` (stała `SITE` w `tools/common.py`). Jeśli repo ma inną nazwę — zmień `SITE`, uruchom `python tools/build_pages.py` i `python tools/make_share.py`.
2. **Publikacja.** Nic nie opublikowano. Przed publikacją potwierdź adres, e-mail i politykę prywatności (zaktualizowana o: wybór języka w localStorage, opcjonalny licznik i formularz).
3. **Przekierowanie językowe.** Pierwsza wizyta na polskiej stronie głównej z przeglądarką bez polskiego → `/en/` (roboty i wejścia z tej samej witryny pomijane; nic nie jest zapisywane, dopóki nie klikniesz przełącznika PL/EN). Jeśli wolisz zawsze PL — usuń skrypt `iceswim-lang` z `<head>` strony głównej (`tools/common.py`).
4. **Google Search Console / weryfikacja.** Cold Dip ma plik `google….html`; dla Ice Swim wymaga to konta Search Console — dodaj plik weryfikacyjny po założeniu usługi.
5. **Opinie i liczby.** Nie ma sekcji opinii ani licznika pobrań (nie ma ich jeszcze). Gdy się pojawią — dodaj prawdziwe, z linkiem do źródła.

## Wersja darmowa / Pro i kod klubowy

- Tabela „Wersja darmowa i Pro” to sekcja `#pro` (`tools/home_a_pro.html`); treść zgodna z README aplikacji (commit 86996e1). Cena: Pro 4,99 USD jednorazowo (KiezelPay); zniżka klubowa −50% to kod rabatowy wpisywany przy płatności u KiezelPay, aplikacja nie ma pola na kod.
- **Nie publikuj kodu klubowego** na stronie ani w repozytorium. Strona opisuje tylko, jak kod działa i że kluby partnerskie dostają go e-mailem. `tools/test_site.py` sprawdza, że w repo nie ma hasha ani wzorca kodu.
- Zrzuty Pro (`free-historia`, `pro-blokada`, `pro-odblokowane`) generuje `tools/real_screens.py` z `ice-swim-app/media/`.
