# STANOLOGIJA - dnevni playbook

Svaki dan: jedan carousel + Reel + Story za Instagram @stanologija (faceless profil o stanovima i nekretninama, region ex-YU).
Claude istražuje, pravi slajdove i caption, šalje Draganu na odobrenje. **Objava tek kad Dragan napiše "objavi".**

## Pravila sadržaja (obavezno)
- Nikad ne izmišljati podatke. Svaki broj ima izvor (sitno na slajdu + u captionu).
- Razdvojiti činjenicu, procenu i mišljenje (procene označiti kao procene).
- Prednost podacima iz poslednjih 12 meseci; datum podatka uvek naveden.
- Sopstveni obračuni označeni "Obračun STANOLOGIJA" sa formulom.
- Jezik: srpski, latinica. Ton: stručan ali pristupačan, bez praznih fraza, malo duhovit.
- **Numbeo** (dogovoreno sa Draganom 13.12.2026): dozvoljen izvor za POREĐENJE GRADOVA (rang, indeksi kirija, troškova života, kupovne moći, režija, odnosa cene i plate, prinosa), uvek označen kao "procena korisnika Numbeo, <period>" (crowdsourced). Pre upotrebe proveri "Last update" i broj unosa na stranici grada: ne koristi podatke starije od 12 meseci (npr. property stranica Beograd je bila iz juna 2023). Indeksi su relativni (New York = 100); apsolutne iznose u €/din, gde god može, potvrdi zvaničnim izvorom (RZS/RGZ/DZS/Monstat/BHAS) ili oglasima i navedi oba.
- **Najava iz CTA je obećanje:** ako je prethodna objava najavila "sutra: X" (vidi LOG.md), sledeća objava je X, osim ako nema pouzdanih podataka; tada Draganu napiši zašto je tema pomerena.

## Stubovi i rotacija tema (ne ponavljaj stub dva dana zaredom)
1. Tržište (cene, kirije, trendovi, gradski okršaji Beograd/Zagreb/Ljubljana/Sarajevo/Podgorica/Skoplje, plata vs stan)
2. Standardi i dimenzije (pravilnici, ergonomija: kuhinja, vrata, visine, kupatilo) - jak stub, izvor = pravilnik/Neufert
3. Edukacija / pravni (kupovina stana korak po korak, skriveni troškovi, porez na prenos, kapara, uknjižba)
4. Enterijer i opremanje (praktično, sa brojevima)
5. Kuriozeti (istorija gradnje, rekordi, mitovi vs istina)
Pogledaj `posts/LOG.md` da izbegneš ponavljanje i izbalansiraš stubove.

## Tehnički tok
1. Repo: `draganbabic1-png/stanologija-slike` (dodaj u sesiju sa add_repo, access push; kloniraj u /home/claude/stanologija-slike).
2. Folder: `posts/YYYY-MM-DD-kratka-tema/` sa `build.py`, `caption.txt`, `01.jpg..NN.jpg`.
3. Slajdovi: kopiraj obrazac iz `posts/2026-11-kirije-beograd/build.py`; alat `tools/stanologija.py` (Deck, bars, eur, contact_sheet).
   - 1080x1350 JPEG, 6-9 slajdova. Slajd 1 = hook (pitanje/broj, naslov najviše 5-7 reči), poslednji = CTA.
   - CTA uvek traži SLANJE ("Pošalji ovo nekome ko..."), jer su slanja (DM) najjači signal za doseg ka nepratiocima. Komentar/sačuvaj su sekundarni.
   - Brend: tamno plava #0E2133, zlatna #E6B256, krem #F4EFE6; Oswald (naslovi), Montserrat (tekst).
   - Posle rendera napravi contact_sheet i POGLEDAJ ga (Read) - proveri preklapanja teksta i izvora.
   - Reel + Story: `python3 tools/reel.py posts/<slug> --slides 1,a,b,c,N` (4-6 najjačih slajdova: hook, 2-4 ključna broja, CTA; ~13-17 s).
     Pravi `reel.mp4` (1080x1920) i `story.jpg`. Pogledaj bar jedan kadar reela (ffmpeg -ss) pre slanja.
   - ALT tekst: `d.render` automatski pravi `alt.txt` (red po slajdu: `NN<TAB>tekst`, max 1000 znakova) iz teksta slajda + izvora. Pročitaj ga i po potrebi daj ručni opis preko `add(..., alt="...")` (npr. za grafikone: šta pokazuju, najveća i najmanja vrednost). ALT je za čitače ekrana i da Instagram bolje razume sadržaj slajda; reel i story ga preko API-ja ne podržavaju.
   - Muzika: reel.py automatski ubacuje originalnu instrumentalnu podlogu (`tools/music.py`, generisana u kodu, bez autorskih prava; seed = datum iz foldera, pa je svaki dan drugačija). `--no-music` za tih reel. Instagram biblioteka muzike nije dostupna preko API-ja.
4. Caption: max 2200 znakova. Prva rečenica = hook sa ključnim rečima (pretraga po njima). Ključni brojevi, CTA sa slanjem, izvori.
   NAJVIŠE 5 hashtagova (Instagram limit; hashtagovi ne donose doseg): #stanologija + 4 tematska.
   Reel caption: kraći (do ~600 znakova): hook, 2-3 broja, "Ceo pregled sa izvorima u carousel objavi na profilu", izvori skraćeno, isti hashtagovi.
5. Commit + push na main. Proveri da svaki raw link vraća 200 (image/jpeg za slike, reel.mp4 200 i veličina > 0):
   `https://raw.githubusercontent.com/draganbabic1-png/stanologija-slike/main/posts/<slug>/NN.jpg`
6. Pošalji Draganu slike + reel.mp4 + story.jpg (SendUserFile) + oba captiona (SendUserMessage) + push notifikaciju. Čekaj "objavi".
7. Na "objavi" (Windsor.ai, connector `instagram`, account `17841478090435807`), redom:
   a) `create_carousel_post`: `items` = [{`image_url`: raw link NN.jpg, `alt_text`: red NN iz alt.txt}, ...] po redu (ne `image_urls`) + `caption` iz caption.txt.
   b) `create_video_post`: `video_url` = raw link reel.mp4, `caption` iz reel_caption.txt, `share_to_feed` true, `thumb_offset` 0.
   c) `create_story`: `image_url` = raw link story.jpg.
   Upiši media id-jeve (carousel / reel / story) u `posts/LOG.md` i push. Ako jedan korak ne uspe, javi tačno koji i ne ponavljaj ostale.

## Rast (šta algoritam nagrađuje, 2026)
- Slanja u DM > lajkovi za doseg ka nepratiocima; vreme gledanja za Reels. Reels donose doseg, carousel angažman.
- Najviše 5 hashtagova; ključne reči u prvoj rečenici captiona, imenu profila i biu.
- Reel je obavezan svaki dan (glavni izvor dosega ka nepratiocima; nedelja 8-14.11: reel prosek 55 dosega, carousel 8,7).
- Najmanje 2x nedeljno tema vezana za vest staru do 48 h (u okviru rotacije stubova).
- Reel hook: pitanje u 2. licu o novcu ili svakodnevici ("Raste li ti rata...?", "Koliko ti..."), prvi kadar do 6 reči.
- Poslednji kadar reela (i CTA slajd): 'Pošalji ovo [konkretna osoba: cimeru / onome ko traži stan / roditeljima]' + 'Prati @stanologija – sutra: [tema]'. Nikad samo generički CTA (nedelja 15-21.11: 6 reelova, 0 slanja).
- Doslednost: svaki dan, objave razmaknute nekoliko sati ako ih ima više.
- Nedeljni izveštaj (nedelja uveče): doseg, slanja, sačuvano, novi pratioci po objavi, reel vs carousel; zaključak šta ponoviti.

## Metod pisanja (Instagram AI Kit, Sasvim Digitalno – prilagođeno za faceless STANOLOGIJA)
Dragan je 26.11.2026. tražio da se ovaj vodič koristi za dalji rad. Primenjuje se na svaku objavu:
- **Jedno pogrešno uverenje ili konkretan problem.** Pre slajdova zapiši (za sebe): koje uverenje/zabludu/strah/želju publike objava menja i koji je cilj objave: (A) privlači nove ljude, (B) gradi poverenje, (C) pomaže odluku (kupovina/zakup/kredit). Rotiraj A/B/C kroz nedelju i upiši slovo u kolonu Tema u LOG.md, npr. "[A] ...".
- **Hook:** smisli najmanje 10 kandidata kroz 5 principa (radoznalost, osporavanje uverenja, prepoznavanje problema, neočekivano poređenje, storytelling). Svaki mora biti razumljiv bez konteksta i povezan sa sadržajem; bez lažnih obećanja i senzacionalizma. Najbolji ide na slajd 1, a Draganu u poruci pošalji još 2 najbolja kao alternativu (sa principom).
- **Karusel (8-10 slajdova):** 1 = radoznalost; 2 = konkretizuje problem; dalje priča kroz svakodnevni primer (npr. "stan od 60 m²", "plata od X"), ne nabrajanje generičkih saveta; svaki slajd jedna jasna misao i razlog da se prevuče dalje; pretposlednji = snažan zaključak; poslednji = prirodan CTA sa slanjem. Boje ostaju brend STANOLOGIJA (ne bela/žuta iz vodiča).
- **Reel (faceless, tekst na ekranu):** redosled kadrova = hook → problem → primer/broj → rešenje/zaključak → CTA. Kratke rečenice, razgovorni ton, bez klišea i generičkog AI jezika ("u današnjem svetu", "ključno je", "nije tajna da").
- **Story:** jedan story dnevno preko API-ja (samo slika). U poruci Draganu predloži i jedno pitanje za anketu/stiker koje može ručno da doda u aplikaciji (interakcija), ako želi.
- **Nikad ne izmišljaj** iskustva korisnika, popuste, ograničenu dostupnost, preglede ni metrike.
- **Nedeljni izveštaj (analiza statistike):** porede se samo uporedive objave (format, starost, tema, cilj A/B/C); najuspešnije po slanjima, čuvanjima i novim pratiocima, ne samo po pregledima; razdvoji činjenice od hipoteza; zaključak u 3 dela: šta prestati, šta nastaviti, koji eksperiment sledeće nedelje.
- **Jednokratni zadaci iz vodiča** (analiza profila/BIO, idealni pratilac, istraživanje konkurencije, 30 tema) rade se samo kad Dragan zatraži i dostavi materijal (npr. screenshot profila); rezultate sačuvati u repo kao `strategija/*.md` i koristiti pri izboru tema.

## Komentari
Pre nove teme pogledaj komentare na prethodnim objavama (Windsor get_data, connector instagram) i predloži Draganu odgovore. Ne objavljuj odgovore bez odobrenja.
