"""Strona główna, część 2: demo, galeria, zasady."""
SHOTS = [
 ("home", "Start: nowe pływanie, historia, statystyki§Start: new swim, history, stats"),
 ("rodzaj", "Basen czy otwarta woda§Pool or open water"),
 ("dystans", "Dystans z listy ICP§Distance from the ICP list"),
 ("temperatura", "Temperatura wody i kategoria§Water temperature and category"),
 ("bezpieczenstwo", "Ekran bezpieczeństwa IWSA§IWSA safety screen"),
 ("plywanie", "Pływanie: czas, długości, tętno§Swimming: time, lengths, heart rate"),
 ("ostrzezenie75", "Ostrzeżenie przy 75% limitu§Warning at 75% of the limit"),
 ("limit", "Limit IWSA osiągnięty§IWSA limit reached"),
 ("koniec", "Zakończyć pływanie?§Finish the swim?"),
 ("korekta", "Korekta dystansu§Distance correction"),
 ("zapis", "Zapis: zapisz, edytuj, wróć§Save: save, edit, go back"),
 ("pb", "Podsumowanie z rekordem PB (Pro)§Summary with a personal best (Pro)"),
 ("historia", "Pełna historia pływań (Pro)§Full swim history (Pro)"),
 ("free-historia", "Wersja darmowa: 5 ostatnich pływań§Free: the last 5 swims"),
 ("statystyki", "Statystyki: najlepszy w kategoriach (Pro)§Stats: best in each category (Pro)"),
 ("jednostki-f", "Jednostki zegarka: temperatura w °F§Watch units: temperature in °F"),
 ("pro-blokada", "Ekran Pro: odblokowanie§Pro screen: unlocking"),
 ("pro-odblokowane", "Pro odblokowane kodem klubowym§Pro unlocked with a club code"),
 ("ow", "Otwarta woda§Open water"),
]
def shots():
    out = []
    for n, cap in SHOTS:
        out.append('<figure class="shot"><button type="button" aria-label="⟦Powiększ§Enlarge⟧: ⟦%s⟧"><img src="{{R}}assets/img/screens/%s-venu.webp" data-base="{{R}}assets/img/screens/%s" width="416" height="416" loading="lazy" decoding="async" alt="⟦Zrzut z symulatora§Simulator screenshot⟧: ⟦%s⟧"></button><figcaption>⟦%s⟧</figcaption></figure>' % (cap, n, n, cap, cap))
    return "".join(out)

def demo_gallery():
    return '''
    <section id="demo"><div class="wrap">
      <h2 class="sec-title">⟦Wypróbuj w przeglądarce§Try it in your browser⟧</h2>
      <p class="sec-lead">⟦Trzy małe demonstracje tego, co robi aplikacja. Liczą się lokalnie — nic nie jest wysyłane.§Three small demos of what the app does. They run locally — nothing is sent anywhere.⟧</p>
      <div class="demo">
        <div class="tabs" role="tablist" aria-label="Demo">
          <button class="tab" role="tab" id="tab-iwsa" aria-selected="true" aria-controls="panel-iwsa">⟦Temperatura → kategoria IWSA§Temperature → IWSA category⟧</button>
          <button class="tab" role="tab" id="tab-pace" aria-selected="false" aria-controls="panel-pace" tabindex="-1">⟦Dystans i tempo§Distance and pace⟧</button>
          <button class="tab" role="tab" id="tab-stats" aria-selected="false" aria-controls="panel-stats" tabindex="-1">⟦Czas vs temperatura§Time vs temperature⟧</button>
        </div>
        <div class="tabpanel" role="tabpanel" id="panel-iwsa" aria-labelledby="tab-iwsa">
          <div class="demo-grid">
            <div>
              <div class="field"><label class="f" for="temp-num">⟦Temperatura wody, °C§Water temperature, °C⟧</label><div class="temp-big" id="temp-big" aria-hidden="true">2,4 °C</div>
                <input type="range" id="temp-range" min="-5" max="25" step="0.1" value="2.4" aria-label="⟦Temperatura wody§Water temperature⟧">
                <input type="number" id="temp-num" min="-5" max="25" step="0.1" value="2.4" inputmode="decimal"></div>
              <p class="note">⟦Tak ekran bezpieczeństwa w aplikacji dobiera kategorię i orientacyjny limit: A (−2…0 °C) 8 min, B (0…5 °C) 15 min, C (5…10 °C) 30 min, D (powyżej 10 °C) bez limitu. To podpowiedź, nie ocena Twojego stanu ani oficjalne narzędzie.§This is how the app's safety screen picks the category and an indicative limit: A (−2…0 °C) 8 min, B (0…5 °C) 15 min, C (5…10 °C) 30 min, D (above 10 °C) no limit. It is a hint, not an assessment of your condition nor an official tool.⟧</p>
            </div>
            <div class="result" id="temp-out" aria-live="polite"></div>
          </div>
        </div>
        <div class="tabpanel" role="tabpanel" id="panel-pace" aria-labelledby="tab-pace" hidden>
          <div class="demo-grid">
            <div>
              <div class="field"><span class="f">⟦Dystans z listy ICP§Distance from the ICP list⟧</span>
                <div class="dist-chips" id="dist-chips"><button type="button" data-d="25" aria-pressed="false">25 m</button><button type="button" data-d="50" aria-pressed="false">50 m</button><button type="button" data-d="100" aria-pressed="false">100 m</button><button type="button" data-d="250" aria-pressed="true">250 m</button><button type="button" data-d="500" aria-pressed="false">500 m</button><button type="button" data-d="750" aria-pressed="false">750 m</button><button type="button" data-d="1000" aria-pressed="false">1000 m</button></div></div>
              <div class="row2">
                <div class="field"><label class="f" for="pace-time">⟦Czas (mm:ss)§Time (mm:ss)⟧</label><input type="text" id="pace-time" value="3:48" inputmode="decimal" placeholder="3:48" autocomplete="off"></div>
                <div class="field"><label class="f" for="pace-real">⟦Dystans faktyczny, m (opcja)§Real distance, m (optional)⟧</label><input type="number" id="pace-real" min="1" step="1" inputmode="numeric" placeholder="250"></div>
              </div>
              <p class="note">⟦Tak działa korekta: jeśli zegarek zmierzył 287 m, a trasa miała 250 m, wpisz 250 — tempo liczy się z dystansu faktycznego.§This is how correction works: if the watch measured 287 m but the course was 250 m, enter 250 — the pace uses the real distance.⟧</p>
            </div>
            <div class="result" id="pace-out" aria-live="polite"></div>
          </div>
        </div>
        <div class="tabpanel" role="tabpanel" id="panel-stats" aria-labelledby="tab-stats" hidden>
          <span class="sample-tag">⟦Przykładowe dane demonstracyjne — nie są prawdziwymi wynikami§Sample demo data — not real results⟧</span>
          <div class="demo-grid">
            <div>
              <div class="seg" id="chart-dist" role="group" aria-label="⟦Dystans§Distance⟧" style="margin-bottom:12px"><button type="button" data-d="100" aria-pressed="false">100 m</button><button type="button" data-d="250" aria-pressed="true">250 m</button><button type="button" data-d="500" aria-pressed="false">500 m</button></div>
              <svg class="chart" id="chart" viewBox="0 0 640 320" role="img" aria-label="⟦Wykres czasu względem temperatury wody§Chart of time against water temperature⟧"></svg>
              <div class="legend"><span><i style="background:#bff0ff"></i>A ≤ 0 °C</span><span><i style="background:#6fd8ff"></i>B 0–5 °C</span><span><i style="background:#2a9fd6"></i>C &gt; 5 °C</span></div>
            </div>
            <div class="result" id="chart-out" aria-live="polite"></div>
          </div>
        </div>
      </div>
    </div></section>

    <section id="gallery" class="alt"><div class="wrap">
      <div class="gallery-head">
        <div><h2 class="sec-title">⟦Na zegarku§On the watch⟧</h2>
        <p class="sec-lead" style="margin:0">⟦Prawdziwe zrzuty z symulatora Garmin, wersja 0.3.0 — kliknij, żeby powiększyć. Przełącznik zmienia zegarek: Venu 2 Plus albo fēnix 7.§Real Garmin simulator screenshots, version 0.3.0 — click to enlarge. The switch changes the watch: Venu 2 Plus or fēnix 7.⟧</p></div>
        <div class="seg" role="group" aria-label="⟦Styl zegarka§Watch style⟧"><button type="button" data-bezel="venu" aria-pressed="true">Venu</button><button type="button" data-bezel="fenix" aria-pressed="false">fēnix</button></div>
      </div>
      <!-- Prawdziwe zrzuty z symulatora (tools/real_screens.py). -->
      <div class="shots">@@SHOTS@@</div>
      <p class="shots-note">⟦Zrzuty pochodzą z symulatora, nie z zegarka. Dane na ekranach są testowe, a interfejs jest po polsku (aplikacja ma też angielski). Test na prawdziwym zegarku dopiero przed nami.§The screenshots come from the simulator, not a watch. The data on screen is test data and the interface is in Polish (the app also has English). A test on a real watch is still ahead.⟧</p>
    </div></section>
    <dialog class="lightbox" id="lightbox" aria-label="⟦Podgląd ekranu§Screen preview⟧"><div class="lb"><img id="lb-img" alt="" width="800" height="800"><p id="lb-cap"></p></div>
      <button class="lb-btn lb-prev" id="lb-prev" type="button" aria-label="⟦Poprzedni§Previous⟧">‹</button><button class="lb-btn lb-next" id="lb-next" type="button" aria-label="⟦Następny§Next⟧">›</button><button class="lb-close" id="lb-close" type="button" aria-label="⟦Zamknij§Close⟧">×</button></dialog>

    <section id="rules" data-mfold="⟦Pokaż zasady i limity§Show the rules and limits⟧"><div class="wrap">
      <h2 class="sec-title">⟦Dystanse i zasady§Distances and rules⟧</h2>
      <p class="sec-lead">⟦Aplikacja używa dystansów z regulaminu Ice Cup Poland (sezon 2026/27) i kategorii temperatury IWSA. To skrót — obowiązuje regulamin imprezy.§The app uses the distances from the Ice Cup Poland rules (2026/27 season) and the IWSA temperature categories. This is a summary — the event rules prevail.⟧</p>
      <div class="two">
        <div><h3 class="sub">Ice Cup Poland (ICP)</h3>
          <div class="table-wrap"><table><thead><tr><th>⟦Dystans§Distance⟧</th><th>⟦Rodzaj§Type⟧</th></tr></thead><tbody>
            <tr><td>25 m</td><td>sprint</td></tr><tr><td>50 m</td><td>sprint</td></tr><tr><td>100 m</td><td>⟦sprint (do 100 m)§sprint (up to 100 m)⟧</td></tr>
            <tr><td>250 m</td><td>endurance</td></tr><tr><td>500 m</td><td>endurance</td></tr><tr><td>750 m</td><td>endurance</td></tr><tr><td>1000 m</td><td>endurance</td></tr></tbody></table></div>
          <p class="note">⟦Endurance — od 101 m; limit 25:00 w wodzie. Zegarek jest dozwolony, neopren nie.§Endurance — from 101 m; 25:00 limit in the water. A watch is allowed, a wetsuit is not.⟧</p></div>
        <div><h3 class="sub">⟦Kategorie IWSA§IWSA categories⟧</h3>
          <div class="table-wrap"><table><thead><tr><th>⟦Kat.§Cat.⟧</th><th>⟦Woda§Water⟧</th><th>⟦Zakres§Range⟧</th><th>⟦Limit w aplikacji§App limit⟧</th></tr></thead><tbody>
            <tr><td>A</td><td>⟦lodowa§ice⟧</td><td>−2 … 0 °C</td><td>8 min</td></tr><tr><td>B</td><td>⟦mroźna§freezing⟧</td><td>0 … +5 °C</td><td>15 min</td></tr><tr><td>C</td><td>⟦zimna§cold⟧</td><td>+5 … +10 °C</td><td>30 min</td></tr><tr><td>D</td><td>⟦powyżej kategorii§above the categories⟧</td><td>&gt; +10 °C</td><td>⟦brak§none⟧</td></tr></tbody></table></div>
          <p class="note">⟦Źródła: <a href="https://www.icp.org.pl/zasady" rel="noopener">icp.org.pl/zasady</a>, <a href="https://iwsa.me/winter-swimming-world-championship/rules/" rel="noopener">iwsa.me</a>. Limity w aplikacji są tylko orientacyjne (to nie regulamin zawodów). Więcej w <a href="{{link:g1}}">poradniku</a>.§Sources: <a href="https://www.icp.org.pl/zasady" rel="noopener">icp.org.pl/zasady</a>, <a href="https://iwsa.me/winter-swimming-world-championship/rules/" rel="noopener">iwsa.me</a>. The limits in the app are indicative only (not competition rules). More in the <a href="{{link:g1}}">guide</a>.⟧</p></div>
      </div>
      <div class="callout" style="margin-top:22px">⟦<strong>Społeczność Ice Cup.</strong> Ice Swim powstaje z myślą o pływakach lodowych, także tych startujących w <a href="https://www.icp.org.pl" rel="noopener">Ice Cup Poland</a>. To niezależny projekt — nie jest oficjalną aplikacją ICP ani IWSA, nie sędziuje i nie liczy oficjalnych punktów.§<strong>The Ice Cup community.</strong> Ice Swim is made with ice swimmers in mind, including those racing in <a href="https://www.icp.org.pl" rel="noopener">Ice Cup Poland</a>. It is an independent project — not an official ICP or IWSA app, it does not judge and does not count official points.⟧</div>
    </div></section>
'''.replace("@@SHOTS@@", shots())
