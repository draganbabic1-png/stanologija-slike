import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 21.12.2026):
# Zakon o republičkim administrativnim taksama, prečišćen tekst Paragraf (usklađeni iznosi 54/2026):
#   Tar. br. 1 zahtev 430. Tar. br. 215b st. 5: promena imaoca prava na osnovu jedne isprave 7.010, svaka sledeća isprava
#   kojom se dokazuje pravni kontinuitet 2.100 (tač. 12); upis susvojine bračnih/vanbračnih supružnika 420 (tač. 13);
#   hipoteka 6-30 mil. din 73.490 (tač. 16); brisanje hipoteke 4.830 (tač. 20); izvod iz baze 710 (st. 3). Javni uvid bez takse.
#   Čl. 19: upis po ispravi koju dostavi beležnik nije "po službenoj dužnosti" u smislu oslobođenja -> taksa se plaća.
#   Kontrola zbira: advokatunovomsadu.rs (provereno 28.10.2026): 7.440 / 850 / 73.920 / 5.260 / 1.140.
# Zakon o osnovama svojinskopravnih odnosa, čl. 33 (mgsi.gov.rs): svojina na osnovu pravnog posla stiče se upisom.
# genge.rs (ažur. 14.12.2026): beležnik šalje ispravu u roku od 24 h; katastar 5 radnih dana; javni pristup eKatastar.
# prvikvadrat.rs (12.11.2026): 420 umesto 7.010 za suvlasnike sa određenim udelima; upozorenje za bračne parove.
# Ciljana konvalidacija: RGZ odgovori 8.1.2026, nova.rs 5.1.2026 (ugovori overeni pre 1.9.2014, druge isprave do 8.6.2018),
#   bez roka, podnošenje besplatno, bez advokata, zabeležba godinu dana. Prvi pozitivan slučaj 15.1.2026 (RGZ 16.1.2026).
# RGZ obaveštenje od 12.10.2026: ostali zahtevi za upis samo preko profesionalnih korisnika.
# B92/Tanjug 24.10.2026: "Svoj na svome" naknadni rok istekao 24.10.2026, 2,7 mil. prijava.
# Kurs NBS 21.12.2026: 117,7875 (Telegraf Biznis).

KURS = 117.7875
Z = 430
SAM, PAR = 7010 + Z, 420 + Z
LANAC = 7010 + 2 * 2100 + Z
HIP, BRIS, IZVOD = 73490 + Z, 4830 + Z, 710 + Z
def n(x): return f"{x:,.0f}".replace(",", ".")
def din(x): return n(x) + " din"
def e(x): return n(x / KURS) + " €"

TAK = "Zakon o republičkim administrativnim taksama, tar. br. 1 i 215b (iznosi: Sl. glasnik RS 54/2026)"

EXTRA = """
h1{line-height:1.16}h2{line-height:1.2}
.tbl{margin-top:32px;width:100%;border-collapse:collapse;font-size:32px}
.tbl td{padding:17px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:50px;white-space:nowrap;padding-left:20px;color:var(--gold)}
.tbl small{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase;line-height:1.25}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:72px;color:var(--gold);line-height:1.1;white-space:nowrap;margin-top:12px}
.duo .c .t{font-size:28px;line-height:1.45;margin-top:8px}
.li{font-size:32px;line-height:1.4;padding:17px 0 17px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:9px;font-family:Oswald;font-weight:700;font-size:48px;line-height:1;color:var(--gold)}
.li b{color:var(--gold)}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Uknjižba stana · Srbija</div>
<h1>Platio si stan.<br><span class="gold">Još nije tvoj.</span></h1>
<div class="lead">Ugovor je overen, ključevi su u džepu. Po zakonu fali još jedan korak. Taksa za njega je oko 63 €.</div>
<div class="tag">Prevuci →</div></div>""",
    alt="Naslovni slajd: Uknjižba stana u Srbiji. Platio si stan, još nije tvoj. Ugovor je overen, ključevi su u džepu, ali po zakonu fali još jedan korak: upis u katastar. Taksa je oko 63 €.")

add("""<div class="kick">Kad kupiš stan ugovorom</div><h2>Vlasnik postaješ<br><span class="gold">upisom u katastar</span></h2>
<div class="duo">
<div class="c"><div class="n">Ugovor + novac<br>+ ključevi</div><div class="t">daju ti pravo da tražiš upis</div></div>
<div class="c h"><div class="n">Upis<br>u katastar</div><div class="t">tek tada je stan pravno tvoj</div></div>
</div>
<div class="card" style="font-size:32px"><b>Zašto je važno?</b>Dok u katastru piše tuđe ime, teže prodaješ, teže stavljaš stan pod hipoteku, a rizikuješ i da ga neko proda dvaput.</div>""",
    "Zakon o osnovama svojinskopravnih odnosa, čl. 33 (sticanje na osnovu pravnog posla; za nasledstvo važe druga pravila). Rizici: Nekretnine Obradović (3.8.2026).")

add(f"""<div class="kick">Jedan kupac, jedan ugovor</div><h2>Upis košta<br><span class="gold">oko {e(SAM)}</span></h2>
<table class="tbl">
<tr><td>Upis novog vlasnika</td><td class="r">7.010 din</td></tr>
<tr><td>Taksa za zahtev</td><td class="r">430 din</td></tr>
<tr><td><b>Ukupno katastru</b></td><td class="r">{din(SAM)}</td></tr>
</table>
<div class="card" style="font-size:32px"><b>Isto za svaki stan</b>Taksa ne zavisi od cene: garsonjera i penthaus plaćaju jednako. Notar i porez su odvojeni troškovi.</div>""",
    f"{TAK}. Kurs NBS 21.12.2026: 117,79 din. Obračun STANOLOGIJA: 7.010 + 430.")

add(f"""<div class="kick">Kupujete zajedno?</div><h2>Paru upis može da<br>košta <span class="gold">{din(PAR)}</span></h2>
<div class="duo">
<div class="c"><div class="n">Redovna<br>taksa</div><div class="g">{n(SAM)}</div><div class="t">din ≈ {e(SAM)}</div></div>
<div class="c h"><div class="n">Partneri kao<br>suvlasnici</div><div class="g">{n(PAR)}</div><div class="t">din ≈ {e(PAR)}</div></div>
</div>
<div class="li" style="margin-top:26px">Važi za <b>bračne i vanbračne</b> partnere.</div>
<div class="li">Oba imena u ugovoru, sa <b>određenim udelima</b> (npr. pola-pola).</div>
<div class="li">Udeli menjaju i imovinska prava u braku. Zbog {e(SAM-PAR)} ne odlučuj <b>bez razgovora sa notarom</b>.</div>""",
    f"{TAK}, st. 5 tač. 12 i 13; uslovi: Prvi Kvadrat (12.11.2026), Paragraf (2017). Oba iznosa sa 430 din za zahtev.")

add(f"""<div class="kick">Kad račun poraste</div><h2>Najskuplji upis<br>nije <span class="gold">vlasništvo</span></h2>
<table class="tbl">
<tr><td>Upis hipoteke<small>kredit od 6 do 30 miliona din</small></td><td class="r">{din(HIP)}</td></tr>
<tr><td>Lanac od 3 neupisana ugovora<small>+2.100 din za svaki sledeći papir</small></td><td class="r">{din(LANAC)}</td></tr>
<tr><td>Upis vlasništva<small>jedan ugovor</small></td><td class="r">{din(SAM)}</td></tr>
<tr><td>Brisanje hipoteke<small>kad otplatiš kredit</small></td><td class="r">{din(BRIS)}</td></tr>
<tr><td>Izvod iz katastra<small>po nepokretnosti</small></td><td class="r">{din(IZVOD)}</td></tr>
</table>""",
    f"{TAK}. Svi iznosi sa 430 din za zahtev. Obračun STANOLOGIJA, lanac: 7.010 + 2 × 2.100 + 430.")

add("""<div class="kick">Kako ide</div><h2>Zahtev ne nosiš ti.<br><span class="gold">Šalje ga notar.</span></h2>
<div class="duo">
<div class="c"><div class="n">Notar</div><div class="g">24 sata</div><div class="t">rok da overen ugovor pošalje katastru</div></div>
<div class="c h"><div class="n">Katastar</div><div class="g">5 dana</div><div class="t">radnih, rok za odluku. U praksi ume da potraje duže.</div></div>
</div>
<div class="card" style="font-size:32px"><b>Traži broj predmeta</b>Uzmi od notara potvrdu da je ugovor poslat. Po tom broju pratiš dokle je upis stigao.</div>""",
    "GENGE, vodič za uknjižbu (ažurirano 14.12.2026); praksa duža od roka: Nekretnine Obradović (26.6.2026). Rok važi kad ugovor dostavlja notar.")

add("""<div class="kick">Stari ugovor u fioci?</div><h2>Od januara 2026.<br><span class="gold">ima novi put</span></h2>
<div style="margin-top:22px">
<div class="li">Za ugovore overene <b>pre 1. septembra 2014.</b> koji nisu mogli da se upišu zbog formalnih grešaka.</div>
<div class="li">Slikaš papire telefonom i šalješ preko <b>aplikacije RGZ</b>. Prijava je besplatna, advokat nije obavezan.</div>
<div class="li">Taksu plaćaš <b>tek ako upis može</b>. Roka za prijavu nema.</div>
<div class="li">Upis nosi zabeležbu da može da se preispita <b>godinu dana</b>.</div>
</div>
<div class="note">Ovo nije legalizacija. Rok za „Svoj na svome” istekao je 24.10.2026.</div>""",
    "Ciljana konvalidacija: RGZ, odgovori građanima (8.1.2026) i saopštenje (Nova.rs, 5.1.2026); „Svoj na svome”: B92/Tanjug (24.10.2026).")

add("""<div class="kick">Proveri svoj stan · besplatno</div><h2>Ko piše kao vlasnik<br><span class="gold">tvog stana?</span></h2>
<div style="margin-top:22px">
<div class="li">Otvori <b>eKatastar, javni pristup</b> (sajt RGZ) i traži po adresi ili parceli.</div>
<div class="li">Nađi <b>svoj stan</b>, ne samo zgradu.</div>
<div class="li">Pogledaj <b>ime i udeo</b>: 1/1 ili 1/2 nije isto.</div>
<div class="li">Proveri <b>terete i zabeležbe</b>: hipoteka, spor, zahtev koji još čeka.</div>
<div class="li">Još stoji bivši vlasnik? Kreni od <b>notara koji je overio ugovor</b>.</div>
</div>""",
    "GENGE (14.12.2026); javni uvid bez takse: Zakon o republičkim administrativnim taksama, tar. br. 215b, napomena. Za zvanične potrebe treba izvod.")

add(f"""<div style="margin-top:100px"><div class="kick">Ključ otvara vrata</div>
<h1 style="font-size:98px">Katastar kaže<br><span class="gold">čiji je stan</span></h1>
<div class="lead">Pošalji ovo onome ko je kupio stan, a nikad nije proverio čije ime piše u katastru.</div>
<div class="tag">Prati @stanologija · sutra: mesto za krevet</div></div>""",
    "Opšte informacije za Srbiju, nije pravni savet.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
print(SAM, SAM/KURS, PAR, PAR/KURS, SAM-PAR, (SAM-PAR)/KURS, LANAC, HIP, HIP/KURS, BRIS, IZVOD, 73490/7010)
