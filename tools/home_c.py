"""Strona główna, część 3: ograniczenia, zegarki, status, poradniki, FAQ, kontakt."""
import json, re
from common import EMAIL, COLDDIP, HEATDIP, COLDDIP_STORE, HEATDIP_STORE, FACE_MORS_STORE, FACE_LEVEL_STORE, FACE_HEAT_STORE, SITE, store_btns, sub_lang

def faq_item(q, a):
    return '<details><summary><h3>⟦%s⟧</h3></summary><p class="answer">⟦%s⟧</p></details>' % (q, a)

FAQ = [
 ("Gdzie pobrać Ice Swim?§Where do I get Ice Swim?", "Z aplikacji Connect IQ Store na telefonie — wyszukaj „Ice Swim”. Kod QR i link do sklepu znajdziesz na górze tej strony.§From the Connect IQ Store app on your phone — search for “Ice Swim”. The QR code and the store link are at the top of this page."),
 ("Ile kosztuje? Czym różni się wersja darmowa od Pro?§How much does it cost? What is the difference between Free and Pro?", "Pływanie i bezpieczeństwo (ekran IWSA, wibracje) są za darmo, razem z ostatnim wynikiem, historią 5 ostatnich pływań i 3 miejscami. Pro kosztuje 4,99 USD jednorazowo (bez subskrypcji) i dodaje pełną historię (do 100 pływań), statystyki czas–temperatura, rekordy PB, tętno na żywo i średnie, 8 miejsc i własne progi ostrzeżeń. Pływania zapisują się do 100 także w wersji darmowej, więc po zakupie Pro nic nie przepada. Tabela jest <a href=\"#pro\">wyżej</a>.§Swimming and safety (the IWSA screen, vibrations) are free, along with the last result, a history of the last 5 swims and 3 places. Pro costs $4.99 one-time (no subscription) and adds full history (up to 100 swims), time–temperature stats, personal bests, live and average heart rate, 8 places and custom warning thresholds. Swims are stored up to 100 even in the free version, so nothing is lost when you buy Pro. The table is <a href=\"#pro\">above</a>."),
 ("Jak kupić Pro?§How do I buy Pro?", "Na ekranie Pro w aplikacji naciśnij START — zegarek pokaże 6-cyfrowy kod. Wpisz go na kzl.io/code i zapłać (płatności obsługuje KiezelPay); po chwili Pro odblokuje się samo. Zegarek potrzebuje do tego połączenia z telefonem. Zakup jest jednorazowy, 4,99 USD.§Open the Pro screen in the app and press START — the watch shows a 6-digit code. Enter it at kzl.io/code and pay (payments are handled by KiezelPay); after a moment Pro unlocks by itself. The watch needs a phone connection for this. It is a one-time purchase, $4.99."),
 ("Jak działa zniżka dla klubów (−50%) i jak ją dostać?§How does the club discount (50% off) work and how can my club get it?", "Kluby partnerskie dostają kod rabatowy KiezelPay, który obniża cenę Pro o połowę. Członek klubu wpisuje go na stronie płatności kzl.io/code (po wpisaniu kodu z zegarka). Aplikacja nie zna kodu i niczego nim nie odblokowuje — to zwykły kod rabatowy przy płatności. Kod dostajesz od swojego klubu; ta strona go nie podaje. Prowadzisz klub lub grupę i chcesz kod dla członków? Napisz na <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20kod%20rabatowy%20dla%20klubu\">@@MAIL@@</a>.§Partner clubs get a KiezelPay discount code that takes half off the Pro price. A club member enters it on the kzl.io/code payment page (after entering the code from the watch). The app does not know the code and unlocks nothing with it — it is an ordinary discount code at checkout. You get the code from your club; this site does not publish it. Do you run a club or group and want a code for your members? Write to <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20kod%20rabatowy%20dla%20klubu\">@@MAIL@@</a>."),
 ("Dlaczego dystans trzeba korygować ręcznie?§Why do I have to correct the distance manually?", "GPS na nadgarstku w wodzie nie jest dokładny — ręka często jest pod wodą, a trasa zygzakuje. Na basenie GPS w ogóle nie pomaga. Dlatego Ice Swim traktuje GPS jako podpowiedź, a Ty po wyjściu ustawiasz dystans faktyczny. Więcej w <a href=\"{{link:g2}}\">poradniku</a>.§Wrist GPS is not accurate in water — your arm is often underwater and the track zigzags. In a pool GPS does not help at all. So Ice Swim treats GPS as a hint and after the swim you set the real distance. More in the <a href=\"{{link:g2}}\">guide</a>."),
 ("Czy w Garmin Connect zobaczę poprawiony dystans?§Will I see the corrected distance in Garmin Connect?", "W Garmin Connect aktywność nazywa się „Pływanie lodowe” („Ice Swim” po angielsku). Garmin Connect pokazuje dystans i czas zapisane natywnie przez zegarek — tego aplikacja nie może podmienić. Poprawiony dystans, temperaturę, miejsce i czas pływania zapisujemy w polach dodatkowych aktywności; zwykle widać je po instalacji aplikacji ze sklepu (nie przy ręcznym sideloadzie). Statystyki w aplikacji liczą się z poprawionego dystansu.§In Garmin Connect the activity is named “Ice Swim” (“Pływanie lodowe” in Polish). Garmin Connect shows the distance and time the watch recorded natively — the app cannot replace those. We store the corrected distance, temperature, place and swim time in additional activity fields; they usually appear when the app is installed from the store (not via manual sideloading). The in-app stats use the corrected distance."),
 ("Czy to oficjalna aplikacja Ice Cup? Czy liczy punkty?§Is this an official Ice Cup app? Does it count points?", "Nie. Ice Swim jest niezależną aplikacją stworzoną z myślą o pływakach lodowych, także tych z Ice Cup Poland. Nie sędziuje, nie liczy oficjalnych punktów i nie zastępuje pomiaru na zawodach. Oficjalne zasady: <a href=\"https://www.icp.org.pl/zasady\" rel=\"noopener\">icp.org.pl/zasady</a>.§No. Ice Swim is an independent app made with ice swimmers in mind, including those at Ice Cup Poland. It does not judge, count official points or replace timing at events. Official rules: <a href=\"https://www.icp.org.pl/zasady\" rel=\"noopener\">icp.org.pl/zasady</a>."),
 ("Czy zadziała na Garmin Swim 2?§Will it work on the Garmin Swim 2?", "Nie. Swim 2 obsługuje tylko tarcze zegarka, nie aplikacje Connect IQ, więc Ice Swim się na nim nie zainstaluje.§No. The Swim 2 only supports watch faces, not Connect IQ apps, so Ice Swim cannot be installed on it."),
 ("Czy aplikacja mówi, jak długo mogę być w wodzie?§Does the app tell me how long I can stay in the water?", "Pokazuje tylko orientacyjny limit wg kategorii IWSA (A: 8 min, B: 15, C: 30, D: brak) i wibruje przy 75% oraz 100%, a po przekroczeniu limitu powtarza ostrzeżenie co 30 s, z podświetleniem ekranu. To podpowiedź, nie ocena Twojego stanu. Aplikacja nie namawia, żeby zostać w wodzie, i nie zastępuje asekuracji — jeśli czujesz dreszcze, drętwienie albo zawroty głowy, wychodź z wody.§It only shows an indicative limit by IWSA category (A: 8 min, B: 15, C: 30, D: none) and vibrates at 75% and 100%, then repeats the warning every 30 s with the backlight on once the limit is passed. It is a hint, not an assessment of your condition. The app never urges you to stay in and does not replace safety cover — if you feel shivering, numbness or dizziness, get out of the water."),
 ("Co znaczy „PB w kat. B”?§What does “PB in cat. B” mean?", "Funkcja Pro. Rekord osobisty liczony osobno dla dystansu, trybu (basen / otwarta woda) i kategorii temperatury wody. Do PB liczą się tylko pływania, w których dystans mieści się w ±10% planowanego.§A Pro feature. A personal best counted separately for distance, mode (pool / open water) and water temperature category. Only swims whose distance is within ±10% of the planned one count towards a PB."),
 ("Na jakich zegarkach działa?§Which watches does it run on?", "Obsługiwane są Venu 2/2 Plus/2S/3/3S/4/X1, Forerunner 55/165/170/255/265/570/955/965/970 oraz fēnix 6/7/8/9/E. Nieobsługiwane: Venu (1) i Venu Sq. Sprawdzarka modelu jest niżej.§Supported: Venu 2/2 Plus/2S/3/3S/4/X1, Forerunner 55/165/170/255/265/570/955/965/970 and fēnix 6/7/8/9/E. Not supported: Venu (1) and Venu Sq. The model checker is below."),
 ("Jak ustawię listę miejsc?§How do I set up my list of places?", "W ustawieniach aplikacji w Garmin Connect Mobile dopisujesz do 8 miejsc w Pro, 3 w wersji darmowej (do 24 znaków każde). Na zegarku wybierasz je z listy razem z ostatnio użytymi.§In the app settings in Garmin Connect Mobile you add up to 8 places in Pro, 3 in the free version (up to 24 characters each). On the watch you pick one from the list together with recently used ones."),
 ("Czy da się obsługiwać aplikację w wodzie i na zimnie?§Can I use the app in the water and in the cold?", "Tak. Na ekranie pływania dotyk jest ignorowany (krople), a START i BACK wystarczą. Na Venu, gdy dotyk jest zablokowany, działa tryb tylko na przyciskach: START = +, BACK = −, po 4 s bez ruchu wartość się zatwierdza. Korektę, temperaturę i miejsce ustawiasz po wyjściu z wody.§Yes. On the swim screen touch is ignored (water drops) and START and BACK are enough. On Venu with touch locked there is a button-only mode: START = +, BACK = −, and after 4 s idle the value is confirmed. You set the correction, temperature and place after leaving the water."),
 ("Co, jeśli zaliczę długość przez pomyłkę?§What if I count a length by mistake?", "Na basenie naciśnij BACK w ciągu 5 s od długości — aplikacja pokaże „Cofnięto długość”. Ograniczenie: znacznik okrążenia w pliku aktywności zostaje, ale dystans po korekcie i tak ustawiasz po wyjściu z wody.§In the pool press BACK within 5 s of the length — the app shows “Cofnięto długość” (length undone). One limitation: the lap marker stays in the activity file, but you set the corrected distance after leaving the water anyway."),
 ("Czy aplikacja używa °F, yd i mil?§Does the app use °F, yards and miles?", "Tak, według ustawień zegarka: temperatura w °F (także zakresy kategorii IWSA) i dystans z GPS w yd / mi. Dystanse ICP — plan, korekta i długość basenu — zostają w metrach, bo to nazwy konkurencji. Do pliku aktywności zawsze trafiają °C i metry. Zakres temperatury w aplikacji to −5,0…25,0 °C.§Yes, following your watch settings: temperature in °F (including the IWSA category ranges) and GPS distance in yd / mi. ICP distances — plan, correction and pool length — stay in metres because they are the event names. The activity file always gets °C and metres. The temperature range in the app is −5.0…25.0 °C."),
 ("Czym różni się od Cold Dip?§How is it different from Cold Dip?", "<a href=\"@@COLD@@pl/\" rel=\"noopener\">Cold Dip</a> służy do morsowania i zimnych kąpieli. Ice Swim to osobna aplikacja do pływania w zimnej wodzie, z dystansami ICP i statystykami czas–temperatura.§<a href=\"@@COLD@@\" rel=\"noopener\">Cold Dip</a> is for cold-water dips. Ice Swim is a separate app for swimming in cold water, with ICP distances and time–temperature stats."),
 ("Jak ją zainstaluję?§How do I install it?", "Z aplikacji Connect IQ Store na telefonie (nie z Google Play ani App Store): wyszukaj „Ice Swim”. Link ze strony otwarty na telefonie przeniesie Cię od razu do tej aplikacji; na komputerze zeskanuj kod QR albo skopiuj link i wyślij go sobie na telefon.§From the Connect IQ Store app on your phone (not from Google Play or the App Store): search for “Ice Swim”. The link on this page opens straight in that app when you tap it on your phone; on a computer scan the QR code or copy the link and send it to your phone."),
 ("Co dzieje się z adresem e-mail z formularza?§What happens to the email address from the form?", "Domyślnie formularz tylko otwiera Twój program pocztowy z gotową wiadomością — strona niczego sama nie wysyła. Adres służy wyłącznie do odpowiedzi na wiadomość, bez newslettera. Na prośbę usunę korespondencję. Szczegóły: polityka prywatności.§By default the form only opens your mail app with a ready message — the page sends nothing itself. The address is used only to answer your message, with no newsletter. I will delete the correspondence on request. Details: the privacy policy."),
 ("Jak zgłosić błąd lub pomysł?§How do I report a bug or an idea?", "Napisz na <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim\">@@MAIL@@</a> i podaj model zegarka oraz wersję aplikacji (widoczną w Garmin Connect IQ Store). Odpowiadam osobiście.§Write to <a href=\"mailto:@@MAIL@@?subject=Ice%20Swim\">@@MAIL@@</a> and include your watch model and the app version (shown in the Connect IQ Store). I reply personally."),
]

LIMITS = [
 ("Dystans w Garmin Connect§Distance in Garmin Connect", "Connect pokazuje dystans i czas natywne. Poprawiony dystans jest w polu dodatkowym i w statystykach aplikacji.§Connect shows the native distance and time. The corrected distance lives in an additional field and in the app's stats."),
 ("Pola dodatkowe§Additional fields", "Zwykle widać je w Connect po instalacji aplikacji ze sklepu, nie przy ręcznym sideloadzie.§They usually show in Connect after installing from the store, not via manual sideloading."),
 ("Limity IWSA są orientacyjne§IWSA limits are indicative", "Ekran bezpieczeństwa i wibracje to podpowiedź według kategorii IWSA. Aplikacja nie jest sprzętem ratunkowym, nie sędziuje i nie zastępuje asekuracji.§The safety screen and vibrations are a hint based on IWSA categories. The app is not rescue equipment, does not judge and does not replace safety cover."),
 ("Długości na basenie§Pool lengths", "Długości zaliczasz przyciskiem. Automatyczne wykrywanie nawrotów i stylu nie jest częścią aplikacji.§You count lengths with a button. Automatic turn and stroke detection is not part of the app."),
 ("Tętno§Heart rate", "W Pro aplikacja pokazuje tętno na żywo z czujnika zegarka, a średnie zapisuje w historii. Archiwum z paska HRM-Swim jest niedostępne dla aplikacji Connect IQ.§In Pro the app shows live heart rate from the watch sensor and stores the average in the history. The HRM-Swim strap archive is not available to Connect IQ apps."),
 ("Venu (1), Venu Sq i Swim 2§Venu (1), Venu Sq and Swim 2", "Venu (1) i Venu Sq nie są obsługiwane. Garmin Swim 2 nie obsługuje aplikacji Connect IQ (tylko tarcze).§Venu (1) and Venu Sq are not supported. The Garmin Swim 2 does not support Connect IQ apps (watch faces only)."),
]

def app_card(img, name, lead, price, links):
    btns = "".join('<a class="btn %s btn-sm" href="%s" rel="noopener" target="_blank">⟦%s⟧</a>' % (c, u, t) for c, u, t in links)
    return ('<article class="card app-card"><img src="{{R}}assets/img/%s" width="72" height="72" alt="" loading="lazy" decoding="async">'
            '<div><h4>%s</h4><p>⟦%s⟧</p>%s<div class="btn-row">%s</div></div></article>') % (
            img, name, lead, ('<p class="app-price">⟦%s⟧</p>' % price) if price else "", btns)

def apps_html():
    st = "Connect IQ Store§Connect IQ Store"
    return (
      app_card("colddip-icon.webp", "Cold Dip", "Aplikacja do morsowania i zimnych kąpieli: timer, temperatura wody, historia i statystyki.§An app for cold-water dips and ice baths: timer, water temperature, history and stats.", "Darmowa, Pro opcjonalnie§Free, Pro optional",
               [("btn", "@@COLDSTORE@@", st), ("btn-ghost", "@@COLD@@⟦pl/§⟧", "Strona Cold Dip§Cold Dip website")]) +
      app_card("heatdip-icon.webp", "Heat Dip", "Aplikacja do saunowania: rundy sauna–chłodzenie–odpoczynek, tętno i temperatura kabiny.§A sauna app: sauna–cooling–rest rounds, heart rate and cabin temperature.", "14 dni za darmo, potem 2,99 USD§14 days free, then $2.99",
               [("btn", "@@HEATSTORE@@", st), ("btn-ghost", "@@HEAT@@⟦pl/§⟧", "Strona Heat Dip§Heat Dip website")]))

def faces_html():
    st = "Connect IQ Store§Connect IQ Store"
    return (
      app_card("face-mors.webp", "Mors – tarcza", "Animowana tarcza z morsem dla pływaków lodowych — mors reaguje na pogodę.§An animated walrus watch face for ice swimmers — the walrus reacts to the weather.", "3,99 USD, 24 h za darmo§$3.99, 24-hour free trial", [("btn", "@@FACEMORS@@", st)]) +
      app_card("face-morslevel.webp", "Mors Level", "Tarcza z morsem, który rośnie wraz z Twoimi minutami w zimnej wodzie.§A walrus watch face that grows with your minutes in cold water.", "2,99 USD, 7 dni za darmo§$2.99, 7-day free trial", [("btn", "@@FACELEVEL@@", st)]) +
      app_card("face-heatdip.webp", "Heat Dip Face – Sauna", "Animowana tarcza saunowa: mors w saunie, inna scenka przy każdym uniesieniu nadgarstka.§An animated sauna watch face: a walrus in the sauna, a different scene on every wrist raise.", "3,99 USD, 24 h za darmo§$3.99, 24-hour free trial", [("btn", "@@FACEHEAT@@", st)]))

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
      <p class="sec-lead">⟦Ice Swim 1.0 działa na zegarkach Venu, Forerunner i fēnix z Connect IQ 3.3 lub nowszym. Wpisz model, żeby sprawdzić.§Ice Swim 1.0 runs on Venu, Forerunner and fēnix watches with Connect IQ 3.3 or newer. Type a model to check.⟧</p>
      <div class="checker"><label class="f" for="model-q">⟦Model zegarka§Watch model⟧</label><input type="text" id="model-q" placeholder="Venu 3, Forerunner 265, fēnix 7…" autocomplete="off"><p class="checker-out note" id="model-out" aria-live="polite" style="margin:0"></p></div>
      <ul class="model-list" id="model-list"></ul>
      <div class="callout warn" style="margin-top:18px">⟦<strong>Swim 2 nie jest obsługiwany</strong> — to zegarek tylko z tarczami. <strong>Venu (1) i Venu Sq nie są obsługiwane</strong> (brak wyboru tekstu, mało przycisków). Wersje fēnix 6/7/8/9 i Forerunner obejmują warianty (np. S, X, Pro, Music) z manifestu.§<strong>The Swim 2 is not supported</strong> — it only runs watch faces. <strong>Venu (1) and Venu Sq are not supported</strong> (no text picker, few buttons). The fēnix 6/7/8/9 and Forerunner entries cover the variants (e.g. S, X, Pro, Music) from the manifest.⟧</div>
    </div></section>

    <section id="notify" class="notify"><div class="wrap"><div class="request-box">
      <h2 class="sec-title">⟦Napisz do mnie§Write to me⟧</h2>
      <p class="sec-lead">⟦Pytanie, błąd, pomysł albo kod rabatowy dla klubu? Zostaw adres i napisz, jaki masz zegarek — odpowiem osobiście.§A question, a bug, an idea or a club discount code? Leave your email and tell me which watch you have — I will reply personally.⟧</p>
      <form class="notify-form" data-ice-form novalidate>
        <fieldset><legend>⟦O co chodzi?§What is it about?⟧</legend>
          <label class="nf-chip"><input type="checkbox" name="want" value="notify" checked><span>⟦Pytanie lub pomysł§Question or idea⟧</span></label>
          <label class="nf-chip"><input type="checkbox" name="want" value="bug"><span>⟦Zgłaszam błąd§I am reporting a bug⟧</span></label>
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
      <p class="search-note nf-privacy">⟦Adres służy tylko do odpowiedzi na tę wiadomość. Bez newslettera; napisz, a usunę. Wolisz zwykły mail? <a href="mailto:@@MAIL@@?subject=Ice%20Swim" data-mail-alt>@@MAIL@@</a>§The address is used only to answer this message. No newsletter; write to me and I will delete it. Prefer plain email? <a href="mailto:@@MAIL@@?subject=Ice%20Swim" data-mail-alt>@@MAIL@@</a>⟧</p>
    </div></div></section>

    <section id="guides"><div class="wrap">
      <h2 class="sec-title">⟦Poradnik§Guides⟧</h2>
      <div class="guides">
        <a class="card guide-card" href="{{link:g1}}"><h3>⟦Dystanse ICP i kategorie temperatury IWSA§ICP distances and IWSA temperature categories⟧</h3><p>⟦Skrót zasad, z których korzysta aplikacja.§A summary of the rules the app uses.⟧</p></a>
        <a class="card guide-card" href="{{link:g2}}"><h3>⟦GPS w wodzie i ręczna korekta dystansu§GPS in water and manual distance correction⟧</h3><p>⟦Dlaczego zegarek się myli i co z tym zrobić.§Why the watch gets it wrong and what to do about it.⟧</p></a>
      </div>
    </div></section>


    <section id="apps"><div class="wrap">
      <h2 class="sec-title">⟦Inne aplikacje i tarcze autora§More apps and watch faces by the author⟧</h2>
      <p class="sec-lead">⟦Ice Swim stworzył ten sam autor co Cold Dip (morsowanie) i Heat Dip (saunowanie). Poniżej aplikacje i tarcze zegarka z Connect IQ Store.§Ice Swim is made by the same author as Cold Dip (cold-water dips) and Heat Dip (sauna). Below: the apps and watch faces in the Connect IQ Store.⟧</p>
      <h3 class="sub">⟦Aplikacje§Apps⟧</h3>
      <div class="apps-grid">@@APPS@@</div>
      <h3 class="sub">⟦Tarcze zegarka§Watch faces⟧</h3>
      <div class="apps-grid">@@FACES@@</div>
    </div></section>

    <section id="faq" class="alt" data-mfold="⟦Pokaż wszystkie pytania§Show all questions⟧"><div class="wrap">
      <h2 class="sec-title">FAQ</h2>
      <p class="sec-lead">⟦Najczęstsze pytania.§Common questions.⟧</p>
      <div class="faq">@@FAQS@@</div>
    </div></section>


    <section id="clubs" class="alt"><div class="wrap">
      <h2 class="sec-title">⟦Dla klubów i grup§For clubs and groups⟧</h2>
      <p class="sec-lead">⟦Prowadzisz klub, grupę albo fanpage pływaków lodowych? Możesz pokazać Ice Swim swoim członkom. Kluby partnerskie mogą dostać kod rabatowy KiezelPay: −50% na Pro dla członków. Poniżej gotowy tekst, grafiki i plakat A4 z kodem QR do strony.§Run a club, group or fan page for ice swimmers? Feel free to show Ice Swim to your members. Partner clubs can get a KiezelPay discount code: 50% off Pro for their members. Below: a ready text, graphics and an A4 poster with a QR code to this site.⟧</p>
      <div class="clubs-box">
        <div>
          <label class="share-label" for="club-text">⟦Tekst do skopiowania§Text to copy⟧</label>
          <textarea id="club-text" class="share-text" rows="9" readonly>⟦❄️ Pływasz lodowo z zegarkiem Garmin? Ice Swim to aplikacja Connect IQ: dystanse Ice Cup 25–1000 m, ekran bezpieczeństwa IWSA z orientacyjnym limitem czasu, korekta dystansu po pływaniu, temperatura wody i rekordy PB (Pro: 4,99 USD jednorazowo; kluby partnerskie mogą dostać kod −50%). Do pobrania w Connect IQ Store. Tworzy pływak lodowy z Bydgoszczy. 👉 @@SITE@@§❄️ Ice swimming with a Garmin watch? Ice Swim is a Connect IQ app: Ice Cup distances 25–1000 m, an IWSA safety screen with an indicative time limit, distance correction after the swim, water temperature and personal bests (Pro: $4.99 one-time; partner clubs can get a 50% code). Available in the Connect IQ Store. Made by an ice swimmer from Bydgoszcz, Poland. 👉 @@SITE@@en/⟧</textarea>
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
        <article class="card"><h3>⟦📣 Ice Swim w Twoim klubie§📣 Ice Swim in your club⟧</h3><p>⟦Chcesz pokazać Ice Swim członkom klubu? Napisz, ile osób i jakie macie zegarki — podeślę materiały i pomogę z konfiguracją.§Want to show Ice Swim to your club members? Write how many people and which watches you have — I will send materials and help with setup.⟧</p>
          <a class="btn btn-ghost btn-sm" data-mail-alt href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20klub&amp;body=Cze%C5%9B%C4%87%20%C5%81ukasz%2C%0A%0A">⟦Napisz o swoim klubie§Write about your club⟧</a></article>
        <article class="card"><h3>⟦🏷️ Kod rabatowy −50% dla klubu§🏷️ A 50% discount code for your club⟧</h3><p>⟦Klub partnerski może dostać kod rabatowy KiezelPay na −50% Pro dla wszystkich członków. Członek wpisuje go na stronie płatności kzl.io/code — w aplikacji nic się nie wpisuje. Napisz do mnie: kod wysyłam e-mailem, nie publikuję go na stronie.§A partner club can get a KiezelPay discount code for 50% off Pro for all its members. A member enters it on the kzl.io/code payment page — nothing is typed into the app. Write to me: I send the code by email and do not publish it on the site.⟧</p>
          <a class="btn btn-ghost btn-sm" data-mail-alt href="mailto:@@MAIL@@?subject=Ice%20Swim%20%E2%80%94%20kod%20rabatowy%20dla%20klubu&amp;body=Cze%C5%9B%C4%87%20%C5%81ukasz%2C%0A%0A">⟦Poproś o kod dla klubu§Ask for a club code⟧</a></article>
      </div>
    </div></section>

    <section id="support" hidden data-flag="showSupport"><div class="wrap"><div class="request-box support-box">
      <h2 class="sec-title">⟦Postaw kawę§Buy me a coffee⟧</h2>
      <p class="sec-lead">⟦Jeśli Ice Swim Ci się przyda, możesz wesprzeć jego rozwój.§If Ice Swim turns out useful to you, you can support its development.⟧</p>
      <a class="btn" id="support-link" href="#">⟦Postaw kawę§Buy me a coffee⟧</a>
    </div></div></section>

    <section id="contact"><div class="wrap"><div class="request-box">
      <h2 class="sec-title">⟦Masz pytanie albo pomysł?§Have a question or an idea?⟧</h2>
      <p class="sec-lead">⟦Napisz i podaj model zegarka — pomogę z instalacją i ustawieniami, a każdy pomysł chętnie przeczytam.§Write and include your watch model — I will help with installation and settings and I am glad to read every idea.⟧</p>
      <div class="cta-row"><a class="btn" data-mail-alt href="mailto:@@MAIL@@?subject=Ice%20Swim">⟦Napisz do Łukasza§Write to Łukasz⟧</a><a class="btn btn-ghost" href="{{link:support}}">⟦Wsparcie i kontakt§Support and contact⟧</a>@@STORE@@</div>
    </div></div></section>
  </main>
'''
    h = h.replace("@@APPS@@", apps_html()).replace("@@FACES@@", faces_html())
    for k, v in (("@@COLDSTORE@@", COLDDIP_STORE), ("@@HEATSTORE@@", HEATDIP_STORE), ("@@HEAT@@", HEATDIP), ("@@FACEMORS@@", FACE_MORS_STORE), ("@@FACELEVEL@@", FACE_LEVEL_STORE), ("@@FACEHEAT@@", FACE_HEAT_STORE)):
        h = h.replace(k, v)
    return h.replace("@@STORE@@", store_btns("btn")).replace("@@SITE@@", SITE).replace("@@LIMITS@@", limits).replace("@@FAQS@@", faqs).replace("@@COLD@@", COLDDIP).replace("@@MAIL@@", EMAIL)


def faq_ld(lang):
    """FAQPage JSON-LD (jak w Cold Dip) z tych samych pytań i odpowiedzi co sekcja FAQ."""
    def txt(x): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", sub_lang(x, lang).replace("@@COLD@@", COLDDIP).replace("@@MAIL@@", EMAIL))).strip()
    ent = [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in FAQ]
    return '<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ent}, ensure_ascii=False)
