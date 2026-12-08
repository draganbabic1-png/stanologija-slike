import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Snaga lanaca lampica (EnergySage, 15.12.2025): 100 klasičnih = 40 W, 100 LED = 5-10 W;
# jelka 1,8 m / 600 lampica: 240 W klasične vs 60 W LED.
KL100, LED100_MIN, LED100 = 40, 5, 10
KL600, LED600 = 240, 60
H, DANA = 6, 30                       # pretpostavka: 6 h dnevno, 30 dana
# EPS garantovano snabdevanje (cenovnik od 1.10.2025), din/kWh sa naknadama, akcizom i PDV-om (BlokVolt, 1.12.2026)
ZEL, PLA = 11.90, 17.33

def kwh(w, h=H, d=DANA): return w * h * d / 1000
def n(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def din(x): return n(x) + " din"

K100, L100, L100m = kwh(KL100), kwh(LED100), kwh(LED100_MIN)
K600, L600 = kwh(KL600), kwh(LED600)
K600_24, L600_24 = kwh(KL600, 24), kwh(LED600, 24)

CEN = "Cena EPS, zelena zona, 11,90 din/kWh sa naknadama, akcizom i PDV-om (cenovnik od 1.10.2025; BlokVolt, 1.12.2026)."
SNAGA = "Snaga lampica: EnergySage (15.12.2025)."

EXTRA = """
.tbl{margin-top:40px;width:100%;border-collapse:collapse;font-size:34px}
.tbl td{padding:20px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:54px;white-space:nowrap;padding-left:20px;color:var(--gold)}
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
add("""<div style="margin-top:120px"><div class="kick">Srbija · decembar · jelka</div>
<h1>Koliko te koštaju<br><span class="gold">lampice</span><br>za jelku?</h1>
<div class="lead">Ista jelka, isti mesec: od 129 do 2.995 dinara. Sve zavisi od dve stvari.</div>
<div class="tag">Prevuci →</div></div>""",
    alt="Naslovni slajd: Koliko te koštaju lampice za jelku? Ista jelka, isti mesec: od 129 do 2.995 dinara, zavisno od vrste lampica i koliko sati gore.")

# 2 PROBLEM: SNAGA
add(f"""<div class="kick">Razlika 1: vrsta lampica</div><h2>Isti lanac,<br><span class="gold">4 do 8 puta</span><br>manje struje</h2>
<div class="duo">
<div class="c"><div class="n">100 klasičnih<br>sijaličica</div><div class="g">{KL100} W</div><div class="t">mala sijalica sa žarnom niti, troši i na toplotu</div></div>
<div class="c h"><div class="n">100 LED<br>lampica</div><div class="g">{LED100_MIN}–{LED100} W</div><div class="t">ista dužina i broj svetala</div></div>
</div>
<div class="note" style="margin-top:30px">Stare lampice sa sijaličicama i dalje su po podrumima i ormarima. Svake godine izađu na jelku.</div>""",
    SNAGA + " Obračun STANOLOGIJA: 40 ÷ 10 = 4; 40 ÷ 5 = 8.")

# 3 PRIMER 100 LAMPICA
add(f"""<div class="kick">Primer: 100 lampica, 6 h dnevno, 30 dana</div><h2>Jedan lanac<br>za ceo mesec</h2>
<table class="tbl">
<tr><td>Klasične, {KL100} W<small>{n(K100, 1)} kWh</small></td><td class="r dim">{din(K100*ZEL)}</td></tr>
<tr><td>LED, {LED100} W<small>{n(L100, 1)} kWh</small></td><td class="r">{din(L100*ZEL)}</td></tr>
<tr><td>LED, {LED100_MIN} W<small>{n(L100m, 1)} kWh</small></td><td class="r">{din(L100m*ZEL)}</td></tr>
</table>
<div class="note" style="margin-top:30px">Jedan LED lanac košta mesečno manje od jedne kafe u gradu.</div>""",
    SNAGA + " " + CEN + " Obračun STANOLOGIJA: W × 6 h × 30 dana ÷ 1000 × 11,90 din.")

# 4 CELA JELKA
add(f"""<div class="kick">Jelka 1,8 m, 600 lampica · 6 h dnevno</div><h2>Cela jelka,<br>ceo mesec</h2>
<div class="duo">
<div class="c"><div class="n">Klasične<br>{KL600} W</div><div class="g">{n(K600*ZEL)}</div><div class="t">dinara · {n(K600, 1)} kWh</div></div>
<div class="c h"><div class="n">LED<br>{LED600} W</div><div class="g">{n(L600*ZEL)}</div><div class="t">dinara · {n(L600, 1)} kWh</div></div>
</div>
<div class="card" style="font-size:31px"><b>{din(K600*ZEL - L600*ZEL)}</b>razlike mesečno, samo zbog vrste lampica.</div>""",
    SNAGA + " " + CEN + " Obračun STANOLOGIJA: 240 W i 60 W × 6 h × 30 dana; pretpostavka 6 h dnevno.",
    alt=f"Poređenje za jelku od 1,8 m sa 600 lampica, 6 sati dnevno, 30 dana: klasične 240 W troše 43,2 kWh, oko {n(K600*ZEL)} dinara; LED 60 W troše 10,8 kWh, oko {n(L600*ZEL)} dinara. Razlika oko {n(K600*ZEL-L600*ZEL)} dinara mesečno. Obračun STANOLOGIJA po EPS zelenoj zoni 11,90 din/kWh.")

# 5 NON-STOP
add(f"""<div class="kick">Razlika 2: koliko sati gore</div><h2>Ako gore<br><span class="gold">dan i noć</span></h2>
<table class="tbl">
<tr><td>LED, 24 h<small>{n(L600_24, 1)} kWh · zelena zona</small></td><td class="r">{din(L600_24*ZEL)}</td></tr>
<tr><td>Klasične, 24 h<small>{n(K600_24, 1)} kWh · zelena zona</small></td><td class="r dim">{din(K600_24*ZEL)}</td></tr>
<tr><td>Klasične, 24 h<small>ako si već preko 350 kWh (plava)</small></td><td class="r dim">{din(K600_24*PLA)}</td></tr>
</table>
<div class="note" style="margin-top:30px">LED jelka non-stop košta isto kao klasična 6 sati dnevno.</div>""",
    SNAGA + " Cene EPS sa svim nametima: zelena 11,90, plava 17,33 din/kWh (BlokVolt, 1.12.2026). Obračun STANOLOGIJA: 600 lampica × 24 h × 30 dana.",
    alt=f"Jelka sa 600 lampica upaljena 24 sata, 30 dana: LED 43,2 kWh, oko {n(L600_24*ZEL)} dinara; klasične 172,8 kWh, oko {n(K600_24*ZEL)} dinara u zelenoj zoni, ili oko {n(K600_24*PLA)} dinara ako je domaćinstvo već preko 350 kWh, u plavoj zoni. Obračun STANOLOGIJA.")

# 6 EU TEST
add("""<div class="kick">Jeftino ne znači bezbedno</div><h2>EU je testirala<br>87 lanaca lampica</h2>
<div class="big" style="margin-top:40px">48%</div>
<div class="lead" style="margin-top:10px">nije prošlo bar jedan test bezbednosti</div>
<div class="card" style="font-size:31px"><b>9 lanaca</b>ozbiljan rizik. Najčešće: strujni udar, požar, opekotine. Neki „za spoljnu upotrebu” nisu bili vodootporni.</div>""",
    "Izvor: EU CASP 2024 (koordinisana akcija Evropske komisije i nadzornih organa), Lighting chains: 87 uzoraka iz 11 zemalja, akreditovana laboratorija. Sa proverom oznaka nije prošlo 55%.",
    alt="EU test 2024: od 87 lanaca novogodišnjih lampica iz 11 zemalja, 48% nije prošlo bar jedan test bezbednosti, 9 lanaca nosi ozbiljan rizik. Najčešći rizici: strujni udar, požar i opekotine; neki lanci označeni za spoljnu upotrebu nisu bili vodootporni.")

# 7 KUPOVINA
add("""<div class="kick">Pre kupovine</div><h2>Šta da pogledaš<br>na kutiji</h2>
<div style="margin-top:36px">
<div class="li">Napolju, na terasi: najmanje <b>IP44</b>. Druga cifra 4 = zaštita od prskanja vode iz svih pravaca.</div>
<div class="li">Kupuj tamo gde dobiješ <b>atest</b>.</div>
<div class="li">Oštećen kabl ili napukla sijaličica? <b>Baci lanac</b>, ne lepi ga izolir-trakom.</div>
<div class="li">Stare lampice sa sijaličicama: vreme je za <b>LED</b>. Sijalice mogu da se ugreju i do 90 °C.</div>
</div>""",
    "Izvori: Reichelt, IP klase (2017, ažur. 2024); EU CASP 2024 (savet: odmah baciti oštećen lanac); vatrogasci za RTS, Novosti (14.12.2021).")

# 8 KORISCENJE
add("""<div class="kick">Kad zasvetli</div><h2>Pravila koja<br>čuvaju stan</h2>
<div style="margin-top:36px">
<div class="li">Pali uveče, <b>gasi pre spavanja</b> i kad izlaziš. Tajmer to radi umesto tebe.</div>
<div class="li">Jelka dalje od <b>radijatora, grejalice, šporeta i TV-a</b>.</div>
<div class="li">Ne kiti jelku <b>upaljenim</b> lampicama. Uključi ih tek na kraju.</div>
<div class="li">Bez slabih <b>produžnih kablova</b>: pod opterećenjem se zapale.</div>
</div>""",
    "Izvori: Uprava za vatrogasno-spasilačke jedinice MUP (N. Gagić za RTS, Novosti 14.12.2021); URSZR Slovenija (23.12.2022).")

# 9 CTA
add(f"""<div style="margin-top:120px"><div class="kick">Ista jelka, isti mesec</div>
<h1 style="font-size:96px">{n(L600*ZEL)} ili<br><span class="gold">{n(K600_24*PLA)} din</span></h1>
<div class="lead">Pošalji ovo onome ko kod vas kiti jelku i ostavlja lampice upaljene celu noć.</div>
<div class="tag">Prati @stanologija · sutra: tržište stanova</div></div>""",
    "Obračun STANOLOGIJA: 600 LED, 6 h × 30 dana, zelena zona vs 600 klasičnih, 24 h × 30 dana, plava zona.",
    alt=f"Ista jelka, isti mesec: {n(L600*ZEL)} ili {n(K600_24*PLA)} dinara. Pošalji ovo onome ko kod vas kiti jelku i ostavlja lampice upaljene celu noć. Prati @stanologija.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/-home-claude-stanologija-slike/0fd7287b-a3be-5975-b2f1-1d20bbe6f899/scratchpad/sheet.jpg")
print(K100*ZEL, L100*ZEL, L100m*ZEL, K600*ZEL, L600*ZEL, K600_24*ZEL, K600_24*PLA, L600_24*ZEL)
