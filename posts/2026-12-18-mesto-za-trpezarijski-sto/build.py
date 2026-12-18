import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet, bars

# Izvori (provereno 18.12.2026):
# IKEA NL / SG (vodiči za trpezariju, bez datuma, (c) 1999-2026): najmanje 60 cm po odrasloj osobi; pribor za jednog 60 x 35 cm;
#   80 cm od stola do najbližeg zida ili ormara; 120 cm do kuhinjskih elemenata (da neko sedi, a neko kuva).
# IKEA CH (customer service): najmanje 60 cm po osobi; na čelu stola dovoljno je 40 cm.
# Houzz, Key Measurements for Planning the Perfect Dining Room (S. Randel, 12.11.2022): 36-42 in (91-107 cm) oko celog stola
#   da se sedi; invalidska kolica 54 in (137 cm); ako se tuda prolazi 48-60 in (122-152 cm); klupa dubina min 2 ft (61 cm).
# Room & Board, How to Design a Dining Room (bez datuma): najmanje 36 in oko svih strana; 18-24 in po osobi; dubina stola 30-36 in.
# uMebluje (PL, vodič o ergonomiji, "16 March", (c) 2026): po osobi min 60 x 40 cm, udobno 70 cm; stolice sa rukonaslonima 70-75 cm;
#   pravougaoni (min / udobno): 4 = 120x80 / 140x90, 6 = 180x80 / 200x100, 8 = 240x90 / 260x100;
#   okrugli: 90 cm 2-3 osobe, 100-110 za 4, 120-130 za 5-6, 150+ za 8; od ivice do prepreke min 70-80 cm, prolaz iza 100-110 cm;
#   visina stola 75-76 cm, sedište 45 cm, ~30 cm za noge.
# Obračun STANOLOGIJA: zona = (dužina + 2 x 80) x (širina + 2 x 80), stolice sa sve četiri strane.
R = 80
RECT = [(4, (120, 80), (140, 90)), (6, (180, 80), (200, 100)), (8, (240, 90), (260, 100))]
def zona(l, w): return (l + 2 * R, w + 2 * R)
def m2(l, w): return l * w / 10000
def os_(n): return f"{n} osobe" if n < 5 else f"{n} osoba"
def f2(x): return f"{x:.2f}".replace(".", ",")
def m(x): return f"{x / 100:.1f}".replace(".", ",")
for n, mn, ud in RECT:
    print(n, mn, zona(*mn), round(m2(*mn), 2), round(m2(*zona(*mn)), 2), round(m2(*zona(*mn)) / m2(*mn), 1))
ROUND = [("2–3", 90), ("4", 110), ("5–6", 130), ("8", 150)]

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
.lab{width:300px;min-width:300px;flex-shrink:0;font-size:32px}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Trpezarija · mere</div>
<h1>Sto od 1 m²<br>traži <span class="gold">7 m²</span></h1>
<div class="lead">Sto 120 × 80 cm za četvoro. Kad dodaš stolice i prolaz, zauzima 2,8 × 2,4 m poda.</div>
<div class="tag">Prevuci →</div></div>""",
    "Obračun STANOLOGIJA: sto 0,96 m², sa 80 cm sa svake strane 6,72 m². Razmak: IKEA.",
    alt="Naslovni slajd, STANOLOGIJA: Sto od 1 m² traži 7 m². Sto 120 puta 80 cm za četvoro, kad dodaš stolice i prolaz, zauzima 2,8 puta 2,4 m poda. Obračun STANOLOGIJA: sto 0,96 m², sa 80 cm sa svake strane 6,72 m². Razmak po IKEA.")

add("""<div class="kick">Zašto sto u radnji izgleda mali</div><h2>Tri broja<br><span class="gold">pre kupovine</span></h2>
<div class="def"><b>60 cm</b>po osobi za stolom. Toliko zauzimaju tanjir, pribor i čaše (60 × 35 cm) i laktovi.</div>
<div class="def"><b>80 cm</b>od ivice stola do zida ili ormara, da izvučeš stolicu i sedneš.</div>
<div class="def"><b>120 cm</b>do kuhinjskih elemenata, da jedan sedi, a drugi kuva iza njega.</div>""",
    "Izvor: IKEA, vodiči za trpezariju (NL, SG, CH), preuzeto dec. 2026. Preporuke, nisu propis.")

cl = [("Do zida<small>IKEA</small>", 80), ("Da se sedi<small>Houzz, gornja</small>", 107), ("Prolaz iza<small>uMebluje, gornja</small>", 110),
      ("Do kuhinje<small>IKEA</small>", 120), ("Kolica<small>Houzz</small>", 137)]
add(f"""<div class="kick">Od ivice stola do prepreke</div><h2>Koliko mesta<br><span class="gold">iza stolice?</span></h2>
<div style="margin-top:40px">{bars(cl, 137, lambda v: f"{v} cm", hi=lambda v: v in (80, 120))}</div>
<div class="note">Donja granica je 80 cm. Ako iza tvoje stolice neko prolazi sa tanjirima, računaj 1 m i više.</div>""",
    "Izvori: IKEA (80 i 120 cm); Houzz, nov. 2022 (91–107 cm, kolica 137 cm, prolaz 122–152 cm); uMebluje, 2026 (70–80, prolaz 100–110 cm).",
    alt="Slajd 3/9, STANOLOGIJA. Grafikon: koliko mesta treba od ivice stola do prepreke. Do zida ili ormara 80 cm (IKEA). Da se sedi oko stola 91 do 107 cm (Houzz). Prolaz iza stolice 100 do 110 cm (uMebluje). Do kuhinjskih elemenata 120 cm (IKEA). Za invalidska kolica 137 cm (Houzz). Donja granica je 80 cm; ako iza stolice neko prolazi, računaj 1 m i više.")

tr = "".join(f'<tr><td>{n}</td><td>{mn[0]} × {mn[1]}</td><td>{ud[0]} × {ud[1]}</td><td class="v">{m(zona(*mn)[0])} × {m(zona(*mn)[1])} m</td></tr>' for n, mn, ud in RECT)
add(f"""<div class="kick">Pravougaoni sto · sačuvaj</div><h2>Za koliko ljudi,<br><span class="gold">koliko sobe</span></h2>
<table class="t"><tr><th>Osoba</th><th>Sto najmanje (cm)</th><th>Sto udobno (cm)</th><th>Zona sa stolicama</th></tr>{tr}</table>
<div class="note">Zona = najmanji sto + 80 cm sa svake strane, stolice oko celog stola. Za udobni sto dodaj još 20 cm.</div>""",
    "Mere stolova: uMebluje, vodič o ergonomiji (2026). Obračun STANOLOGIJA: (dužina + 160) × (širina + 160) cm; razmak 80 cm po IKEA.",
    alt="Slajd 4/9, STANOLOGIJA. Tabela, pravougaoni sto: " + "; ".join(
        f"{os_(n)}: sto najmanje {mn[0]} × {mn[1]} cm, udobno {ud[0]} × {ud[1]} cm, zona sa stolicama {m(zona(*mn)[0])} × {m(zona(*mn)[1])} m" for n, mn, ud in RECT) +
        ". Zona je najmanji sto plus 80 cm sa svake strane. Mere stolova uMebluje, obračun STANOLOGIJA.")

rows = ""
for n, mn, _ in RECT:
    rows += bars([(f"{os_(n)}<small>samo sto</small>", m2(*mn))], 10, lambda v: f"{f2(v)} m²", hi=lambda v: False)
    rows += bars([(f"<small>sa stolicama</small>", m2(*zona(*mn)))], 10, lambda v: f"{f2(v)} m²")
add(f"""<div class="kick">Sto vs. sto sa stolicama</div><h2>Pod koji stvarno<br><span class="gold">nestaje</span></h2>
<div style="margin-top:36px">{rows}</div>
<div class="note">Za osmoro: 10 m² poda za jedan sto. Uz zid ili sa klupom manje.</div>""",
    "Obračun STANOLOGIJA: najmanji stolovi po uMebluje, 80 cm sa svake strane po IKEA. Sto uz zid zauzima manje (sledeći slajdovi).",
    alt="Slajd 5/9, STANOLOGIJA. Grafikon: površina samog stola i stola sa stolicama i razmakom od 80 cm. 4 osobe: sto 0,96 m², sa stolicama 6,72 m². 6 osoba: 1,44 i 8,16 m². 8 osoba: 2,16 i 10,00 m². Obračun STANOLOGIJA po merama uMebluje i razmaku IKEA.")

tr2 = "".join(f'<tr><td>{n}</td><td class="v">{dm} cm</td><td>{m(dm + 2 * R)} × {m(dm + 2 * R)} m</td></tr>' for n, dm in ROUND)
add(f"""<div class="kick">Okrugli sto</div><h2>Lepši za razgovor,<br><span class="gold">gladan prostora</span></h2>
<table class="t"><tr><th>Osoba</th><th>Prečnik</th><th>Kvadrat sa stolicama</th></tr>{tr2}</table>
<div class="note">Na 90 cm četvoro je „vrlo tesno“. Okrugli sto ne može uz zid, pa mu treba slobodno mesto sa svih strana.</div>""",
    "Prečnici: uMebluje (2026), gornja vrednost raspona. Obračun STANOLOGIJA: prečnik + 2 × 80 cm (IKEA).",
    alt="Slajd 6/9, STANOLOGIJA. Tabela, okrugli sto: 2 do 3 osobe prečnik 90 cm, prostor 2,5 × 2,5 m; 4 osobe 110 cm, 2,7 × 2,7 m; 5 do 6 osoba 130 cm, 2,9 × 2,9 m; 8 osoba 150 cm, 3,1 × 3,1 m. Na 90 cm četvoro je vrlo tesno. Prečnici uMebluje, obračun STANOLOGIJA: prečnik plus 2 puta 80 cm.")

add("""<div class="kick">Sitnice koje se osete</div><h2>Gde se kupovina<br><span class="gold">najčešće omakne</span></h2>
<div class="def"><b>75–76 cm</b>visina stola, sedište stolice oko 45 cm: ostaje ~30 cm za noge.</div>
<div class="def"><b>70–75 cm</b>po osobi za stolice sa rukonaslonima, umesto 60 cm.</div>
<div class="def"><b>40 cm</b>dovoljno je na čelu stola, pa uži sto lakše primi još dvoje.</div>""",
    "Izvori: uMebluje (2026) za visine i stolice sa rukonaslonima; IKEA CH za 40 cm na čelu. Preporuke, nisu propis.")

add("""<div class="kick">Tvoja soba, tvoj sto</div><h2>Soba minus<br><span class="gold">160 cm</span></h2>
<div class="lead" style="font-size:36px;margin-top:30px">Najveći sto = dužina sobe − 160 cm, širina sobe − 160 cm.</div>
<div class="def"><b>Soba 3,0 × 2,6 m</b>Sto najviše 140 × 100 cm. Staje udobni sto za četvoro (140 × 90), ali ne za šestoro (najmanje 180 cm).</div>
<div class="chk"><b>Uz zid:</b> jedna duža strana bez stolica štedi 80 cm, ali gubiš mesta za sedenje.</div>
<div class="chk"><b>Klupa:</b> dubina najmanje 61 cm, a gurne se ispod stola.</div>
<div class="chk"><b>Traka na podu:</b> obeleži sto i 80 cm oko njega pre kupovine.</div>""",
    "Obračun STANOLOGIJA (razmak 80 cm po IKEA; 140 × 90 udobno za 4 po uMebluje). Klupa: Houzz (2022).",
    alt="Slajd 8/9, STANOLOGIJA: najveći sto je dužina sobe minus 160 cm i širina sobe minus 160 cm. Primer: soba 3,0 × 2,6 m, sto najviše 140 × 100 cm; staje udobni sto za četvoro 140 × 90, ali ne za šestoro, kome treba najmanje 180 cm. Uz zid jedna duža strana bez stolica štedi 80 cm, ali gubiš mesta. Klupa dubine najmanje 61 cm (Houzz). Traka na podu: obeleži sto i 80 cm oko njega pre kupovine. Obračun STANOLOGIJA.")

add("""<div style="margin-top:110px"><div class="kick">Trpezarijski sto</div>
<h1 style="font-size:104px">Prvo traka.<br><span class="gold">Pa sto.</span></h1>
<div class="lead">Pošalji ovo onome ko ovih dana bira sto za praznike, pre nego što ga naruči.</div>
<div class="tag">Prati @stanologija · sutra: najskuplji kvadrat u regionu</div></div>""",
    "Preporuke proizvođača i stručnih vodiča, nisu propis.",
    alt="Prvo traka, pa sto. Pošalji ovo onome ko ovih dana bira sto za praznike, pre nego što ga naruči. Prati @stanologija, sutra: najskuplji kvadrat u regionu. Preporuke proizvođača i stručnih vodiča, nisu propis.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
