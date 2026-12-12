import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori:
# Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, "Sl. glasnik RS" 58/2012, 74/2015, 82/2015
#   čl. 19: kupatilo 3,00 m², WC (posebna prostorija) 1,30 m²; čl. 17: širina kupatila 160 cm, WC 90 cm;
#   čl. 15: dvoiposobni i veći stan = kupatilo i WC; čl. 26: vrata kupatila i WC 70 cm; čl. 14 i 43: provetravanje.
#   Original 58/2012 čl. 20 (zamenjen 74/2015): kada 70/140, umivaonik 45/60, WC šolja 40/60, veš mašina 60/60 + 70 cm ispred,
#   70 cm ispred elemenata, 60 cm ispred šolje. Primena: zgrade sa 3+ stana (čl. 1a).
# Roca (rocalife, "Discover the ideal height..."), Geberit UK ("The perfect installation height") – preporuke proizvođača.

PRAV = "Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova (Sl. glasnik RS 58/2012, 74/2015, 82/2015)"

EXTRA = """
.tb{width:100%;border-collapse:collapse;margin-top:44px}
.tb td{font-size:34px;padding:22px 6px;border-bottom:1px solid #2A4562;vertical-align:middle}
.tb td.v{font-family:Oswald;font-weight:600;font-size:54px;color:var(--gold);text-align:right;white-space:nowrap}
.tb td .s2{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
.ck .li:before{content:"✓";font-size:38px;top:14px}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:72px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.strike{text-decoration:line-through;text-decoration-color:var(--gold);text-decoration-thickness:4px;color:var(--muted)}
.plan{margin-top:90px;display:flex;gap:40px;align-items:center}
.room{width:320px;height:376px;border:6px solid var(--gold);position:relative;flex-shrink:0}
.room .w{position:absolute;top:-46px;left:0;right:0;text-align:center;font-family:Oswald;font-size:32px;color:var(--gold)}
.room .h{position:absolute;right:-118px;top:160px;font-family:Oswald;font-size:32px;color:var(--gold)}
.room .a{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Oswald;font-weight:700;font-size:64px}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Srbija · mere za kupatilo</div>
<h1>Koliko malo<br>sme da bude<br><span class="gold">kupatilo?</span></h1>
<div class="lead">Odgovor iz pravilnika: manje nego što misliš. A kadu ti niko ne garantuje.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvor: " + PRAV + ".",
    alt="Naslovni slajd: Koliko malo sme da bude kupatilo? Odgovor iz srpskog pravilnika za projektovanje stanova: manje nego što misliš, a kada nije obavezna.")

# 2 MINIMUMI
add("""<div class="kick">Najmanje dozvoljeno</div><h2>Mere po<br><span class="gold">pravilniku</span></h2>
<table class="tb">
<tr><td>Kupatilo, površina<span class="s2">čl. 19</span></td><td class="v">3,00 m²</td></tr>
<tr><td>Kupatilo, širina<span class="s2">čl. 17, između završno obrađenih zidova</span></td><td class="v">160 cm</td></tr>
<tr><td>Poseban WC, površina<span class="s2">čl. 19</span></td><td class="v">1,30 m²</td></tr>
<tr><td>Poseban WC, širina<span class="s2">čl. 17</span></td><td class="v">90 cm</td></tr>
<tr><td>Vrata kupatila i WC-a<span class="s2">čl. 26</span></td><td class="v">70 cm</td></tr>
</table>""",
    "Izvor: " + PRAV + ", čl. 17, 19, 26. Važi za projektovanje stambenih zgrada sa 3 i više stanova.",
    alt="Najmanje mere po srpskom Pravilniku o uslovima i normativima za projektovanje stambenih zgrada i stanova: kupatilo najmanje 3,00 kvadratna metra i najmanje 160 cm široko; poseban WC najmanje 1,30 kvadratnih metara i 90 cm širine; vrata kupatila i WC-a 70 cm. Važi za zgrade sa 3 i više stanova.")

# 3 IZNENADJENJE
add("""<div class="kick">Ovo malo ko zna</div><h2>Kada u kupatilu?<br><span class="gold">Od 2015. ne mora</span></h2>
<div style="margin-top:30px">
<div class="li">Pravilnik iz 2012. tražio je: <span class="strike">kada 70 × 140 cm</span>, <span class="strike">umivaonik 45 × 60</span>, <span class="strike">WC šolja 40 × 60</span>.</div>
<div class="li">I mesto za veš mašinu <span class="strike">60 × 60 cm</span> sa 70 cm slobodno ispred.</div>
<div class="li">Izmena 2015. (Sl. glasnik 74/2015) to je <b>izbrisala</b>. Ostali su samo površina i širina.</div>
</div>
<div class="note">Šta staje unutra, sada je na projektantu i investitoru.</div>""",
    "Izvor: Pravilnik, Sl. glasnik RS 58/2012, čl. 20 (osnovni tekst) i 74/2015 (izmena kojom je čl. 20 zamenjen).",
    alt="Ovo malo ko zna: pravilnik iz 2012. tražio je u kupatilu kadu 70 x 140 cm, umivaonik 45 x 60 cm, WC šolju 40 x 60 cm i mesto za veš mašinu 60 x 60 cm sa 70 cm slobodnog prostora ispred. Izmena iz 2015. (Službeni glasnik 74/2015) izbrisala je te zahteve; ostali su samo minimalna površina i širina.")

# 4 POSEBAN WC
add("""<div class="kick">Koliko kupatila</div><h2>Kada stan mora<br>da ima <span class="gold">poseban WC?</span></h2>
<div class="duo">
<div class="c"><div class="n">Garsonjera do<br>dvosobnog</div><div class="g">1</div><div class="t">kupatilo<br>(WC može u njemu)</div></div>
<div class="c h"><div class="n">Dvoiposobni<br>i veći</div><div class="g">1 + 1</div><div class="t">kupatilo<br>+ poseban WC</div></div>
</div>
<div class="note" style="margin-top:30px">Kupuješ 2,5-sobni u novoj zgradi, a WC je samo u kupatilu? Pitaj zašto.</div>""",
    "Izvor: " + PRAV + ", čl. 15.",
    alt="Kada stan mora da ima poseban WC, po članu 15 pravilnika: garsonjera, jednosoban, jednoiposoban i dvosoban stan imaju jedno kupatilo; dvoiposobni i veći stan mora da ima kupatilo i poseban WC.")

# 5 PROZOR
add("""<div class="kick">Kupatilo bez prozora</div><h2>Prozor nije<br>obavezan. <span class="gold">Ventilacija jeste.</span></h2>
<div style="margin-top:30px">
<div class="li">Kupatilo se provetrava <b>prirodno</b> (prozor na fasadi ili krovu) <b>ili veštački</b>. (čl. 14)</div>
<div class="li">Instalacija <b>veštačkog provetravanja</b> mora se predvideti za kupatilo i WC. (čl. 43)</div>
<div class="li">Do 2015. to je važilo samo kad nema prirodnog provetravanja.</div>
</div>
<div class="note">Pre kupovine: upali ventilator i drži papir uz rešetku.</div>""",
    "Izvor: " + PRAV + ", čl. 14 i 43 (izmena 74/2015). Savet sa papirom: STANOLOGIJA.",
    alt="Kupatilo bez prozora: po pravilniku prozor nije obavezan, kupatilo se može provetravati prirodno ili veštački (član 14), ali se za kupatilo i WC mora predvideti instalacija veštačkog provetravanja (član 43, posle izmene iz 2015). Savet: pre kupovine upali ventilator i drži papir uz rešetku da proveriš da li vuče.")

# 6 KAKO IZGLEDA MINIMUM
add("""<div class="kick">Kako izgleda minimum</div><h2>3 m² pri širini<br>od 160 cm</h2>
<div class="plan">
<div class="room"><div class="w">160 cm</div><div class="h">188 cm</div><div class="a">3,00 m²</div></div>
<div style="margin-left:110px;font-size:30px;line-height:1.45">
<div><b class="gold">Kada 140 cm</b><br>uz zid od 160: ostaje 20 cm.</div>
<div style="margin-top:24px"><b class="gold">Tuš 80 × 80</b><br>najčešći format kabine.</div>
<div style="margin-top:24px"><b class="gold">Ispred šolje</b><br>60–70 cm slobodno.</div>
</div></div>""",
    "Obračun STANOLOGIJA: 3,00 m² ÷ 1,60 m = 1,875 m (~188 cm); 160 − 140 = 20 cm. Kada 140: stari pravilnik 2012; tuš 80 × 80 i 60–70 cm: preporuke Roca.",
    alt="Kako izgleda minimum: kupatilo od 3 kvadratna metra pri minimalnoj širini od 160 cm duboko je oko 188 cm (obračun 3,00 podeljeno sa 1,60). Kada od 140 cm postavljena uz zid od 160 cm ostavlja 20 cm. Tuš kabina 80 x 80 cm je najčešći format, a ispred WC šolje preporučuje se 60 do 70 cm slobodnog prostora (preporuke proizvođača Roca).")

# 7 VISINE
add("""<div class="kick">Za majstora</div><h2>Preporučene<br><span class="gold">visine</span></h2>
<table class="tb" style="margin-top:30px">
<tr><td>Gornja ivica lavaboa<span class="s2">90 cm za više ukućane</span></td><td class="v">85 cm</td></tr>
<tr><td>WC šolja, bez daske</td><td class="v">40–42 cm</td></tr>
<tr><td>Baterija za tuš</td><td class="v">110 cm</td></tr>
<tr><td>Tuš glava (ruža)</td><td class="v">200–220 cm</td></tr>
<tr><td>Držač za peškir</td><td class="v">120–130 cm</td></tr>
<tr><td>Donja ivica ogledala<span class="s2">iznad lavaboa</span></td><td class="v">+15–20 cm</td></tr>
</table>""",
    "Izvor: preporuke proizvođača Roca (rocalife) i Geberit UK; nisu obavezne po propisu. Geberit računa sa osobom ~176 cm.",
    alt="Preporučene visine u kupatilu, po proizvođačima Roca i Geberit (preporuke, nisu propis): gornja ivica lavaboa 85 cm, za više ukućane 90 cm; WC šolja bez daske 40 do 42 cm; baterija za tuš 110 cm; tuš glava 200 do 220 cm; držač za peškir 120 do 130 cm; donja ivica ogledala 15 do 20 cm iznad lavaboa.")

# 8 CEKLISTA
add("""<div class="kick">Pre nego što kupiš ili renoviraš</div><h2>Izmeri <span class="gold">ovih 5</span></h2>
<div class="ck" style="margin-top:30px">
<div class="li">Širina kupatila: najmanje <b>160 cm</b> od pločice do pločice.</div>
<div class="li">Vrata: najmanje <b>70 cm</b>.</div>
<div class="li">Ispred lavaboa <b>70 cm</b>, ispred šolje <b>60–70 cm</b> slobodno.</div>
<div class="li">Mesto za veš mašinu: <b>nije obavezno</b>, proveri da postoji.</div>
<div class="li">Ventilator <b>stvarno vuče</b>, naročito ako nema prozora.</div>
</div>""",
    "Izvor: Pravilnik (čl. 17, 26, 43); prostor ispred elemenata: preporuke Roca. Izbor stavki: STANOLOGIJA.",
    alt="Čeklista pre kupovine ili renoviranja kupatila: širina najmanje 160 cm od pločice do pločice; vrata najmanje 70 cm; ispred lavaboa 70 cm, ispred šolje 60 do 70 cm slobodnog prostora; mesto za veš mašinu nije obavezno po pravilniku, proveri da postoji; ventilator mora da vuče, naročito ako kupatilo nema prozor.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Kupatilo po pravilniku</div>
<h1 style="font-size:104px">3 m², 160 cm,<br><span class="gold">a kada? Ne mora.</span></h1>
<div class="lead">Pošalji ovo onome ko upravo renovira kupatilo ili gleda stan u novogradnji.</div>
<div class="tag">Prati @stanologija · sutra: kirije u regionu</div></div>""",
    "Izvor: " + PRAV + ".",
    alt="Kupatilo po pravilniku: najmanje 3 kvadratna metra, širina 160 cm, a kada od 2015. ne mora. Pošalji ovo onome ko upravo renovira kupatilo ili gleda stan u novogradnji. Prati @stanologija.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
