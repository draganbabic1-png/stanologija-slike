import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 31.12.2026):
# CB1 = Coolblue, "Energy consumption fridge" (izmenjeno 3.12.2024): frižider troši oko 70-390 kWh godišnje;
#   kombinovani frižider sa zamrzivačem: A 109 / B 129 / C 157 / D 194 / E 229 / F 253 kWh/god.
# CB2 = Coolblue, "How much energy do you save with a new fridge" (19.5.2025): frižider traje oko 15 godina;
#   nalepnica A-G od marta 2021 (ranije A+++ do F).
# EK = Evropska komisija, Energy Efficient Products - Fridges and freezers: nalepnica A-G od 1.3.2021;
#   prosečna potrošnja 1990 477 kWh/god, 2020 181 kWh/god (-56%), 2030 očekivano 114 kWh/god.
# EG = Energuide.be (Brussels Environment / energetska agencija), ažurirano 15.5.2026: frižider i zamrzivač do 15% računa;
#   +1 °C u prostoriji +3%; svaki stepen ispod preporučenog do +5%; frižider +4 do +5 °C, zamrzivač -18 °C;
#   2 mm inja ~+10%; usisavanje rešetke jednom godišnje -5 do 10%; razmak od zida 5-10 cm;
#   klimatske klase SN 10-32 °C, N 16-32, ST 16-38, T 16-43; izbegavati negrejana mesta ispod 10 °C;
#   ne stavljati vruća jela; prazan zamrzivač troši više.
# EPS garantovano snabdevanje sa naknadama, akcizom i PDV: zelena 11,90 din/kWh (BlokVolt 1.12.2026).
# Obračun STANOLOGIJA: kWh × 11,90; dan = god ÷ 365; mesec = god ÷ 12; 15 godina po današnjoj ceni.
ZEL = 11.90

def n(x, d=0):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def rbars(rows, maxv, unit=" din"):
    out = ""
    for lab, v, on in rows:
        w = int(380 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{n(v)}{unit}</div></div>'
    return out

EXTRA = """
h1{line-height:1.08}h2{line-height:1.16}
.row{margin:0 0 24px}
.lab{width:360px;min-width:360px;flex-shrink:0;font-size:32px;line-height:1.2}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:56px}.val{font-size:40px}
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
CEN = "EPS cena sa naknadama, akcizom i PDV, zelena zona 11,90 din/kWh (BlokVolt 1.12.2026)."
CB = "Coolblue, potrošnja kombinovanih frižidera po klasi (dec. 2024)."
N = 9
d = Deck(n=N); add = d.add

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Frižider · struja</div>
<h1>Radi 8.760 sati<br><span class="gold">godišnje. Koliko košta?</span></h1>
<div class="lead">Jedini uređaj u stanu koji nikad ne gasiš. Novi troši oko 3,5 dinara dnevno, stari i četiri puta više.</div>
<div class="tag">Prevuci →</div></div>""",
    "Obračun STANOLOGIJA: 24 h × 365 = 8.760 h; 109 kWh ÷ 365 × 11,90 din. " + CB + " Evropska komisija (prosek 1990: 477 kWh). " + CEN,
    alt="Naslovni slajd, STANOLOGIJA: Frižider radi 8.760 sati godišnje. Koliko košta? Jedini uređaj u stanu koji nikad ne gasiš. Novi kombinovani frižider klase A troši oko 3,5 dinara dnevno, a prosečan frižider iz 1990. oko četiri puta više. Obračun STANOLOGIJA prema podacima Coolblue i Evropske komisije i ceni EPS zelene zone od 11,90 dinara po kWh.")

# 2 PROBLEM
add("""<div class="kick">Zašto je bitan</div><h2>Mali uređaj,<br><span class="gold">račun bez pauze</span></h2>
<div class="def"><b>Do 15%</b>računa za struju mogu da budu frižider i zamrzivač (Energuide, Belgija).</div>
<div class="def"><b>477 → 181 kWh</b>prosečna godišnja potrošnja frižidera u EU, 1990. i 2020: −56%. Za 2030. očekuje se 114 kWh.</div>
<div class="note">Novi frižideri su mnogo bolji. Problem je onaj koji ti zuji u kuhinji 15 godina.</div>""",
    "Izvori: Energuide.be, ažurirano 15.5.2026; Evropska komisija, Energy Efficient Products: Fridges and freezers.",
    alt="Slajd 2/9, STANOLOGIJA. Mali uređaj, račun bez pauze. Frižider i zamrzivač mogu da budu do 15 odsto računa za struju, prema belgijskoj energetskoj agenciji Energuide. Prosečna godišnja potrošnja frižidera u EU pala je sa 477 kWh 1990. na 181 kWh 2020, minus 56 odsto; za 2030. očekuje se 114 kWh. Izvor: Evropska komisija.")

# 3 KLASE
kl = [(f"Klasa {c}<small>{k} kWh/god</small>", k*ZEL, c == "A") for c, k in zip("ABCDEF", [109, 129, 157, 194, 229, 253])]
add(f"""<div class="kick">Kombinovani frižider · godišnje</div><h2>Klasa na nalepnici<br><span class="gold">= dinari na računu</span></h2>
<div style="margin-top:34px">{rbars(kl, 253*ZEL)}</div>
<div class="note">Nalepnica A–G važi od marta 2021. Stari „A+++“ nije današnji A.</div>""",
    "Obračun STANOLOGIJA: kWh × 11,90 din, zaokruženo. " + CB + " " + CEN,
    alt="Slajd 3/9, STANOLOGIJA. Grafikon, obračun STANOLOGIJA: godišnji trošak struje kombinovanog frižidera sa zamrzivačem po energetskoj klasi, u zelenoj zoni EPS. Klasa A 109 kWh, oko 1.297 dinara. B 129 kWh, oko 1.535. C 157 kWh, oko 1.868. D 194 kWh, oko 2.309. E 229 kWh, oko 2.725. F 253 kWh, oko 3.011 dinara, najviše. Nalepnica A do G važi od marta 2021; stari A+++ nije današnji A. Potrošnja po klasama: Coolblue.")

# 4 DAN / MESEC
add("""<div class="kick">Obračun · zelena zona</div><h2>Stari frižider:<br><span class="gold">4,4× skuplji</span></h2>
<table class="t"><tr><th>Frižider</th><th>Dnevno</th><th>Mesečno</th></tr>
<tr><td>Nov, klasa A<br><small>109 kWh/god</small></td><td class="m">3,55 din</td><td class="v">108 din</td></tr>
<tr><td>Nov, klasa F<br><small>253 kWh/god</small></td><td class="m">8,25 din</td><td class="v">251 din</td></tr>
<tr><td>Prosek EU 1990.<br><small>477 kWh/god</small></td><td class="m">15,55 din</td><td class="v">473 din</td></tr></table>
<div class="note">477 ÷ 109 = 4,4. Prosek iz 1990. je okvir za stare uređaje, ne merenje tvog frižidera.</div>""",
    "Obračun STANOLOGIJA: kWh ÷ 365 (ili ÷ 12) × 11,90 din. " + CB + " Evropska komisija (prosek 1990).",
    alt="Slajd 4/9, STANOLOGIJA. Tabela, obračun STANOLOGIJA u zelenoj zoni: nov kombinovani frižider klase A, 109 kWh godišnje, oko 3,55 dinara dnevno i 108 dinara mesečno. Nov klase F, 253 kWh, 8,25 dinara dnevno i 251 dinar mesečno. Prosečan frižider u EU 1990, 477 kWh, 15,55 dinara dnevno i 473 dinara mesečno, 4,4 puta više od klase A. Prosek iz 1990. je okvir za stare uređaje, ne merenje konkretnog frižidera.")

# 5 15 GODINA
lt = [("A umesto F<small>144 kWh manje godišnje</small>", 144*ZEL*15, True), ("A umesto proseka 1990.<small>368 kWh manje godišnje</small>", 368*ZEL*15, True)]
add(f"""<div class="kick">Frižider traje ~15 godina</div><h2>Razlika za ceo<br><span class="gold">život frižidera</span></h2>
<div style="margin-top:40px">{rbars(lt, 368*ZEL*15)}</div>
<div class="note">Po današnjoj ceni struje. Ako cena raste, razlika raste s njom. Zato se klasa gleda pre cene u radnji.</div>""",
    "Obračun STANOLOGIJA: (253 − 109) × 11,90 × 15 = 25.704 din; (477 − 109) × 11,90 × 15 = 65.688 din. Trajanje ~15 god: Coolblue (maj 2025).",
    alt="Slajd 5/9, STANOLOGIJA. Grafikon, obračun STANOLOGIJA za 15 godina, koliko prosečno traje frižider prema Coolblue, po današnjoj ceni struje. Kombinovani frižider klase A umesto klase F troši 144 kWh manje godišnje: ušteda oko 25.704 dinara. Klasa A umesto proseka iz 1990. troši 368 kWh manje godišnje: ušteda oko 65.688 dinara. Ako cena struje raste, raste i razlika.")

# 6 GDE CURI
add("""<div class="kick">Gde curi struja</div><h2>Male greške,<br><span class="gold">procenti na računu</span></h2>
<div class="chk"><b>Do +5% po stepenu</b> hladnije od preporučenog.</div>
<div class="chk"><b>~+10%</b> kad se u zamrzivaču nahvata 2 mm inja.</div>
<div class="chk"><b>+3%</b> za svaki stepen toplije u prostoriji: ne pored rerne, radijatora i sunca.</div>
<div class="chk"><b>−5 do 10%</b> kad jednom godišnje usisaš rešetku pozadi.</div>
<div class="chk"><b>5–10 cm</b> razmaka od zida.</div>""",
    "Izvor: Energuide.be, „How to reduce the energy consumption of my refrigerator and freezer“, ažurirano 15.5.2026.",
    alt="Slajd 6/9, STANOLOGIJA. Gde curi struja, prema belgijskoj agenciji Energuide, maj 2026: svaki stepen hladnije od preporučenog do 5 odsto više; 2 milimetra inja u zamrzivaču oko 10 odsto više; svaki stepen toplije u prostoriji 3 odsto više, zato ne pored rerne, radijatora i sunca; usisavanje rešetke pozadi jednom godišnje 5 do 10 odsto manje; razmak od zida 5 do 10 centimetara.")

# 7 TEMPERATURA
add("""<div class="kick">Podesi jednom</div><h2>+4 °C i −18 °C.<br><span class="gold">Ne hladnije.</span></h2>
<div class="def"><b>+4 do +5 °C</b>frižider. <b style="display:inline;font-size:30px">−18 °C</b> zamrzivač za čuvanje hrane.</div>
<div class="def"><b>do ~545 din godišnje</b>Primer: frižider klase E na +2 umesto +4 °C (do +10%) i sa 2 mm inja (~+10%): do oko 46 kWh više.</div>
<div class="note">Gruba procena: procenti se sabiraju približno, stvarno zavisi od uređaja.</div>""",
    "Izvor temperatura i procenata: Energuide.be (15.5.2026); IKEA: frižider +3 do +5 °C, zamrzivač −18 °C. Obračun STANOLOGIJA: 229 kWh × 20% × 11,90 din ≈ 545 din.",
    alt="Slajd 7/9, STANOLOGIJA. Podesi jednom: frižider na plus 4 do plus 5 stepeni, zamrzivač na minus 18 stepeni za čuvanje hrane, ne hladnije. Primer, obračun STANOLOGIJA: kombinovani frižider klase E od 229 kWh godišnje podešen na plus 2 umesto plus 4 stepena, do 10 odsto više, i sa 2 milimetra inja, oko 10 odsto više: do oko 46 kWh, odnosno do oko 545 dinara godišnje. Gruba procena, stvarna potrošnja zavisi od uređaja. Izvori: Energuide.be maj 2026, IKEA.")

# 8 PRAZNICI
add("""<div class="kick">Novogodišnja noć</div><h2>Frižider pun<br><span class="gold">do vrha? Može.</span></h2>
<div class="chk"><b>Pun zamrzivač je dobar.</b> Prazan troši više.</div>
<div class="chk"><b>Ne stavljaj vruće.</b> Sarma i pečenje prvo da se ohlade.</div>
<div class="chk"><b>Ne na hladnu terasu.</b> Frižider klase SN radi na 10 do 32 °C, klase N na 16 do 32 °C. Mesta ispod 10 °C se izbegavaju.</div>
<div class="chk"><b>Pogledaj nalepnicu</b> pre kupovine u januarskim akcijama: kWh godišnje piše na njoj.</div>""",
    "Izvori: Energuide.be (15.5.2026, klimatske klase SN 10–32, N 16–32, ST 16–38, T 16–43 °C); Evropska komisija (nalepnica sa godišnjom potrošnjom u kWh). Saveti su mišljenje STANOLOGIJA.",
    alt="Slajd 8/9, STANOLOGIJA. Novogodišnja noć, frižider pun do vrha: pun zamrzivač je dobar, prazan troši više. Ne stavljaj vruće, sarma i pečenje prvo da se ohlade. Ne na hladnu terasu: frižideri klimatske klase SN rade na 10 do 32 stepena, klase N na 16 do 32, a mesta ispod 10 stepeni se izbegavaju. Pre kupovine u januarskim akcijama pogledaj nalepnicu, na njoj piše godišnja potrošnja u kWh. Izvori: Energuide.be, Evropska komisija.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Frižider · struja · 2027.</div>
<h1 style="font-size:100px">Pogledaj klasu,<br><span class="gold">ne samo cenu.</span></h1>
<div class="lead">Pošalji ovo roditeljima koji i dalje drže frižider od pre 20 godina.</div>
<div class="tag">Prati @stanologija · sutra: koliko mesta traži dnevna soba</div></div>""",
    "Izvori: Evropska komisija, Coolblue (2024, 2025), Energuide.be (2026), IKEA, BlokVolt/EPS (dec. 2026).",
    alt="Pogledaj klasu, ne samo cenu. Pošalji ovo roditeljima koji i dalje drže frižider od pre 20 godina. Prati @stanologija, sutra: koliko mesta traži dnevna soba. Izvori: Evropska komisija, Coolblue, Energuide.be, IKEA, BlokVolt i EPS.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
