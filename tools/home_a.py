"""Strona główna, część 1: hero, funkcje, jak to działa."""
from common import EMAIL, COLDDIP

ICON = {
 "pool": '<path d="M3 8h18M3 13c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2M3 18c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2"/>',
 "list": '<path d="M5 7h14M5 12h14M5 17h14"/><circle cx="9" cy="7" r="1.6" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.6" fill="currentColor" stroke="none"/><circle cx="15" cy="17" r="1.6" fill="currentColor" stroke="none"/>',
 "ruler": '<path d="M3 16 16 3l5 5L8 21z"/><path d="m7 12 2 2m1-5 2 2m1-5 2 2"/>',
 "temp": '<path d="M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0z"/>',
 "pin": '<path d="M12 21s7-5.2 7-11a7 7 0 1 0-14 0c0 5.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.2"/>',
 "chart": '<path d="M4 4v16h16"/><path d="m8 15 3-4 3 2 4-6"/>',
 "swim": '<circle cx="16" cy="6" r="2"/><path d="m4 14 5-3 4 2 3-3M3 19c2 0 2-1.5 4-1.5S9 19 11 19s2-1.5 4-1.5S17 19 19 19s2-1 2-1"/>',
 "btn": '<rect x="7" y="3" width="10" height="18" rx="3"/><path d="M19 8v3M19 14v2"/>',
 "calm": '<circle cx="12" cy="12" r="9"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9.5h.01M15 9.5h.01"/>',
}
def card(icon, title, body):
    return '<article class="card"><div class="icon"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></div><h3>%s</h3><p>%s</p></article>' % (ICON[icon], title, body)

CARDS = [
 ("pool", "Basen i otwarta woda§Pool and open water", "Dwa tryby pływania. Na basenie wybierasz długość toru (25, 50 lub własną) i zaliczasz długości przyciskiem; na otwartej wodzie GPS jest tylko podpowiedzią.§Two swim modes. In the pool you pick the lane length (25, 50 or custom) and count lengths with a button; in open water GPS is only a hint."),
 ("list", "Dystanse Ice Cup§Ice Cup distances", "Lista 25, 50, 100, 250, 500, 750 i 1000 m — tak jak w regulaminie ICP. Aplikacja pamięta ostatni wybór.§The list 25, 50, 100, 250, 500, 750 and 1000 m — as in the ICP rules. The app remembers your last choice."),
 ("ruler", "Ręczna korekta dystansu§Manual distance correction", "GPS na nadgarstku w wodzie bywa niedokładny. Po wyjściu ustawiasz faktyczny dystans — i to on liczy się w statystykach Ice Swim.§Wrist GPS can drift in water. After you get out you set the real distance — and that is what Ice Swim's stats use."),
 ("temp", "Temperatura wody§Water temperature", "Wpisujesz ją po pływaniu, w zakresie od −2 do 15 °C. Domyślnie podpowiada wartość z ostatniego pływania w tym miejscu.§You enter it after the swim, from −2 to 15 °C. By default it suggests the value from your last swim at that place."),
 ("pin", "Miejsce§Place", "Własna lista miejsc ustawiana w Garmin Connect Mobile; na zegarku wybierasz z listy jednym przyciskiem.§Your own list of places set in Garmin Connect Mobile; on the watch you pick from the list with one button."),
 ("chart", "Czas a temperatura§Time vs temperature", "Najlepszy czas na dystansie, wyniki w zbliżonej temperaturze i grupy IWSA A/B/C — z poprawionego dystansu i zatrzymanego czasu.§Best time at a distance, results at similar temperatures and IWSA groups A/B/C — from the corrected distance and the stopped time."),
 ("swim", "Zapis jako pływanie§Recorded as a swim", "Aktywność trafia do Garmin Connect jako pływanie (basen lub otwarta woda), z polami dodatkowymi: poprawiony dystans, temperatura, miejsce i czas.§The activity goes to Garmin Connect as a swim (pool or open water), with extra fields: corrected distance, temperature, place and time."),
 ("btn", "Sterowanie przyciskami§Button controls", "W wodzie dotyk bywa zablokowany, więc wszystko da się zrobić przyciskami. Przycisk Wstecz nie wyłączy aplikacji w trakcie pływania.§Touch is often locked in water, so everything works with buttons. The Back button will not exit the app mid-swim."),
 ("calm", "Bez presji§No pressure", "Aplikacja nie sędziuje, nie liczy oficjalnych punktów i nigdy nie namawia, żeby zostać w wodzie dłużej.§The app does not judge, does not count official points and never urges you to stay in the water longer."),
]
def cards():
    return "".join(card(i, "⟦%s⟧" % t, "⟦%s⟧" % b) for i, t, b in CARDS)

def hero_how():
    h = '''  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <span class="badge">⟦Aplikacja na zegarki Garmin · w przygotowaniu§Garmin watch app · in development⟧</span>
          <h1>Ice Swim</h1>
          <p class="tagline">⟦Pływanie lodowe zapisane jak należy: dystans z listy Ice Cup, korekta dystansu, temperatura wody, miejsce i statystyki.§Ice swimming recorded properly: Ice Cup distances, distance correction, water temperature, place and stats.⟧</p>
          <div class="cta-row">
            <span class="btn btn-xl btn-soon" role="link" aria-disabled="true">⟦Connect IQ — wkrótce§Connect IQ — coming soon⟧</span>
            <a class="btn btn-ghost" href="#demo">⟦Wypróbuj demo§Try the demo⟧</a>
          </div>
          <p class="note">⟦Chcesz przetestować betę? <a href="{{link:support}}">Napisz do mnie</a>.§Want to test the beta? <a href="{{link:support}}">Write to me</a>.⟧</p>
          <p class="byline">⟦Tworzy Łukasz Pszenny, pływak lodowy z Bydgoszczy i autor <a href="@@COLD@@pl/" rel="noopener">Cold Dip</a>.§Made by Łukasz Pszenny, an ice swimmer from Bydgoszcz, Poland, and the author of <a href="@@COLD@@" rel="noopener">Cold Dip</a>.⟧</p>
        </div>
        <div>
          <!-- MOCKUP: makiety ekranów (assets/img/screens). Podmień na prawdziwe zrzuty z symulatora pod tymi samymi nazwami plików. -->
          <div class="watch-stage">
            <img class="w1" src="{{R}}assets/img/screens/distance-fenix-⟦pl§en⟧.webp" width="800" height="800" alt="⟦Makieta: wybór dystansu ICP na zegarku w stylu fēnix§Mockup: ICP distance picker on a fēnix-style watch⟧" decoding="async">
            <img class="w2" src="{{R}}assets/img/screens/swim-venu-⟦pl§en⟧.webp" width="800" height="800" alt="⟦Makieta: ekran pływania z czasem i długościami na zegarku w stylu Venu§Mockup: swim screen with time and lengths on a Venu-style watch⟧" fetchpriority="high">
            <img class="w3" src="{{R}}assets/img/screens/summary-venu-⟦pl§en⟧.webp" width="800" height="800" alt="⟦Makieta: podsumowanie pływania§Mockup: swim summary⟧" decoding="async">
          </div>
          <p class="mock-cap">⟦Ilustracja — makiety ekranów. Zrzuty z symulatora Garmin pojawią się przed premierą.§Illustration — screen mockups. Garmin simulator screenshots will replace them before release.⟧</p>
        </div>
      </div>
    </section>
    <div class="band"><div class="wrap"><ul class="chips">
      <li>⟦Basen i otwarta woda§Pool and open water⟧</li><li>⟦Dystanse ICP 25–1000 m§ICP distances 25–1000 m⟧</li><li>⟦Korekta dystansu§Distance correction⟧</li><li>⟦Temperatura wody i miejsce§Water temperature and place⟧</li><li>Venu · Forerunner · fēnix</li>
    </ul></div></div>

    <section id="features"><div class="wrap">
      <h2 class="sec-title">⟦Co potrafi§What it does⟧</h2>
      <p class="sec-lead">⟦Zrobiona pod pływanie w zimnej wodzie — od basenu po przerębel. Ty decydujesz, ile płyniesz.§Built for swimming in cold water — from the pool to the ice hole. You decide how far you swim.⟧</p>
      <div class="features">@@CARDS@@</div>
    </div></section>

    <section id="how" class="alt"><div class="wrap">
      <h2 class="sec-title">⟦Jak to działa§How it works⟧</h2>
      <p class="sec-lead">⟦Od wyboru dystansu do zapisu — w jednym przepływie, na przyciskach.§From picking a distance to saving — in one flow, on buttons.⟧</p>
      <div class="howto-grid">
        <div>
          <!-- MOCKUP VIDEO: film złożony z makiet (ffmpeg, tools/make_video.py). Podmień na nagranie z symulatora. -->
          <div class="player">
            <video src="{{R}}assets/video/ice-swim-promo-⟦pl§en⟧.mp4" poster="{{R}}assets/video/ice-swim-promo-⟦pl§en⟧.jpg" width="1280" height="720" preload="none" playsinline controls aria-label="⟦Film z makiet: Ice Swim od wyboru dystansu do zapisu§Mockup video: Ice Swim from distance selection to saving⟧"></video>
            <button class="player-big" type="button" aria-label="⟦Odtwórz film§Play video⟧"><span><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span></button>
            <div class="player-ui"><button class="player-btn" type="button" aria-label="⟦Odtwórz§Play⟧"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></button><div class="player-bar" tabindex="0" role="slider" aria-label="⟦Postęp filmu§Video progress⟧"><i></i></div><span class="player-time">0:00</span></div>
          </div>
          <p class="player-cap">⟦Animacja z makiet ekranów (~18 s), bez prawdziwych wyników. Nagranie z symulatora zastąpi ją po testach.§Animation built from screen mockups (~18 s), no real results. A simulator recording will replace it after testing.⟧</p>
        </div>
        <ol class="steps">
          <li>⟦<b>Wybierz tryb i dystans</b>: Basen lub Otwarta woda, potem dystans z listy ICP.§<b>Pick the mode and distance</b>: Pool or Open water, then a distance from the ICP list.⟧</li>
          <li>⟦<b>Płyń</b>. Na basenie zaliczasz długości przyciskiem; w otwartej wodzie czas po prostu leci.§<b>Swim</b>. In the pool you count lengths with a button; in open water the time just runs.⟧</li>
          <li>⟦<b>Koniec</b> zatrzymuje stoper aplikacji — wpisywanie na brzegu nie wydłuża Twojego czasu w statystykach.§<b>Finish</b> stops the app's timer — entering data on the shore does not lengthen your time in the stats.⟧</li>
          <li>⟦<b>Skoryguj dystans</b>, wpisz temperaturę wody i wybierz miejsce.§<b>Correct the distance</b>, enter the water temperature and choose the place.⟧</li>
          <li>⟦<b>Zapisz</b> i zobacz tempo oraz porównanie z poprzednim razem na tym dystansie.§<b>Save</b> and see the pace and comparison with your last time at this distance.⟧</li>
        </ol>
      </div>
    </div></section>
'''
    return h.replace("@@COLD@@", COLDDIP).replace("@@CARDS@@", cards())
