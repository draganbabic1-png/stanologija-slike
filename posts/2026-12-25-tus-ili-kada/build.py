import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 25.12.2026):
# CCW (Consumer Council for Water, UK), "How much water do you use?" (izmenjeno 11.4.2025): "A full bath uses 80 litres";
#   power/mixer tuš ~15 l/min; električni tuš 6 l/min.
# Isle of Man Government, Water advice: kada obično do 88 l; tuš 56 l za 8 min, 24 l za 4 min; štedljiva ruža 4-5 l/min.
# Groundwork UK (letak, okt. 2023): prosečno tuširanje u UK traje 7,5 minuta.
# Energy Saving Trust (jan. 2024): jaki (power) tuševi često troše više vode od pune kade.
# Kurir Biznis (29.11.2026): neke ruže ~9 l/min, druge 15, 20 i više; neke do 25 l/min. Test: 10 s u posudu x 6.
#   Primer: 1,5 l = 9 l/min; 2,5 l = 15 l/min.
# Novosti (11.12.2026): Beograd od 1.1.2027 voda i kanalizacija +11,5%; kubik vode za domaćinstva oko 107 din,
#   odvođenje oko 43 din; pogonska spremnost 210 -> 234 din mesečno; 15 m3: oko 255 din više mesečno, ~3.060 godišnje.
#   Odluka Nadzornog odbora JKP BVK uz saglasnost gradonačelnika (Kurir 2.12.2026, Biznis.rs 3.12.2026).
# EPS garantovano snabdevanje (od 1.10.2025), sa naknadama, akcizom i PDV: zelena zona 11,90 din/kWh (BlokVolt 1.12.2026).
# Fizika: 1,163 Wh za 1 l vode +1 °C.
# Obračun STANOLOGIJA (pretpostavke): voda iz cevi 10 °C zimi, voda za kupanje 38 °C (DT 28 °C); bojler bez gubitaka;
#   cena vode 107 + 43 = 150 din/m3 (Beograd 2027, bez pogonske spremnosti).
VODA = (107 + 43) / 1000      # din po litru
KWH = 1.163 * 28 / 1000       # kWh po litru
ZEL = 11.90
def n(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def cost(l): return l * VODA, l * KWH * ZEL, l * VODA + l * KWH * ZEL
CASES = [("Puna kada", 80), ("Tuš 7,5 min · 9 l/min", 67.5), ("Tuš 7,5 min · 15 l/min", 112.5), ("Tuš 10 min · 15 l/min", 150)]
for lab, l in CASES:
    print(lab, l, [n(c, 1) for c in cost(l)], n(l * KWH, 2))
for f in (6, 9, 15, 25): print("min do kade", f, n(80 / f, 1))
d915 = (cost(112.5)[2] - cost(67.5)[2]) * 30
print("mesecno razlika 15 vs 9:", n(d915), "x4:", n(d915 * 4))
kada30 = cost(80)[2] * 30; tus9_30 = cost(67.5)[2] * 30
print("kada 30x", n(kada30), "tus9 30x", n(tus9_30))

def rbars(rows, maxv):
    out = ""
    for lab, v, txt, on in rows:
        w = int(470 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{txt}</div></div>'
    return out

EXTRA = """
h1{line-height:1.08}h2{line-height:1.16}
.row{margin:0 0 28px}
.lab{width:360px;min-width:360px;flex-shrink:0;font-size:31px;line-height:1.2}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:60px}.val{font-size:40px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:24px 36px;margin-top:24px;font-size:31px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:48px;color:var(--gold);display:block}
.chk{font-size:32px;line-height:1.42;margin-top:24px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
.formula{font-family:Oswald;font-weight:600;font-size:62px;color:var(--gold);margin-top:34px;text-transform:uppercase}
table.t{width:100%;border-collapse:collapse;margin-top:30px;font-size:31px}
table.t th{font-family:Oswald;font-weight:600;font-size:25px;line-height:1.2;text-align:left;color:var(--muted);padding:10px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:16px 8px;border-bottom:1px solid #2A4562}
table.t td.v{font-family:Oswald;font-weight:600;font-size:40px;color:var(--gold)}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Kupatilo · mit ili istina</div>
<h1>Tuš ili kada:<br><span class="gold">šta je skuplje?</span></h1>
<div class="lead">Puna kada: oko 80 litara. Jak tuš: oko 15 litara u minuti. Posle 5 i po minuta tuš je potrošio više od kade.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvor: CCW, UK (2025): puna kada 80 l, power/mixer tuš ~15 l/min. Obračun STANOLOGIJA: 80 ÷ 15 = 5,3 min.",
    alt="Naslovni slajd, STANOLOGIJA: Tuš ili kada, šta je skuplje? Puna kada troši oko 80 litara, a jak tuš oko 15 litara u minuti (CCW, Velika Britanija, 2025). Posle 5 i po minuta tuš je potrošio više vode od pune kade (obračun STANOLOGIJA: 80 podeljeno sa 15 = 5,3 minuta).")

add(f"""<div class="kick">Zašto baš sad</div><h2>Voda u Beogradu<br><span class="gold">od 1. januara +11,5%</span></h2>
<div class="def"><b>~107 din</b>kubik vode za domaćinstva</div>
<div class="def"><b>~43 din</b>kubik odvođenja otpadnih voda. Zajedno ~150 din za 1.000 litara.</div>
<div class="def"><b>210 → 234 din</b>pogonska spremnost mesečno. Za 15 m³: oko 255 din više svakog meseca.</div>""",
    "Izvor: Novosti (11.12.2026); odluka NO JKP BVK uz saglasnost gradonačelnika (Kurir 2.12.2026). Cene okvirne („oko”).",
    alt="Slajd 2/9, STANOLOGIJA. Zašto baš sad: voda u Beogradu poskupljuje 11,5 odsto od 1. januara 2027. Kubik vode za domaćinstva oko 107 dinara, kubik odvođenja otpadnih voda oko 43 dinara, zajedno oko 150 dinara za 1.000 litara. Pogonska spremnost raste sa 210 na 234 dinara mesečno. Za 15 kubika mesečno račun je veći za oko 255 dinara. Izvor: Novosti, 11.12.2026; odluka Nadzornog odbora JKP Beogradski vodovod i kanalizacija uz saglasnost gradonačelnika (Kurir, 2.12.2026).")

bt = [("Puna kada", 80, "80 l", False), ("Tuš 7,5 min<small>električni, 6 l/min</small>", 45, "45 l", False),
      ("Tuš 7,5 min<small>štedljiva ruža, 9 l/min</small>", 67.5, "68 l", False),
      ("Tuš 7,5 min<small>jak tuš, 15 l/min</small>", 112.5, "113 l", True), ("Tuš 7,5 min<small>do 25 l/min</small>", 187.5, "188 l", True)]
add(f"""<div class="kick">Isto vreme, različita ruža</div><h2>Koliko litara<br><span class="gold">po kupanju</span></h2>
<div style="margin-top:36px">{rbars(bt, 187.5)}</div>
<div class="note">7,5 minuta je prosečno tuširanje u Velikoj Britaniji. Ruža odlučuje više od toga da li biraš tuš ili kadu.</div>""",
    "Izvori: CCW (2025): kada 80 l, 6 i ~15 l/min; Kurir (29.11.2026): 9 do 25 l/min; Groundwork (2023): 7,5 min. Obračun STANOLOGIJA: l/min × 7,5.",
    alt="Slajd 3/9, STANOLOGIJA. Grafikon: koliko litara vode potroši jedno kupanje. Puna kada 80 litara (CCW). Tuširanje od 7,5 minuta, što je prosek u Velikoj Britaniji (Groundwork): električni tuš 6 l/min = 45 litara; štedljiva ruža 9 l/min = oko 68 litara; jak tuš 15 l/min = oko 113 litara; ruža do 25 l/min (Kurir, 2026) = oko 188 litara. Jak tuš od 7,5 minuta troši više od pune kade. Obračun STANOLOGIJA: litara u minuti puta 7,5.")

rows = "".join(f'<tr><td>{a}</td><td>{f} l/min</td><td class="v">{n(80 / f, 1)} min</td></tr>' for a, f in
               [("Električni tuš", 6), ("Štedljiva ruža", 9), ("Jak tuš", 15), ("Najjače ruže", 25)])
add(f"""<div class="kick">Granica</div><h2>Posle koliko minuta<br><span class="gold">tuš = puna kada?</span></h2>
<table class="t"><tr><th>Tuš</th><th>Protok</th><th>Do 80 litara</th></tr>{rows}</table>
<div class="note">Sa jakim tušem kada pobeđuje već posle 5 minuta. Sa električnim tušem tek posle 13.</div>""",
    "Obračun STANOLOGIJA: 80 l ÷ protok. Izvori protoka: CCW (2025), Kurir (29.11.2026).",
    alt="Slajd 4/9, STANOLOGIJA. Tabela, obračun STANOLOGIJA: posle koliko minuta tuširanja potrošiš koliko i puna kada od 80 litara. Električni tuš 6 l/min: 13,3 minuta. Štedljiva ruža 9 l/min: 8,9 minuta. Jak tuš 15 l/min: 5,3 minuta. Najjače ruže 25 l/min: 3,2 minuta. Izvori protoka: CCW 2025 i Kurir 2026.")

add("""<div class="kick">Test od 10 sekundi</div><h2>Koliko troši<br><span class="gold">tvoja ruža?</span></h2>
<div class="formula">litri za 10 s × 6</div>
<div class="def"><b>1,5 l za 10 s</b>= 9 l/min. Štedljivo.</div>
<div class="def"><b>2,5 l za 10 s</b>= 15 l/min. Jak tuš: posle 5 minuta prestiže kadu.</div>
<div class="note">Treba ti kofa ili posuda sa merom i sat. Pusti vodu kao kad se tuširaš.</div>""",
    "Izvor: Kurir Biznis (29.11.2026), test i primeri.")

tr = "".join(f'<tr><td>{a}</td><td>{int(l + 0.5)} l</td><td>{n(cost(l)[0])}</td><td>{n(cost(l)[1])}</td><td class="v">{n(cost(l)[2])}</td></tr>' for a, l in CASES)
add(f"""<div class="kick">Beograd 2027 · u dinarima</div><h2>Koliko košta<br><span class="gold">jedno kupanje</span></h2>
<table class="t"><tr><th>Kupanje</th><th>Litara</th><th>Voda i<br>kanal.</th><th>Grejanje<br>bojlerom</th><th>Ukupno</th></tr>{tr}</table>
<div class="note">Grejanje je veći deo računa od same vode. Pretpostavka: voda 10 °C zagrejana na 38 °C, zelena zona.</div>""",
    "Obračun STANOLOGIJA: litri × 0,150 din (voda ~107 + odvođenje ~43 din/m³, Novosti 11.12.2026) + litri × 28 °C × 1,163 Wh × 11,90 din/kWh (EPS zelena, BlokVolt 1.12.2026). Bez gubitaka bojlera.",
    alt="Slajd 6/9, STANOLOGIJA. Tabela, obračun STANOLOGIJA za Beograd od 1.1.2027, cena jednog kupanja u dinarima: vodovod i kanalizacija plus struja za bojler. Puna kada 80 l: voda 12, grejanje 31, ukupno 43 din. Tuš 7,5 minuta sa 9 l/min, 68 l: voda 10, grejanje 26, ukupno 36 din. Tuš 7,5 minuta sa 15 l/min, 113 l: voda 17, grejanje 44, ukupno 60 din. Tuš 10 minuta sa 15 l/min, 150 l: voda 22, grejanje 58, ukupno 81 din. Pretpostavke: voda iz cevi 10 °C, kupanje na 38 °C, zelena zona 11,90 din/kWh, bez gubitaka bojlera.")

add(f"""<div class="kick">Mesec dana</div><h2>Ruža koja<br><span class="gold">košta stotine</span></h2>
<div class="def"><b>~{n(round(d915, -1))} din mesečno</b>razlika za jednu osobu: svaki dan 7,5 min pod jakim (15 l/min) umesto štedljivim tušem (9 l/min).</div>
<div class="def"><b>~{n(round(d915 * 4, -1))} din mesečno</b>za četvoročlanu porodicu, uz iste navike.</div>
<div class="note">Procena: zavisi od temperature vode, bojlera i tarife. U plavoj zoni struje razlika je veća.</div>""",
    "Obračun STANOLOGIJA: (60,5 − 36,3 din) × 30 dana; × 4 osobe. Cene i pretpostavke kao na prethodnom slajdu.")

add("""<div class="kick">Zaključak</div><h2>Nije pitanje kade,<br><span class="gold">već ruže i minuta</span></h2>
<div class="chk"><b>Kratak tuš sa štedljivom ružom</b> je najjeftiniji. Ispod 9 minuta troši manje od kade.</div>
<div class="chk"><b>Jak tuš od 10 minuta</b> troši skoro dve kade vode.</div>
<div class="chk"><b>Uradi test kofom.</b> Iznad 12 l/min razmisli o štedljivoj ruži.</div>
<div class="chk"><b>Minut manje</b> pod jakim tušem = 15 litara manje.</div>""",
    "Izvori: CCW (2025); Kurir (29.11.2026); Energy Saving Trust (2024): jaki tuševi često troše više od pune kade. Obračun STANOLOGIJA: 150 ÷ 80 = 1,9.")

add("""<div style="margin-top:110px"><div class="kick">Kupatilo</div>
<h1 style="font-size:100px">Kada nije<br><span class="gold">uvek gora.</span></h1>
<div class="lead">Pošalji ovo ukućaninu koji se tušira po 20 minuta.</div>
<div class="tag">Prati @stanologija · sutra: koliko široka moraju da budu vrata i hodnik</div></div>""",
    "Izvori: CCW (2025), Kurir (29.11.2026), Novosti (11.12.2026). Obračuni STANOLOGIJA su procene.",
    alt="Kada nije uvek gora. Pošalji ovo ukućaninu koji se tušira po 20 minuta. Prati @stanologija, sutra: koliko široka moraju da budu vrata i hodnik. Izvori: CCW 2025, Kurir 2026, Novosti 2026; obračuni STANOLOGIJA su procene.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
