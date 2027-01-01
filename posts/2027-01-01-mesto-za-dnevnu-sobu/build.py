import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet, bars

# Izvori (provereno 1.1.2027):
# Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, Sl. glasnik RS 58/2012, 74/2015, 82/2015
#   (preciscen tekst, savskivenac.rs): cl. 19 t.1 dnevna soba 16,00 m2; cl. 17 st. 2 najmanja sirina dnevne i visenamenske
#   sobe: garsonjera, jednosobni, jednoiposobni 320 / dvosobni, dvoiposobni 340 / trosobni, troiposobni 360 / cetvorosobni+ 380 cm;
#   cl. 17 st. 1 ne uze od polovine duzine; sirine mere izmedju zavrsno obradjenih povrsina; cl. 1a zgrade sa 3+ stana.
# Houzz (S. Randel, 6.2.2019): sofa 213 cm duga, 98 cm duboka (manja 183, veca 244); love seat 152 / 97-102; ugaona 335 / 137;
#   fotelja 91-102 sirina, 102-112 dubina; stocic 30 do 46-51 cm od sedista, duzina min 107 cm; prolaz 77-91 cm;
#   izmedju komada min 61 cm; razgovor 244 cm idealno; tepih - nema; TV 1,5-2,5x dijagonala.
# IKEA ES (c) 1999-2026: sofa najvise 2x duza od stocica; stocic +-10 cm od sedista; 45 cm sofa-stocic; +15 cm bocni stolovi;
#   prolaz lezaljka - TV komoda min 45 cm.
# Homes & Gardens (S. Warwick, 23.3.2025): sofa od zida 3-5 in (8-13 cm); sofa-stocic 14-18 in (36-46 cm);
#   izmedju vecih komada 30-36 in (76-91 cm), usko 24 in (61 cm); bocni sto 2-4 in (5-10 cm) od sofe, visina +-2 in (5 cm)
#   od rukonaslona; tepih 12-18 in (30-46 cm) od zida.
# Castlery UK (Faye, 21.1.2026): TV-sofa 32" 120-150 / 42" 170-200 / 50" 200-230 / 60" 245-275 / 70" 290-320 cm; 4K 20-30% blize.
# Obracun STANOLOGIJA: zid iza sofe ~10 cm (H&G 8-13) + dubina sofe 98 cm (Houzz) = 108 cm; ostaje = sirina sobe - 108;
#   TV na zidu naspram sofe. Najveci TV = najveci cija donja granica (Castlery) <= ostaje.
BACK = 10 + 98
TV = [(32, 120, 150), (42, 170, 200), (50, 200, 230), (60, 245, 275), (70, 290, 320)]
W = [("Garsonjera, 1, 1,5", 320), ("Dvosoban, 2,5", 340), ("Trosoban, 3,5", 360), ("Četvorosoban+", 380)]
def m(x): return f"{x / 100:.2f}".replace(".", ",")
def best(left): return max(t for t, lo, hi in TV if lo <= left)
for n, w in W: print(n, w, w - BACK, best(w - BACK))
for t, lo, hi in TV: print(t, lo + BACK, hi + BACK)

EXTRA = """
h1{line-height:1.18}h2{line-height:1.22}
.def{border-left:8px solid var(--gold);background:#16304A;padding:22px 36px;margin-top:22px;font-size:31px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:46px;color:var(--gold);display:block}
.chk{font-size:32px;line-height:1.42;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
table.t{width:100%;border-collapse:collapse;margin-top:30px;font-size:34px}
table.t th{font-family:Oswald;font-weight:600;font-size:26px;line-height:1.2;text-align:left;color:var(--muted);padding:12px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:16px 8px;border-bottom:1px solid #2A4562}
table.t td.v{font-family:Oswald;font-weight:600;font-size:42px;color:var(--gold)}
.lab{width:330px;min-width:330px;flex-shrink:0;font-size:31px}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Dnevna soba · mere</div>
<h1>TV od 60″ traži<br><span class="gold">3,53 m sobe</span></h1>
<div class="lead">Pravilnik za dnevnu sobu u dvosobnom stanu traži najmanje 3,40 m širine. Sofa i TV od 60″ tu ne staju po preporuci.</div>
<div class="tag">Prevuci →</div></div>""",
    "Pravilnik, Sl. glasnik RS 58/2012, 74/2015, 82/2015, čl. 17. Razmak TV–sofa: Castlery (jan. 2026). Obračun STANOLOGIJA.",
    alt="Naslovni slajd, STANOLOGIJA: TV od 60 inča traži 3,53 m sobe. Pravilnik za dnevnu sobu u dvosobnom stanu traži najmanje 3,40 m širine, pa sofa i TV od 60 inča tu ne staju po preporuci. Obračun STANOLOGIJA: 245 cm od TV-a do sofe, 98 cm dubina sofe i oko 10 cm do zida.")

tr = "".join(f'<tr><td>{n}</td><td class="v">{m(w)} m</td></tr>' for n, w in W)
add(f"""<div class="kick">Šta kaže pravilnik (Srbija)</div><h2>Dnevna soba<br><span class="gold">po propisu</span></h2>
<div class="def"><b>16 m²</b>najmanja površina dnevne sobe. Ne sme biti uža od pola svoje dužine.</div>
<table class="t"><tr><th>Stan</th><th>Najmanja širina</th></tr>{tr}</table>
<div class="note">U garsonjeri i jednosobnom to je višenamenska soba (dnevna + spavanje). Važi za zgrade sa 3+ stana.</div>""",
    "Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, čl. 1a, 15, 17 i 19 (Sl. glasnik RS 58/2012, 74/2015, 82/2015).",
    alt="Slajd 2/9, STANOLOGIJA. Šta kaže pravilnik u Srbiji: najmanja površina dnevne sobe je 16 m², i soba ne sme biti uža od polovine svoje dužine. Najmanja širina dnevne ili višenamenske sobe: garsonjera, jednosoban i jednoiposoban stan 3,20 m; dvosoban i dvoiposoban 3,40 m; trosoban i troiposoban 3,60 m; četvorosoban i veći 3,80 m. U garsonjeri i jednosobnom stanu to je višenamenska soba. Pravilnik važi za zgrade sa tri i više stanova.")

cl = [("Sofa – zid<small>H&G, gornja</small>", 13), ("Sofa – stočić<small>IKEA</small>", 45), ("Između komada<small>Houzz, najmanje</small>", 61),
      ("Prolaz<small>Houzz, gornja</small>", 91), ("Razgovor<small>Houzz, idealno</small>", 244)]
add(f"""<div class="kick">Razmaci koji se ne vide na slici</div><h2>Koliko mesta<br><span class="gold">između nameštaja?</span></h2>
<div style="margin-top:36px">{bars(cl, 244, lambda v: f"{v} cm", hi=lambda v: v in (45, 91))}</div>
<div class="note">Prolaz kroz dnevnu sobu: 77–91 cm. Dve sofe za razgovor: oko 2,44 m jedna od druge.</div>""",
    "Izvori: Homes & Gardens, mar. 2025 (iza sofe 3–5 in = 8–13 cm); IKEA (sofa–stočić 45 cm); Houzz, feb. 2019 (prolaz 77–91, između komada min 61, razgovor 244 cm). Preporuke, nisu propis.",
    alt="Slajd 3/9, STANOLOGIJA. Grafikon: preporučeni razmaci u dnevnoj sobi. Sofa od zida 8 do 13 cm (Homes & Gardens). Sofa do stočića 45 cm (IKEA). Između komada nameštaja najmanje 61 cm (Houzz). Prolaz kroz sobu 77 do 91 cm (Houzz). Idealno rastojanje za razgovor 244 cm (Houzz). Preporuke, nisu propis.")

tr = "".join(f'<tr><td>{t}″</td><td class="v">{m(lo)}–{m(hi)} m</td></tr>' for t, lo, hi in TV)
add(f"""<div class="kick">Od ekrana do sofe · sačuvaj</div><h2>Koliko daleko<br><span class="gold">od televizora?</span></h2>
<table class="t"><tr><th>Dijagonala</th><th>TV – sofa</th></tr>{tr}</table>
<div class="note">Kod 4K ekrana možeš sesti 20–30% bliže bez gubitka oštrine.</div>""",
    "Izvor: Castlery UK, „Distance from TV to sofa“ (21.1.2026).",
    alt="Slajd 4/9, STANOLOGIJA. Tabela: preporučeno rastojanje od televizora do sofe. 32 inča: 1,20 do 1,50 m. 42 inča: 1,70 do 2,00 m. 50 inča: 2,00 do 2,30 m. 60 inča: 2,45 do 2,75 m. 70 inča: 2,90 do 3,20 m. Kod 4K ekrana može se sesti 20 do 30 posto bliže. Izvor Castlery UK, januar 2026.")

tr = "".join(f'<tr><td>{m(w)} m</td><td>{m(w - BACK)} m</td><td class="v">do {best(w - BACK)}″</td></tr>' for n, w in W)
add(f"""<div class="kick">Soba po propisu → koji TV</div><h2>Koliko ostaje<br><span class="gold">do ekrana</span></h2>
<table class="t"><tr><th>Širina sobe<br>(pravilnik)</th><th>Ostaje do TV-a<br>(− 1,08 m)</th><th>Najveći TV</th></tr>{tr}</table>
<div class="note">Sofa 98 cm duboka + ~10 cm do zida = 1,08 m. TV na zidu naspram sofe, gledanje preko širine sobe.</div>""",
    "Obračun STANOLOGIJA: širina − (10 + 98) cm; TV kome je donja granica rastojanja (Castlery 2026) u tom prostoru. Sofa: Houzz (2019); zid: H&G (2025).",
    alt="Slajd 5/9, STANOLOGIJA. Tabela, obračun STANOLOGIJA: koliko prostora do televizora ostaje u dnevnoj sobi najmanje širine po pravilniku, kad se oduzme sofa duboka 98 cm i oko 10 cm do zida, ukupno 1,08 m. Soba 3,20 m: ostaje 2,12 m, najveći TV 50 inča. Soba 3,40 m: ostaje 2,32 m, do 50 inča. Soba 3,60 m: ostaje 2,52 m, do 60 inča. Soba 3,80 m: ostaje 2,72 m, do 60 inča. TV je na zidu naspram sofe.")

add("""<div class="kick">Pre nego što naručiš</div><h2>Koliko je velika<br><span class="gold">sofa zapravo</span></h2>
<div class="def"><b>213 × 98 cm</b>tipična trosed sofa. Manja 183, veća 244 cm dužine.</div>
<div class="def"><b>335 × 137 cm</b>ugaona sofa. Dvosed: oko 152 cm, dubok 97–102 cm.</div>
<div class="def"><b>½ sofe</b>najmanja dužina stočića: sofa 213 cm → stočić od ~107 cm. Visina ±10 cm od sedišta.</div>""",
    "Izvori: Houzz, feb. 2019 (mere sofa, stočić min 107 cm); IKEA (sofa najviše 2× duža od stočića, visina ±10 cm). Obračun STANOLOGIJA: 213 ÷ 2.")

add("""<div class="kick">Sitnice koje se osete</div><h2>Gde se dnevna soba<br><span class="gold">najčešće omakne</span></h2>
<div class="def"><b>30–46 cm</b>poda između tepiha i zida. Tepih do zida smanjuje sobu.</div>
<div class="def"><b>5–10 cm</b>od bočnog stočića do sofe. Visina: do ±5 cm od rukonaslona.</div>
<div class="def"><b>45 cm</b>najmanji prolaz između ležaljke i TV komode.</div>""",
    "Izvori: Homes & Gardens, mar. 2025 (tepih 12–18 in, bočni sto 2–4 in, visina ±2 in); IKEA (prolaz 45 cm).")

add("""<div class="kick">Tvoja dnevna soba</div><h2>Širina sobe<br><span class="gold">minus 1,08 m</span></h2>
<div class="lead" style="font-size:35px;margin-top:28px">Izmeri od zida iza sofe do zida sa TV-om i oduzmi 1,08 m. To je tvoje rastojanje do ekrana.</div>
<div class="def"><b>Soba 3,40 × 5,00 m</b>Ostaje 2,32 m: TV 50″ staje (2,00–2,30), 60″ ne (od 2,45). Sa 4K ekranom (20–30% bliže) staje i 60″.</div>
<div class="chk"><b>Sofa uz zid</b>, ne na sredini, ako je soba uska.</div>
<div class="chk"><b>Prolaz 77–91 cm</b> ne sme da ide između sofe i TV-a.</div>""",
    "Obračun STANOLOGIJA: 340 − 108 = 232 cm. Obračun 4K: 245 × 0,7–0,8 = 172–196 cm. Razmaci: Castlery (2026), Houzz (2019), H&G (2025).",
    alt="Slajd 8/9, STANOLOGIJA: izmeri rastojanje od zida iza sofe do zida sa televizorom i oduzmi 1,08 m, to je rastojanje do ekrana. Primer, obračun STANOLOGIJA: dnevna soba 3,40 puta 5,00 m, ostaje 2,32 m; TV od 50 inča staje jer traži 2,00 do 2,30 m, TV od 60 inča ne, jer traži od 2,45 m; sa 4K ekranom, uz koji se sedi 20 do 30 posto bliže, staje i 60 inča. Saveti: u uskoj sobi sofa ide uz zid, ne na sredinu; prolaz od 77 do 91 cm ne sme da ide između sofe i televizora.")

add("""<div style="margin-top:110px"><div class="kick">Dnevna soba</div>
<h1 style="font-size:104px">Prvo metar.<br><span class="gold">Pa televizor.</span></h1>
<div class="lead">Pošalji ovo onome ko bira novi TV ili sofu, pre nego što naruči.</div>
<div class="tag">Prati @stanologija · sutra: klima ili TA peć, šta je jeftinije?</div></div>""",
    "Preporuke proizvođača i stručnih vodiča, nisu propis. Propis: samo širina i površina sobe.",
    alt="Prvo metar, pa televizor. Pošalji ovo onome ko bira novi TV ili sofu, pre nego što naruči. Prati @stanologija, sutra: klima ili TA peć, šta je jeftinije. Preporuke proizvođača i stručnih vodiča, nisu propis; propis određuje samo širinu i površinu sobe.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
