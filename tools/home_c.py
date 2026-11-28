"""Strona główna, część 3: ograniczenia, zegarki, status, poradniki, FAQ, kontakt."""
from common import EMAIL, COLDDIP

def faq_item(q, a):
    return '<details><summary><h3>⟦%s⟧</h3></summary><p class="answer">⟦%s⟧</p></details>' % (q, a)

FAQ = [
 ("Czy Ice Swim jest już w sklepie Connect IQ?§Is Ice Swim in the Connect IQ store yet?", "Jeszcze nie. Przycisk sklepu pojawi się tutaj po publikacji — do tego czasu jest oznaczony „wkrótce”.§Not yet. The store button will appear here after release — until then it is marked “coming soon”."),
 ("Ile kosztuje?§How much does it cost?", "Cena nie jest jeszcze ustalona. Informacja pojawi się razem z publikacją.§The price has not been decided yet. It will be announced with the release."),
 ("Dlaczego dystans trzeba korygować ręcznie?§Why do I have to correct the distance manually?", "GPS na nadgarstku w wodzie nie jest dokładny — ręka często jest pod wodą, a trasa zygzakuje. Na basenie GPS w ogóle nie pomaga. Dlatego Ice Swim traktuje GPS jako podpowiedź, a Ty po wyjściu ustawiasz dystans faktyczny. Więcej w <a href=\"{{link:g2}}\">poradniku</a>.§Wrist GPS is not accurate in water — your arm is often underwater and the track zigzags. In a pool GPS does not help at all. So Ice Swim treats GPS as a hint and after the swim you set the real distance. More in the <a href=\"{{link:g2}}\">guide</a>."),
 ("Czy w Garmin Connect zobaczę poprawiony dystans?§Will I see the corrected distance in Garmin Connect?", "Garmin Connect pokazuje dystans i czas zapisane natywnie przez zegarek — tego aplikacja nie może podmienić. Poprawiony dystans, temperaturę, miejsce i czas pływania zapisujemy w polach dodatkowych aktywności; zwykle widać je po instalacji aplikacji ze sklepu lub bety (nie przy ręcznym sideloadzie). Statystyki w aplikacji liczą się z poprawionego dystansu.§Garmin Connect shows the distance and time the watch recorded natively — the app cannot replace those. We store the corrected distance, temperature, place and swim time in additional activity fields; they usually appear when the app is installed from the store or a beta (not via manual sideloading). The in-app stats use the corrected distance."),
 ("Czy to oficjalna aplikacja Ice Cup? Czy liczy punkty?§Is this an official Ice Cup app? Does it count points?", "Nie. Ice Swim jest niezależną aplikacją stworzoną z myślą o pływakach lodowych, także tych z Ice Cup Poland. Nie sędziuje, nie liczy oficjalnych punktów i nie zastępuje pomiaru na zawodach. Oficjalne zasady: <a href=\"https://www.icp.org.pl/zasady\" rel=\"noopener\">icp.org.pl/zasady</a>.§No. Ice Swim is an independent app made with ice swimmers in mind, including those at Ice Cup Poland. It does not judge, count official points or replace timing at events. Official rules: <a href=\"https://www.icp.org.pl/zasady\" rel=\"noopener\">icp.org.pl/zasady</a>."),
 ("Czy zadziała na Garmin Swim 2?§Will it work on the Garmin Swim 2?", "Nie. Swim 2 obsługuje tylko tarcze zegarka, nie aplikacje Connect IQ, więc Ice Swim się na nim nie zainstaluje.§No. The Swim 2 only supports watch faces, not Connect IQ apps, so Ice Swim cannot be installed on it."),
 ("Na jakich zegarkach będzie działać?§Which watches will it run on?", "Planowane są Venu, Forerunner i fēnix z Connect IQ 3.3 lub nowszym — szczegóły i sprawdzarka modelu poniżej. Ostateczna lista zależy od testów w symulatorze i na zegarkach.§Venu, Forerunner and fēnix with Connect IQ 3.3 or newer are planned — see the details and the model checker below. The final list depends on testing in the simulator and on real watches."),
 ("Jak ustawię listę miejsc?§How do I set up my list of places?", "W ustawieniach aplikacji w Garmin Connect Mobile dopisujesz miejsca (do 24 znaków każde). Na zegarku wybierasz je z listy.§In the app settings in Garmin Connect Mobile you add places (up to 24 characters each). On the watch you pick one from the list."),
 ("Czy da się obsługiwać aplikację w wodzie i na zimnie?§Can I use the app in the water and in the cold?", "Sterowanie jest oparte na przyciskach, bo na wielu zegarkach dotyk w trakcie pływania jest blokowany. Dane (korekta, temperatura, miejsce) wpisujesz po wyjściu z wody.§Controls are button-based because touch is locked during swimming on many watches. You enter the data (correction, temperature, place) after leaving the water."),
 ("Czym różni się od Cold Dip?§How is it different from Cold Dip?", "<a href=\"@@COLD@@pl/\" rel=\"noopener\">Cold Dip</a> służy do morsowania i zimnych kąpieli. Ice Swim to osobna aplikacja do pływania w zimnej wodzie, z dystansami ICP i statystykami czas–temperatura.§<a href=\"@@COLD@@\" rel=\"noopener\">Cold Dip</a> is for cold-water dips. Ice Swim is a separate app for swimming in cold water, with ICP distances and time–temperature stats."),
 ("Jak dołączyć do bety?§How can I join the beta?", "Napisz na <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20beta\">@@MAIL@@</a> i podaj model zegarka. Beta będzie instalowana ze sklepu Connect IQ.§Write to <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20beta\">@@MAIL@@</a> and include your watch model. The beta will be installed through the Connect IQ store."),
]

LIMITS = [
 ("Dystans w Garmin Connect§Distance in Garmin Connect", "Connect pokazuje dystans i czas natywne. Poprawiony dystans jest w polu dodatkowym i w statystykach aplikacji.§Connect shows the native distance and time. The corrected distance lives in an additional field and in the app's stats."),
 ("Pola dodatkowe§Additional fields", "Zwykle widać je w Connect po instalacji aplikacji ze sklepu lub bety, nie przy ręcznym sideloadzie.§They usually show in Connect after installing from the store or a beta, not via manual sideloading."),
 ("Autonawroty i styl§Auto-turns and stroke type", "W pierwszej wersji długości na basenie zaliczasz przyciskiem. Automatyczne wykrywanie nawrotów i stylu dopiero po testach.§In the first version you count pool lengths with a button. Automatic turn and stroke detection only after testing."),
 ("Tętno§Heart rate", "Aplikacja zapisuje żywy odczyt, jeśli zegarek go ma. Archiwum z paska HRM-Swim jest niedostępne dla aplikacji Connect IQ.§The app records the live reading if the watch has one. The HRM-Swim strap archive is not available to Connect IQ apps."),
 ("Garmin Swim 2§Garmin Swim 2", "Nie obsługuje aplikacji Connect IQ (tylko tarcze), więc Ice Swim go nie obejmie.§Does not support Connect IQ apps (watch faces only), so Ice Swim will not cover it."),
 ("Czas w Connect§Time in Connect", "Zegar Garmin Connect może liczyć dalej podczas wpisywania danych. Statystyki Ice Swim używają czasu zatrzymanego przy „Koniec”.§The Garmin Connect clock may keep running while you enter data. Ice Swim stats use the time stopped at “Finish”."),
]

def home_tail():
    faqs = "".join(faq_item(q, a) for q, a in FAQ)
    limits = "".join('<article class="card"><h3>⟦%s⟧</h3><p>⟦%s⟧</p></article>' % (t, b) for t, b in LIMITS)
    h = '''
    <section id="limits" class="alt"><div class="wrap">
      <h2 class="sec-title">⟦Uczciwie o ograniczeniach§Honest about the limits⟧</h2>
      <p class="sec-lead">⟦Platforma Garmin Connect IQ ma swoje granice. Lepiej znać je z góry.§The Garmin Connect IQ platform has its limits. Better to know them up front.⟧</p>
      <div class="features">@@LIMITS@@</div>
    </div></section>

    <section id="watches"><div class="wrap">
      <h2 class="sec-title">⟦Czy zadziała na Twoim zegarku?§Will it work on your watch?⟧</h2>
      <p class="sec-lead">⟦Planowane rodziny: Venu, Forerunner i fēnix z Connect IQ 3.3 lub nowszym. Wpisz model, żeby sprawdzić. Lista końcowa zależy od testów.§Planned families: Venu, Forerunner and fēnix with Connect IQ 3.3 or newer. Type a model to check. The final list depends on testing.⟧</p>
      <div class="checker"><label class="f" for="model-q">⟦Model zegarka§Watch model⟧</label><input type="text" id="model-q" placeholder="Venu 3, Forerunner 265, fēnix 7…" autocomplete="off"><p class="checker-out note" id="model-out" aria-live="polite" style="margin:0"></p></div>
      <ul class="model-list" id="model-list"></ul>
      <div class="callout warn" style="margin-top:18px">⟦<strong>Swim 2 nie jest obsługiwany</strong> — to zegarek tylko z tarczami. Starsze modele bez wyboru tekstu (np. pierwsze Venu, Forerunner 55) są „do potwierdzenia”.§<strong>The Swim 2 is not supported</strong> — it only runs watch faces. Older models without a text picker (e.g. the original Venu, Forerunner 55) are “to be confirmed”.⟧</div>
    </div></section>

    <section id="status" class="alt"><div class="wrap">
      <h2 class="sec-title">⟦Status projektu§Project status⟧</h2>
      <ol class="timeline">
        <li class="now"><small>⟦Teraz§Now⟧</small><b>⟦Prototyp§Prototype⟧</b>⟦Kod pierwszej wersji gotowy; sprawdzanie na symulatorze Garmin.§First-version code is written; checking in the Garmin simulator.⟧</li>
        <li><small>⟦Dalej§Next⟧</small><b>⟦Testy na zegarkach§Tests on watches⟧</b>⟦Zapis FIT, przyciski, dotyk, pamięć.§FIT recording, buttons, touch, memory.⟧</li>
        <li><small>⟦Potem§Then⟧</small><b>Beta</b>⟦Mała grupa pływaków, instalacja ze sklepu.§A small group of swimmers, installed via the store.⟧</li>
        <li><small>⟦Cel§Goal⟧</small><b>⟦Publikacja§Release⟧</b>⟦Connect IQ Store — przycisk pojawi się tutaj.§Connect IQ Store — the button will appear here.⟧</li>
      </ol>
    </div></section>

    <section id="guides"><div class="wrap">
      <h2 class="sec-title">⟦Poradnik§Guides⟧</h2>
      <div class="guides">
        <a class="card guide-card" href="{{link:g1}}"><h3>⟦Dystanse ICP i kategorie temperatury IWSA§ICP distances and IWSA temperature categories⟧</h3><p>⟦Skrót zasad, z których korzysta aplikacja.§A summary of the rules the app uses.⟧</p></a>
        <a class="card guide-card" href="{{link:g2}}"><h3>⟦GPS w wodzie i ręczna korekta dystansu§GPS in water and manual distance correction⟧</h3><p>⟦Dlaczego zegarek się myli i co z tym zrobić.§Why the watch gets it wrong and what to do about it.⟧</p></a>
      </div>
    </div></section>

    <section id="faq" class="alt"><div class="wrap">
      <h2 class="sec-title">FAQ</h2>
      <p class="sec-lead">⟦Najczęstsze pytania przed premierą.§Common questions before release.⟧</p>
      <div class="faq">@@FAQS@@</div>
    </div></section>

    <section id="contact"><div class="wrap"><div class="request-box">
      <h2 class="sec-title">⟦Chcesz testować Ice Swim albo masz pomysł?§Want to test Ice Swim or have an idea?⟧</h2>
      <p class="sec-lead">⟦Szukam pływaków lodowych na betę — basen i otwarta woda, Venu, Forerunner albo fēnix. Napisz i podaj model zegarka.§I am looking for ice swimmers for the beta — pool and open water, Venu, Forerunner or fēnix. Write and include your watch model.⟧</p>
      <div class="cta-row"><a class="btn" href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20beta">⟦Napisz do Łukasza§Write to Łukasz⟧</a><a class="btn btn-ghost" href="{{link:support}}">⟦Wsparcie i kontakt§Support and contact⟧</a><span class="btn btn-soon" role="link" aria-disabled="true">⟦Connect IQ — wkrótce§Connect IQ — coming soon⟧</span></div>
    </div></div></section>
  </main>
'''
    return h.replace("@@LIMITS@@", limits).replace("@@FAQS@@", faqs).replace("@@COLD@@", COLDDIP).replace("@@MAIL@@", EMAIL)
