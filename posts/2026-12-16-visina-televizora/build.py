import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 16.12.2026):
# CE Pro, How High to Mount a TV in the Home (20.4.2023, izm. 15.7.2025): centar ekrana oko 42 inča od poda, za ekrane do 85";
#   vertikalni ugao najviše 15°; 10-15 cm (4-6 in) između nameštaja i TV-a. Zasebna lista MantelMount (proizvođač nosača, iskustveno):
#   centar 43" = 56 in, 55" = 61 in, 65" = 65 in, 70" = 67 in ("allow for greater floor clearance").
# Bob Vila, How High to Mount TV (2018, izm. 20.11.2026): centar 42 in "under most circumstances"; kamin: 6-12 in iznad police,
#   nezapaljiva barijera, moguć gubitak garancije; prosek visine očiju ukućana.
# Houzz (24.4.2015): 42 in = sedište ~18 in + oči ~24 in iznad sedišta.
# TCL Srbija (8.10.2026): centar otprilike u visini očiju kad sedite; previsoko = napor u vratu; ne kačiti automatski iznad komode;
#   razdaljina 43" 1,3 / 55" 1,7 / 65" 2,0 / 75" 2,3 / 85" 2,6 m.
# Samsung SG (20.10.2026): visine ekrana 43" 560, 55" 710, 65" 831, 75" 955, 85" 1080 mm (informativno); razdaljina 1,4/1,7/2,0/2,3/2,6 m.
# OSHA eTool (računarski monitori): previsok monitor -> glava nazad, zamor mišića vrata i ramena.
# LG Magazine (RU, 12.7.2024): kuhinja sedeći 120-130 cm, stojeći 140-150 cm; spavaća soba nagib nosača 25-30°.
IN = 2.54
C = round(42 * IN)                      # 107 cm
TV = [(43, 56.0, "1,3–1,4"), (55, 71.0, "1,7"), (65, 83.1, "2,0"), (75, 95.5, "2,3"), (85, 108.0, "2,6")]
donja = {s: round(C - h / 2) for s, h, _ in TV}
gornja = {s: round(C + h / 2) for s, h, _ in TV}
komoda = {s: donja[s] - 10 for s in donja}
ugao = {c: round(math.degrees(math.atan((c - C) / 200))) for c in (107, 130, 150, 170)}
print(C, donja, gornja, komoda, ugao, round(65 * IN), round(65 * IN) - C)

EXTRA = """
h1{line-height:1.2}h2{line-height:1.22}
.duo{display:flex;gap:28px;margin-top:44px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.2}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:96px;color:var(--gold);line-height:1.1;margin-top:14px}
.duo .c .t{font-size:28px;line-height:1.45;margin-top:8px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:26px 36px;margin-top:24px;font-size:31px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:44px;color:var(--gold);display:block}
.chk{font-size:33px;line-height:1.42;margin-top:24px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
.step{display:flex;gap:26px;align-items:flex-start;margin:28px 0}
.step .k{font-family:Oswald;font-weight:700;font-size:70px;color:var(--gold);line-height:1;width:60px;flex-shrink:0}
.step .x{font-size:34px;line-height:1.4}
table.t{width:100%;border-collapse:collapse;margin-top:34px;font-size:36px}
table.t th{font-family:Oswald;font-weight:600;font-size:27px;line-height:1.2;text-align:left;color:var(--muted);padding:12px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:17px 8px;border-bottom:1px solid #2A4562}
table.t td.v{font-family:Oswald;font-weight:600;font-size:46px;color:var(--gold)}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Dnevna soba · mere</div>
<h1>Da li ti je<br>TV <span class="gold">previsoko?</span></h1>
<div class="lead">Rupe se buše stojeći, a televizor se gleda sedeći. Tu nastane greška koju posle oseti vrat.</div>
<div class="tag">Prevuci →</div></div>""",
    alt="Naslovni slajd, STANOLOGIJA: Da li ti je TV previsoko? Rupe se buše stojeći, a televizor se gleda sedeći. Tu nastane greška koju posle oseti vrat.")

add("""<div class="kick">Isti televizor od 65 inča</div><h2>Dva saveta,<br><span class="gold">58 cm razlike</span></h2>
<div class="duo"><div class="c h"><div class="n">Opšte pravilo</div><div class="g">107 cm</div><div class="t">od poda do centra ekrana</div></div>
<div class="c"><div class="n">Lista proizvođača nosača</div><div class="g">165 cm</div><div class="t">od poda do centra ekrana</div></div></div>
<div class="lead" style="font-size:35px">Viša lista ostavlja više mesta ispod ekrana. Ali ako gledaš sa kauča, važnije je gde su ti oči.</div>""",
    "Izvor: CE Pro (2023, izmena 2025): pravilo 42 inča; zasebna lista firme MantelMount, 65 inča. 1 inč = 2,54 cm, zaokruženo.",
    alt="Slajd 2/9, STANOLOGIJA: isti televizor od 65 inča, dva saveta, 58 cm razlike. Opšte pravilo: centar ekrana na 107 cm od poda. Lista proizvođača nosača MantelMount: 165 cm. Viša lista ostavlja više mesta ispod ekrana, ali ako gledaš sa kauča, važnije je gde su ti oči. Izvor: CE Pro, 2023, izmena 2025.")

add("""<div class="kick">Pravilo</div><h2>Centar ekrana =<br><span class="gold">tvoje oči kad sediš</span></h2>
<div class="big" style="font-size:190px;margin-top:40px">≈ 107 cm</div>
<div class="note" style="font-size:32px">od poda do sredine ekrana: sedište kauča oko 46 cm + oči oko 61 cm iznad sedišta.</div>
<div class="def"><b>Zašto ne više?</b>Kad je ekran previsoko, zabacuješ glavu, a mišići vrata i ramena se zamaraju. To važi za monitor na poslu, a TCL isto upozorava za TV.</div>""",
    "Izvori: CE Pro (2023), Bob Vila (izmena nov. 2026), Houzz (2015): 42 inča; TCL Srbija (okt. 2026); OSHA, uputstvo za monitore. Preporuka, nije propis.",
    alt="Slajd 3/9, STANOLOGIJA: centar ekrana treba da bude u visini tvojih očiju kad sediš, oko 107 cm od poda. Računica: sedište kauča oko 46 cm plus oči oko 61 cm iznad sedišta. Kad je ekran previsoko, zabacuješ glavu, a mišići vrata i ramena se zamaraju; to važi za monitore (OSHA), a TCL isto upozorava za televizor. Preporuka, nije propis. Izvori: CE Pro, Bob Vila, Houzz, TCL Srbija, OSHA.")

add("""<div class="kick">Tvoj kauč nije prosek</div><h2>Izmeri za<br><span class="gold">dva minuta</span></h2>
<div style="margin-top:34px">
<div class="step"><div class="k">1</div><div class="x">Sedi <b class="gold">onako kako stvarno gledaš</b> TV, zavaljen ako se zavališ.</div></div>
<div class="step"><div class="k">2</div><div class="x">Neko drugi meri od poda do tvojih očiju. Ako vas je više, uzmite <b class="gold">prosek</b>.</div></div>
<div class="step"><div class="k">3</div><div class="x">Izmeri visinu televizora i podeli sa <b class="gold">2</b>.</div></div>
<div class="step"><div class="k">4</div><div class="x">Oči minus pola televizora = <b class="gold">donja ivica</b>.</div></div></div>
<div class="note">Primer: oči 107 cm, TV od 55 inča visok 71 cm. 107 − 35,5 = oko 72 cm od poda do donje ivice.</div>""",
    "Prosek ukućana: Bob Vila (izmena nov. 2026). Visina TV-a: Samsung (okt. 2026), informativno. Obračun STANOLOGIJA.",
    alt="Slajd 4/9, STANOLOGIJA: izmeri za dva minuta. 1: sedi onako kako stvarno gledaš TV. 2: neko drugi meri od poda do tvojih očiju, ako vas je više uzmite prosek. 3: izmeri visinu televizora i podeli sa 2. 4: oči minus pola televizora je donja ivica. Primer: oči 107 cm, TV od 55 inča visok 71 cm, donja ivica je oko 72 cm od poda. Obračun STANOLOGIJA.")

tr = "".join(f'<tr><td>{s}″</td><td class="v">{donja[s]} cm</td><td>{gornja[s]} cm</td><td>{komoda[s]} cm</td><td>{m} m</td></tr>' for s, h, m in TV)
add(f"""<div class="kick">Sačuvaj · centar na 107 cm</div><h2>Pošalji majstoru<br><span class="gold">ovu tabelu</span></h2>
<table class="t"><tr><th>TV</th><th>Donja ivica</th><th>Gornja ivica</th><th>Komoda najviše</th><th>Od očiju do ekrana</th></tr>{tr}</table>
<div class="note">Komoda najviše = donja ivica minus 10 cm. Što veći ekran, to niža komoda. Tvoj TV može da odstupa: izmeri ga.</div>""",
    "Obračun STANOLOGIJA: 107 cm ± pola visine TV-a (Samsung, okt. 2026). Razmak 10–15 cm: CE Pro, Bob Vila. Udaljenost: Samsung i TCL Srbija (okt. 2026).",
    alt="Slajd 5/9, STANOLOGIJA. Tabela za centar ekrana na 107 cm od poda: " + "; ".join(
        f"TV {s} inča: donja ivica {donja[s]} cm, gornja {gornja[s]} cm, komoda najviše {komoda[s]} cm, udaljenost {m} m" for s, h, m in TV) +
        ". Komoda najviše je donja ivica minus 10 cm. Obračun STANOLOGIJA po dimenzijama Samsung; udaljenost Samsung i TCL Srbija.")

b = "".join(f'<div class="row"><div class="lab">{c} cm</div><div class="bar{"" if u > 15 else " dim"}" style="width:{max(6, int(520 * u / 18))}px"></div><div class="val">{u}°</div></div>' for c, u in ugao.items())
add(f"""<div class="kick">Kauč na 2 metra</div><h2>Koliko gledaš<br><span class="gold">uvis?</span></h2>
<div class="note" style="margin:26px 0 34px">Visina centra ekrana → ugao (oči na 107 cm)</div>{b}
<div class="card" style="font-size:32px;margin-top:20px;padding:30px 40px"><b>Granica: 15°</b>Na 170 cm si je prešao. Sa dva metra, svakih 10 cm više je oko 3° uvis.</div>""",
    "Obračun STANOLOGIJA: arctan((visina centra − 107) ÷ 200). Granica od najviše 15° po vertikali: CE Pro (2023).",
    alt="Slajd 6/9, STANOLOGIJA. Grafikon: koliko gledaš uvis sa kauča na 2 metra, oči na 107 cm. Centar ekrana na 107 cm: 0 stepeni; 130 cm: 7; 150 cm: 12; 170 cm: 17 stepeni, preko granice od 15 stepeni koju navodi CE Pro. Svakih 10 cm više je oko 3 stepena uvis. Obračun STANOLOGIJA.")

add("""<div class="kick">Kad 107 cm ne važi</div><h2>Druga soba,<br><span class="gold">druga visina</span></h2>
<div class="def"><b>Kuhinja</b>120–130 cm ako gledaš sedeći za stolom, 140–150 cm ako uglavnom stojiš.</div>
<div class="def"><b>Spavaća soba</b>Meri oči dok ležiš. Viši TV traži nosač sa nagibom: LG navodi 25–30°.</div>
<div class="def"><b>Iznad kamina</b>Bar 15–30 cm iznad police i nezapaljiva zaštita. Proveri garanciju: ovo mesto može da je poništi.</div>""",
    "Izvori: LG Magazine (jul 2024) za kuhinju i nagib; Bob Vila (izmena nov. 2026) za kamin: 6–12 inča. Merenje ležeći: savet STANOLOGIJA.")

add("""<div class="kick">Pre prve rupe</div><h2>Zalepi<br><span class="gold">karton na zid</span></h2>
<div class="chk"><b>Karton</b> u veličini TV-a, krep traka, pa jedno veče sedi i gledaj.</div>
<div class="chk"><b>Rupe nisu u centru ekrana.</b> Izmeri na poleđini gde nosač hvata TV.</div>
<div class="chk"><b>Vodovi:</b> proveri struju i cevi u zidu pre bušenja.</div>
<div class="chk"><b>Zid:</b> za gips i šuplji blok trebaju drugi tiplovi nego za beton.</div>
<div class="chk"><b>Utičnica</b> i kablovi iza ekrana, ne pored njega.</div>
<div class="note" style="margin-top:34px">TV je već previsoko? Probaj nosač sa nagibom pre nego što bušiš ponovo.</div>""",
    "Praktični saveti STANOLOGIJA. Nosač sa nagibom: CE Pro (2023). Težinu TV-a i nosivost proveri u uputstvu nosača.")

add("""<div style="margin-top:110px"><div class="kick">Visina televizora</div>
<h1 style="font-size:104px">Prvo sedi.<br><span class="gold">Pa buši.</span></h1>
<div class="lead">Pošalji ovo onome ko upravo kači televizor, pre nego što uključi bušilicu.</div>
<div class="tag">Prati @stanologija · sutra: __SUTRA__</div></div>""".replace("__SUTRA__", "porez na stan u 2027."),
    "Preporuke proizvođača i stručnih medija, nisu propis.",
    alt="Prvo sedi, pa buši. Pošalji ovo onome ko upravo kači televizor, pre nego što uključi bušilicu. Prati @stanologija, sutra: porez na stan u 2027. Preporuke proizvođača i stručnih medija, nisu propis.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
