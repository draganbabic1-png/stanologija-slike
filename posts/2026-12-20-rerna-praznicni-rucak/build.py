import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 20.12.2026):
# Svet24 (1.4.2026): električna rerna obično 2.000-5.000 W, frižider 300-800 W; rerna u domaćinstvu 40-90 kWh mesečno.
# Kurir Biznis (1.8.2026): grejači rerne često preko 3 kW; ventilator: ista jela na 20 °C nižoj temperaturi, ~20% kraće;
#   otvaranje vrata spušta temperaturu 15-20 °C; piroliza 450-500 °C do dva sata.
# Teka (proizvođač, 20.5.2025, ažur. 16.6.2025): pečeno pile za 3-4 osobe, ~1 h: 1.353 Wh (izmereno u njihovoj rerni).
# Evropska komisija, Energy Efficient Products - Domestic ovens: prosečna nova el. rerna 2020: 84 kWh godišnje, 110 korišćenja;
#   grej samo ako recept traži; gasi 10 min pre kraja dužeg pečenja; ne otvaraj vrata; ventilator = niža temperatura.
# Utility Dive (25.11.2015), procena TXU Energy: ćurka ~8 kWh = rerna 2 kW × 4 h.
# Energetska nalepnica: informacioni list rerne klase A, 65 l (Nitom.rs, UPV659BV1): 0,86 kWh/ciklus standard, 0,78 ventilator;
#   primer nalepnice Siemens/BSH Srbija: 0,87 / 0,69 kWh/ciklus.
# ČEZ (4.2.2022): svakim otvaranjem vrata izlazi do 20% toplote.
# Gorenje uputstvo (SR): grej praznu rernu samo ako recept traži; isključi ~10 min pre kraja.
# EPS garantovano snabdevanje (od 1.10.2025) sa naknadama, akcizom i PDV-om: zelena 11,90, plava 17,33 din/kWh (BlokVolt 1.12.2026).
# Zahtev EPS +21,8% (30.11.2026): zelena 11,90 -> 14,49 din/kWh (scenario); AERS bez odluke (srpske.rs 8.12.2026).

ZEL, PLA, NOVA = 11.90, 17.33, 14.49
PILE = 1.353                  # kWh, Teka
EU = 84 / 110                 # kWh po korišćenju, obračun iz EK proseka
CURKA = 2 * 4                 # kWh, TXU procena
MAX = 3 * 4                   # kWh, gornja granica: 3 kW grejač bez pauze 4 h (termostat realno gasi grejač)

def n(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def din(x): return n(x) + " din"

CEN = "EPS cene sa naknadama, akcizom i PDV-om: zelena 11,90, plava 17,33 din/kWh (BlokVolt, 1.12.2026)."

EXTRA = """
.tbl{margin-top:36px;width:100%;border-collapse:collapse;font-size:32px}
.tbl td{padding:18px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:52px;white-space:nowrap;padding-left:20px;color:var(--gold)}
.tbl td.r.dim{color:var(--muted)}
.tbl small{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:58px;color:var(--gold);line-height:1.05;white-space:nowrap;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
"""

N = 8
d = Deck(n=N)
add = d.add

# 1 HOOK
add(f"""<div style="margin-top:120px"><div class="kick">Srbija · praznici · rerna</div>
<h1>Koliko struje<br>pojede <span class="gold">praznično<br>pečenje?</span></h1>
<div class="lead">Pile od sat vremena: oko {din(PILE*ZEL)}. Ćurka od 4 sata: oko {din(CURKA*ZEL)}. Ali račun ne diže samo pečenje.</div>
<div class="tag">Prevuci →</div></div>""",
    alt=f"Naslovni slajd: Koliko struje pojede praznično pečenje? Pile od sat vremena oko {din(PILE*ZEL)}, ćurka od 4 sata oko {din(CURKA*ZEL)} po zelenoj zoni EPS. Ali račun ne diže samo pečenje.")

# 2 SNAGA
add("""<div class="kick">Zašto rerna ima lošu reputaciju</div><h2>Najjači uređaj<br>u kuhinji</h2>
<div class="duo">
<div class="c h"><div class="n">Električna<br>rerna</div><div class="g">2–5 kW</div><div class="t">grejači često preko 3 kW</div></div>
<div class="c"><div class="n">Frižider</div><div class="g">0,3–0,8 kW</div><div class="t">radi ceo dan, ali slabije</div></div>
</div>
<div class="card" style="font-size:31px"><b>Ali ne vuče punu snagu ceo sat.</b>Kad dostigne temperaturu, termostat gasi i pali grejače.</div>""",
    "Snaga: Svet24 (1.4.2026); grejači preko 3 kW: Kurir Biznis (1.8.2026).",
    alt="Snaga uređaja: električna rerna obično 2 do 5 kilovata, grejači često preko 3 kW; frižider 0,3 do 0,8 kW. Rerna ne vuče punu snagu ceo sat, jer termostat posle zagrevanja gasi i pali grejače.")

# 3 PRIMERI
add(f"""<div class="kick">Jedno pečenje · zelena zona</div><h2>Koliko košta<br>jedan ručak</h2>
<table class="tbl">
<tr><td>Prosečno korišćenje rerne u EU<small>{n(EU, 2)} kWh</small></td><td class="r">{din(EU*ZEL)}</td></tr>
<tr><td>Pečeno pile, ~1 h<small>{n(PILE, 2)} kWh, izmereno (Teka)</small></td><td class="r">{din(PILE*ZEL)}</td></tr>
<tr><td>Ćurka, 4 h na 2 kW<small>{CURKA} kWh, procena (TXU)</small></td><td class="r">{din(CURKA*ZEL)}</td></tr>
<tr><td>Gornja granica: 3 kW, 4 h bez pauze<small>{MAX} kWh, teorijski</small></td><td class="r dim">{din(MAX*ZEL)}</td></tr>
</table>""",
    "EK: nova rerna 2020 = 84 kWh/god., 110 korišćenja; Teka (2025); TXU preko Utility Dive (2015). " + CEN + " Obračun STANOLOGIJA: kWh × 11,90.",
    alt=f"Tabela, cena jednog pečenja po zelenoj zoni 11,90 din/kWh: prosečno korišćenje rerne u EU {n(EU, 2)} kWh, oko {din(EU*ZEL)}; pečeno pile oko 1 sat {n(PILE, 2)} kWh, oko {din(PILE*ZEL)}; ćurka 4 sata na 2 kW, 8 kWh, oko {din(CURKA*ZEL)}; teorijska gornja granica 3 kW 4 sata bez pauze, 12 kWh, oko {din(MAX*ZEL)}. Obračun STANOLOGIJA.")

# 4 ZONA
add(f"""<div class="kick">Ista ćurka, {CURKA} kWh</div><h2>Skupo je<br><span class="gold">kad</span> pečeš</h2>
<table class="tbl">
<tr><td>Zelena zona<small>11,90 din/kWh</small></td><td class="r">{din(CURKA*ZEL)}</td></tr>
<tr><td>Ako EPS dobije +21,8%<small>14,49 din/kWh · zahtev, bez odluke AERS</small></td><td class="r">{din(CURKA*NOVA)}</td></tr>
<tr><td>Plava zona, preko 350 kWh<small>17,33 din/kWh</small></td><td class="r dim">{din(CURKA*PLA)}</td></tr>
</table>
<div class="note" style="margin-top:30px">Decembar = grejalice, bojler, lampice. Mnogi tad pređu u plavu zonu, pa je svaki kWh skuplji 46%.</div>""",
    "EPS cene (BlokVolt, 1.12.2026); zahtev EPS 30.11.2026, AERS bez odluke (srpske.rs, 8.12.2026). Obračun STANOLOGIJA: 17,33 ÷ 11,90 = 1,46.",
    alt=f"Ista ćurka od 8 kWh: u zelenoj zoni oko {din(CURKA*ZEL)}; ako EPS dobije traženo poskupljenje od 21,8 odsto oko {din(CURKA*NOVA)}; u plavoj zoni, preko 350 kWh mesečno, oko {din(CURKA*PLA)}. U decembru mnogi pređu u plavu zonu, gde je kWh skuplji 46 odsto. Obračun STANOLOGIJA.")

# 5 VENTILATOR
add("""<div class="kick">Piše na energetskoj nalepnici</div><h2>Uključi<br><span class="gold">ventilator</span></h2>
<div class="duo">
<div class="c"><div class="n">Rerna klase A<br>65 l</div><div class="g">0,86 → 0,78</div><div class="t">kWh po ciklusu · −9%</div></div>
<div class="c h"><div class="n">Primer nalepnice<br>71 l</div><div class="g">0,87 → 0,69</div><div class="t">kWh po ciklusu · −21%</div></div>
</div>
<div class="card" style="font-size:31px"><b>Pravilo iz kuhinje:</b>sa ventilatorom isto jelo na oko 20 °C nižoj temperaturi.</div>""",
    "Informacioni list rerne UPV659BV1 (Nitom.rs); primer nalepnice Siemens/BSH Srbija; Kurir Biznis (1.8.2026). Obračun STANOLOGIJA: 0,78 ÷ 0,86; 0,69 ÷ 0,87.",
    alt="Energetska nalepnica, potrošnja po standardnom ciklusu: rerna klase A od 65 litara 0,86 kWh standardno i 0,78 kWh sa ventilatorom, 9 odsto manje; primer nalepnice za rernu od 71 litar 0,87 i 0,69 kWh, 21 odsto manje. Sa ventilatorom se isto jelo peče na oko 20 °C nižoj temperaturi.")

# 6 VRATA
add("""<div class="kick">Najskuplja navika</div><h2>„Samo da<br>proverim”</h2>
<div class="big" style="margin-top:40px">do −20 °C</div>
<div class="lead" style="margin-top:10px">svaki put kad otvoriš vrata rerne (15–20 °C)</div>
<div class="card" style="font-size:31px"><b>Do 20% toplote</b>izađe pri jednom otvaranju. Rerna onda mora ponovo da dogreje. Gledaj kroz staklo, upali sijalicu.</div>""",
    "Kurir Biznis (1.8.2026): pad 15-20 °C; ČEZ (4.2.2022): do 20% toplote; EK i Gorenje: ne otvarati vrata tokom pečenja.")

# 7 PRAVILA
add("""<div class="kick">Za praznični ručak</div><h2>4 pravila<br>bez žrtve ukusa</h2>
<div style="margin-top:30px">
<div class="li">Zagrevaj praznu rernu <b>samo kad recept traži</b>.</div>
<div class="li"><b>Isključi 10 minuta pre kraja</b> dužeg pečenja: toplota u rerni dovrši posao.</div>
<div class="li">Peci <b>više jela odjednom</b>: krompir uz meso, kolač odmah posle, dok je rerna vruća.</div>
<div class="li"><b>Piroliza</b> (samočišćenje) radi na 450–500 °C do 2 sata. Ne pre ručka.</div>
</div>""",
    "Evropska komisija, Domestic ovens (saveti); uputstvo Gorenje (SR); informacioni list rerne (Nitom.rs); Kurir Biznis (1.8.2026).")

# 8 CTA
add(f"""<div style="margin-top:110px"><div class="kick">Ista ćurka, ista rerna</div>
<h1 style="font-size:96px">{n(CURKA*ZEL)} ili<br><span class="gold">{din(CURKA*PLA)}</span></h1>
<div class="lead">Pošalji ovo onome ko kod vas peče za praznike i otvara rernu svakih 10 minuta.</div>
<div class="tag">Prati @stanologija · sutra: koliko košta uknjižba</div></div>""",
    "Obračun STANOLOGIJA: 8 kWh × 11,90 (zelena) vs × 17,33 din/kWh (plava).",
    alt=f"Ista ćurka, ista rerna: {n(CURKA*ZEL)} ili {din(CURKA*PLA)}, zavisno od zone. Pošalji ovo onome ko kod vas peče za praznike i otvara rernu svakih 10 minuta. Prati @stanologija, sutra: koliko košta uknjižba stana.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
print(EU, EU*ZEL, PILE*ZEL, PILE*PLA, CURKA*ZEL, CURKA*NOVA, CURKA*PLA, MAX*ZEL, 0.78/0.86, 0.69/0.87, PLA/ZEL)
