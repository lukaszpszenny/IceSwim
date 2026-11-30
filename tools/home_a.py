"""Strona główna, część 1: hero, funkcje, jak to działa."""
from common import EMAIL, COLDDIP, store_btns

ICON = {
 "pool": '<path d="M3 8h18M3 13c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2M3 18c2 0 2-2 4-2s2 2 4 2 2-2 4-2 2 2 4 2"/>',
 "list": '<path d="M5 7h14M5 12h14M5 17h14"/><circle cx="9" cy="7" r="1.6" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.6" fill="currentColor" stroke="none"/><circle cx="15" cy="17" r="1.6" fill="currentColor" stroke="none"/>',
 "ruler": '<path d="M3 16 16 3l5 5L8 21z"/><path d="m7 12 2 2m1-5 2 2m1-5 2 2"/>',
 "temp": '<path d="M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0z"/>',
 "pin": '<path d="M12 21s7-5.2 7-11a7 7 0 1 0-14 0c0 5.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.2"/>',
 "chart": '<path d="M4 4v16h16"/><path d="m8 15 3-4 3 2 4-6"/>',
 "swim": '<circle cx="16" cy="6" r="2"/><path d="m4 14 5-3 4 2 3-3M3 19c2 0 2-1.5 4-1.5S9 19 11 19s2-1.5 4-1.5S17 19 19 19s2-1 2-1"/>',
 "btn": '<rect x="7" y="3" width="10" height="18" rx="3"/><path d="M19 8v3M19 14v2"/>',
 "shield": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.500 7-4.500 7-9V6z"/><path d="M12 8v5M12 16h.01"/>',
 "bell": '<path d="M6 16V11a6 6 0 1 1 12 0v5l1.500 2h-15z"/><path d="M10 21h4"/>',
 "heart": '<path d="M12 20s-7-4.400-7-10a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 5.600-7 10-7 10z"/>',
 "trophy": '<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5a3 3 0 0 0 3 4M16 6h3a3 3 0 0 1-3 4M12 13v4M9 20h6"/>',
 "undo": '<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/>',
 "calm": '<circle cx="12" cy="12" r="9"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9.5h.01M15 9.5h.01"/>',
}
def card(icon, title, body):
    return '<article class="card"><div class="icon"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></div><h3>%s</h3><p>%s</p></article>' % (ICON[icon], title, body)

CARDS = [
 ("pool", "Basen i otwarta woda§Pool and open water", "Basen: długość 25, 50, 20, 33 m lub własna 10–100 m, długości zaliczasz przyciskiem, a przypadkową cofniesz BACK-iem w ciągu 5 s. Otwarta woda: GPS jest tylko podpowiedzią.§Pool: lane length 25, 50, 20, 33 m or custom 10–100 m, lengths counted with a button, and an accidental one is undone with BACK within 5 s. Open water: GPS is only a hint."),
 ("list", "Dystanse Ice Cup§Ice Cup distances", "Lista 25, 50, 100, 250, 500, 750 i 1000 m jak w regulaminie ICP — albo „bez celu”. Aplikacja pamięta ostatni wybór.§The list 25, 50, 100, 250, 500, 750 and 1000 m as in the ICP rules — or “no target”. The app remembers your last choice."),
 ("shield", "Ekran bezpieczeństwa IWSA§IWSA safety screen", "Przed wejściem: kategoria A/B/C/D z temperatury wody, orientacyjny limit czasu i przypomnienie o asekuracji. Można go wyłączyć w ustawieniach.§Before you enter: category A/B/C/D from the water temperature, an indicative time limit and a reminder to have safety cover. It can be switched off in the settings."),
 ("bell", "Wibracja przy 75% i 100%§Vibration at 75% and 100%", "Zegarek wibruje przy 75% i 100% orientacyjnego limitu (A: 8 min, B: 15, C: 30), potem co 30 s, z podświetleniem ekranu. Na basenie także po przepłynięciu planowanego dystansu.§The watch vibrates at 75% and 100% of the indicative limit (A: 8 min, B: 15, C: 30), then every 30 s, with the backlight on. In the pool also when the planned distance is done."),
 ("heart", "Tętno na żywo§Live heart rate", "Pro: tętno z czujnika zegarka widać na ekranie pływania, a średnie zapisuje się w historii.§Pro: heart rate from the watch sensor shows on the swim screen and the average is stored in the history."),
 ("ruler", "Korekta po wyjściu z wody§Correction after the swim", "Dystans (krok 1 → 5 → 10 m przy przytrzymaniu), temperatura wody (0,1 → 0,5 → 1,0 °C, od −5 do 25 °C) i miejsce. Domyślna temperatura: z ostatniego pływania w tym miejscu, inaczej 2,0 °C.§Distance (step 1 → 5 → 10 m when held), water temperature (0.1 → 0.5 → 1.0 °C, from −5 to 25 °C) and place. Default temperature: from your last swim at that place, otherwise 2.0 °C."),
 ("trophy", "Rekordy PB§Personal bests", "Pro: PB osobno dla dystansu, trybu (basen / otwarta woda) i kategorii temperatury: „NOWY REKORD”, „PB w kat. B”, „+0:05 do PB”. Liczą się pływania w ±10% planowanego dystansu.§Pro: PB separately for distance, mode (pool / open water) and temperature category: “NEW RECORD”, “PB in cat. B”, “+0:05 to PB”. Swims within ±10% of the planned distance count."),
 ("chart", "Historia i statystyki§History and stats", "Ostatnie 5 pływań za darmo; w Pro do 100 oraz statystyki: najlepszy czas ogółem i w każdej kategorii IWSA — z poprawionego dystansu i zatrzymanego czasu.§The last 5 swims are free; Pro keeps up to 100 and adds stats: the best time overall and in each IWSA category — from the corrected distance and the stopped time."),
 ("pin", "Miejsce§Place", "Lista miejsc ustawiana w Garmin Connect Mobile (3 za darmo, do 8 w Pro, po 24 znaki) plus ostatnio użyte; na zegarku wybierasz z listy.§A list of places set in Garmin Connect Mobile (3 free, up to 8 in Pro, 24 characters each) plus recently used; on the watch you pick from the list."),
 ("temp", "Jednostki i godzina§Units and clock", "Temperatura w °F oraz dystans z GPS w yd / mi — zgodnie z ustawieniami zegarka. Dystanse ICP zostają w metrach, bo to nazwy konkurencji. Na ekranie pływania widać też godzinę (12 / 24 h), jeśli mieści się w kole.§Temperature in °F and GPS distance in yd / mi — as set on your watch. ICP distances stay in metres because they are the names of the events. The swim screen also shows the time of day (12 / 24 h) when it fits the round display."),
 ("undo", "„Zakończyć?” i „Wróć do pływania”§“Finish?” and “Back to swimming”", "Przycisk Wstecz w wodzie nie zamyka aplikacji — pyta „Zakończyć pływanie?” i zatrzymuje Twój czas. Na ekranie zapisu możesz zapisać, edytować, odrzucić albo wrócić do pływania.§The Back button in the water does not close the app — it asks “Finish the swim?” and freezes your time. On the save screen you can save, edit, discard or go back to swimming."),
 ("btn", "Sterowanie przyciskami§Button controls", "Dotyk na ekranie pływania jest ignorowany (krople). Na Venu, gdy dotyk jest zablokowany: START = +, BACK = −, po 4 s bez ruchu wartość się zatwierdza.§Touch on the swim screen is ignored (water drops). On Venu with touch locked: START = +, BACK = −, and after 4 s idle the value is confirmed."),
 ("swim", "Zapis jako pływanie§Recorded as a swim", "Aktywność trafia do Garmin Connect jako pływanie o nazwie „Pływanie lodowe” („Ice Swim” po angielsku), z polami dodatkowymi: poprawiony dystans, temperatura, miejsce, czas pływania i planowany dystans.§The activity goes to Garmin Connect as a swim named “Ice Swim” (“Pływanie lodowe” in Polish), with extra fields: corrected distance, temperature, place, swim time and planned distance."),
]
def cards():
    return "".join(card(i, "⟦%s⟧" % t, "⟦%s⟧" % b) for i, t, b in CARDS)

def hero_how():
    h = '''  <main id="main">
    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <span class="badge">⟦Prototyp v0.3.0 · testy w symulatorze§Prototype v0.3.0 · tested in the simulator⟧</span>
          <h1>Ice Swim</h1>
          <p class="tagline">⟦Pływanie lodowe zapisane jak należy: dystanse Ice Cup, ekran bezpieczeństwa IWSA, korekta dystansu, temperatura wody, rekordy PB i statystyki.§Ice swimming recorded properly: Ice Cup distances, IWSA safety screen, distance correction, water temperature, PB records and stats.⟧</p>
          <div class="cta-row">
            @@STORE@@
            <a class="btn btn-ghost" href="#demo">⟦Wypróbuj demo§Try the demo⟧</a>
          </div>
          <p class="search-note" data-store-note hidden>⟦Albo wyszukaj „Ice Swim” w aplikacji Connect IQ Store na telefonie — Ice Swim instaluje się z niej, nie z Google Play ani App Store.§Or search “Ice Swim” in the Connect IQ Store app on your phone — Ice Swim installs from it, not from Google Play or the App Store.⟧</p>
          <p class="search-note" data-store-phone hidden>⟦Link otworzy się od razu w aplikacji Connect IQ Store.§The link opens straight in the Connect IQ Store app.⟧</p>
          <div class="store-qr" data-store-desktop hidden><div class="qr-img" aria-hidden="false"></div><div><p>⟦Zeskanuj telefonem — strona aplikacji otworzy się w Connect IQ Store.§Scan with your phone — the app page opens in the Connect IQ Store.⟧</p><button type="button" class="btn btn-ghost btn-sm" data-copy-store>⟦Kopiuj link§Copy link⟧</button></div></div>
          <p class="note">⟦Chcesz przetestować betę albo wiedzieć o premierze? <a href="#notify">Zostaw adres</a>.§Want to test the beta or hear about the release? <a href="#notify">Leave your email</a>.⟧</p>
          <p class="byline">⟦Tworzy Łukasz Pszenny, pływak lodowy z Bydgoszczy i autor <a href="@@COLD@@pl/" rel="noopener">Cold Dip</a>.§Made by Łukasz Pszenny, an ice swimmer from Bydgoszcz, Poland, and the author of <a href="@@COLD@@" rel="noopener">Cold Dip</a>.⟧</p>
        </div>
        <div>
          <!-- Telefony: krótka pętla z prawdziwych zrzutów (tools/make_loop.py). Ładuje się tylko na wąskim ekranie (assets/js/extras.js). -->
          <figure class="hero-loop"><video class="loop-video" data-src="{{R}}assets/video/ice-swim-loop.mp4" poster="{{R}}assets/video/ice-swim-loop.jpg" width="480" height="480" autoplay muted loop playsinline preload="none" aria-label="⟦Pętla ze zrzutów z symulatora: ekran bezpieczeństwa, pływanie, ostrzeżenie przy 75%, rekord PB§Loop of simulator screenshots: safety screen, swimming, warning at 75%, a personal best⟧"></video><figcaption>⟦Zrzuty z symulatora Garmin (Venu 2 Plus), v0.3.0.§Garmin simulator screenshots (Venu 2 Plus), v0.3.0.⟧</figcaption></figure>
          <div class="hero-stage-wrap">
          <!-- Prawdziwe zrzuty z symulatora Garmin (fēnix 7, Venu 2 Plus), wersja 0.3.0; źródło: tools/real_screens.py -->
          <div class="watch-stage">
            <img class="w1" src="{{R}}assets/img/screens/bezpieczenstwo-fenix.webp" width="260" height="260" alt="⟦Zrzut z symulatora (fēnix 7): ekran bezpieczeństwa IWSA przed wejściem§Simulator screenshot (fēnix 7): IWSA safety screen before entering⟧" decoding="async">
            <img class="w2" src="{{R}}assets/img/screens/plywanie-venu.webp" width="416" height="416" alt="⟦Zrzut z symulatora (Venu 2 Plus): ekran pływania z czasem, długościami i tętnem§Simulator screenshot (Venu 2 Plus): swim screen with time, lengths and heart rate⟧" fetchpriority="high">
            <img class="w3" src="{{R}}assets/img/screens/pb-fenix.webp" width="260" height="260" alt="⟦Zrzut z symulatora (fēnix 7): podsumowanie z rekordem PB§Simulator screenshot (fēnix 7): summary with a personal best⟧" decoding="async">
          </div>
          <p class="mock-cap">⟦Prawdziwe zrzuty z symulatora Garmin (Venu 2 Plus, fēnix 7), wersja 0.3.0. Interfejs po polsku.§Real Garmin simulator screenshots (Venu 2 Plus, fēnix 7), version 0.3.0. Polish interface.⟧</p>
          </div>
        </div>
      </div>
    </section>
    <div class="band"><div class="wrap"><ul class="chips">
      <li>⟦Basen i otwarta woda§Pool and open water⟧</li><li>⟦Dystanse ICP 25–1000 m§ICP distances 25–1000 m⟧</li><li>⟦Ekran bezpieczeństwa IWSA§IWSA safety screen⟧</li><li>⟦Korekta dystansu§Distance correction⟧</li><li>⟦Rekordy PB (Pro)§PB records (Pro)⟧</li><li>Venu · Forerunner · fēnix</li>
    </ul></div></div>

    <section id="features" data-mfold="⟦Pokaż wszystkie funkcje§Show all features⟧"><div class="wrap">
      <h2 class="sec-title">⟦Co potrafi§What it does⟧</h2>
      <p class="sec-lead">⟦Zrobiona pod pływanie w zimnej wodzie — od basenu po przerębel. Ty decydujesz, ile płyniesz.§Built for swimming in cold water — from the pool to the ice hole. You decide how far you swim.⟧</p>
      <div class="features">@@CARDS@@</div>
    </div></section>

    @@PRO@@
    <section id="how" class="alt" data-mfold="⟦Pokaż wszystkie kroki§Show all steps⟧"><div class="wrap">
      <h2 class="sec-title">⟦Jak to działa§How it works⟧</h2>
      <p class="sec-lead">⟦Od wyboru dystansu do zapisu — w jednym przepływie, na przyciskach.§From picking a distance to saving — in one flow, on buttons.⟧</p>
      <div class="howto-grid">
        <div>
          <!-- Film złożony ze zrzutów z symulatora Garmin (ffmpeg, tools/make_video.py). -->
          <div class="player">
            <video src="{{R}}assets/video/ice-swim-promo-⟦pl§en⟧.mp4" poster="{{R}}assets/video/ice-swim-promo-⟦pl§en⟧.jpg" width="1280" height="720" preload="none" playsinline controls aria-label="⟦Film ze zrzutów z symulatora: Ice Swim od wyboru dystansu do rekordu PB§Video from simulator screenshots: Ice Swim from distance selection to a personal best⟧"></video>
            <button class="player-big" type="button" aria-label="⟦Odtwórz film§Play video⟧"><span><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span></button>
            <div class="player-ui"><button class="player-btn" type="button" aria-label="⟦Odtwórz§Play⟧"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></button><div class="player-bar" tabindex="0" role="slider" aria-label="⟦Postęp filmu§Video progress⟧"><i></i></div><span class="player-time">0:00</span></div>
          </div>
          <p class="player-cap">⟦Animacja (~20 s) ze zrzutów z symulatora Garmin (Venu 2 Plus), wersja 0.3.0. Dane w zrzutach są testowe.§Animation (~20 s) built from Garmin simulator screenshots (Venu 2 Plus), version 0.3.0. The data in the screenshots is test data.⟧</p>
        </div>
        <ol class="steps">
          <li>⟦<b>Wybierz tryb, dystans, miejsce i temperaturę wody</b>: basen lub otwarta woda, dystans z listy ICP.§<b>Pick the mode, distance, place and water temperature</b>: pool or open water, a distance from the ICP list.⟧</li>
          <li>⟦<b>Ekran bezpieczeństwa</b>: kategoria IWSA, orientacyjny limit czasu i przypomnienie o asekuracji.§<b>Safety screen</b>: IWSA category, an indicative time limit and a safety reminder.⟧</li>
          <li>⟦<b>Płyń</b>: czas, długości i tętno. Wibracja przy 75% i 100% limitu.§<b>Swim</b>: time, lengths and heart rate. Vibration at 75% and 100% of the limit.⟧</li>
          <li>⟦<b>„Zakończyć pływanie?”</b> zatrzymuje Twój czas — wpisywanie na brzegu go nie wydłuża.§<b>“Finish the swim?”</b> freezes your time — entering data on the shore does not extend it.⟧</li>
          <li>⟦<b>Skoryguj dystans</b> i temperaturę wody. Na zapisie możesz też wrócić do pływania.§<b>Correct the distance</b> and water temperature. On the save screen you can also go back to swimming.⟧</li>
          <li>⟦<b>Zapisz</b> i zobacz podsumowanie: tempo, PB w kategorii temperatury i różnicę do rekordu.§<b>Save</b> and see the summary: pace, PB in the temperature category and the gap to your record.⟧</li>
        </ol>
      </div>
    </div></section>
'''
    return h.replace("@@STORE@@", store_btns("btn btn-xl")).replace("@@COLD@@", COLDDIP).replace("@@CARDS@@", cards()).replace("@@PRO@@", open(__import__("os").path.join(__import__("os").path.dirname(__file__), "home_a_pro.html"), encoding="utf-8").read())
