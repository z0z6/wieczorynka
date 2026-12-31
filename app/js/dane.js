// Dane gry: postacie, ciosy, kombosy, specjale, areny. Liczby do strojenia są tutaj.
export const G = {};                    // stan współdzielony między modułami (wypełnia main.js)
export const RING = 5.2;
// Tempo stylu mroczne: `czas` przyspiesza całą walkę, `zycie` i `oslona` rosną razem z nim, żeby rundy nie były krótsze.
// `pasek` hamuje ładowanie specjali, bo przy większym zapasie życia pada więcej ciosów.
export const TEMPA = { szybkie: { n: 'Szybkie', czas: 1.3, zycie: 1.6, oslona: 1.5, pasek: .52 }, ostre: { n: 'Bardzo szybkie', czas: 1.55, zycie: 1.95, oslona: 1.85, pasek: .42 }, szalone: { n: 'Szalone', czas: 1.8, zycie: 2.3, oslona: 2.2, pasek: .36 } };
export const TEMPO_LALKI = { czas: 1, zycie: 1, oslona: 1, pasek: 1 };
export const DOMYSLNE = { tempo: 'ostre', styl: 'lalki', sound: true, voice: true, music: true, level: 'normalny', rumble: true, dead: 25, bloom: true, maps: null, arena: 'losowa' };

// Wspólna baza ciosów: obrażenia, posunięcie do przodu (m), odrzut. Zasięg i klatki pochodzą z animacji (ruchy.json).
const BAZA = {
  a1: { dmg: 7, adv: .45 }, a2: { dmg: 7, adv: .45 }, a3: { dmg: 13, adv: .8, launch: 4.2 },
  b1: { dmg: 13, adv: .55, push: 2.6 }, b2: { dmg: 12, adv: .5, push: 3 }, bb: { dmg: 10, adv: .45, pop: 6.2 },
  fa: { dmg: 10, adv: 1.25, push: 3 }, fb: { dmg: 16, adv: 1.1, launch: 3.9, ground: 1 }, ba: { dmg: 6, adv: .1, low: 1, push: 2.2 },
  k: { dmg: 5, adv: .35, push: 3 }, k2: { dmg: 7, adv: .3, low: 1, trip: 1 }, fk: { dmg: 10, adv: 1.6, launch: 4 }, sa: { dmg: 9, adv: .5, push: 2.8 },
  throw: { dmg: 17, adv: .35, launch: 4.4 }, super: { dmg: 5, adv: 1.9, every: 5, launch: 6, ground: 1 },
  cast: { dmg: 0 }, slam: { dmg: 0 }, leap: { dmg: 14, launch: 4.4, ground: 1 }, dash: { dmg: 12, push: 3.4 },
};
// Co z czego wychodzi. Każdy cios może paść w jednym łańcuchu tylko raz, więc pętli nie ma.
const LANCUCH = {
  a1: { a: 'a2', b: 'b1', k: 'k' }, a2: { a: 'a3', b: 'bb', k: 'k2' }, b1: { b: 'b2', a: 'a2', k: 'k' }, b2: { a: 'a3', k: 'k2' },
  k: { k: 'k2', a: 'a2', b: 'bb' }, k2: { b: 'fb' }, fa: { a: 'a2', b: 'bb', k: 'k2' }, sa: { a: 'a2', b: 'b1', k: 'k2' }, ba: { a: 'a2', b: 'bb' }, bb: { a: 'a2', k: 'fk' },
};
export const NAZWY = { a1: 'Cięcie', a2: 'Cięcie zwrotne', a3: 'Finisz', b1: 'Z góry', b2: 'Poprawka', bb: 'Podbicie', fa: 'Doskok', fb: 'Z wyskoku', ba: 'Podcięcie bronią', k: 'Kopniak', k2: 'Zamiatanie', fk: 'Kopniak z wyskoku', sa: 'Cios po uniku', throw: 'Rzut' };

export const POSTACIE = {
  naparstek: { imie: 'Naparstek', kto: 'jeż krawiec', bron: 'igła', styl: 'szybkie pchnięcia', hp: 99, sila: 0.91, walk: 2.5, run: 4.9, side: 2.5, r: .32, h: 1.45, tip: [.35, 1.42], smuga: [0xfff1d0, 0xd23a30], swish: 'swishN', hit: 'hitN', iskry: [0xc8322b, 0xf4e7cb, 0xe9b44c],
    super: 'Ścieg tysiąca dobranocek', s1: { n: 'Grad szpilek', opis: 'trzy szpilki wachlarzem', clip: 'cast', at: 11, fx: 'proj', model: 'szpilka', ile: 3, rozrzut: 7, v: 11, dmg: 5, stun: .32 }, s2: { n: 'Fastryga', opis: 'przebiega na wylot i podrywa', clip: 'dash', fx: 'dash', dist: 4.4, dmg: 12, pop: 4.6, przez: 1 },
    lancuch: { a3: { k: 'fk' } }, combo: ['a a a k:Krótki ścieg', 'a a b k:Zakładka', 'a b b a:Lamówka', 'F+a b a a:Przymiarka', 'k b a a:Gorset', 'a k k b:Prucie', 'unik a b b:Ślepy ścieg', 'F+a k b:Napa', 'B+a b k:Zatrzask'] },
  piernat: { imie: 'Piernat', kto: 'borsuk', bron: 'szkandela na żar', styl: 'wolny i ciężki', hp: 120, sila: 1.3, walk: 1.95, run: 3.9, side: 1.9, r: .42, h: 1.9, tip: [.75, 1.5], smuga: [0xffe2a0, 0xf0752a], swish: 'swishP', hit: 'hitP', iskry: [0xff8a2e, 0xffc04a, 0xe2432c],
    super: 'Wielkie grzanie pościeli', s1: { n: 'Garść żaru', opis: 'rzuca żar, który chwilę płonie', clip: 'cast', at: 11, fx: 'lob', model: 'zar', dist: 2.8, dmg: 8, strefa: { r: 1.15, t: 3.2, dps: 5, kol: 0xff6a1a } }, s2: { n: 'Pod kołdrę', opis: 'leczy się i przez chwilę nie da się go zachwiać', clip: 'slam', at: 14, fx: 'pancerz', hp: 13, t: 3 },
    lancuch: {}, combo: ['a a a:Trzepanie kołdry', 'a a b k:Wietrzenie', 'a b b a:Ścielenie', 'b b k b:Pobudka o świcie', 'F+a b a a:Gorący kompres', 'k a b k:Budyń', 'unik b b a:Drzemka', 'B+a a a:Pranie', 'b a b k:Maglowanie'] },
  chochla: { imie: 'Kuma Chochla', kto: 'żaba kucharka', bron: 'chochla i pokrywka', styl: 'skoki i kontry', hp: 110, sila: 1.08, walk: 2.2, run: 4.4, side: 2.4, r: .36, h: 1.42, tip: [.5, 1.2], smuga: [0xffe0b0, 0xd7893f], swish: 'swishN', hit: 'hitP', iskry: [0xff9a3a, 0xd7893f, 0xf7ecd0],
    super: 'Zupa dnia', s1: { n: 'Wrzątek', opis: 'chlusta wrzątkiem i odcina drogę', clip: 'cast', at: 11, fx: 'fala', ile: 3, krok: 1.15, dmg: 6, strefa: { r: .85, t: 3.6, dps: 7, kol: 0xffa24a, wolno: 1 } }, s2: { n: 'Żabi skok', opis: 'spada z góry prosto na głowę', clip: 'leap', fx: 'skok', dmg: 14 },
    lancuch: { b2: { b: 'fb' } }, combo: ['a a a:Mieszanie', 'a a b k:Podrzucanie naleśnika', 'b b b:Ubijanie piany', 'a b a k:Szczypta soli', 'F+a b k:Przepis babci', 'k k b:Tłuczek', 'unik a a:Z pieca na talerz', 'B+a b a a:Odcedzanie', 'k a b k:Dokładka'] },
  klemens: { imie: 'Nietoperz Klemens', kto: 'hrabia bez zamku', bron: 'parasol ze szpicem', styl: 'dystans i ataki z powietrza', hp: 93, sila: 0.87, walk: 2.4, run: 4.7, side: 2.7, r: .30, h: 1.6, tip: [.4, 1.46], smuga: [0xe8d8f0, 0x7a2a4a], swish: 'swishN', hit: 'hitN', iskry: [0x7a2a4a, 0xe8d8f0, 0xeeb04a],
    super: 'Bal o północy', s1: { n: 'Do góry nogami', opis: 'znika i spada zza pleców', clip: 'leap', fx: 'znik', dmg: 13 }, s2: { n: 'Podmuch', opis: 'zdmuchuje przeciwnika, także z areny', clip: 'cast', at: 11, fx: 'podmuch', zasieg: 3.4, dmg: 4, sila: 7.4 },
    lancuch: { a3: { b: 'fb' } }, combo: ['a a a b:Menuet', 'a a b k:Ukłon', 'F+a a a:Walc na trzy', 'a k k b:Deszcz ze śniegiem', 'b b a:Bilet wizytowy', 'k b k:Kolacja o czwartej', 'unik a b b:Zza kotary', 'B+a b a:Rękawiczka', 'F+a b k:Parasolka i wiatr'] },
  walenty: { imie: 'Kogut Walenty', kto: 'budzi wszystkich o piątej', bron: 'budzik na łańcuchu', styl: 'szerokie zamachy', hp: 115, sila: 1.27, walk: 2.2, run: 4.4, side: 2.2, r: .34, h: 1.6, tip: [.7, 1.08], koniec: 'ch3', smuga: [0xfff1c8, 0xc8322b], swish: 'swishP', hit: 'hitP', iskry: [0xeeb04a, 0xc8322b, 0xf3dfae],
    super: 'Piąta nad ranem', s1: { n: 'Pobudka', opis: 'dzwonek ogłusza wszystkich wokół', clip: 'slam', at: 14, fx: 'nova', r: 2.7, dmg: 6, stun: 1.1 }, s2: { n: 'Drzemka', opis: 'budzik wybucha po chwili', clip: 'cast', at: 11, fx: 'bomba', dist: 2.6, t: 1.25, r: 1.7, dmg: 16 },
    lancuch: { a3: { b: 'b2' } }, combo: ['a a a b:Wskazówka godzinowa', 'a a b k:Kukuryku', 'b b a:Kwadrans po', 'a b b k:Punktualność', 'F+a b a a:Jeszcze pięć minut', 'k k b:Drapanie', 'unik a a a:Sprężyna', 'B+a b k:Nakręcanie', 'k a a b:Zmiana czasu'] },
  kolatek: { imie: 'Bóbr Kołatek', kto: 'szewc', bron: 'dwa młotki', styl: 'serie z bliska', hp: 120, sila: 1.08, walk: 2.3, run: 4.5, side: 2.2, r: .38, h: 1.45, tip: [.3, .6], dwie: 1, smuga: [0xe8f0f4, 0x8a5128], swish: 'swishN', hit: 'hitN', iskry: [0xffe6a0, 0xc9d2d6, 0x8a5128],
    super: 'Termin na wczoraj', s1: { n: 'Podkucie', opis: 'przybija przeciwnika do podłogi', clip: 'slam', at: 14, fx: 'przybij', zasieg: 3.6, dmg: 7, t: 1.5 }, s2: { n: 'Grad ćwieków', opis: 'pięć ćwieków naraz', clip: 'cast', at: 11, fx: 'proj', model: 'cwiek', ile: 5, rozrzut: 9, v: 10, dmg: 3.6, stun: .3 },
    lancuch: { a3: { b: 'b1' }, b2: { b: 'bb' } }, combo: ['a a a b b k:Para na miarę', 'a a b k:Obcas', 'b b b a:Zelówka', 'a b b b:Kopyto', 'F+a a a b:Dratwa', 'k a a:Sznurowadło', 'unik a b b b:Pasta do butów', 'B+a a a:Podeszwa', 'k b a a b:Reklamacja'] },
  szpulka: { imie: 'Wiewiórka Szpulka', kto: 'mistrzyni jo-jo', bron: 'szpulka na nitce', styl: 'uniki i zasięg', hp: 89, sila: 0.83, walk: 2.9, run: 5.6, side: 3.1, r: .28, h: 1.35, tip: [.7, 1.2], koniec: 'ch5', smuga: [0xffe8d0, 0xff5a3c], swish: 'swishN', hit: 'hitN', iskry: [0xff5a3c, 0xd79a55, 0xf6e3c0],
    super: 'Kłębowisko', s1: { n: 'Supeł', opis: 'łapie nitką i przyciąga', clip: 'cast', at: 11, fx: 'lasso', zasieg: 5.2, dmg: 6, stun: .75 }, s2: { n: 'Kołowrotek', opis: 'wiruje, uderzając kilka razy', clip: 'a3', fx: 'wir', dmg: 4.2, every: 3 },
    lancuch: { a3: { k: 'fk' }, k2: { a: 'a1', b: 'fb' } }, combo: ['a a a k:Na okrętkę', 'a a b k:Orzeszek', 'k k a b:Pętelka', 'b b a k:Zygzakiem', 'F+a b k:Skok po żołądź', 'k k b:Kitą po nosie', 'unik a a a:Karuzela', 'B+a b a:Rozplątywanie', 'k b a a:Zapasy na zimę'] },
  firanka: { imie: 'Ćma Firanka', kto: 'nocna krawcowa', bron: 'wielkie nożyce', styl: 'wirujące cięcia', hp: 100, sila: 1.1, walk: 2.6, run: 5.0, side: 2.9, r: .30, h: 1.5, tip: [.35, 1.32], smuga: [0xffffff, 0xa8566a], swish: 'swishN', hit: 'hitN', iskry: [0xe7dccb, 0xa8566a, 0xeeb04a], unosi: 1,
    super: 'Ostatnie cięcie', s1: { n: 'Ciemno', opis: 'pył ze skrzydeł gasi światło', clip: 'cast', at: 11, fx: 'ciemno', t: 4.2, dmg: 3 }, s2: { n: 'Zygzak', opis: 'dwa przeloty z cięciem', clip: 'dash', fx: 'dash', dist: 4.6, dmg: 7, przez: 1, dwa: 1 },
    lancuch: { a3: { b: 'fb' } }, combo: ['a a a b:Do lampy', 'a a b k:Wycięte z papieru', 'b b a:Falbana', 'a b b k:Zasłona', 'F+a a a:Koronka', 'k b a a:Mól w szafie', 'unik a k b:Podszewka', 'B+a b k:Karnisz', 'k a a b:Wykrój'] },
  slomislaw: { imie: 'Strach Słomisław', kto: 'pilnuje pola', bron: 'widły', styl: 'zasięg i chwyty', hp: 110, sila: 1.13, walk: 1.9, run: 3.8, side: 1.9, r: .34, h: 1.85, tip: [.8, 1.56], smuga: [0xf0e0b0, 0x6b5a2a], swish: 'swishP', hit: 'hitP', iskry: [0xecd084, 0xa87f2e, 0x3a2016],
    super: 'Żniwa', s1: { n: 'Wrony', opis: 'stado goni przeciwnika', clip: 'cast', at: 11, fx: 'proj', model: 'wrona', ile: 5, rozrzut: 34, v: 5.6, dmg: 3.8, stun: .26, goni: 2.6 }, s2: { n: 'Młocka', opis: 'chwyt, którego nie da się zablokować', clip: 'throw', fx: 'chwyt', zasieg: 1.9, dmg: 21 },
    lancuch: {}, combo: ['a a a:Orka', 'a a b k:Snopek', 'b b a:Stodoła', 'a b b k:Przedwiośnie', 'F+a b a a:Miedza', 'k k b:Na wróble', 'unik b b a:Zagon', 'B+a b k:Podorywka', 'k a b k:Dożynki'] },
  // --- z legend i dawnej literatury (domena publiczna, wygląd własny) ---
  smok: { imie: 'Smok Wawelski', krotko: 'Smok', kto: 'z legendy krakowskiej', bron: 'pazury i ogon', styl: 'ciężkie łapy, zamiata ogonem', hp: 136, sila: 1.34, walk: 2.0, run: 4.0, side: 2.0, r: .42, h: 1.75, tip: [.03, .36], dwie: 1, smuga: [0xffe2b0, 0xe0562a], swish: 'swishP', hit: 'hitP', iskry: [0xffc04a, 0xe0562a, 0xf0e2bd],
    super: 'Wypić pół Wisły', s1: { n: 'Zianie siarką', opis: 'długi strumień ognia przed sobą', clip: 'cast', at: 11, fx: 'zianie', zasieg: 3.1, dmg: 4.4, strefa: { r: 1.0, t: 2.4, dps: 5, kol: 0xffa21a } }, s2: { n: 'Baran z siarką', opis: 'podrzuca owcę, która wybucha', clip: 'cast', at: 11, fx: 'bomba', model: 'baran', dist: 2.6, t: 1.2, r: 1.8, dmg: 16 },
    lancuch: { a3: { k: 'fk' }, k2: { a: 'a1', b: 'fb' } }, combo: ['a a a k:Smocza Jama', 'a a b k:Krakowskim targiem', 'a k k b:Hejnał', 'b b a:Kość wieloryba', 'F+a b k:Skuba na śniadanie', 'k b a a:Planty', 'unik a b b:Zakole Wisły', 'B+a a a:Podgrodzie', 'k k a b:Lajkonik'] },
  babajaga: { imie: 'Baba Jaga', krotko: 'Baba Jaga', kto: 'z baśni ludowych', bron: 'miotła', styl: 'zasięg i wirowanie', hp: 104, sila: 1.04, walk: 2.3, run: 4.7, side: 2.5, r: .33, h: 1.55, tip: [.75, 1.48], smuga: [0xf4e7cb, 0x7a1f3a], swish: 'swishP', hit: 'hitN', iskry: [0xc79a55, 0x7a1f3a, 0x8fbf5a],
    super: 'Do pieca!', s1: { n: 'Kurza stopka', opis: 'chatka tupie z góry w miejsce, gdzie stał przeciwnik', clip: 'slam', at: 14, fx: 'stopka', r: 1.15, dmg: 15 }, s2: { n: 'Lot na miotle', opis: 'przelatuje na wylot', clip: 'dash', fx: 'dash', dist: 5, dmg: 12, przez: 1, pop: 4.4 },
    lancuch: { a3: { b: 'b2' } }, combo: ['a a a b:Zamiatanie śladów', 'a a b k:Chatka obróć się', 'a b b a:Zioła na sen', 'b b k b:Kocioł', 'F+a b a a:Piernikowy dach', 'k k b:Kociubą po plecach', 'unik a b a:Mgła nad bagnem', 'B+a b k:Drzazga', 'k a b k:Rózga'] },
  bazyliszek: { imie: 'Bazyliszek', krotko: 'Bazyliszek', kto: 'z warszawskiej piwnicy', bron: 'szpony, dziób i ogon', styl: 'szybkie doskoki', hp: 107, sila: 1.06, walk: 2.6, run: 5.1, side: 2.8, r: .33, h: 1.65, tip: [.03, .40], dwie: 1, smuga: [0xfff6a0, 0x4f9a4a], swish: 'swishN', hit: 'hitN', iskry: [0xffe34a, 0x4f9a4a, 0x8f86b8],
    super: 'Lustro nie pomoże', s1: { n: 'Kamienny wzrok', opis: 'zamienia przeciwnika w kamień, osłona chroni', clip: 'cast', at: 11, fx: 'kamien', zasieg: 4.6, dmg: 5, t: 1.35 }, s2: { n: 'Jad', opis: 'pluje jadem, który zostaje na ziemi', clip: 'cast', at: 11, fx: 'lob', model: 'jad', dist: 3.0, dmg: 6, strefa: { r: 1.05, t: 3.8, dps: 8, kol: 0x8fe04a, wolno: 1 } },
    lancuch: { a3: { k: 'fk' }, k2: { a: 'a1', b: 'fb' } }, combo: ['a a a k:Krzywe Koło', 'a a b k:Skarb w piwnicy', 'a b a k:Zimne schody', 'b b a k:Trzy klucze', 'F+a a b k:Dziobanie', 'k k a b:Ogon w ogniu', 'unik a a a:Zwierciadło', 'B+a b a:Jajo koguta', 'k b a a:Stare Miasto'] },
  twardowski: { imie: 'Pan Twardowski', krotko: 'Twardowski', kto: 'szlachcic z legendy', bron: 'szabla', styl: 'szermierz i czarnoksiężnik', hp: 99, sila: 0.98, walk: 2.4, run: 4.7, side: 2.5, r: .30, h: 1.7, tip: [.12, 1.25], smuga: [0xffffff, 0xe3b04b], swish: 'swishN', hit: 'hitN', iskry: [0xe3b04b, 0xffffff, 0x8f1f2c],
    super: 'Cyrograf', s1: { n: 'Lustro', opis: 'sobowtór tnie przeciwnika od tyłu', clip: 'cast', at: 11, fx: 'sobowtor', dmg: 13 }, s2: { n: 'Na Księżyc', opis: 'wzlatuje i spada z góry', clip: 'leap', fx: 'skok', dmg: 14 },
    lancuch: { a3: { b: 'b2' } }, combo: ['a a a b:Karczma Rzym', 'a a b k:Zajazd', 'a b b a:Szlacheckie słowo', 'b b a:Krzesanica', 'F+a b k:Na odlew', 'k a a b:Konwent', 'unik a a b:Zwodnica', 'B+a a a:Referencja', 'k b k:Trzy życzenia'] },
  boruta: { imie: 'Diabeł Boruta', krotko: 'Boruta', kto: 'z zamku w Łęczycy', bron: 'maczuga', styl: 'miażdży i zaskakuje', hp: 126, sila: 1.31, walk: 1.95, run: 3.9, side: 1.9, r: .42, h: 1.95, tip: [.8, 1.48], smuga: [0xffd0a0, 0x8f1f2c], swish: 'swishP', hit: 'hitP', iskry: [0xff7a1a, 0x8f1f2c, 0x3a2a26],
    super: 'Skarbiec łęczycki', s1: { n: 'Pod ziemię', opis: 'zapada się i wyrasta pod przeciwnikiem', clip: 'slam', at: 14, fx: 'ziemia', dmg: 15 }, s2: { n: 'Smoła', opis: 'rozlewa smołę, w której grzęzną nogi', clip: 'cast', at: 11, fx: 'lob', model: 'smola', dist: 2.6, dmg: 6, strefa: { r: 1.35, t: 4.6, dps: 3, kol: 0x2a1c18, wolno: 1, ciemna: 1 } },
    lancuch: {}, combo: ['a a a:Szlachcic na zagrodzie', 'a a b k:Loch', 'a b b k:Beczka miodu', 'b b a:Dębowa kłoda', 'F+a b a a:Bagna', 'k b a a:Sejmik', 'unik b b a:Północ na wieży', 'B+a b k:Kopyto w drzwi', 'k a a:Rogiem w bramę'] },
  koszalek: { imie: 'Koszałek-Opałek', krotko: 'Koszałek', kto: 'kronikarz krasnoludków', bron: 'gęsie pióro', styl: 'mały, zwinny, złośliwy', hp: 97, sila: .98, walk: 2.8, run: 5.4, side: 3.0, r: .26, h: 1.25, tip: [.3, 1.18], smuga: [0xffffff, 0x3f6f8a], swish: 'swishN', hit: 'hitN', iskry: [0xffffff, 0x3f6f8a, 0xe9b44c],
    super: 'Księga od deski do deski', s1: { n: 'Kleks', opis: 'atrament zalewa oczy i podłogę', clip: 'cast', at: 11, fx: 'lob', model: 'kleks', dist: 3.0, dmg: 6, strefa: { r: 1.15, t: 3.2, dps: 2, kol: 0x1a1c3a, wolno: 1, ciemna: 1, slepi: 2.4 } }, s2: { n: 'Fruwające kartki', opis: 'pięć ostrych kartek z kroniki', clip: 'cast', at: 11, fx: 'proj', model: 'kartka', ile: 5, rozrzut: 10, v: 9.5, dmg: 3.6, stun: .28 },
    lancuch: { a3: { k: 'fk' }, k2: { a: 'a1', b: 'fb' } }, combo: ['a a a k:Przecinek', 'a a b k:Przypis dolny', 'a b b a:Dopisek na marginesie', 'b b a k:Nowy rozdział', 'F+a b a a:Myślnik', 'k k a b:Errata', 'unik a b b:Między wierszami', 'B+a b k:Korekta', 'k b a a:Spis treści'] },
};
// Poprawka życia tylko w mordobiciu: szybkie tempo osłabia lekkie postacie, a wzmacnia ciężkie.
export const WMROKU = { szpulka: 1.14, klemens: 1.14, walenty: 1.05, piernat: .95, kolatek: .95, slomislaw: .96, koszalek: .92 };
export const KOLEJNOSC = Object.keys(POSTACIE);

/** Łączy dane z animacji (ruchy.json) z tabelami powyżej. */
export function zlozRuchy(R) {
  for (const id of KOLEJNOSC) {
    const c = POSTACIE[id], r = R[id]; c.id = id; c.len = r.len; c.moves = {};
    for (const [n, m] of Object.entries(r.moves)) {
      const b = BAZA[n]; if (!b) continue; const x = { n, ...m, ...b, next: { ...(LANCUCH[n] || {}), ...(c.lancuch[n] || {}) } }; x.dmg *= c.sila; if (m.pop) x.pop = b.pop; if (!Object.keys(x.next).length) delete x.next;
      if (n === 'super') { x.last = m.last ?? m.act[1] - 3; x.every = id === 'piernat' ? 7 : 5; } x.reach = m.reach; c.moves[n] = x;
    }
    c.moves.a3.adv = .9; c.ileCombo = policz(c);
  }
}
function policz(c) { // ile różnych łańcuchów o długości co najmniej 2
  let n = 0; const idz = (m, uz) => { const nx = c.moves[m]?.next || {}; for (const k in nx) if (!uz.includes(nx[k]) && c.moves[nx[k]]) { n++; if (uz.length < 6) idz(nx[k], [...uz, nx[k]]); } }; for (const s of ['a1', 'b1', 'k', 'fa', 'ba', 'sa', 'bb']) idz(s, [s]); return n;
}
/** „F+a b k” -> lista ciosów, żeby komputer i trening umiały wykonać kombos z listy. */
export function rozpiszCombo(c, s) { const t = s.split(' '); let m, i = 0; const st = { a: 'a1', b: 'b1', k: 'k', 'F+a': 'fa', 'B+a': 'ba', 'F+b': 'fb', 'B+b': 'bb' }; if (t[0] === 'unik') { m = 'sa'; i = 2; if (t[1] === 'b') m = 'sa'; } else { m = st[t[0]]; i = 1; } const out = [m]; for (; i < t.length; i++) { m = c.moves[m]?.next?.[t[i]]; if (!m) break; out.push(m); } return out; }

export const LEVELS = { latwy: { react: .15, think: .46, agg: .34, side: .12, dodge: .10, combo: .25, spec: .10 }, normalny: { react: .40, think: .25, agg: .58, side: .26, dodge: .28, combo: .6, spec: .22 }, trudny: { react: .72, think: .13, agg: .82, side: .38, dodge: .5, combo: .92, spec: .38 } };

// ---------- areny ----------
export const ARENY = {
  tamborek: { nazwa: 'Tamborek nad łóżkiem', styl: 'lalki', dno: -3.75, spadek: 'Do łóżka!', hemi: [0x9fd2cc, 0x7a4a36, .78], key: [0xffbe7a, 3.4, [-9, 9, 6]], rim: [0x7fe0ea, 1.9, [3, 8, -14]], mgla: [0x12322c, 16, 46], env: .32, exp: .95, pyl: 'kurz' },
  ogrod: { nazwa: 'Pieniek w ogrodzie', styl: 'lalki', dno: -3.7, spadek: 'W trawę!', hemi: [0xbfe0d0, 0x6a5a34, 1.0], key: [0xffc890, 3.0, [-8, 9, 7]], rim: [0x9fe0e0, 1.8, [-7, 8, -14]], mgla: [0x7f9a8a, 18, 60], env: .36, exp: .98, pyl: 'swietliki' },
  kredens: { nazwa: 'Patera na kredensie', styl: 'lalki', dno: -3.8, spadek: 'Na obrus!', hemi: [0xf4ead4, 0x8a5a44, .95], key: [0xffd2a0, 2.7, [-7, 10, 5]], rim: [0xbfe8e4, 1.4, [6, 8, -12]], mgla: [0x9aa99c, 20, 60], env: .5, exp: .88, pyl: 'kurz' },
  kuznia: { nazwa: 'Kuźnia pod łóżkiem', styl: 'mrok', dno: -3.7, spadek: 'W żar!', hemi: [0x7a5a50, 0xa03010, .8], key: [0xffc9a0, 2.6, [-5, 11, 6]], rim: [0xff5a1e, 4.2, [7, 3, -11]], mgla: [0x260b06, 11, 34], env: .42, exp: 1.12, pyl: 'iskry', pkt: [[0xff5a18, 60, [0, -2, 0]]] },
  zegar: { nazwa: 'Wieża zegarowa', styl: 'mrok', dno: -7.2, spadek: 'W otchłań!', hemi: [0x8aa0b8, 0x2e2a30, .95], key: [0xd4e6ff, 2.9, [-7, 11, -5]], rim: [0xffa850, 2.0, [8, 5, 9]], mgla: [0x161c28, 12, 42], env: .42, exp: 1.12, pyl: 'deszcz', blysk: 1 },
  cmentarz: { nazwa: 'Cmentarz zabawek', styl: 'mrok', dno: -3.7, spadek: 'Do dołu!', hemi: [0x8a6a78, 0x2a2620, .85], key: [0xffd0a8, 2.5, [-6, 10, 7]], rim: [0xff4a32, 4.0, [5, 7, -13]], mgla: [0x2a1218, 9, 34], env: .36, exp: 1.14, pyl: 'popiol', dymy: 1 },
};
export const KWESTIE = {
  lalki: ['Zanim zgaśnie lampka, ktoś zamknie oczy.', 'Nić została nawleczona. Odwrotu nie ma.', 'Kołdra pamięta każdego, kto z nią przegrał.', 'Zęby umyte. Pora na przeznaczenie.', 'Jeszcze pięć minut. Tylko pięć minut.'],
  mrok: ['Tej nocy nikt nie zostawił zapalonej lampki.', 'Bajka się skończyła. Zostały zęby.', 'Pod łóżkiem też ktoś słucha.', 'Szwy puszczają zawsze w ciszy.', 'Nikt nie przyjdzie sprawdzić, czy śpisz.'],
};
