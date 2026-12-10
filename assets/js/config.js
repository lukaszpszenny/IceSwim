/* Ice Swim — przełączniki strony. Wszystko, co wymaga zewnętrznego konta lub adresu, jest TU i domyślnie WYŁĄCZONE.
 * Zmień wartość, odśwież stronę — nie trzeba niczego przebudowywać (HTML się nie zmienia).
 *
 * storeUrl         Adres Connect IQ Store aplikacji: https://apps.garmin.com/apps/<UUID> (albo samo <UUID>).
 *                  Puste = wszędzie neutralna plakietka „Szukaj Ice Swim w Connect IQ Store”. Gdy ustawisz:
 *                  - przyciski „Pobierz z Connect IQ Store” zastępują plakietki (nagłówek, hero, kontakt, pasek na telefonie, poradniki),
 *                  - na telefonie link idzie na adres BEZ prefiksu języka (apps.garmin.com/apps/<UUID>) — wtedy otwiera się od razu
 *                    w aplikacji Connect IQ Store i w języku użytkownika; na komputerze link ma prefiks języka strony (pl-PL / en-US)
 *                    i pojawia się kod QR „otwórz na telefonie” oraz przycisk „Kopiuj link”.
 * goatcounterCode  Kod konta GoatCounter (część przed .goatcounter.com). Puste = brak licznika.
 *                  „iceswim” = https://iceswim.goatcounter.com — osobne konto, nie Cold Dip.
 *                  Licznik jest bez ciasteczek; wizyta idzie ze ścieżką strony (/IceSwim/…), więc w panelu
 *                  widać ją osobno od stron Cold Dip. Stopka sama zmienia zdanie o prywatności. Zdarzenia kliknięć: „klik-…”.
 * notifyUrl        Punkt REST Supabase tabeli iceswim_notify (np. https://<projekt>.supabase.co/rest/v1/iceswim_notify).
 * notifyKey        PUBLICZNY klucz (publishable/anon) tego projektu — tabela ma pozwalać tylko na INSERT (patrz docs/KONFIGURACJA.md).
 *                  Gdy któreś jest puste, formularz „Napisz do mnie” otwiera zwykłego maila (mailto) z wypełnioną treścią.
 * showSupport      true = pokaż blok „Postaw kawę” (wymaga supportUrl, np. Buy Me a Coffee / PayPal).
 * supportUrl       Pełny link do płatności. Puste = blok ukryty.
 * Uwaga: nie używamy kluczy ani adresów z Cold Dip — to osobny projekt. */
window.ICESWIM_CONFIG = {
  storeUrl: "https://apps.garmin.com/apps/e45fbc53-3df4-4989-8a03-32d0640432e2",
  goatcounterCode: "iceswim",
  notifyUrl: "",
  notifyKey: "",
  showSupport: false,
  supportUrl: ""
};
