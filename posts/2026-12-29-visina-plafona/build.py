import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 29.12.2026):
# SRB = Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, Sl. glasnik RS 58/2012, 74/2015, 82/2015
#   (prečišćen tekst savskivenac.rs; ćirilica mgsi.gov.rs). Zgrade sa 3+ stana (čl. 1a), primena od 1.6.2013 (čl. 53).
#   čl. 18: "Najmanja svetla visina u svim stambenim prostorijama u stanu iznosi 260 cm, osim u slučaju potkrovlja."
#   čl. 13 st. 5: dubina jednostrano osvetljenog prostora max 3 svetle visine. čl. 6: horizontalna komunikacija min 240 cm,
#   pomoćni/tehnički 220. čl. 5: vetrobran 240. čl. 7: između dva stepenišna kraka 220. čl. 22: stanarska ostava 220.
#   čl. 3: garaža 220. čl. 26: unutrašnji otvori 200 cm. Kupatilo/WC/hodnik u stanu: bez broja za visinu.
# HR = Pravilnik minimalnih tehničkih uvjeta za projektiranje i gradnju stanova iz Programa POS, NN 106/2004, čl. 1 (samo POS),
#   čl. 9: stambene prostorije min 2,60 m (od završnog poda do završnog stropa); kosi strop najniži deo 2,20;
#   potkrovlje nagib > 30° najniži deo 1,50; garaža 2,20; podrumska ostava 2,20. čl. 10: dubina sobe max 2,5 svijetle visine.
# SI = Pravilnik o minimalnih tehničnih zahtevah za graditev stanovanjskih stavb in stanovanj (čistopis 1.6.2022, tax-fin-lex.si), čl. 12:
#   stanovanjski prostori min 2,50 m; predprostor, prostor za higienu i ostava (čl. 10 st. 2-3) min 2,20;
#   mora biti ispunjeno na najmanje 2/3 tlorisne površine; kod kosih stropova 2/3 površine gde je visina > 1,80 m;
#   rekonstrukcija: ako je visina < 2,50 m, ne sme se dodatno smanjiti. čl. 9: garaža 2,20.
# K = Kurir, 7.4.2024: "Visina plafona kod salonaca je od 3,2 do četiri metra" (Uroš Jovanović, Art nekretnine), građeni između dva rata,
#   najviše Stari grad, Palilula, Savski venac. Kurir 12.7.2026: salonski stanovi 1918-1941.
# Obračun STANOLOGIJA: 3 × 2,60 = 7,80 m; 2,5 × 2,60 = 6,50 m; 20 m² × 2,60/3,20/4,00 = 52/64/80 m³ (+23%/+54%).

def n(x, d=0):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def rbars(rows, maxv, unit):
    out = ""
    for lab, v, on, txt in rows:
        w = int(400 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{txt}</div></div>'
    return out

EXTRA = """
h1{line-height:1.08}h2{line-height:1.16}
.row{margin:0 0 28px}
.lab{width:360px;min-width:360px;flex-shrink:0;font-size:32px;line-height:1.2}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:60px}.val{font-size:42px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:22px 36px;margin-top:22px;font-size:30px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:46px;color:var(--gold);display:block}
.chk{font-size:31px;line-height:1.42;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
table.t{width:100%;border-collapse:collapse;margin-top:30px;font-size:30px}
table.t th{font-family:Oswald;font-weight:600;font-size:24px;line-height:1.2;text-align:left;color:var(--muted);padding:10px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:15px 8px;border-bottom:1px solid #2A4562;line-height:1.25}
table.t td.v{font-family:Oswald;font-weight:600;font-size:38px;color:var(--gold);white-space:nowrap}
table.t td.m{font-family:Oswald;font-weight:600;font-size:38px;color:var(--cream);white-space:nowrap}
"""
SRB = "Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, Sl. glasnik RS 58/2012, 74/2015, 82/2015"
HR = "HR: Pravilnik za stanove iz Programa POS, NN 106/2004, čl. 9–10"
SI = "SI: Pravilnik o minimalnih tehničnih zahtevah za graditev stanovanjskih stavb in stanovanj (čistopis 1.6.2022), čl. 12"
N = 9
d = Deck(n=N); add = d.add

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Stan · visina plafona</div>
<h1>Koliko nizak sme<br><span class="gold">da bude plafon?</span></h1>
<div class="lead">U Srbiji postoji tačan broj. U Sloveniji je 10 cm niži. A u mansardi važe sasvim druga pravila.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvori: " + SRB + ", čl. 18; " + SI + ".",
    alt="Naslovni slajd, STANOLOGIJA: Koliko nizak sme da bude plafon u stanu? U Srbiji postoji tačan broj, u Sloveniji je 10 centimetara niži, a u mansardi važe druga pravila. Izvori: srpski Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, član 18, i slovenački pravilnik o minimalnim tehničkim zahtevima za stambene zgrade, član 12.")

# 2 SRBIJA BROJ
add("""<div class="kick">Srbija · pravilnik, čl. 18</div><h2>Najmanje 2,60 m<br><span class="gold">u svakoj sobi</span></h2>
<div class="def"><b>260 cm svetle visine</b>u svim stambenim prostorijama u stanu, osim u potkrovlju. Svetla visina = od gotovog poda do gotovog plafona.</div>
<div class="def"><b>Zgrade sa 3+ stana</b>Pravilnik važi za stambene zgrade sa tri i više stanova, za projekte od 1. juna 2013.</div>
<div class="note">Spušteni plafon od gips-ploče takođe ulazi u račun: meri se do njega, ne do betona.</div>""",
    "Izvor: " + SRB + ", čl. 1a, 18 i 53.",
    alt="Slajd 2/9, STANOLOGIJA. Srbija: najmanja svetla visina u svim stambenim prostorijama u stanu je 260 centimetara, osim u potkrovlju. Svetla visina se meri od gotovog poda do gotovog plafona. Pravilnik važi za stambene zgrade sa tri i više stanova i za projekte od 1. juna 2013. Izvor: Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, Službeni glasnik RS 58/2012, 74/2015 i 82/2015, članovi 1a, 18 i 53.")

# 3 OSTALE VISINE
add("""<div class="kick">Srbija · ostale visine</div><h2>Hodnik, ostava,<br><span class="gold">stepenište, garaža</span></h2>
<table class="t"><tr><th>Prostor</th><th>Najmanje</th></tr>
<tr><td>Sobe, dnevna, kuhinja</td><td class="v">260 cm</td></tr>
<tr><td>Hodnici zgrade, vetrobran na ulazu</td><td class="v">240 cm</td></tr>
<tr><td>Između dva kraka stepeništa</td><td class="v">220 cm</td></tr>
<tr><td>Stanarska ostava, garaža</td><td class="v">220 cm</td></tr>
<tr><td>Unutrašnja vrata</td><td class="m">200 cm</td></tr></table>
<div class="note">Za kupatilo, WC i hodnik unutar stana pravilnik ne daje poseban broj za visinu.</div>""",
    "Izvor: " + SRB + ", čl. 3, 5, 6, 7, 18, 22 i 26.",
    alt="Slajd 3/9, STANOLOGIJA. Tabela, Srbija, najmanje svetle visine: sobe, dnevna soba i kuhinja 260 cm; hodnici zgrade i vetrobran na ulazu 240 cm; prostor između dva kraka stepeništa 220 cm; stanarska ostava i garaža 220 cm; unutrašnja vrata 200 cm. Za kupatilo, WC i hodnik unutar stana pravilnik ne daje poseban broj za visinu. Izvor: srpski stambeni pravilnik, članovi 3, 5, 6, 7, 18, 22 i 26.")

# 4 REGION
rg = [("Srbija<small>sve stambene prostorije</small>", 260, True, "2,60 m"),
      ("Hrvatska<small>stanovi iz programa POS</small>", 260, True, "2,60 m"),
      ("Slovenija<small>stambene prostorije</small>", 250, False, "2,50 m"),
      ("Slovenija<small>hodnik, kupatilo, ostava</small>", 220, False, "2,20 m")]
add(f"""<div class="kick">Region · najmanja svetla visina</div><h2>Ljubljana dozvoljava<br><span class="gold">10 cm niže</span></h2>
<div style="margin-top:36px">{rbars(rg, 260, "")}</div>
<div class="note">U Hrvatskoj je 2,60 m propisano za stanove iz programa POS (društveno poticana stanogradnja). Slovenija traži 2,50 m na najmanje dve trećine površine svake prostorije.</div>""",
    "Izvori: " + SRB + ", čl. 18; " + HR + "; " + SI + ".",
    alt="Slajd 4/9, STANOLOGIJA. Grafikon, najmanja svetla visina u regionu: Srbija 2,60 m u svim stambenim prostorijama; Hrvatska 2,60 m za stanove iz programa društveno poticane stanogradnje POS; Slovenija 2,50 m u stambenim prostorijama i 2,20 m u hodniku, prostoriji za higijenu i ostavi. Slovenija traži 2,50 m na najmanje dve trećine površine svake prostorije. Izvori: srpski pravilnik član 18, hrvatski pravilnik za POS stanove NN 106/2004 član 9, slovenački pravilnik član 12.")

# 5 POTKROVLJE
add("""<div class="kick">Mansarda · kosi plafon</div><h2>Ispod kosine<br><span class="gold">pravila popuštaju</span></h2>
<table class="t"><tr><th>Država</th><th>Šta važi za kosi plafon</th></tr>
<tr><td>Srbija</td><td>Potkrovlje izuzeto od 2,60 m; broja nema</td></tr>
<tr><td>Hrvatska (POS)</td><td>Najniži deo sobe <b class="gold">2,20 m</b>; u potkrovlju sa nagibom krova preko 30° <b class="gold">1,50 m</b></td></tr>
<tr><td>Slovenija</td><td><b class="gold">2,50 m</b> na 2/3 površine koja je viša od <b class="gold">1,80 m</b></td></tr></table>
<div class="note">Kvadrati u mansardi nisu isto što i kvadrati u kojima možeš da stojiš. Pitaj koliko m² je ispod 1,80 m.</div>""",
    "Izvori: " + SRB + ", čl. 18; " + HR + "; " + SI + ".",
    alt="Slajd 5/9, STANOLOGIJA. Tabela, kosi plafon i mansarda: Srbija izuzima potkrovlje od pravila 2,60 m i ne daje broj. Hrvatska, za POS stanove: najniži deo sobe sa kosim plafonom najmanje 2,20 m, a u potkrovlju sa nagibom krova preko 30 stepeni najmanje 1,50 m. Slovenija: 2,50 m na dve trećine površine koja je viša od 1,80 m. Savet: kvadrati u mansardi nisu isto što i kvadrati u kojima možeš da stojiš, pitaj koliko kvadrata je ispod 1,80 m.")

# 6 DUBINA SOBE
add("""<div class="kick">Visina određuje dubinu</div><h2>Niži plafon,<br><span class="gold">plića soba</span></h2>
<div class="def"><b>Srbija: 3 × visina</b>soba sa prozorom samo na jednoj strani sme biti duboka najviše tri svetle visine. 3 × 2,60 = <b style="display:inline;font-size:30px">7,80 m</b></div>
<div class="def"><b>Hrvatska (POS): 2,5 × visina</b>2,5 × 2,60 = <b style="display:inline;font-size:30px">6,50 m</b> najveća dubina sobe.</div>
<div class="note">Logika: dnevno svetlo kroz prozor ne dopire duboko. Što je plafon viši, to je i prozor viši, a svetlo ide dalje u sobu.</div>""",
    "Izvori: " + SRB + ", čl. 13 st. 5; " + HR + " (čl. 10). Obračun STANOLOGIJA: 3 × 2,60 m; 2,5 × 2,60 m.",
    alt="Slajd 6/9, STANOLOGIJA. Visina određuje dubinu sobe. Srbija: prostor osvetljen sa jedne strane sme biti dubok najviše tri svetle visine, 3 puta 2,60 je 7,80 m. Hrvatska, POS stanovi: dubina sobe najviše 2,5 svetle visine, 2,5 puta 2,60 je 6,50 m. Obračun STANOLOGIJA. Logika: dnevno svetlo kroz prozor ne dopire duboko; viši plafon omogućava viši prozor i svetlo dalje u sobi. Mišljenje o logici je STANOLOGIJA.")

# 7 STARI STANOVI
vb = [("Soba 20 m² · 2,60 m<small>minimum danas</small>", 52, False, "52 m³"),
      ("Soba 20 m² · 3,20 m<small>salonac, donja granica</small>", 64, True, "64 m³"),
      ("Soba 20 m² · 4,00 m<small>salonac, gornja granica</small>", 80, True, "80 m³")]
add(f"""<div class="kick">Salonski stanovi · između dva rata</div><h2>3,2 do 4 m:<br><span class="gold">i prednost i mana</span></h2>
<div style="margin-top:36px">{rbars(vb, 80, "")}</div>
<div class="note">Ista soba, do 54% više vazduha za grejanje. Salonci su najčešći na Starom gradu, Paliluli i Savskom vencu (agent za Kurir).</div>""",
    "Izvor: Kurir, 7.4.2024, izjava agenta (Art nekretnine): visina plafona kod salonaca 3,2–4 m. Obračun STANOLOGIJA: 20 m² × visina; 64 ÷ 52 = +23%, 80 ÷ 52 = +54%.",
    alt="Slajd 7/9, STANOLOGIJA. Salonski stanovi građeni između dva rata imaju plafone od 3,2 do 4 metra, prema izjavi agenta za nekretnine za Kurir iz aprila 2024. Grafikon, obračun STANOLOGIJA za sobu od 20 kvadrata: sa visinom 2,60 m 52 kubna metra vazduha; sa 3,20 m 64 kubna metra, 23 odsto više; sa 4,00 m 80 kubnih metara, 54 odsto više. Salonci su najčešći na Starom gradu, Paliluli i Savskom vencu.")

# 8 CEKLISTA
add("""<div class="kick">Pre kupovine ili zakupa</div><h2>Ponesi metar<br><span class="gold">i pogledaj gore</span></h2>
<div class="chk"><b>Izmeri svaku sobu,</b> ne samo dnevnu. Novogradnja ispod 2,60 m? Traži objašnjenje.</div>
<div class="chk"><b>Mansarda:</b> pitaj koliko m² je ispod 1,80 m. Tu ne stojiš, ali plaćaš.</div>
<div class="chk"><b>Spušten plafon</b> za rasvetu ili klimu krade visinu. Proveri da ne padne ispod minimuma.</div>
<div class="chk"><b>Visok plafon</b> = više vazduha za grejanje. Pitaj za račune iz zime.</div>
<div class="note">Saveti su mišljenje STANOLOGIJA. Brojevi su iz pravilnika na prethodnim slajdovima.</div>""",
    "Izvori kao na slajdovima 2–7.",
    alt="Slajd 8/9, STANOLOGIJA. Čeklista pre kupovine ili zakupa: izmeri svetlu visinu svake sobe, ne samo dnevne; ako je u novogradnji ispod 2,60 m, traži objašnjenje. U mansardi pitaj koliko kvadrata je ispod 1,80 m, jer tu ne stojiš, a plaćaš. Spušten plafon za rasvetu ili klimu smanjuje visinu, proveri da ne padne ispod minimuma. Visok plafon znači više vazduha za grejanje, pitaj za račune iz zime. Saveti su mišljenje STANOLOGIJA.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Stan · plafon · metar</div>
<h1 style="font-size:100px">2,60 m.<br><span class="gold">Izmeri pre potpisa.</span></h1>
<div class="lead">Pošalji ovo nekome ko gleda stan u potkrovlju.</div>
<div class="tag">Prati @stanologija · sutra: koliko poreza plaćaš kad kupiš polovan stan</div></div>""",
    "Izvori: pravilnici Srbije (Sl. glasnik RS 58/2012, 74/2015, 82/2015), Hrvatske (NN 106/2004, POS) i Slovenije (čistopis 1.6.2022); Kurir 7.4.2024.",
    alt="2,60 metara. Izmeri pre potpisa. Pošalji ovo nekome ko gleda stan u potkrovlju. Prati @stanologija, sutra: koliko poreza plaćaš kad kupiš polovan stan. Izvori: pravilnici Srbije, Hrvatske i Slovenije, Kurir.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
