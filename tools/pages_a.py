"""Podstrony: wsparcie i polityka prywatności."""
from common import EMAIL, prose, store_btns

def support():
    inner = '''
      <p>⟦Pytania, błąd, pomysł albo chęć dołączenia do bety — napisz. Odpowiadam osobiście.§A question, a bug, an idea or a wish to join the beta — write to me. I reply personally.⟧</p>
      <div class="request-box" style="margin:24px 0">
        <div class="mail-row"><a class="btn" data-mail-alt href="mailto:@@MAIL@@?subject=Ice%20Swim">⟦Napisz e-mail§Send an email⟧</a><code class="mail">@@MAIL@@</code></div>
        <p class="note">⟦W wiadomości podaj model zegarka i wersję aplikacji (gdy już będzie dostępna).§Please include your watch model and the app version (once available).⟧</p>
      </div>
      <h2>⟦Sklep Connect IQ§Connect IQ store⟧</h2>
      <p class="btn-row">@@STORE@@<a class="btn btn-ghost" href="{{link:home#notify}}">⟦Powiadom mnie / zapis do bety§Notify me / join the beta⟧</a></p>
      <p>⟦Ice Swim nie jest jeszcze opublikowana. Link do sklepu pojawi się na stronie głównej i tutaj.§Ice Swim is not published yet. The store link will appear on the home page and here.⟧</p>
      <h2>⟦Beta§Beta⟧</h2>
      <p>⟦Beta będzie instalowana ze sklepu Connect IQ (a nie ręcznym plikiem), żeby pola dodatkowe — poprawiony dystans, temperatura i miejsce — były widoczne w Garmin Connect. Napisz, podając model zegarka.§The beta will be installed through the Connect IQ store (not a manual file) so the additional fields — corrected distance, temperature and place — show up in Garmin Connect. Write to me with your watch model.⟧</p>
      <h2>⟦Rozwiązywanie problemów§Troubleshooting⟧</h2>
      <div class="faq">
        <details><summary><h3>⟦Nie widzę poprawionego dystansu w Garmin Connect§I can't see the corrected distance in Garmin Connect⟧</h3></summary><p class="answer">⟦Connect pokazuje natywny dystans. Poprawiony dystans, temperaturę i miejsce szukaj w polach dodatkowych aktywności; zwykle pojawiają się po instalacji ze sklepu lub bety. W samej aplikacji statystyki liczą się z poprawionego dystansu.§Connect shows the native distance. Look for the corrected distance, temperature and place in the activity's additional fields; they usually appear after installing from the store or a beta. In the app itself the stats use the corrected distance.⟧</p></details>
        <details><summary><h3>⟦Mojego zegarka nie ma na liście§My watch is not on the list⟧</h3></summary><p class="answer">⟦Napisz model — sprawdzę, czy ma Connect IQ 3.3+ i wystarczająco pamięci. Venu (1) i Venu Sq są odłożone na później, a Garmin Swim 2 nie obsługuje aplikacji.§Send me the model — I will check whether it has Connect IQ 3.3+ and enough memory. Venu (1) and Venu Sq are postponed and the Garmin Swim 2 does not support apps.⟧</p></details>
        <details><summary><h3>⟦Ekran dotykowy nie reaguje w wodzie§The touchscreen does not respond in the water⟧</h3></summary><p class="answer">⟦To zamierzone zachowanie wielu zegarków podczas pływania, a Ice Swim na ekranie pływania ignoruje dotyk. Na Venu z zablokowanym dotykiem wartości ustawiasz przyciskami: START = +, BACK = −, po 4 s bez ruchu się zatwierdzają.§This is intended behaviour on many watches during swimming, and Ice Swim ignores touch on the swim screen. On Venu with touch locked you set values with buttons: START = +, BACK = −, and they are confirmed after 4 s idle.⟧</p></details>
        <details><summary><h3>⟦Nie widzę swoich miejsc na liście§My places are not in the list⟧</h3></summary><p class="answer">⟦Miejsca dopisujesz w ustawieniach aplikacji w Garmin Connect Mobile (do 8, po 24 znaki). Po zapisaniu zsynchronizuj zegarek.§Add places in the app settings in Garmin Connect Mobile (up to 8, 24 characters each). Sync the watch after saving.⟧</p></details>
        <details><summary><h3>⟦Czas w Garmin Connect jest dłuższy niż w Ice Swim§The time in Garmin Connect is longer than in Ice Swim⟧</h3></summary><p class="answer">⟦Zegar aktywności Garmin działa do zakończenia sesji, także podczas wpisywania danych. Ice Swim zatrzymuje własny stoper przy „Koniec” i to ten czas wchodzi do statystyk.§The Garmin activity clock runs until the session ends, including while you enter data. Ice Swim stops its own timer at “Finish” and that time feeds the stats.⟧</p></details>
      </div>
      <h2>⟦Bezpieczeństwo§Safety⟧</h2>
      <p>⟦Pływanie w zimnej wodzie jest ryzykowne. Ice Swim nie jest wyrobem medycznym ani sprzętem ratunkowym i nie ocenia Twojego stanu. Ekran bezpieczeństwa pokazuje tylko orientacyjny limit czasu wg kategorii IWSA i wibruje przy 75% oraz 100%; aplikacja nie namawia, żeby zostać w wodzie. Zadbaj o asekurację, przy dreszczach, drętwieniu lub zawrotach głowy wyjdź z wody, a przy wątpliwościach zdrowotnych skonsultuj się z lekarzem.§Swimming in cold water is risky. Ice Swim is not a medical device or rescue equipment and does not assess your condition. The safety screen only shows an indicative time limit by IWSA category and vibrates at 75% and 100%; the app never urges you to stay in. Arrange safety cover, get out of the water if you feel shivering, numbness or dizziness, and see a doctor if you have health concerns.⟧</p>
    '''.replace("@@MAIL@@", EMAIL).replace("@@STORE@@", store_btns("btn"))
    return prose("⟦Wsparcie i kontakt§Support and contact⟧", inner, "⟦Wsparcie§Support⟧")

def privacy():
    inner = '''
      <p><em>⟦Ostatnia aktualizacja: 28 listopada 2026§Last updated: 28 November 2026⟧</em></p>
      <h2>⟦Kto odpowiada§Who is responsible⟧</h2>
      <p>⟦Autor aplikacji i strony: Łukasz Pszenny, Bydgoszcz, <a href="mailto:@@MAIL@@">@@MAIL@@</a>.§Author of the app and site: Łukasz Pszenny, Bydgoszcz, Poland, <a href="mailto:@@MAIL@@">@@MAIL@@</a>.⟧</p>
      <h2>⟦Aplikacja Ice Swim§The Ice Swim app⟧</h2>
      <ul>
        <li>⟦Aplikacja działa na zegarku Garmin. Nie ma własnego serwera ani kont i <strong>nie wysyła Twoich danych do autora</strong>.§The app runs on your Garmin watch. It has no server or accounts and <strong>does not send your data to the author</strong>.⟧</li>
        <li>⟦Dane pływania — czas, dystans (także poprawiony), temperatura wody, miejsce, a jeśli zegarek je mierzy, tętno i lokalizacja GPS — zapisują się na zegarku oraz w aktywności zapisanej w Garmin Connect, na zasadach <a href="https://www.garmin.com/privacy/" rel="noopener">Garmin</a>.§Swim data — time, distance (including the corrected one), water temperature, place and, if your watch measures them, heart rate and GPS location — is stored on the watch and in the activity saved to Garmin Connect, under <a href="https://www.garmin.com/privacy/" rel="noopener">Garmin's</a> terms.⟧</li>
        <li>⟦Lista miejsc, którą wpisujesz w ustawieniach aplikacji w Garmin Connect Mobile, jest przechowywana przez Garmin jako ustawienie aplikacji i synchronizowana z zegarkiem.§The list of places you enter in the app settings in Garmin Connect Mobile is stored by Garmin as an app setting and synced to the watch.⟧</li>
        <li>⟦Historia i statystyki są trzymane lokalnie na zegarku. Odinstalowanie aplikacji usuwa dane lokalne; aktywności w Garmin Connect usuwasz w Garmin Connect.§History and stats are kept locally on the watch. Uninstalling the app removes the local data; you delete activities in Garmin Connect itself.⟧</li>
        <li>⟦Aplikacja nie zawiera reklam ani analityki.§The app contains no ads or analytics.⟧</li>
      </ul>
      <h2>⟦Strona internetowa§The website⟧</h2>
      <ul>
        <li>⟦Nie używa ciasteczek, trackerów, reklam ani zewnętrznych czcionek i skryptów. W przeglądarce zapamiętuje <strong>wyłącznie wybór języka</strong> (localStorage), i to dopiero gdy klikniesz przełącznik PL/EN. Przy pierwszej wizycie na polskiej stronie głównej sprawdza lokalnie listę języków przeglądarki i, gdy nie ma w niej polskiego, przechodzi na wersję angielską — nic nie jest wysyłane.§It uses no cookies, trackers, ads or external fonts and scripts. In your browser it remembers <strong>only your language choice</strong> (localStorage), and only after you click the PL/EN switch. On a first visit to the Polish home page it checks your browser's language list locally and, if Polish is not on it, moves to the English version — nothing is sent anywhere.⟧</li>
        <li>⟦Opcjonalny licznik odwiedzin: autor może włączyć GoatCounter (bez ciasteczek i danych osobowych; liczy wizyty i kliknięcia w przyciski). Gdy będzie włączony, stopka każdej strony mówi o tym wprost.§Optional visit counter: the author may switch on GoatCounter (no cookies, no personal data; it counts visits and button clicks). When it is on, the footer of every page says so.⟧</li>
        <li>⟦Formularz „Powiadom mnie / beta” domyślnie tylko otwiera Twój program pocztowy z gotową wiadomością — strona niczego sama nie wysyła. Jeśli autor kiedyś podłączy zapis do bazy, formularz zapisze adres e-mail, rodzinę i model zegarka, ewentualną wiadomość, język, adres podstrony i parametry utm — wyłącznie po to, by odpowiedzieć na zgłoszenie (powiadomienie o premierze lub beta). Na prośbę usunę zgłoszenie.§The “Notify me / beta” form by default only opens your mail app with a ready message — the page sends nothing itself. If the author later connects a database, the form will store your email address, watch family and model, an optional message, the language, the sub-page address and utm parameters — only to answer your request (a release notification or the beta). I will delete a submission on request.⟧</li>
        <li>⟦Demonstracje na stronie liczą się w Twojej przeglądarce; wpisane wartości nigdzie nie są wysyłane.§The demos on the page run in your browser; the values you type are not sent anywhere.⟧</li>
        <li>⟦Strona jest hostowana na zewnętrznej platformie (np. GitHub Pages), która może zapisywać standardowe logi techniczne, takie jak adres IP, na własnych zasadach.§The site is hosted on a third-party platform (e.g. GitHub Pages), which may keep standard technical logs such as IP addresses under its own policy.⟧</li>
      </ul>
      <h2>⟦Wiadomości e-mail§Emails⟧</h2>
      <p>⟦Jeśli napiszesz na podany adres, użyję Twojego adresu i treści wyłącznie do odpowiedzi. Na prośbę usunę korespondencję.§If you write to the address above I will use your address and message only to reply. I will delete the correspondence on request.⟧</p>
      <h2>⟦Twoje prawa§Your rights⟧</h2>
      <p>⟦Autor nie przechowuje danych z aplikacji, więc nie ma czego udostępniać ani usuwać po swojej stronie. W sprawach dotyczących korespondencji napisz na adres kontaktowy.§The author does not hold data from the app, so there is nothing to export or delete on his side. For anything about correspondence, write to the contact address.⟧</p>
      <h2>⟦Zmiany§Changes⟧</h2>
      <p>⟦Jeśli aplikacja zacznie zbierać więcej danych (np. gdy pojawi się aplikacja towarzysząca), ta polityka zostanie zaktualizowana przed wydaniem.§If the app starts collecting more data (for example a companion app), this policy will be updated before release.⟧</p>
    '''.replace("@@MAIL@@", EMAIL)
    return prose("⟦Polityka prywatności§Privacy policy⟧", inner, "⟦Polityka prywatności§Privacy policy⟧")
