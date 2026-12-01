import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Fizika: zagrevanje 1 l vode za 1 °C = 4,186 kJ = 1,1628 Wh (specifična toplota vode).
WH = 4.186 / 3.6
L = 80                      # bojler 80 l (primer)
T_ZIMA, T_LETO, T_SET, T_VRUCE = 10, 20, 60, 75   # pretpostavke: ulazna voda zimi/leti, termostat
def kwh(dt): return L * dt * WH / 1000
PUN = kwh(T_SET - T_ZIMA)        # 4,65 kWh
LETO = kwh(T_SET - T_LETO)       # 3,72 kWh
VRUCE = kwh(T_VRUCE - T_ZIMA)    # 6,05 kWh
MES = PUN * 30                   # 139,5 kWh

# EPS garantovano snabdevanje, cenovnik od 1.10.2025, din/kWh SA naknadama, akcizom i PDV-om (BlokVolt, ažurirano 1.12.2026).
ZEL, PLA, VT, NT = 11.90, 17.33, 13.45, 4.15

def n(x, d=0):
    s = f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s
def din(x): return n(x) + " din"

CEN = "Cene EPS (garantovano snabdevanje, cenovnik od 1.10.2025) sa naknadama, akcizom 7,5% i PDV 20%: BlokVolt, tarife EPS (1.12.2026). Poskupljenje se ne očekuje do kraja grejne sezone (SD/Energija Balkana, 22.11.2026)."
FIZ = "Obračun STANOLOGIJA: litri × razlika temperature × 1,163 Wh (toplota potrebna da se 1 l vode zagreje za 1 °C). Bez toplotnih gubitaka bojlera."

EXTRA = """
.tbl{margin-top:40px;width:100%;border-collapse:collapse;font-size:35px}
.tbl td{padding:20px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:56px;white-space:nowrap;padding-left:20px;color:var(--gold)}
.tbl td.r.dim{color:var(--muted)}
.tbl small{display:block;font-size:25px;color:var(--muted);margin-top:4px}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:80px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add(f"""<div style="margin-top:120px"><div class="kick">Srbija · struja · zima</div>
<h1>Koliko košta<br>jedan pun<br><span class="gold">bojler?</span></h1>
<div class="lead">80 litara, od hladne vode do 60 °C. Račun po EPS ceni, i 3 podešavanja koja ga menjaju i do 3 puta.</div>
<div class="tag">Prevuci →</div></div>""")

# 2 FIZIKA
add(f"""<div class="kick">Odakle račun</div><h2>Bojler ne troši<br>vodu, troši <span class="gold">stepene</span></h2>
<table class="tbl">
<tr><td>1 litar, +1 °C</td><td class="r">1,163 Wh</td></tr>
<tr><td>80 litara, +1 °C</td><td class="r">93 Wh</td></tr>
<tr><td>80 litara, 10 → 60 °C<small>pun bojler zimi</small></td><td class="r">{n(PUN, 2)} kWh</td></tr>
</table>
<div class="note" style="margin-top:30px">Grejač pretvara struju u toplotu skoro 1 : 1. Koliko stepeni dižeš, toliko plaćaš.</div>""",
    FIZ + " Pretpostavka: voda iz cevi zimi oko 10 °C.")

# 3 CENA PO TARIFI
add(f"""<div class="kick">Jedan pun bojler ({n(PUN, 2)} kWh)</div><h2>Ista voda,<br>četiri cene</h2>
<table class="tbl">
<tr><td>Zelena zona<small>jednotarifno brojilo</small></td><td class="r">{din(PUN*ZEL)}</td></tr>
<tr><td>Plava zona<small>preko 350 kWh mesečno</small></td><td class="r dim">{din(PUN*PLA)}</td></tr>
<tr><td>Zelena, dnevna (VT)<small>dvotarifno brojilo</small></td><td class="r dim">{din(PUN*VT)}</td></tr>
<tr><td>Zelena, noćna (NT)<small>dvotarifno brojilo</small></td><td class="r">{din(PUN*NT)}</td></tr>
</table>""",
    CEN + " Obračun STANOLOGIJA: kWh × cena.")

# 4 MESECNO
add(f"""<div class="kick">Jedan pun bojler dnevno, 30 dana</div><h2>{n(MES)} kWh<br>mesečno</h2>
<div class="duo">
<div class="c"><div class="n">Danju, zelena<br>jednotarifno</div><div class="g">{n(MES*ZEL)}</div><div class="t">dinara mesečno</div></div>
<div class="c h"><div class="n">Noću, zelena<br>niža tarifa</div><div class="g">{n(MES*NT)}</div><div class="t">dinara mesečno</div></div>
</div>
<div class="card" style="font-size:31px"><b>{n(MES/350*100)}%</b>zelene zone (350 kWh) ode samo na bojler. Uz grejalicu, ostatak brzo prelazi u skuplju plavu.</div>""",
    CEN + f" Obračun STANOLOGIJA: {n(PUN, 2)} kWh × 30 = {n(MES, 1)} kWh; × 11,90 i × 4,15 din.")

# 5 ZIMA
add(f"""<div class="kick">Zašto zimi račun raste</div><h2>Ista količina,<br><span class="gold">+25%</span> struje</h2>
<div class="duo">
<div class="c"><div class="n">Leto<br>voda iz cevi ~20 °C</div><div class="g">{n(LETO, 2)}</div><div class="t">kWh za pun bojler</div></div>
<div class="c h"><div class="n">Zima<br>voda iz cevi ~10 °C</div><div class="g">{n(PUN, 2)}</div><div class="t">kWh za pun bojler</div></div>
</div>
<div class="note">Hladnija voda ulazi u bojler, pa grejač mora da je digne za 50 umesto 40 stepeni.</div>""",
    FIZ + " Temperature vode iz cevi su pretpostavka za primer (procena), stvarne zavise od grada i mreže.")

# 6 TERMOSTAT
add(f"""<div class="kick">Podešavanje 1: termostat</div><h2>75 °C umesto 60 °C<br>= <span class="gold">+30%</span> struje</h2>
<table class="tbl">
<tr><td>Termostat 60 °C</td><td class="r">{n(PUN, 2)} kWh</td></tr>
<tr><td>Termostat 75 °C<small>i više kamenca, brže habanje</small></td><td class="r dim">{n(VRUCE, 2)} kWh</td></tr>
</table>
<div class="card" style="font-size:31px"><b>55–60 °C</b>preporuka Ministarstva rudarstva i energetike. Ne niže od toga: SZO savetuje bar 60 °C u rezervoaru zbog bakterije legionele.</div>""",
    FIZ + " Preporuka do 60 °C i 55–60 °C: Ministarstvo rudarstva i energetike i stručnjaci (Novosti, 30.8.2022); kamenac: N1 (20.9.2022); legionela: SZO, Legionella and the prevention of legionellosis (2007).")

# 7 NOCNA TARIFA
add(f"""<div class="kick">Podešavanje 2: kad greje</div><h2>Noćna struja je<br><span class="gold">3,2× jeftinija</span></h2>
<table class="tbl">
<tr><td>Dnevna (VT), zelena</td><td class="r dim">13,45 din</td></tr>
<tr><td>Noćna (NT), zelena</td><td class="r">4,15 din</td></tr>
</table>
<div class="li" style="margin-top:30px">Treba ti <b>dvotarifno brojilo</b> i tajmer ili uklopni sat na bojleru.</div>
<div class="li">NT traje 8 h: <b>Beograd 00–08</b>, Vojvodina 23–07, centralna Srbija 22–06.</div>""",
    CEN + " Cene po kWh sa svim nametima. Termini NT: BlokVolt; Espreso/Mondo, 30.9.2026.")

# 8 GASITI ILI NE
add("""<div class="kick">Podešavanje 3: gasiti ili ne?</div><h2>Zavisi ko je<br>kod kuće</h2>
<div class="duo">
<div class="c"><div class="n">Pali po potrebi</div><div class="t" style="font-size:30px;margin-top:16px">Živiš sam ili u paru, van kuće si veći deo dana.</div></div>
<div class="c h"><div class="n">Može stalno</div><div class="t" style="font-size:30px;margin-top:16px">Veća porodica, jedan bojler za kuhinju i kupatilo.</div></div>
</div>
<div class="li" style="margin-top:30px">Gašenje na sat-dva ne štedi: vodu posle opet zagrevaš od hladnog.</div>
<div class="li">Bojler i grejač očisti od kamenca <b>jednom godišnje</b>, ređe ako je voda meka.</div>""",
    "Izvori: Novosti (30.8.2022), saveti stručnjaka; N1 (20.9.2022). Saveti, ne merenje.")

# 9 CTA
add(f"""<div style="margin-top:120px"><div class="kick">Isti bojler, isti tuš</div>
<h1 style="font-size:96px">{n(MES*ZEL)} ili<br><span class="gold">{n(MES*NT)} din</span></h1>
<div class="lead">Pošalji ovo cimeru (ili roditeljima) koji drže bojler na 75 °C i greju ga danju.</div>
<div class="tag">Prati @stanologija · sutra: zašto se znoje prozori</div></div>""",
    "Obračun STANOLOGIJA: pun bojler 80 l dnevno, 30 dana, zelena zona danju (jednotarifno) vs noćna tarifa.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-home-claude-stanologija-slike/ebe1544d-7144-53d0-b770-1b37d50e209f/scratchpad/sheet.jpg")
print(PUN, LETO, VRUCE, MES, PUN*ZEL, PUN*PLA, PUN*VT, PUN*NT, MES*ZEL, MES*NT, MES/350, VRUCE/PUN, PUN/LETO, VT/NT)
