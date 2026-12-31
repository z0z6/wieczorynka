# Wieczorynka: Ostatnia dobranocka

Bijatyka 3D z bronią w świecie wieczornych bajek. Piętnaścioro wojowników: dziewięcioro oryginalnych kukiełek i sześcioro z polskich legend. Dwa style gry: **Dobranocka** (ruch jak w filmie lalkowym, spokojne areny) i **Mordobicie** (pełna płynność, zbroje, złowieszcze areny).

## Gra w przeglądarce

https://z0z6.github.io/wieczorynka/

Strona odświeża się sama po każdej zmianie w `app/` na gałęzi `main` (`.github/workflows/pages.yml`).

## Pobieranie

Zakładka **Actions**, ostatnie udane „Budowanie”, na dole „Artifacts”:

| Paczka | System |
| --- | --- |
| `android-apk` | Android 8 lub nowszy (zezwól na instalację z nieznanego źródła) |
| `linux-appimage` | Linux x64 (`chmod +x`, potem uruchom) |
| `windows-portable` | Windows x64, bez instalacji. Zapis ustawień powstaje obok pliku |

Tag `v*` (na przykład `git tag v0.2.0 && git push --tags`) tworzy wydanie z trzema plikami.

## Postacie

| Postać | Broń | Specjal | Przód + specjal | Super |
| --- | --- | --- | --- | --- |
| Naparstek, jeż | igła | Grad szpilek | Fastryga | Ścieg tysiąca dobranocek |
| Piernat, borsuk | szkandela | Garść żaru | Pod kołdrę | Wielkie grzanie pościeli |
| Kuma Chochla, żaba | chochla i pokrywka | Wrzątek | Żabi skok | Zupa dnia |
| Nietoperz Klemens | parasol | Do góry nogami | Podmuch | Bal o północy |
| Kogut Walenty | budzik na łańcuchu | Pobudka | Drzemka | Piąta nad ranem |
| Bóbr Kołatek | dwa młotki | Podkucie | Grad ćwieków | Termin na wczoraj |
| Wiewiórka Szpulka | szpulka na nitce | Supeł | Kołowrotek | Kłębowisko |
| Ćma Firanka | nożyce | Ciemno | Zygzak | Ostatnie cięcie |
| Strach Słomisław | widły | Wrony | Młocka | Żniwa |
| Smok Wawelski | pazury i ogon | Zianie siarką | Baran z siarką | Wypić pół Wisły |
| Baba Jaga | miotła | Kurza stopka | Lot na miotle | Do pieca! |
| Bazyliszek | szpony, dziób, ogon | Kamienny wzrok | Jad | Lustro nie pomoże |
| Pan Twardowski | szabla | Lustro | Na Księżyc | Cyrograf |
| Diabeł Boruta | maczuga | Pod ziemię | Smoła | Skarbiec łęczycki |
| Koszałek-Opałek | gęsie pióro | Kleks | Fruwające kartki | Księga od deski do deski |

Ostatnia szóstka pochodzi z legend, baśni ludowych i tekstu Marii Konopnickiej (zm. 1910). Wygląd, ciosy i imiona umiejętności powstały na potrzeby tej gry, bez wzorowania się na późniejszych ilustracjach i filmach.

## Sterowanie

| Akcja | Gracz 1 | Gracz 2 | Pad (Xbox) |
| --- | --- | --- | --- |
| Ruch | WSAD | strzałki | gałka |
| Cięcie / z góry / kopniak | F / G / H | J / K / L | X / Y / B |
| Osłona | R | I | A lub RB |
| Unik | Q | U | LB |
| Specjal / super | T / Y | O / P | RT / LT |

W pojedynkę działają oba zestawy, spacja osłania, Shift robi unik. Osłona razem z cięciem to rzut. F11 włącza pełny ekran. Przyciski pada można zmienić w opcjach.

## Tempo mordobicia

W opcjach są trzy poziomy: Szybkie, Bardzo szybkie (domyślne) i Szalone. Zdrowie i osłona rosną razem z tempem, więc rundy nie robią się krótsze. Mnożniki są w `TEMPA` w `app/js/dane.js`.

## Budowa projektu

- `app/`: cała gra (HTML i moduły JS, bez kroku budowania). `js/dane.js` trzyma statystyki, kombosy i specjale, więc tam stroi się balans.
- `blender/`: skrypty, z których powstają modele, animacje, areny, tekstury i plakaty (`pip install bpy scikit-image pillow`, potem `python3 tekstury.py`, `python3 eksport.py`, `python3 obrazy.py portrety`). Eksport zapisuje też pliki `.blend` w `blender/zrodla/`.
- `electron/`, `android/`: powłoki. `npm install && npm start` uruchamia grę na komputerze.
- `test/`: `npm test` sprawdza dane. `python3 test/przebieg.py` przechodzi całą grę w Chrome, `python3 test/balans.py` rozgrywa turniej komputerów (Playwright).

APK jest podpisany kluczem testowym z repozytorium. To wystarcza do prywatnej instalacji i aktualizacji, ale przed publikacją w sklepie trzeba go zastąpić własnym, tajnym kluczem.

Three.js: licencja MIT (`app/vendor/three-LICENSE`). Kroje Ranchers, Alegreya Sans i Grenze Gotisch: SIL Open Font License.
