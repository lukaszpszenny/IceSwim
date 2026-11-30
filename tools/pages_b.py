"""Podstrony: poradniki."""
from common import prose

def g1():
    inner = '''
      <p>⟦Ice Swim opiera się na dwóch zestawach zasad: dystansach <strong>Ice Cup Poland</strong> i kategoriach temperatury <strong>IWSA</strong>. Poniżej skrót — to nie zastępuje regulaminu żadnej imprezy.§Ice Swim builds on two sets of rules: the <strong>Ice Cup Poland</strong> distances and the <strong>IWSA</strong> temperature categories. Below is a summary — it does not replace any event's rules.⟧</p>
      <h2>⟦Dystanse Ice Cup Poland§Ice Cup Poland distances⟧</h2>
      <ul>
        <li>⟦Dystanse: 25, 50, 100, 250, 500, 750 i 1000 m.§Distances: 25, 50, 100, 250, 500, 750 and 1000 m.⟧</li>
        <li>⟦Sprint to dystanse do 100 m, endurance — od 101 m.§Sprint means distances up to 100 m, endurance — from 101 m.⟧</li>
        <li>⟦Limit czasu w wodzie: 25:00. Zegarek jest dozwolony, neopren nie.§In-water time limit: 25:00. A watch is allowed, a wetsuit is not.⟧</li>
        <li>⟦ICP prowadzi też klasy zależne od temperatury wody poniżej 5,0 °C — szczegóły w regulaminie.§ICP also runs classes depending on water temperature below 5.0 °C — see the rules for details.⟧</li>
      </ul>
      <p class="sources">⟦Źródło: regulamin ICP 2026/27 — <a href="https://www.icp.org.pl/zasady" rel="noopener">icp.org.pl/zasady</a>.§Source: ICP rules 2026/27 — <a href="https://www.icp.org.pl/zasady" rel="noopener">icp.org.pl/zasady</a>.⟧</p>
      <h2>⟦Kategorie temperatury IWSA§IWSA temperature categories⟧</h2>
      <div class="table-wrap"><table><thead><tr><th>⟦Kat.§Cat.⟧</th><th>⟦Nazwa§Name⟧</th><th>⟦Temperatura§Temperature⟧</th><th>⟦Dozwolone dystanse§Allowed distances⟧</th></tr></thead><tbody>
        <tr><td>A</td><td>⟦Woda lodowa§Ice water⟧</td><td>−2 … 0 °C</td><td>25, 50, 100, 200 m</td></tr>
        <tr><td>B</td><td>⟦Woda mroźna§Freezing water⟧</td><td>0 … +5 °C</td><td>25, 50, 100, 200 m (⟦450 m opcjonalnie§450 m optional⟧)</td></tr>
        <tr><td>C</td><td>⟦Woda zimna§Cold water⟧</td><td>+5 … +10 °C</td><td>25, 50, 100, 200, 450 m (⟦1000 m opcjonalnie§1000 m optional⟧)</td></tr></tbody></table></div>
      <h2>⟦Limity czasu w pływaniu endurance (IWSA)§Endurance time limits (IWSA)⟧</h2>
      <ul>
        <li>200 m — ⟦8 minut§8 minutes⟧</li><li>450 m — ⟦15 minut§15 minutes⟧</li><li>1000 m — ⟦30 minut§30 minutes⟧</li>
      </ul>
      <p>⟦IWSA wymaga dla dystansów endurance m.in. badań lekarskich (450 i 1000 m), asystenta i kwalifikacji z zimniejszej wody. Szczegóły w regulaminie.§For endurance distances IWSA requires, among other things, medical checks (450 and 1000 m), an assistant and qualifying swims in colder water. See the rules for details.⟧</p>
      <p class="sources">⟦Źródło: <a href="https://iwsa.me/winter-swimming-world-championship/rules/" rel="noopener">iwsa.me — General winter swimming rules</a> (aktualizacja 28.11.2024). Reguły mogą się zmieniać.§Source: <a href="https://iwsa.me/winter-swimming-world-championship/rules/" rel="noopener">iwsa.me — General winter swimming rules</a> (updated 28 Nov 2024). Rules may change.⟧</p>
      <h2>⟦Jak korzysta z tego Ice Swim§How Ice Swim uses this⟧</h2>
      <p>⟦Aplikacja podpowiada dystanse z listy ICP, a na ekranie bezpieczeństwa pokazuje kategorię IWSA z temperatury wody (A: −2…0 °C, B: 0…5 °C, C: 5…10 °C, D: powyżej 10 °C) i orientacyjny limit czasu — 8, 15 albo 30 min, w kategorii D bez limitu. Wibruje przy 75% i 100% limitu, a w statystykach liczy najlepszy czas ogółem i w każdej kategorii. Limity są tylko podpowiedzią: aplikacja nie sędziuje, nie liczy oficjalnych punktów i nie jest powiązana z ICP ani IWSA. Spróbuj <a href="{{link:home#demo}}">demo temperatury i kategorii</a>.§The app suggests distances from the ICP list and on its safety screen shows the IWSA category from the water temperature (A: −2…0 °C, B: 0…5 °C, C: 5…10 °C, D: above 10 °C) and an indicative time limit — 8, 15 or 30 min, none in category D. It vibrates at 75% and 100% of the limit and in its stats counts the best time overall and in each category. The limits are only a hint: the app does not judge, count official points or have any affiliation with ICP or IWSA. Try the <a href="{{link:home#demo}}">temperature and category demo</a>.⟧</p>
    '''
    return prose("⟦Dystanse ICP i kategorie temperatury IWSA§ICP distances and IWSA temperature categories⟧", inner, "⟦Poradnik§Guides⟧", cta=True)

def g2():
    inner = '''
      <p>⟦Pierwsze pytanie pływaków lodowych po zobaczeniu aktywności w Garmin Connect: „dlaczego mam 287 m na 250-metrowej trasie?”. Krótko o przyczynach i o tym, jak Ice Swim to ujmuje.§The first question ice swimmers ask after seeing an activity in Garmin Connect: “why do I have 287 m on a 250 m course?”. A short look at the causes and how Ice Swim handles it.⟧</p>
      <h2>⟦Dlaczego GPS w wodzie się myli§Why GPS drifts in water⟧</h2>
      <ul>
        <li>⟦Sygnał GPS jest odbierany głównie wtedy, gdy nadgarstek wynurza się z wody; trasa składa się z pojedynczych punktów, między którymi zegarek „dorysowuje” linię.§The GPS signal is mostly received when your wrist leaves the water; the track is made of single fixes with the watch drawing lines between them.⟧</li>
        <li>⟦Zygzaki, zakręty i prąd dodają metry, których nie przepłynąłeś względem trasy.§Zigzags, turns and current add metres you did not swim along the course.⟧</li>
        <li>⟦Na basenie (hala) GPS zwykle nie pomaga w ogóle — dystans bierze się z liczby długości.§In a pool (indoors) GPS usually does not help at all — distance comes from the number of lengths.⟧</li>
        <li>⟦Typ aktywności ustawiony przez aplikację Connect IQ nie włącza fabrycznych filtrów pływackich zegarka.§The activity type set by a Connect IQ app does not switch on the watch's built-in swim filters.⟧</li>
      </ul>
      <h2>⟦Co robi Ice Swim§What Ice Swim does⟧</h2>
      <ul>
        <li>⟦<strong>Basen:</strong> dystans = liczba długości × długość basenu, a po pływaniu możesz go skorygować.§<strong>Pool:</strong> distance = number of lengths × pool length, and you can correct it after the swim.⟧</li>
        <li>⟦<strong>Otwarta woda:</strong> GPS jest tylko podpowiedzią. Po wyjściu ustawiasz dystans faktyczny — na przykład znany odcinek między bojami.§<strong>Open water:</strong> GPS is only a hint. After you get out you set the real distance — for example a known stretch between buoys.⟧</li>
        <li>⟦Czas zostaje zatrzymany przy „Koniec”, zanim zaczniesz wpisywać dane na brzegu.§The time is stopped at “Finish”, before you start entering data on the shore.⟧</li>
        <li>⟦Tempo i porównania liczą się z poprawionego dystansu i zatrzymanego czasu.§Pace and comparisons use the corrected distance and the stopped time.⟧</li>
      </ul>
      <h2>⟦Co zobaczysz w Garmin Connect§What you will see in Garmin Connect⟧</h2>
      <p>⟦Garmin Connect pokaże dystans i czas natywne dla sesji — aplikacja nie może ich podmienić. Poprawiony dystans, temperaturę wody, miejsce i czas pływania zapisujemy w polach dodatkowych aktywności; zwykle są widoczne po instalacji aplikacji ze sklepu lub bety.§Garmin Connect will show the session's native distance and time — the app cannot replace them. We store the corrected distance, water temperature, place and swim time in additional activity fields; they are usually visible when the app is installed from the store or a beta.⟧</p>
      <h2>⟦Wskazówki§Tips⟧</h2>
      <ul>
        <li>⟦Jeśli to możliwe, płyń po zmierzonej trasie (boje, brzeg, znany odcinek).§If possible, swim a measured course (buoys, shoreline, a known stretch).⟧</li>
        <li>⟦Regulamin ICP przewiduje tolerancję długości trasy na otwartej wodzie (w skrócie: do 10%) — sprawdź aktualny regulamin.§The ICP rules allow a tolerance on open-water course length (in short: up to 10%) — check the current rules.⟧</li>
        <li>⟦Spróbuj <a href="{{link:home#demo}}">demo dystansu i tempa</a>, żeby zobaczyć, jak korekta zmienia tempo na 100 m.§Try the <a href="{{link:home#demo}}">distance and pace demo</a> to see how correction changes your pace per 100 m.⟧</li>
      </ul>
    '''
    return prose("⟦GPS w wodzie i ręczna korekta dystansu§GPS in water and manual distance correction⟧", inner, "⟦Poradnik§Guides⟧", cta=True)
