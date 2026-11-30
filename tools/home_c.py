"""Strona główna, część 3: ograniczenia, zegarki, status, poradniki, FAQ, kontakt."""
import json, re
from common import EMAIL, COLDDIP, SITE, store_btns, sub_lang

def faq_item(q, a):
    return '<details><summary><h3>⟦%s⟧</h3></summary><p class="answer">⟦%s⟧</p></details>' % (q, a)

FAQ = [
 ("Czy Ice Swim jest już w sklepie Connect IQ?§Is Ice Swim in the Connect IQ store yet?", "Jeszcze nie. Przycisk sklepu pojawi się tutaj po publikacji — do tego czasu jest oznaczony „wkrótce”.§Not yet. The store button will appear here after release — until then it is marked “coming soon”."),
 ("Ile kosztuje? Czym różni się wersja darmowa od Pro?§How much does it cost? What is the difference between Free and Pro?", "Pływanie i bezpieczeństwo (ekran IWSA, wibracje) są za darmo, razem z ostatnim wynikiem, historią 5 ostatnich pływań i 3 miejscami. Pro dodaje pełną historię (do 100 pływań), statystyki czas–temperatura, rekordy PB, tętno na żywo i średnie, 8 miejsc i własne progi ostrzeżeń. Pływania zapisują się do 100 także w wersji darmowej, więc po odblokowaniu Pro nic nie przepada. Cena Pro: cena wkrótce. Tabela jest <a href=\"#pro\">wyżej</a>.§Swimming and safety (the IWSA screen, vibrations) are free, along with the last result, a history of the last 5 swims and 3 places. Pro adds full history (up to 100 swims), time–temperature stats, personal bests, live and average heart rate, 8 places and custom warning thresholds. Swims are stored up to 100 even in the free version, so nothing is lost when you unlock Pro. Pro price: coming soon. The table is <a href=\"#pro\">above</a>."),
 ("Jak odblokować Pro?§How do I unlock Pro?", "Na dwa sposoby. <b>1. Kod klubowy</b> (Pro za darmo dla członków klubów partnerskich): w telefonie otwórz Garmin Connect → urządzenie → Ice Swim → Ustawienia → „Kod klubowy”, wpisz kod od klubu i zsynchronizuj zegarek. <b>2. Zakup przez KiezelPay</b>: zegarek pokaże 6-cyfrowy kod, który wpisujesz na kzl.io/code; po zapłacie Pro odblokuje się samo. Zakup jeszcze nie działa, a cena to „cena wkrótce”.§Two ways. <b>1. A club code</b> (free Pro for members of partner clubs): on your phone open Garmin Connect → your device → Ice Swim → Settings → “Kod klubowy”, type the code from your club and sync the watch. <b>2. Buying through KiezelPay</b>: the watch shows a 6-digit code that you enter at kzl.io/code; after payment Pro unlocks by itself. Buying does not work yet and the price is “coming soon”."),
 ("Jak działa kod klubowy i jak go dostać dla swojego klubu?§How does the club code work and how can my club get one?", "Kod daje Pro bez opłat członkom klubu partnerskiego. Sprawdza się go lokalnie na zegarku — nigdzie nie jest wysyłany — a wielkość liter, spacje i myślniki nie mają znaczenia. Zły kod niczego nie odblokowuje, a usunięcie kodu z ustawień zdejmuje Pro. Kod dostajesz od swojego klubu; ta strona go nie podaje. Prowadzisz klub lub grupę i chcesz kod dla członków? Napisz na <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20kod%20klubowy\">@@MAIL@@</a>.§The code gives members of a partner club Pro at no charge. It is checked locally on the watch — it is not sent anywhere — and case, spaces and dashes do not matter. A wrong code unlocks nothing and removing the code from the settings removes Pro. You get the code from your club; this site does not publish it. Do you run a club or group and want a code for your members? Write to <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20kod%20klubowy\">@@MAIL@@</a>."),
 ("Dlaczego dystans trzeba korygować ręcznie?§Why do I have to correct the distance manually?", "GPS na nadgarstku w wodzie nie jest dokładny — ręka często jest pod wodą, a trasa zygzakuje. Na basenie GPS w ogóle nie pomaga. Dlatego Ice Swim traktuje GPS jako podpowiedź, a Ty po wyjściu ustawiasz dystans faktyczny. Więcej w <a href=\"{{link:g2}}\">poradniku</a>.§Wrist GPS is not accurate in water — your arm is often underwater and the track zigzags. In a pool GPS does not help at all. So Ice Swim treats GPS as a hint and after the swim you set the real distance. More in the <a href=\"{{link:g2}}\">guide</a>."),
 ("Czy w Garmin Connect zobaczę poprawiony dystans?§Will I see the corrected distance in Garmin Connect?", "W Garmin Connect aktywność nazywa się „Pływanie lodowe” („Ice Swim” po angielsku). Garmin Connect pokazuje dystans i czas zapisane natywnie przez zegarek — tego aplikacja nie może podmienić. Poprawiony dystans, temperaturę, miejsce i czas pływania zapisujemy w polach dodatkowych aktywności; zwykle widać je po instalacji aplikacji ze sklepu lub bety (nie przy ręcznym sideloadzie). Statystyki w aplikacji liczą się z poprawionego dystansu.§In Garmin Connect the activity is named “Ice Swim” (“Pływanie lodowe” in Polish). Garmin Connect shows the distance and time the watch recorded natively — the app cannot replace those. We store the corrected distance, temperature, place and swim time in additional activity fields; they usually appear when the app is installed from the store or a beta (not via manual sideloading). The in-app stats use the corrected distance."),
 ("Czy to oficjalna aplikacja Ice Cup? Czy liczy punkty?§Is this an official Ice Cup app? Does it count points?", "Nie. Ice Swim jest niezależną aplikacją stworzoną z myślą o pływakach lodowych, także tych z Ice Cup Poland. Nie sędziuje, nie liczy oficjalnych punktów i nie zastępuje pomiaru na zawodach. Oficjalne zasady: <a href=\"https://www.icp.org.pl/zasady\" rel=\"noopener\">icp.org.pl/zasady</a>.§No. Ice Swim is an independent app made with ice swimmers in mind, including those at Ice Cup Poland. It does not judge, count official points or replace timing at events. Official rules: <a href=\"https://www.icp.org.pl/zasady\" rel=\"noopener\">icp.org.pl/zasady</a>."),
 ("Czy zadziała na Garmin Swim 2?§Will it work on the Garmin Swim 2?", "Nie. Swim 2 obsługuje tylko tarcze zegarka, nie aplikacje Connect IQ, więc Ice Swim się na nim nie zainstaluje.§No. The Swim 2 only supports watch faces, not Connect IQ apps, so Ice Swim cannot be installed on it."),
 ("Czy aplikacja mówi, jak długo mogę być w wodzie?§Does the app tell me how long I can stay in the water?", "Pokazuje tylko orientacyjny limit wg kategorii IWSA (A: 8 min, B: 15, C: 30, D: brak) i wibruje przy 75% oraz 100%, a po przekroczeniu limitu powtarza ostrzeżenie co 30 s, z podświetleniem ekranu. To podpowiedź, nie ocena Twojego stanu. Aplikacja nie namawia, żeby zostać w wodzie, i nie zastępuje asekuracji — jeśli czujesz dreszcze, drętwienie albo zawroty głowy, wychodź z wody.§It only shows an indicative limit by IWSA category (A: 8 min, B: 15, C: 30, D: none) and vibrates at 75% and 100%, then repeats the warning every 30 s with the backlight on once the limit is passed. It is a hint, not an assessment of your condition. The app never urges you to stay in and does not replace safety cover — if you feel shivering, numbness or dizziness, get out of the water."),
 ("Co znaczy „PB w kat. B”?§What does “PB in cat. B” mean?", "Funkcja Pro. Rekord osobisty liczony osobno dla dystansu, trybu (basen / otwarta woda) i kategorii temperatury wody. Do PB liczą się tylko pływania, w których dystans mieści się w ±10% planowanego.§A Pro feature. A personal best counted separately for distance, mode (pool / open water) and water temperature category. Only swims whose distance is within ±10% of the planned one count towards a PB."),
 ("Na jakich zegarkach będzie działać?§Which watches will it run on?", "W manifeście są Venu 2/2 Plus/2S/3/3S/4/X1, Forerunner 55/165/170/255/265/570/955/965/970 oraz fēnix 6/7/8/9/E. Odłożone: Venu (1) i Venu Sq. Na razie sprawdzałem aplikację w symulatorze (Venu 2 Plus, fēnix 7, Forerunner 55, Venu X1, Forerunner 970); test na prawdziwym zegarku jeszcze przede mną. Sprawdzarka modelu jest niżej.§The manifest includes Venu 2/2 Plus/2S/3/3S/4/X1, Forerunner 55/165/170/255/265/570/955/965/970 and fēnix 6/7/8/9/E. Postponed: Venu (1) and Venu Sq. So far I have checked the app in the simulator (Venu 2 Plus, fēnix 7, Forerunner 55, Venu X1, Forerunner 970); a test on a real watch is still ahead. The model checker is below."),
 ("Jak ustawię listę miejsc?§How do I set up my list of places?", "W ustawieniach aplikacji w Garmin Connect Mobile dopisujesz do 8 miejsc w Pro, 3 w wersji darmowej (do 24 znaków każde). Na zegarku wybierasz je z listy razem z ostatnio użytymi.§In the app settings in Garmin Connect Mobile you add up to 8 places in Pro, 3 in the free version (up to 24 characters each). On the watch you pick one from the list together with recently used ones."),
 ("Czy da się obsługiwać aplikację w wodzie i na zimnie?§Can I use the app in the water and in the cold?", "Tak. Na ekranie pływania dotyk jest ignorowany (krople), a START i BACK wystarczą. Na Venu, gdy dotyk jest zablokowany, działa tryb tylko na przyciskach: START = +, BACK = −, po 4 s bez ruchu wartość się zatwierdza. Korektę, temperaturę i miejsce ustawiasz po wyjściu z wody.§Yes. On the swim screen touch is ignored (water drops) and START and BACK are enough. On Venu with touch locked there is a button-only mode: START = +, BACK = −, and after 4 s idle the value is confirmed. You set the correction, temperature and place after leaving the water."),
 ("Co, jeśli zaliczę długość przez pomyłkę?§What if I count a length by mistake?", "Na basenie naciśnij BACK w ciągu 5 s od długości — aplikacja pokaże „Cofnięto długość”. Ograniczenie: znacznik okrążenia w pliku aktywności zostaje, ale dystans po korekcie i tak ustawiasz po wyjściu z wody.§In the pool press BACK within 5 s of the length — the app shows “Cofnięto długość” (length undone). One limitation: the lap marker stays in the activity file, but you set the corrected distance after leaving the water anyway."),
 ("Czy aplikacja używa °F, yd i mil?§Does the app use °F, yards and miles?", "Tak, według ustawień zegarka: temperatura w °F (także zakresy kategorii IWSA) i dystans z GPS w yd / mi. Dystanse ICP — plan, korekta i długość basenu — zostają w metrach, bo to nazwy konkurencji. Do pliku aktywności zawsze trafiają °C i metry. Zakres temperatury w aplikacji to −5,0…25,0 °C.§Yes, following your watch settings: temperature in °F (including the IWSA category ranges) and GPS distance in yd / mi. ICP distances — plan, correction and pool length — stay in metres because they are the event names. The activity file always gets °C and metres. The temperature range in the app is −5.0…25.0 °C."),
 ("Czym różni się od Cold Dip?§How is it different from Cold Dip?", "<a href=\"@@COLD@@pl/\" rel=\"noopener\">Cold Dip</a> służy do morsowania i zimnych kąpieli. Ice Swim to osobna aplikacja do pływania w zimnej wodzie, z dystansami ICP i statystykami czas–temperatura.§<a href=\"@@COLD@@\" rel=\"noopener\">Cold Dip</a> is for cold-water dips. Ice Swim is a separate app for swimming in cold water, with ICP distances and time–temperature stats."),
 ("Jak ją zainstaluję?§How will I install it?", "Po publikacji — z aplikacji Connect IQ Store na telefonie (nie z Google Play ani App Store). Link ze strony otwarty na telefonie przeniesie Cię od razu do tej aplikacji; na komputerze zeskanuj kod QR albo skopiuj link i wyślij go sobie na telefon. Na razie sklepu nie ma, więc przycisk jest oznaczony „wkrótce”.§After release — from the Connect IQ Store app on your phone (not from Google Play or the App Store). The link on this page opens straight in that app when you tap it on your phone; on a computer scan the QR code or copy the link and send it to your phone. There is no store listing yet, so the button says “coming soon”."),
 ("Co dzieje się z adresem e-mail z formularza?§What happens to the email address from the form?", "Domyślnie formularz tylko otwiera Twój program pocztowy z gotową wiadomością — strona niczego sama nie wysyła. Adres służy wyłącznie do odpowiedzi na zgłoszenie (powiadomienie o premierze lub beta), bez newslettera. Na prośbę usunę korespondencję. Szczegóły: polityka prywatności.§By default the form only opens your mail app with a ready message — the page sends nothing itself. The address is used only to answer your request (a release notification or the beta), with no newsletter. I will delete the correspondence on request. Details: the privacy policy."),
 ("Jak dołączyć do bety?§How can I join the beta?", "Napisz na <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20beta\">@@MAIL@@</a> i podaj model zegarka. Beta będzie instalowana ze sklepu Connect IQ.§Write to <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20beta\">@@MAIL@@</a> and include your watch model. The beta will be installed through the Connect IQ store."),
]

LIMITS = [
 ("Dystans w Garmin Connect§Distance in Garmin Connect", "Connect pokazuje dystans i czas natywne. Poprawiony dystans jest w polu dodatkowym i w statystykach aplikacji.§Connect shows the native distance and time. The corrected distance lives in an additional field and in the app's stats."),
 ("Pola dodatkowe§Additional fields", "Zwykle widać je w Connect po instalacji aplikacji ze sklepu lub bety, nie przy ręcznym sideloadzie.§They usually show in Connect after installing from the store or a beta, not via manual sideloading."),
 ("Limity IWSA są orientacyjne§IWSA limits are indicative", "Ekran bezpieczeństwa i wibracje to podpowiedź według kategorii IWSA. Aplikacja nie jest sprzętem ratunkowym, nie sędziuje i nie zastępuje asekuracji.§The safety screen and vibrations are a hint based on IWSA categories. The app is not rescue equipment, does not judge and does not replace safety cover."),
 ("Długości na basenie§Pool lengths", "Długości zaliczasz przyciskiem. Automatyczne wykrywanie nawrotów i stylu na razie nie jest częścią aplikacji.§You count lengths with a button. Automatic turn and stroke detection is not part of the app for now."),
 ("Tętno§Heart rate", "W Pro aplikacja pokazuje tętno na żywo z czujnika zegarka, a średnie zapisuje w historii. Archiwum z paska HRM-Swim jest niedostępne dla aplikacji Connect IQ.§In Pro the app shows live heart rate from the watch sensor and stores the average in the history. The HRM-Swim strap archive is not available to Connect IQ apps."),
 ("Venu (1), Venu Sq i Swim 2§Venu (1), Venu Sq and Swim 2", "Venu (1) i Venu Sq są odłożone na później. Garmin Swim 2 nie obsługuje aplikacji Connect IQ (tylko tarcze).§Venu (1) and Venu Sq are postponed. The Garmin Swim 2 does not support Connect IQ apps (watch faces only)."),
]

def home_tail():
    faqs = "".join(faq_item(q, a) for q, a in FAQ)
    limits = "".join('<article class="card"><h3>⟦%s⟧</h3><p>⟦%s⟧</p></article>' % (t, b) for t, b in LIMITS)
    h = '''
    <section id="limits" class="alt" data-mfold="⟦Pokaż wszystkie ograniczenia§Show all limits⟧"><div class="wrap">
      <h2 class="sec-title">⟦Uczciwie o ograniczeniach§Honest about the limits⟧</h2>
      <p class="sec-lead">⟦Platforma Garmin Connect IQ ma swoje granice. Lepiej znać je z góry.§The Garmin Connect IQ platform has its limits. Better to know them up front.⟧</p>
      <div class="features">@@LIMITS@@</div>
    </div></section>

    <section id="watches"><div class="wrap">
      <h2 class="sec-title">⟦Czy zadziała na Twoim zegarku?§Will it work on your watch?⟧</h2>
      <p class="sec-lead">⟦Wersja 0.3.0 ma w manifeście Venu, Forerunner i fēnix z Connect IQ 3.3 lub nowszym. Wpisz model, żeby sprawdzić. Na razie przeklikane tylko w symulatorze (oznaczone zielono) — testy na zegarkach jeszcze przed nami.§Version 0.3.0 has Venu, Forerunner and fēnix with Connect IQ 3.3 or newer in the manifest. Type a model to check. So far only clicked through in the simulator (marked green) — tests on real watches are still ahead.⟧</p>
      <div class="checker"><label class="f" for="model-q">⟦Model zegarka§Watch model⟧</label><input type="text" id="model-q" placeholder="Venu 3, Forerunner 265, fēnix 7…" autocomplete="off"><p class="checker-out note" id="model-out" aria-live="polite" style="margin:0"></p></div>
      <ul class="model-list" id="model-list"></ul>
      <div class="callout warn" style="margin-top:18px">⟦<strong>Swim 2 nie jest obsługiwany</strong> — to zegarek tylko z tarczami. <strong>Venu (1) i Venu Sq są odłożone</strong> na później (brak wyboru tekstu, mało przycisków). Wersje fēnix 6/7/8/9 i Forerunner obejmują warianty (np. S, X, Pro, Music) z manifestu.§<strong>The Swim 2 is not supported</strong> — it only runs watch faces. <strong>Venu (1) and Venu Sq are postponed</strong> (no text picker, few buttons). The fēnix 6/7/8/9 and Forerunner entries cover the variants (e.g. S, X, Pro, Music) from the manifest.⟧</div>
    </div></section>

    <section id="status" class="alt" data-mfold="⟦Pokaż status projektu§Show the project status⟧"><div class="wrap">
      <h2 class="sec-title">⟦Status projektu§Project status⟧</h2>
      <ol class="timeline">
        <li class="now"><small>⟦Teraz§Now⟧</small><b>⟦Prototyp v0.3.0§Prototype v0.3.0⟧</b>⟦Aplikacja napisana; testy w symulatorze Garmin (Venu 2 Plus, fēnix 7, FR 55, Venu X1, FR 970).§The app is written; tests in the Garmin simulator (Venu 2 Plus, fēnix 7, FR 55, Venu X1, FR 970).⟧</li>
        <li><small>⟦Dalej§Next⟧</small><b>⟦Testy na zegarku§Tests on a watch⟧</b>⟦Przed testami na zegarku: zapis FIT, przyciski, dotyk, tętno, pamięć.§Not tested on a watch yet: FIT recording, buttons, touch, heart rate, memory.⟧</li>
        <li><small>⟦Potem§Then⟧</small><b>Beta</b>⟦Mała grupa pływaków, instalacja ze sklepu.§A small group of swimmers, installed via the store.⟧</li>
        <li><small>⟦Cel§Goal⟧</small><b>⟦Publikacja§Release⟧</b>⟦Connect IQ Store — przycisk pojawi się tutaj.§Connect IQ Store — the button will appear here.⟧</li>
      </ol>
    </div></section>


    <section id="notify" class="notify"><div class="wrap"><div class="request-box">
      <h2 class="sec-title">⟦Powiadom mnie o premierze albo zgłoś się do bety§Notify me at launch or join the beta⟧</h2>
      <p class="sec-lead">⟦Ice Swim jest prototypem testowanym w symulatorze. Zostaw adres i napisz, jaki masz zegarek — odezwę się, gdy będzie premiera albo beta.§Ice Swim is a prototype tested in the simulator. Leave your email and tell me which watch you have — I will write when the release or the beta is ready.⟧</p>
      <form class="notify-form" data-ice-form novalidate>
        <fieldset><legend>⟦Czego chcesz?§What do you want?⟧</legend>
          <label class="nf-chip"><input type="checkbox" name="want" value="notify" checked><span>⟦Powiadomienie o premierze§Launch notification⟧</span></label>
          <label class="nf-chip"><input type="checkbox" name="want" value="beta"><span>⟦Chcę testować betę§I want to test the beta⟧</span></label>
        </fieldset>
        <fieldset><legend>⟦Jaki masz zegarek?§Which watch do you have?⟧</legend>
          <label class="nf-chip"><input type="radio" name="family" value="Venu"><span>Venu</span></label>
          <label class="nf-chip"><input type="radio" name="family" value="Forerunner"><span>Forerunner</span></label>
          <label class="nf-chip"><input type="radio" name="family" value="fenix"><span>fēnix</span></label>
          <label class="nf-chip"><input type="radio" name="family" value="other"><span>⟦Inny§Other⟧</span></label>
        </fieldset>
        <div class="nf-fields">
          <label class="nf-field"><span>E-mail</span><input type="email" name="email" required autocomplete="email" inputmode="email" maxlength="254"></label>
          <label class="nf-field"><span>⟦Model zegarka (opcjonalnie)§Watch model (optional)⟧</span><input type="text" name="model" maxlength="120" autocomplete="off" placeholder="Venu 3, FR 265, fēnix 7…"></label>
          <label class="nf-field nf-wide"><span>⟦Wiadomość (opcjonalnie)§Message (optional)⟧</span><textarea name="message" maxlength="2000" rows="3"></textarea></label>
        </div>
        <input class="nf-hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button type="submit" class="btn nf-submit">⟦Wyślij§Send⟧</button>
        <p class="nf-status" role="status" aria-live="polite"></p>
      </form>
      <p class="search-note nf-privacy">⟦Adres służy tylko do odpowiedzi na to zgłoszenie. Bez newslettera; napisz, a usunę. Wolisz zwykły mail? <a href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20beta" data-mail-alt>@@MAIL@@</a>§The address is used only to answer this request. No newsletter; write to me and I will delete it. Prefer plain email? <a href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20beta" data-mail-alt>@@MAIL@@</a>⟧</p>
    </div></div></section>

    <section id="guides"><div class="wrap">
      <h2 class="sec-title">⟦Poradnik§Guides⟧</h2>
      <div class="guides">
        <a class="card guide-card" href="{{link:g1}}"><h3>⟦Dystanse ICP i kategorie temperatury IWSA§ICP distances and IWSA temperature categories⟧</h3><p>⟦Skrót zasad, z których korzysta aplikacja.§A summary of the rules the app uses.⟧</p></a>
        <a class="card guide-card" href="{{link:g2}}"><h3>⟦GPS w wodzie i ręczna korekta dystansu§GPS in water and manual distance correction⟧</h3><p>⟦Dlaczego zegarek się myli i co z tym zrobić.§Why the watch gets it wrong and what to do about it.⟧</p></a>
      </div>
    </div></section>

    <section id="faq" class="alt" data-mfold="⟦Pokaż wszystkie pytania§Show all questions⟧"><div class="wrap">
      <h2 class="sec-title">FAQ</h2>
      <p class="sec-lead">⟦Najczęstsze pytania przed premierą.§Common questions before release.⟧</p>
      <div class="faq">@@FAQS@@</div>
    </div></section>


    <section id="clubs" class="alt"><div class="wrap">
      <h2 class="sec-title">⟦Dla klubów i grup§For clubs and groups⟧</h2>
      <p class="sec-lead">⟦Prowadzisz klub, grupę albo fanpage pływaków lodowych? Możesz pokazać Ice Swim swoim członkom. Kluby partnerskie mogą dostać kod klubowy, który daje członkom Pro za darmo. Poniżej gotowy tekst, grafiki i plakat A4 z kodem QR do strony.§Run a club, group or fan page for ice swimmers? Feel free to show Ice Swim to your members. Partner clubs can get a club code that gives members Pro for free. Below: a ready text, graphics and an A4 poster with a QR code to this site.⟧</p>
      <div class="clubs-box">
        <div>
          <label class="share-label" for="club-text">⟦Tekst do skopiowania§Text to copy⟧</label>
          <textarea id="club-text" class="share-text" rows="9" readonly>⟦❄️ Pływasz lodowo z zegarkiem Garmin? Ice Swim to aplikacja Connect IQ (prototyp, testy w symulatorze): dystanse Ice Cup 25–1000 m, ekran bezpieczeństwa IWSA z orientacyjnym limitem czasu, korekta dystansu po pływaniu, temperatura wody i rekordy PB (Pro; kluby partnerskie mogą dostać kod). Wkrótce w Connect IQ Store. Tworzy pływak lodowy z Bydgoszczy. 👉 @@SITE@@§❄️ Ice swimming with a Garmin watch? Ice Swim is a Connect IQ app (a prototype tested in the simulator): Ice Cup distances 25–1000 m, an IWSA safety screen with an indicative time limit, distance correction after the swim, water temperature and personal bests. Coming soon to the Connect IQ Store. Made by an ice swimmer from Bydgoszcz, Poland. 👉 @@SITE@@en/⟧</textarea>
          <div class="btn-row clubs-actions">
            <button type="button" class="btn" data-copy-target="club-text">⟦Kopiuj tekst§Copy text⟧</button>
            <button type="button" class="btn btn-ghost" data-share data-share-text="⟦Ice Swim — pływanie lodowe na zegarku Garmin§Ice Swim — ice swimming on your Garmin watch⟧">⟦Udostępnij stronę§Share the site⟧</button>
          </div>
        </div>
        <div class="clubs-media">
          <a class="share-dl" href="{{R}}assets/img/og-⟦pl§en⟧.jpg" download="ice-swim-⟦pl§en⟧-1200x630.jpg"><img src="{{R}}assets/img/og-⟦pl§en⟧.jpg" width="1200" height="630" loading="lazy" decoding="async" alt="⟦Grafika Ice Swim 1200×630§Ice Swim graphic 1200×630⟧"><span>⟦⬇ Grafika 1200×630 (link w poście)§⬇ Graphic 1200×630 (link post)⟧</span></a>
          <a class="share-dl" href="{{R}}assets/img/share/ice-swim-post-⟦pl§en⟧.jpg" download="ice-swim-post-⟦pl§en⟧.jpg"><img src="{{R}}assets/img/share/ice-swim-post-⟦pl§en⟧.jpg" width="1080" height="1350" loading="lazy" decoding="async" alt="⟦Pionowa grafika Ice Swim 4:5§Vertical Ice Swim graphic 4:5⟧"><span>⟦⬇ Grafika 4:5 (post)§⬇ Graphic 4:5 (feed post)⟧</span></a>
        </div>
      </div>
      <div class="clubs-offers">
        <article class="card"><h3>⟦🖨️ Plakat A4 z kodem QR§🖨️ A4 poster with a QR code⟧</h3><p>⟦Na szatnię, saunę albo tablicę ogłoszeń. Kod QR prowadzi na tę stronę.§For the changing room, the sauna or the club notice board. The QR code leads to this site.⟧</p>
          <div class="btn-row"><a class="btn btn-sm" href="{{R}}assets/posters/ice-swim-plakat-⟦pl§en⟧.pdf" download>⟦⬇ Pobierz PDF§⬇ Download PDF⟧</a><a class="btn btn-ghost btn-sm" href="{{R}}assets/posters/ice-swim-plakat-⟦pl§en⟧.png" download>⟦⬇ Pobierz PNG§⬇ Download PNG⟧</a></div></article>
        <article class="card"><h3>⟦⌚ Beta w klubie§⌚ A beta in your club⟧</h3><p>⟦Chcesz, żeby kilku pływaków z klubu przetestowało Ice Swim? Napisz, ile osób i jakie macie zegarki.§Want a few swimmers from your club to test Ice Swim? Write how many people and which watches you have.⟧</p>
          <a class="btn btn-ghost btn-sm" data-mail-alt href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20klub&amp;body=Cze%C5%9B%C4%87%20%C5%81ukasz%2C%0A%0A">⟦Napisz o swoim klubie§Write about your club⟧</a></article>
        <article class="card"><h3>⟦🔑 Kod klubowy Pro§🔑 Pro club code⟧</h3><p>⟦Klub partnerski może dostać kod, który odblokowuje Pro za darmo wszystkim jego członkom. Kod wpisuje się w Garmin Connect (Ustawienia aplikacji → „Kod klubowy”). Napisz do mnie — kod wysyłam e-mailem, nie publikuję go na stronie.§A partner club can get a code that unlocks Pro for free for all its members. It is typed in Garmin Connect (app settings → “Kod klubowy”). Write to me — I send the code by email and do not publish it on the site.⟧</p>
          <a class="btn btn-ghost btn-sm" data-mail-alt href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20kod%20klubowy&amp;body=Cze%C5%9B%C4%87%20%C5%81ukasz%2C%0A%0A">⟦Poproś o kod dla klubu§Ask for a club code⟧</a></article>
      </div>
    </div></section>

    <section id="support" hidden data-flag="showSupport"><div class="wrap"><div class="request-box support-box">
      <h2 class="sec-title">⟦Postaw kawę§Buy me a coffee⟧</h2>
      <p class="sec-lead">⟦Jeśli Ice Swim Ci się przyda, możesz wesprzeć jego rozwój.§If Ice Swim turns out useful to you, you can support its development.⟧</p>
      <a class="btn" id="support-link" href="#">⟦Postaw kawę§Buy me a coffee⟧</a>
    </div></div></section>

    <section id="contact"><div class="wrap"><div class="request-box">
      <h2 class="sec-title">⟦Chcesz testować Ice Swim albo masz pomysł?§Want to test Ice Swim or have an idea?⟧</h2>
      <p class="sec-lead">⟦Szukam pływaków lodowych na betę — basen i otwarta woda, Venu, Forerunner albo fēnix. Napisz i podaj model zegarka.§I am looking for ice swimmers for the beta — pool and open water, Venu, Forerunner or fēnix. Write and include your watch model.⟧</p>
      <div class="cta-row"><a class="btn" data-mail-alt href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20beta">⟦Napisz do Łukasza§Write to Łukasz⟧</a><a class="btn btn-ghost" href="{{link:support}}">⟦Wsparcie i kontakt§Support and contact⟧</a>@@STORE@@</div>
    </div></div></section>
  </main>
'''
    return h.replace("@@STORE@@", store_btns("btn")).replace("@@SITE@@", SITE).replace("@@LIMITS@@", limits).replace("@@FAQS@@", faqs).replace("@@COLD@@", COLDDIP).replace("@@MAIL@@", EMAIL)


def faq_ld(lang):
    """FAQPage JSON-LD (jak w Cold Dip) z tych samych pytań i odpowiedzi co sekcja FAQ."""
    def txt(x): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", sub_lang(x, lang).replace("@@COLD@@", COLDDIP).replace("@@MAIL@@", EMAIL))).strip()
    ent = [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in FAQ]
    return '<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ent}, ensure_ascii=False)
