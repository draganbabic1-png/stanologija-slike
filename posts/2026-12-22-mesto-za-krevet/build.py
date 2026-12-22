import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet, bars

# Izvori (provereno 22.12.2026):
# Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, Sl. glasnik RS 58/2012, 74/2015, 82/2015
#   (prečišćen tekst, savskivenac.rs): čl. 19 soba za dve osobe 11,00 m², za jednu osobu 7,00 m²;
#   čl. 17 širina: soba za 1 osobu 210 cm, za 2 osobe 240 cm, u dvosobnim i većim bar jedna soba za dvoje 280 cm.
#   Prečišćen tekst nema mere nameštaja ni razmake oko kreveta.
# uMebluje (PL), "How much space should you leave around a bed" (08 April, (c) 2026): min 60 cm sa svake strane,
#   optimum 70-80, ispod 50 neudobno; ormar sa krilima 100-120 cm, klizni 70 cm, komoda 90-100 cm, krevet sa sanducima 140 cm
#   od nogu, radijator 10-15 cm; širina sobe (2x60 / 2x75): 90 -> 210/240, 120 -> 240/270, 140 -> 260/290,
#   160 -> 280/310, 180 -> 300/330; tapaciran okvir +5 do 20 cm; noćni stočić 40-50 cm širine.
# Houzz UK, 10 Key Dimensions... (E. Byrne, 20.4.2017): 60 cm sa svake strane bračnog kreveta; 50-55 cm kod nogu;
#   uzglavlje 30-40 cm iznad dušeka; dubina ormara 60 cm.
# IKEA NL, Furnishing your bedroom ((c) 1999-2026): najmanje 70 cm između kreveta i zida.
# Homes & Gardens (24.3.2025): noćni stočić u visini dušeka +/- 2 in (~5 cm).
# Obračun STANOLOGIJA: zona = (širina + 2 x 60) x (dužina + 55), dušek x 200 cm.
S, F = 60, 55
BEDS = [90, 120, 140, 160, 180]
def zona(w): return (w + 2 * S, 200 + F)
def m2(w, l): return w * l / 10000
def f2(x): return f"{x:.2f}".replace(".", ",")
def m(x): return f"{x / 100:.2f}".replace(".", ",")
for w in BEDS:
    print(w, zona(w), f2(m2(w, 200)), f2(m2(*zona(w))))

EXTRA = """
h1{line-height:1.18}h2{line-height:1.22}
.def{border-left:8px solid var(--gold);background:#16304A;padding:24px 36px;margin-top:24px;font-size:31px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:48px;color:var(--gold);display:block}
.chk{font-size:33px;line-height:1.42;margin-top:24px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
table.t{width:100%;border-collapse:collapse;margin-top:34px;font-size:36px}
table.t th{font-family:Oswald;font-weight:600;font-size:27px;line-height:1.2;text-align:left;color:var(--muted);padding:12px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:18px 8px;border-bottom:1px solid #2A4562}
table.t td.v{font-family:Oswald;font-weight:600;font-size:44px;color:var(--gold)}
.lab{width:320px;min-width:320px;flex-shrink:0;font-size:32px}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Spavaća soba · mere</div>
<h1>Krevet 160 traži<br><span class="gold">2,80 m sobe</span></h1>
<div class="lead">Pravilnik za sobu za dvoje traži samo 2,40 m širine. U njoj krevetu 160 ostaje po 40 cm sa strane.</div>
<div class="tag">Prevuci →</div></div>""",
    "Pravilnik, Sl. glasnik RS 58/2012, 74/2015, 82/2015, čl. 17. Razmak 60 cm: uMebluje, Houzz. Obračun STANOLOGIJA.",
    alt="Naslovni slajd, STANOLOGIJA: Krevet 160 traži 2,80 m sobe. Pravilnik o projektovanju stanova za sobu za dvoje traži samo 2,40 m širine. U njoj krevetu širine 160 cm ostaje po 40 cm sa strane. Obračun STANOLOGIJA: 160 plus 2 puta 60 cm prolaza je 280 cm.")

add("""<div class="kick">Zašto krevet u salonu izgleda mali</div><h2>Tri broja<br><span class="gold">pre kupovine</span></h2>
<div class="def"><b>60 cm</b>sa svake strane bračnog kreveta, da ustaneš i namestiš posteljinu. Ispod 50 cm je neudobno.</div>
<div class="def"><b>50–55 cm</b>kod nogu kreveta, do zida ili nameštaja.</div>
<div class="def"><b>70 cm</b>između kreveta i zida, po IKEA vodiču. Udobno je 70–80 cm sa strane.</div>""",
    "Izvori: Houzz UK (apr. 2017); uMebluje (2026); IKEA NL (preuzeto dec. 2026). Preporuke, nisu propis.")

cl = [("Kod nogu<small>Houzz, gornja</small>", 55), ("Sa strane<small>Houzz, uMebluje</small>", 60), ("Klizni ormar<small>uMebluje</small>", 70),
      ("Komoda<small>uMebluje, gornja</small>", 100), ("Ormar sa krilima<small>uMebluje, gornja</small>", 120), ("Krevet sa sandukom<small>uMebluje, od nogu</small>", 140)]
add(f"""<div class="kick">Od ivice kreveta do prepreke</div><h2>Koliko mesta<br><span class="gold">oko kreveta?</span></h2>
<div style="margin-top:40px">{bars(cl, 140, lambda v: f"{v} cm", hi=lambda v: v in (60, 120))}</div>
<div class="note">Ormar sa krilima traži najviše: vrata + ti ispred njih. Klizna vrata štede pola metra.</div>""",
    "Izvori: Houzz UK, apr. 2017 (60 cm sa strane, 50–55 kod nogu); uMebluje, 2026 (komoda 90–100, ormar sa krilima 100–120, klizni 70, sanduk 140 cm).",
    alt="Slajd 3/9, STANOLOGIJA. Grafikon: koliko mesta treba od ivice kreveta do prepreke. Kod nogu 50 do 55 cm (Houzz). Sa strane 60 cm (Houzz, uMebluje). Do kliznog ormara 70 cm. Do komode 90 do 100 cm. Do ormara sa krilima 100 do 120 cm. Krevet sa sandukom za posteljinu traži 140 cm od nogu (uMebluje). Klizna vrata štede pola metra u odnosu na ormar sa krilima.")

tr = "".join(f'<tr><td>{w} × 200</td><td class="v">{(w + 120) / 100:.2f} m</td><td>{(w + 150) / 100:.2f} m</td></tr>'.replace(".", ",") for w in BEDS)
add(f"""<div class="kick">Dušek → soba · sačuvaj</div><h2>Koliko široka<br><span class="gold">mora da bude soba</span></h2>
<table class="t"><tr><th>Dušek (cm)</th><th>Najmanje<br>(2 × 60 cm)</th><th>Udobno<br>(2 × 75 cm)</th></tr>{tr}</table>
<div class="note">Prolaz sa obe strane, uzglavlje uz zid. Tapaciran okvir dodaje još 5–20 cm.</div>""",
    "Izvor: uMebluje, vodič o razmaku oko kreveta (2026).",
    alt="Slajd 4/9, STANOLOGIJA. Tabela: koliko široka mora da bude soba za dušek dužine 200 cm, sa prolazom sa obe strane. Dušek 90: najmanje 2,10 m, udobno 2,40 m. Dušek 120: 2,40 i 2,70 m. Dušek 140: 2,60 i 2,90 m. Dušek 160: 2,80 i 3,10 m. Dušek 180: 3,00 i 3,30 m. Tapaciran okvir dodaje još 5 do 20 cm. Izvor uMebluje.")

add("""<div class="kick">Šta kaže pravilnik (Srbija)</div><h2>Soba po propisu<br><span class="gold">vs. krevet</span></h2>
<div class="def"><b>2,10 m · 7 m²</b>soba za jednu osobu. Tačno krevet 90 + po 60 cm sa strane.</div>
<div class="def"><b>2,40 m · 11 m²</b>soba za dve osobe. Krevet 160: po 40 cm sa strane. Krevet 140: po 50 cm.</div>
<div class="def"><b>2,80 m</b>bar jedna soba za dvoje u dvosobnom i većem stanu. Tu krevet 160 dobija punih 60 cm.</div>""",
    "Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, čl. 17 i 19 (Sl. glasnik RS 58/2012, 74/2015, 82/2015). Obračun STANOLOGIJA: (širina sobe − dušek) ÷ 2.")

rows = ""
for w in (140, 160, 180):
    rows += bars([(f"Dušek {w}<small>samo dušek</small>", m2(w, 200))], 8, lambda v: f"{f2(v)} m²", hi=lambda v: False)
    rows += bars([(f"<small>sa prolazima</small>", m2(*zona(w)))], 8, lambda v: f"{f2(v)} m²")
add(f"""<div class="kick">Dušek vs. dušek sa prolazom</div><h2>Pod koji krevet<br><span class="gold">stvarno uzima</span></h2>
<div style="margin-top:36px">{rows}</div>
<div class="note">Krevet 160 zauzima 3,2 m², a sa prolazima 7,14 m². Više nego dvostruko.</div>""",
    "Obračun STANOLOGIJA: (dušek + 2 × 60) × (200 + 55) cm; 60 cm sa strane (Houzz UK, uMebluje), 55 cm kod nogu (Houzz UK).",
    alt="Slajd 6/9, STANOLOGIJA. Grafikon: površina samog dušeka i dušeka sa prolazom od 60 cm sa obe strane i 55 cm kod nogu. Dušek 140: 2,80 m², sa prolazima 6,63 m². Dušek 160: 3,20 i 7,14 m². Dušek 180: 3,60 i 7,65 m². Obračun STANOLOGIJA.")

add("""<div class="kick">Sitnice koje se osete</div><h2>Gde se kupovina<br><span class="gold">najčešće omakne</span></h2>
<div class="def"><b>40–50 cm</b>širina noćnog stočića. Dva stočića + krevet 160 = do 2,60 m zida.</div>
<div class="def"><b>±5 cm</b>stočić u visini dušeka, da ne tražiš telefon u mraku.</div>
<div class="def"><b>10–15 cm</b>od radijatora, a uzglavlje 30–40 cm iznad dušeka.</div>""",
    "Izvori: uMebluje, 2026 (stočić, radijator); Homes & Gardens, mar. 2025 (visina ±2 in); Houzz UK, 2017 (uzglavlje). Obračun STANOLOGIJA: 160 + 2 × 50.")

add("""<div class="kick">Tvoja soba, tvoj krevet</div><h2>Širina sobe<br><span class="gold">minus 120 cm</span></h2>
<div class="lead" style="font-size:36px;margin-top:30px">Najširi dušek = širina sobe − 120 cm (uzglavlje uz kraći zid).</div>
<div class="def"><b>Soba 2,80 × 3,60 m</b>Dušek najviše 160. Kod nogu ostaje 105 cm: staje komoda (90–100), ne i ormar sa krilima (100–120).</div>
<div class="chk"><b>Uska soba:</b> okreni krevet uzglavljem uz duži zid i proveri prolaz kod nogu.</div>
<div class="chk"><b>Mera okvira:</b> pitaj spoljne mere kreveta, ne dušeka.</div>
<div class="chk"><b>Traka na podu:</b> obeleži krevet i 60 cm oko njega pre kupovine.</div>""",
    "Obračun STANOLOGIJA: 280 − 2 × 60 = 160; 360 − 200 − 55 = 105 cm. Razmaci: uMebluje (2026), Houzz UK (2017).",
    alt="Slajd 8/9, STANOLOGIJA: najširi dušek je širina sobe minus 120 cm, ako je uzglavlje uz kraći zid. Primer: soba 2,80 puta 3,60 m, dušek najviše 160; kod nogu ostaje 105 cm, pa staje komoda kojoj treba 90 do 100 cm, ali ne i ormar sa krilima kome treba 100 do 120 cm. Saveti: u uskoj sobi okreni krevet uzglavljem uz duži zid; pitaj spoljne mere kreveta, ne dušeka; obeleži krevet i 60 cm oko njega trakom na podu pre kupovine. Obračun STANOLOGIJA.")

add("""<div style="margin-top:110px"><div class="kick">Krevet</div>
<h1 style="font-size:104px">Prvo metar.<br><span class="gold">Pa dušek.</span></h1>
<div class="lead">Pošalji ovo onome ko kupuje krevet ili se useljava u novi stan, pre nego što naruči.</div>
<div class="tag">Prati @stanologija · sutra: koliko je poskupeo kvadrat u 2026.</div></div>""",
    "Preporuke proizvođača i stručnih vodiča, nisu propis. Propis: samo širina i površina sobe.",
    alt="Prvo metar, pa dušek. Pošalji ovo onome ko kupuje krevet ili se useljava u novi stan, pre nego što naruči. Prati @stanologija, sutra: koliko je poskupeo kvadrat u 2026. Preporuke proizvođača i stručnih vodiča, nisu propis; propis određuje samo širinu i površinu sobe.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
