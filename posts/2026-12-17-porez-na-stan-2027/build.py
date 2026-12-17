import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 17.12.2026):
# Cene 2027 (din/m2, stan): Sl. list grada Beograda 96/2026, preneo Kultivisi se (dopuna 10.12.2026).
# Cene 2026: zvanicni nacrt odluke (static.beograd.rs, okt. 2025); Novosti 6.11.2025. Razlike se poklapaju sa iznosima
#   koje je objavila Republika 24.11.2026 (grafika SSP, stan 60 m2: 900.120 / 787.620 / 628.560 / 443.220 ... din).
# +5-6% prosek, Sopot i Barajevo 1,5-2,76%: beograd.rs 23.11.2026, Biznis.rs 24.11.2026.
# Stope BG: 0,40% do 10 mil; 40.000 + 0,6% do 25 mil; amortizacija 1% godisnje, max 40% (Kultivisi se; Zakon cl. 5, 11).
# Umanjenje 50% max 20.000 din, 75% za 65+ do 60 m2, suvlasnici srazmerno: Zakon cl. 13; Kurir 6.12.2026, UNA 27.11.2026.
# Promena prebivalista: prijava 1-31. januar naredne godine, vazi od te godine (cl. 33 st. 5, 33g; Moj dinar 13.11.2026). PPI-2.
# Rokovi 2027: 17.2, 17.5, 16.8, 15.11 (Kultivisi se).
M2 = 60
Z = [("Ekstra stanovanja", 274535, 289537), ("Prva", 254158, 267285), ("Druga", 188334, 198810), ("Treća", 137463, 144850),
     ("Četvrta", 115306, 121345), ("Peta", 103577, 108860), ("Šesta", 78980, 83273), ("Sedma", 68828, 72424), ("Osma", 48258, 50732)]
def porez(p, am=20):
    b = M2 * p * (1 - am / 100)
    return .004 * b if b <= 10e6 else 4e4 + .006 * (b - 10e6)
def sa(x): return x - min(x / 2, 20000)
def f(x): return f"{x:,.0f}".replace(",", ".")
def pc(x): return f"{x:.1f}".replace(".", ",")
R = {z: (porez(b), sa(porez(b)), sa(porez(a)), 100 * (b / a - 1)) for z, a, b in Z}
full, half, half26, _ = R["Treća"]
p1f, p1h, p1h26, p1pc = R["Prva"]
p1h21 = sa(porez(267285, 21))
print({k: [round(v, 2) for v in r] for k, r in R.items()}, p1h21, 100*(p1h/p1h26-1), 100*(p1h21/p1h26-1), half*.5)

EXTRA = """
h1{line-height:1.2}h2{line-height:1.22}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:34px;text-transform:uppercase;line-height:1.25}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:92px;color:var(--gold);line-height:1.15;margin-top:12px}
.duo .c .t{font-size:28px;line-height:1.45;margin-top:8px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:26px 36px;margin-top:24px;font-size:31px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:42px;color:var(--gold);display:block}
.chk{font-size:33px;line-height:1.42;margin-top:24px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
.step{display:flex;gap:26px;align-items:flex-start;margin:30px 0}
.step .k{font-family:Oswald;font-weight:700;font-size:70px;color:var(--gold);line-height:1;width:60px;flex-shrink:0}
.step .x{font-size:34px;line-height:1.4}
table.t{width:100%;border-collapse:collapse;margin-top:18px;font-size:31px}
table.t th{font-family:Oswald;font-weight:600;font-size:27px;line-height:1.2;text-align:left;color:var(--muted);padding:10px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:6px 8px;line-height:1.25;border-bottom:1px solid #2A4562}
table.t td.v{font-family:Oswald;font-weight:600;font-size:37px;color:var(--gold)}
"""
N = 9
d = Deck(n=N); add = d.add
OBR = "Obračun STANOLOGIJA: 60 m² × cena zone, amortizacija 20%, stope 0,4% i 0,6%."

add("""<div style="margin-top:110px"><div class="kick">Srbija · porez na imovinu 2027.</div>
<h1>Plaćaš li<br><span class="gold">dupli porez</span><br>na stan?</h1>
<div class="lead">Isti stan, ista zgrada, ista ulica. Jedan vlasnik plati upola manje jer je u stanu prijavljen.</div>
<div class="tag">Prevuci →</div></div>""",
    alt="Naslovni slajd, STANOLOGIJA: Plaćaš li dupli porez na stan? Srbija, porez na imovinu 2027. Isti stan, ista zgrada, ista ulica. Jedan vlasnik plati upola manje jer je u stanu prijavljen.")

add(f"""<div class="kick">Beograd, treća zona · 60 m²</div><h2>Dva komšije,<br><span class="gold">dva računa</span></h2>
<div class="duo"><div class="c h"><div class="n">Živi u stanu i prijavljen je</div><div class="g">{f(half)}</div><div class="t">dinara za celu 2027.</div></div>
<div class="c"><div class="n">Živi u stanu, nije prijavljen</div><div class="g">{f(full)}</div><div class="t">dinara za celu 2027.</div></div></div>
<div class="lead" style="font-size:36px">Razlika je oko 13.900 dinara godišnje. Svake godine, dok se ne prijavi.</div>
<div class="note">Primer: zgrada sa 20% amortizacije (oko 20 godina).</div>""",
    OBR + " Cena 144.850 din/m² (Sl. list grada Beograda 96/2026, preko Kultiviši se). Umanjenje: Zakon o porezima na imovinu, čl. 13.",
    alt=f"Slajd 2/9, STANOLOGIJA: dva komšije, dva računa. Beograd, treća zona, stan od 60 m², zgrada sa 20% amortizacije (oko 20 godina). Vlasnik koji živi u stanu i prijavljen je plaća {f(half)} dinara za celu 2027. Vlasnik koji živi u stanu, a nije prijavljen, plaća {f(full)} dinara. Razlika je oko 13.900 dinara godišnje. Obračun STANOLOGIJA; cena 144.850 din/m², Sl. list grada Beograda 96/2026 preko Kultiviši se.")

add("""<div class="kick">Pravilo za celu Srbiju</div><h2>Umanjenje<br><span class="gold">od 50%</span></h2>
<div class="note" style="font-size:33px;color:var(--cream)">Najviše 20.000 dinara godišnje. Moraju da važe <b class="gold">oba</b> uslova:</div>
<div class="def"><b>1. Stvarno živiš u stanu</b>Prijava bez stanovanja nije dovoljna.</div>
<div class="def"><b>2. Tu ti je prijavljeno prebivalište</b>Stanovanje bez prijave takođe nije dovoljno.</div>
<div class="def"><b>Stan ima više vlasnika?</b>Umanjenje dobija samo onaj ko tu živi i prijavljen je, srazmerno svom udelu.</div>""",
    "Izvor: Zakon o porezima na imovinu, čl. 13 st. 1 i 2; potvrđeno: UNA (27.11.2026), Kurir (6.12.2026).")

add("""<div class="kick">Ako se prijaviš do 31. decembra</div><h2>Januar je<br><span class="gold">tvoj mesec</span></h2>
<div style="margin-top:34px">
<div class="step"><div class="k">1</div><div class="x">Živiš u svom stanu, a prijavljen si kod roditelja? Prijavi prebivalište u policiji <b class="gold">do kraja 2026.</b></div></div>
<div class="step"><div class="k">2</div><div class="x">Od <b class="gold">1. do 31. januara 2027.</b> podnesi poresku prijavu (PPI-2) lokalnoj poreskoj administraciji.</div></div>
<div class="step"><div class="k">3</div><div class="x">Umanjenje važi <b class="gold">za 2027.</b></div></div></div>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:46px">Prijaviš se tek u 2027?</b>Promena u toku godine ne menja porez za tu godinu. Čekaš 2028.</div>""",
    "Izvor: Zakon o porezima na imovinu, čl. 33 st. 5 i čl. 33g; Moj dinar (13.11.2026), Kultiviši se (10.12.2026). Potrebna dokumenta proveri u svojoj poreskoj administraciji.")

tr = "".join(f'<tr><td>{z}</td><td class="v">{f(R[z][1])}</td><td>{f(R[z][0])}</td></tr>' for z, _, _ in Z)
add(f"""<div class="kick">Beograd 2027 · stan od 60 m²</div><h2>Koliko je <span class="gold">tvoj račun?</span></h2>
<table class="t"><tr><th>Zona</th><th>Sa umanjenjem (din/god.)</th><th>Bez umanjenja (din/god.)</th></tr>{tr}</table>
<div class="note">Zgrada sa 20% amortizacije. Starija = manje, novija = više. Zonu vidiš na svom rešenju.</div>""",
    OBR + " Cene: Sl. list grada Beograda 96/2026, preko Kultiviši se (10.12.2026). Prikazano 9 od 14 zona.",
    alt="Slajd 5/9, STANOLOGIJA. Tabela: godišnji porez za stan od 60 m² u Beogradu 2027, amortizacija 20%, u dinarima, sa umanjenjem / bez umanjenja. " + "; ".join(f"{z} zona {f(R[z][1])} / {f(R[z][0])}" for z, _, _ in Z) + ". Obračun STANOLOGIJA, cene iz Službenog lista grada Beograda 96/2026 preko Kultiviši se.")

b = "".join(f'<div class="row" style="margin-bottom:20px"><div class="lab" style="font-size:34px;width:170px;flex-shrink:0">{n}</div><div class="bar{c}" style="width:{int(440*v/289537)}px;height:62px;flex-shrink:0"></div><div class="val" style="font-size:40px">{f(v)} <span style="font-size:28px;color:var(--muted)">+{pc(R[z][3])}%</span></div></div>'
            for n, z, v, c in [("Ekstra", "Ekstra stanovanja", 289537, ""), ("Prva", "Prva", 267285, ""), ("Druga", "Druga", 198810, " dim"), ("Treća", "Treća", 144850, " dim"), ("Peta", "Peta", 108860, " dim"), ("Osma", "Osma", 50732, " dim")])
add(f"""<div class="kick">Šta je novo u 2027.</div><h2>Kvadrat za porez<br><span class="gold">skuplji 5–6%</span></h2>
<div class="note" style="margin:22px 0 30px">Cena stana po kojoj grad računa porez, din/m², i rast prema 2026.</div>{b}
<div class="note">Sopot i Barajevo: rast 1,5–2,76%. U Nišu je većina cena porasla manje od 1%.</div>""",
    "Izvori: beograd.rs (23.11.2026); Sl. list grada Beograda 96/2026 preko Kultiviši se; nacrt odluke za 2026. (beograd.rs, okt. 2025); Južne vesti (19.11.2026).",
    alt="Slajd 6/9, STANOLOGIJA. Grafikon: cena kvadrata stana po kojoj Beograd računa porez za 2027, u dinarima, i rast prema 2026. " + "; ".join(f"{z} zona {f(b_)}, +{pc(R[z][3])}%" for z, _, b_ in Z if z in ("Ekstra stanovanja", "Prva", "Druga", "Treća", "Peta", "Osma")) + ". Najviša je ekstra zona stanovanja, najniža osma. Sopot i Barajevo rast 1,5 do 2,76%. U Nišu je većina cena porasla manje od 1%. Izvori: beograd.rs, Kultiviši se, Južne vesti.")

add(f"""<div class="kick">Prva zona · 60 m² · sa umanjenjem</div><h2>Cena +{pc(p1pc)}%,<br><span class="gold">račun +{pc(100*(p1h/p1h26-1))}%</span></h2>
<div class="duo"><div class="c"><div class="n">2026.</div><div class="g">{f(p1h26)}</div><div class="t">dinara godišnje</div></div>
<div class="c h"><div class="n">2027.</div><div class="g">{f(p1h)}</div><div class="t">dinara godišnje</div></div></div>
<div class="def"><b>Zašto brže od cene?</b>Iznad osnovice od 10 miliona dinara stopa skače sa 0,4% na 0,6%, a umanjenje ostaje zakucano na 20.000.</div>
<div class="note">Ista amortizacija (20%) u obe godine. Ako se za 2027. prizna još 1%, rast je {pc(100*(p1h21/p1h26-1))}%.</div>""",
    "Obračun STANOLOGIJA: 60 m² × 254.158 / 267.285 din. Stope i umanjenje: Zakon o porezima na imovinu, čl. 11 i 13; cene kao na prethodnom slajdu.",
    alt=f"Slajd 7/9, STANOLOGIJA: prva zona u Beogradu, stan od 60 m² sa umanjenjem. Cena po kojoj se računa porez raste {pc(p1pc)}%, a račun {pc(100*(p1h/p1h26-1))}%: sa {f(p1h26)} dinara u 2026. na {f(p1h)} dinara u 2027. Razlog: iznad osnovice od 10 miliona dinara stopa skače sa 0,4% na 0,6%, a umanjenje ostaje najviše 20.000 dinara. Računato sa istom amortizacijom od 20%; ako se za 2027. prizna još 1%, rast je {pc(100*(p1h21/p1h26-1))}%. Obračun STANOLOGIJA.")

add("""<div class="kick">Za mamu, tatu, babu i dedu</div><h2>Stariji od 65:<br><span class="gold">umanjenje 75%</span></h2>
<div class="chk">Stan ima <b>najviše 60 m²</b>.</div>
<div class="chk">U njemu žive i prijavljeni su <b>samo stariji od 65</b>.</div>
<div class="chk">Stan se <b>ne izdaje</b>.</div>
<div class="chk">Zakon ima i uslov o <b>vrsti zemljišta</b>: pitaj lokalnu poresku.</div>
<div class="def" style="margin-top:38px"><b>Pazi na jednu stvar</b>Ako je u stanu prijavljen i mlađi unuk, ovaj uslov nije ispunjen. Ostaje umanjenje od 50%, ako vlasnik tu živi i prijavljen je.</div>
<div class="note">Umanjenja se ne sabiraju. Važi ono koje je najpovoljnije.</div>""",
    "Izvor: Zakon o porezima na imovinu, čl. 13; Kurir (6.12.2026), Kultiviši se (10.12.2026). Uslov o zemljištu: stan nije na građevinskom zemljištu, odnosno u građevinskom području.")

add("""<div style="margin-top:60px"><div class="kick">Porez na stan 2027.</div>
<h1 style="font-size:92px">Proveri gde si<br><span class="gold">prijavljen.</span></h1>
<div class="lead">Pošalji ovo onome ko živi u svom stanu, a još je prijavljen kod roditelja.</div>
<div class="note" style="font-size:32px;color:var(--cream)">Rate za 2027: <b class="gold">17.&nbsp;februar, 17.&nbsp;maj, 16.&nbsp;avgust i 15.&nbsp;novembar</b></div>
<div class="tag">Prati @stanologija · sutra: koliko mesta traži trpezarijski sto</div></div>""",
    "Rokovi: Kultiviši se (10.12.2026). Informativno, nije poreski savet. Tačan iznos je na rešenju lokalne poreske administracije.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
