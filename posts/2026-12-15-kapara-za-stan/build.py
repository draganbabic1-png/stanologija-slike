import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 15.12.2026):
# ZOO (Zakon o obligacionim odnosima, Srbija): čl. 45 predugovor (st. 2 forma; st. 5 rok 6 meseci); čl. 79 kapara = znak da je
#   ugovor zaključen, st. 3 kapara sama po sebi NE daje pravo na odustanak; čl. 80 st. 1 kriv davalac, st. 2 kriv primalac
#   (izvršenje / šteta + kapara / udvojena kapara), st. 4 sud može smanjiti preveliku; čl. 83 kapara kao odustanica. ius.bg.ac.rs
# Zakon o prometu nepokretnosti, čl. 4 (93/2014, 121/2014, 6/2015): solemnizovana isprava; bez forme ne proizvodi pravno dejstvo.
# Apelacioni sud u Nišu, Gž 3983/2019, 13.9.2019: predugovor sa 2 svedoka, bez propisane forme, kapara 3.000 €,
#   tužba za 6.000 €, dosuđeno 3.000 € (čl. 210 ZOO). Preko Pravni portal, 20.8.2025 (N. Jevtić).
# Apelacioni sud u Beogradu: Gž 4155/2022 (2.3.2023, predugovor overen), Gž 3949/2022 (2.2.2023) - Pravni portal 29.7.2025;
#   Gž 6890/2021, Gž 6734/2021 - GS&M 15.1.2025 (dop. 5.5.2026). Sud: pravila o udvojenoj kapari ne važe za predugovor.
#   Suprotna mišljenja: Javnobeležnička komora, Stručni savet 3.2.2016; autori Pravnog portala i GS&M (delimično).
# Apelacioni sud u Kragujevcu Gž 2315/2021 (8.12.2021): kapara mora biti izričito ugovorena, inače deo cene.
# 10% uobičajeno, nije propisano: 021.rs 3.6.2024, Mojdinar 22.6.2026, Sigma 16.7.2026.
# Kredit: Kurir Biznis 29.7.2026; tri opcije klauzule 021.rs/Euronews 3.6.2024 (N. Čobić; primer zadržavanja 1.000-3.000 €).
# ZSPNFT čl. 46 st. 1 i 2 (Sl. glasnik RS 113/17 ... 94/24, 19/25): gotovina 10.000 € ili više zabranjena i fizičkim licima kod
#   kupoprodaje nepokretnosti; povezane transakcije u godinu dana se sabiraju.
# HR ZOO čl. 303 st. 3 i čl. 304: isto osnovno pravilo (zakon.hr).
# Obračun STANOLOGIJA: 100.000 × 10% = 10.000; udvojeno 2 × 10.000 = 20.000.

EXTRA = """
h1{line-height:1.2}h2{line-height:1.22}
.duo{display:flex;gap:28px;margin-top:44px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:84px;color:var(--gold);line-height:1.05;margin-top:14px}
.duo .c .t{font-size:28px;line-height:1.45;margin-top:8px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:26px 36px;margin-top:24px;font-size:31px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:44px;color:var(--gold);display:block;text-transform:uppercase}
.def.d{border-left-color:#3A5470}
.chk{font-size:32px;line-height:1.42;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Kapara za stan</div>
<h1>Prodavac<br>odustao.<br><span class="gold">Dobijaš duplo?</span></h1>
<div class="lead">Svi kažu da se kapara vraća dvostruko. Sudovi su više puta presudili drugačije.</div>
<div class="tag">Prevuci →</div></div>""",
    "Srbija. Izvori: Zakon o obligacionim odnosima (ZOO), presude apelacionih sudova preko Pravnog portala i GS&amp;M. Opšte informacije, nije pravni savet.",
    alt="Naslovni slajd: Kapara za stan. Prodavac odustao, dobijaš duplo? Svi kažu da se kapara vraća dvostruko, a sudovi u Srbiji su više puta presudili drugačije.")

add("""<div class="kick">Primer: stan od 100.000 €</div><h2>Računaš na<br><span class="gold">20.000 €</span></h2>
<div class="card" style="font-size:33px;padding:32px 40px"><b>10.000 €</b>kapara koju daješ. Običaj je oko 10% cene, ali zakon ne propisuje iznos.</div>
<div class="card" style="font-size:33px;padding:32px 40px"><b>20.000 €</b>toliko očekuješ nazad ako se prodavac predomisli.</div>
<div class="note">Zakon stvarno poznaje dvostruku kaparu. Pitanje je šta si potpisao kad si dao novac.</div>""",
    "Obračun STANOLOGIJA: 100.000 € × 10% × 2. Običaj od oko 10%: Mojdinar (jun 2026), Sigma Nekretnine (jul 2026). Dvostruka kapara: ZOO, čl. 80.")

add("""<div class="kick">Stvaran slučaj · sud u Nišu</div><h2>Tražili 6.000 €.<br><span class="gold">Dobili 3.000 €.</span></h2>
<div class="duo"><div class="c"><div class="n">Tužba</div><div class="g">6.000 €</div><div class="t">dvostruka kapara, kako je pisalo u predugovoru</div></div>
<div class="c h"><div class="n">Presuda</div><div class="g">3.000 €</div><div class="t">samo ono što su kupci dali</div></div></div>
<div class="lead" style="font-size:35px;margin-top:40px">Predugovor su potpisale obe strane i dva svedoka, ali nije bio u propisanoj formi. Za sud je to kao da ga nema.</div>""",
    "Izvor: Apelacioni sud u Nišu, Gž 3983/2019 od 13.9.2019, preko Pravnog portala (20.8.2025). Forma: Zakon o prometu nepokretnosti, čl. 4 (solemnizacija kod javnog beležnika).",
    alt="Stvaran slučaj, Apelacioni sud u Nišu, presuda Gž 3983/2019 od 13.9.2019: kupci su tužbom tražili 6.000 evra, dvostruku kaparu kako je pisalo u predugovoru, a dobili 3.000 evra, samo ono što su dali. Predugovor su potpisale obe strane i dva svedoka, ali nije bio u propisanoj formi. Izvor: Pravni portal, 20.8.2025; Zakon o prometu nepokretnosti, član 4.")

add("""<div class="kick">A ako je predugovor overen?</div><h2>Ni tada duplo<br><span class="gold">nije sigurno</span></h2>
<div class="def"><b>Sud u Beogradu, 2023.</b>Predugovor overen, glavni ugovor nikad potpisan. Stav suda: pravila o dvostrukoj kapari ne važe za predugovor.</div>
<div class="def"><b>Zašto?</b>Kapara je po zakonu znak da je ugovor zaključen. Dok nema glavnog ugovora, sud novac vidi kao deo cene dat unapred.</div>
<div class="def d"><b>Druga strana</b>Javnobeležnička komora (2016) i deo pravnika misle suprotno: kapara važi i uz predugovor.</div>""",
    "Izvori: Apelacioni sud u Beogradu, Gž 4155/2022 (2.3.2023) i Gž 3949/2022 (2.2.2023), Stručni savet Javnobeležničke komore 3.2.2016, preko Pravnog portala (2025); GS&amp;M (dop. maj 2026); ZOO, čl. 79.")

add("""<div class="kick">Tri reči, tri ishoda</div><h2>Šta tačno piše<br><span class="gold">u tvom papiru?</span></h2>
<div class="def"><b>Kapara</b>Znak da je ugovor zaključen. Kriv prodavac: možeš tražiti duplo. Kriv kupac: prodavac može da je zadrži.</div>
<div class="def"><b>Odustanica</b>Dogovoreno pravo da se odustane. Kupac odustane: gubi kaparu. Prodavac odustane: vraća duplo.</div>
<div class="def d"><b>Avans</b>Samo deo cene dat unapred. Posao propadne: vraća se isti iznos. Ako „kapara“ ne piše izričito, sud je to već tretirao ovako.</div>""",
    "Izvori: ZOO, čl. 79, 80, 82 i 83; Apelacioni sud u Kragujevcu, Gž 2315/2021 (8.12.2021) preko Pravnog portala (13.8.2025); Mojdinar (jun 2026) za avans.")

add("""<div class="kick">Kad je glavni ugovor potpisan</div><h2>Kapara nije<br><span class="gold">cena izlaska</span></h2>
<div class="lead" style="font-size:35px;margin-top:32px">Prodavac ne može samo da kaže „evo ti duplo i zdravo“, osim ako je pravo na odustanak ugovoreno. Ako je on kriv, <b class="gold">ti biraš</b>:</div>
<div class="chk"><b>Stan:</b> tražiš da se ugovor ispuni, ako je to još moguće.</div>
<div class="chk"><b>Šteta:</b> tražiš naknadu štete i svoju kaparu nazad.</div>
<div class="chk"><b>Duplo:</b> tražiš dvostruku kaparu.</div>
<div class="note" style="margin-top:34px">Isto osnovno pravilo važi i u Hrvatskoj (ZOO, čl. 303 i 304). Preveliku kaparu sud može da smanji.</div>""",
    "Izvori: ZOO Srbija, čl. 79 st. 3 i čl. 80; ZOO Hrvatska, čl. 303 st. 3 i čl. 304 (zakon.hr).")

add("""<div class="kick">Kupuješ na kredit?</div><h2>Banka te odbije.<br><span class="gold">Čija je kapara?</span></h2>
<div class="lead" style="font-size:35px;margin-top:30px">Odbijen kredit ne vraća kaparu automatski. Odlučuje rečenica u papiru:</div>
<div class="def"><b>Vraća se sve</b>Najbolje za tebe. Upiši rok i iznos kredita.</div>
<div class="def"><b>Vraća se deo</b>Primer agenta: od 10.000 € prodavac zadrži <span style="white-space:nowrap">1.000–3.000 €</span>.</div>
<div class="def d"><b>Ostaje prodavcu</b>Rizik koji nosiš i ako o kreditu ne piše ništa.</div>""",
    "Izvori: Kurir Biznis, 29.7.2026; 021.rs / Euronews Srbija, 3.6.2024 (posrednik Nikola Čobić, primer za stan od 100.000 €).")

add("""<div class="kick">Sačuvaj · pre nego što platiš</div><h2>6 provera<br><span class="gold">pre kapare</span></h2>
<div class="chk"><b>Vlasnik:</b> svež list nepokretnosti i lična karta prodavca.</div>
<div class="chk"><b>Beležnik:</b> predugovor solemnizovan, ne samo potpisan.</div>
<div class="chk"><b>Reč „kapara“:</b> iznos i šta biva ako neko odustane.</div>
<div class="chk"><b>Rok</b> za potpis glavnog ugovora.</div>
<div class="chk"><b>Kredit:</b> šta biva ako banka odbije.</div>
<div class="chk"><b>Račun, ne keš:</b> 10.000 € i više u gotovini prodavac ne sme da primi.</div>
<div class="note">Pitaj advokata i za opciju da odmah ideš na glavni ugovor sa raskidnim uslovom.</div>""",
    "Izvori: Zakon o prometu nepokretnosti, čl. 4; Zakon o sprečavanju pranja novca, čl. 46 (važi i za fizička lica, povezane uplate u godini se sabiraju); SM nekretnine (nov. 2026); Pravni portal (2025).")

add("""<div style="margin-top:110px"><div class="kick">Kapara za stan</div>
<h1 style="font-size:104px">Prvo papir.<br><span class="gold">Pa kapara.</span></h1>
<div class="lead">Pošalji ovo onome ko uskoro daje kaparu za stan.</div>
<div class="tag">Prati @stanologija · sutra: visina TV-a</div></div>""",
    "Opšte informacije za Srbiju, nije pravni savet. Sudska praksa nije potpuno jedinstvena: pre potpisa pitaj advokata ili javnog beležnika.",
    alt="Prvo papir, pa kapara. Pošalji ovo onome ko uskoro daje kaparu za stan. Prati @stanologija, sutra: visina TV-a. Opšte informacije za Srbiju, nije pravni savet; pre potpisa pitaj advokata ili javnog beležnika.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
