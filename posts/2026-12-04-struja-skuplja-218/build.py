import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# EPS zahtev AERS-u (podnet 30.11.2026, javno 2.12.2026): prosečna cena za domaćinstva +21,8% (AERS za N1, preneli Srpske novine 3.12.2026, Srpski ugao 2.12.2026).
P = 0.218
RACUNI = [3000, 4000, 6000, 10000]          # ilustrativni mesečni računi (4.000 din = primer Radojke Nikolić, N1)
# EPS cene po kWh SA naknadama, akcizom i PDV-om, cenovnik od 1.10.2025 (BlokVolt, tarife EPS, ažurirano 1.12.2026) - iste kao u objavi 1.12.2026.
ZEL, PLA = 11.90, 17.33
JES = 300 * ZEL                              # 3.570 din
ZIM = 350 * ZEL + 100 * PLA                  # 5.898 din

def n(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def din(x): return n(x) + " din"

SRC = "Izvori: AERS za N1 (preneli Srpske novine, 3.12.2026; Srpski ugao, 2.12.2026); Bloomberg Adria, 2–3.12.2026."
SCEN = "Obračun STANOLOGIJA: račun × 1,218. Scenario: ceo iznos raste 21,8%. Mrežne naknade nisu deo zahteva, pa stvarni rast može biti manji."
CEN = "Cene EPS sa naknadama, akcizom i PDV-om (cenovnik od 1.10.2025; BlokVolt, 1.12.2026). Obračun STANOLOGIJA: kWh × cena × 1,218. Samo kWh, bez fiksnih stavki računa."

EXTRA = """
.tbl{margin-top:40px;width:100%;border-collapse:collapse;font-size:35px}
.tbl td{padding:20px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:52px;white-space:nowrap;padding-left:20px;color:var(--gold)}
.tbl td.r.dim{color:var(--muted)}
.tbl th{font-size:22px;color:var(--muted);font-weight:600;text-align:right;letter-spacing:2px;padding-bottom:6px}
.tbl th:first-child{text-align:left}
.tbl small{display:block;font-size:25px;color:var(--muted);margin-top:4px}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:84px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
.step{display:flex;gap:30px;align-items:flex-start;padding:20px 0;border-bottom:1px solid #2A4562}
.step .d{font-family:Oswald;font-weight:600;font-size:40px;color:var(--gold);width:230px;flex-shrink:0;line-height:1.2}
.step .t{font-size:31px;line-height:1.4}
.step .t small{display:block;font-size:24px;color:var(--muted);margin-top:4px}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add("""<div style="margin-top:120px"><div class="kick">Srbija · EPS · zahtev od 30.11.</div>
<h1>Struja skuplja<br><span class="gold">21,8%?</span></h1>
<div class="lead">EPS traži od Agencije za energetiku da struja za domaćinstva poskupi 21,8%. Koliko bi ti porastao račun, i od kada.</div>
<div class="tag">Prevuci →</div></div>""")

# 2 STA JE TRAZENO
add("""<div class="kick">Šta je traženo</div><h2>Zahtev je kod<br>Agencije za energetiku</h2>
<div class="duo">
<div class="c h"><div class="n">Domaćinstva</div><div class="g">+21,8%</div><div class="t">prosečna cena na garantovanom snabdevanju</div></div>
<div class="c"><div class="n">Svi kupci na garantovanom</div><div class="g">+22,2%</div><div class="t">domaćinstva i mali kupci zajedno</div></div>
</div>
<div class="card" style="font-size:31px"><b>+41,7 mlrd din</b>godišnje više prihoda za EPS, ako AERS odobri ceo zahtev.</div>""",
    SRC + " Zahtev podnet 30.11.2026, javno potvrđen 2.12.2026.",
    alt="Slajd 2/9, STANOLOGIJA. Naslov: Zahtev je kod Agencije za energetiku. Dve kartice: domaćinstva plus 21,8 odsto, prosečna cena na garantovanom snabdevanju; svi kupci na garantovanom snabdevanju, domaćinstva i mali kupci zajedno, plus 22,2 odsto. Kartica: plus 41,7 milijardi dinara godišnje više prihoda za EPS ako AERS odobri ceo zahtev. Izvori: AERS za N1, preneli Srpske novine 3.12.2026 i Srpski ugao 2.12.2026; Bloomberg Adria. Zahtev podnet 30.11.2026, javno potvrđen 2.12.2026.")

# 3 TVOJ RACUN
rows = "".join(f'<tr><td>{din(r)}</td><td class="r dim">{din(r*(1+P))}</td><td class="r">+{din(r*P)}</td></tr>' for r in RACUNI)
add(f"""<div class="kick">Tvoj račun, mesečno</div><h2>Koliko bi ti<br>račun porastao</h2>
<table class="tbl"><tr><th>SADA</th><th>+21,8%</th><th>RAZLIKA</th></tr>{rows}</table>
<div class="note" style="margin-top:30px">Najjednostavnije: poslednji račun × <span class="gold">0,218</span> = koliko bi ti račun porastao. To je gornja granica.</div>""",
    SCEN,
    alt="Slajd 3/9, STANOLOGIJA. Naslov: Koliko bi ti račun porastao, mesečno. Tabela, sadašnji račun, račun uvećan 21,8 odsto i razlika: 3.000 dinara postaje 3.654, plus 654; 4.000 postaje 4.872, plus 872; 6.000 postaje 7.308, plus 1.308; 10.000 postaje 12.180, plus 2.180 dinara. Savet: poslednji račun puta 0,218 je koliko bi porastao, to je gornja granica. Obračun STANOLOGIJA: scenario u kome ceo iznos raste 21,8 odsto; mrežne naknade nisu deo zahteva, pa stvarni rast može biti manji.")

# 4 PRIMER STAN
add(f"""<div class="kick">Primer: isti stan, dva meseca</div><h2>Zimi poskupljenje<br><span class="gold">boli više</span></h2>
<table class="tbl">
<tr><td>Jesen: 300 kWh<small>sve u zelenoj zoni</small></td><td class="r dim">{din(JES)}</td><td class="r">+{din(JES*P)}</td></tr>
<tr><td>Zima: 450 kWh<small>350 zelena + 100 plava</small></td><td class="r dim">{din(ZIM)}</td><td class="r">+{din(ZIM*P)}</td></tr>
</table>
<div class="card" style="font-size:31px"><b>{n(ZEL*(1+P),2)} din</b>bi koštao kWh u zelenoj zoni umesto {n(ZEL,2)}. U plavoj: {n(PLA*(1+P),2)} umesto {n(PLA,2)} din.</div>""",
    CEN + " Potrošnja 300 i 450 kWh je primer.",
    alt=f"Slajd 4/9, STANOLOGIJA. Naslov: Zimi poskupljenje boli više. Primer istog stana: jesen, 300 kWh, sve u zelenoj zoni, račun za kWh {din(JES)}, uz poskupljenje plus {din(JES*P)}; zima, 450 kWh, od toga 350 u zelenoj i 100 u plavoj zoni, {din(ZIM)}, plus {din(ZIM*P)}. Kartica: kWh u zelenoj zoni bi koštao {n(ZEL*(1+P),2)} dinara umesto {n(ZEL,2)}, u plavoj {n(PLA*(1+P),2)} umesto {n(PLA,2)}. Cene EPS sa naknadama, akcizom i PDV-om, cenovnik od 1.10.2025, preko BlokVolt. Obračun STANOLOGIJA, samo kWh bez fiksnih stavki; potrošnja je primer.")

# 5 ZASTO
add("""<div class="kick">Zašto EPS traži</div><h2>Struju prodaje<br>ispod cene koštanja</h2>
<div class="duo">
<div class="c"><div class="n">Građani plaćaju<br>u proseku</div><div class="g">52,3 €</div><div class="t">po MWh</div></div>
<div class="c h"><div class="n">Proizvodnja<br>košta EPS</div><div class="g">~70 €</div><div class="t">po MWh u 2026.</div></div>
</div>
<div class="li" style="margin-top:30px">Malo vode u Dunavu: Đerdap proizveo manje, <b>15–20%</b> struje kupljeno na tržištu po <b>300+ €/MWh</b></div>
<div class="li">Taksa na CO2: oko <b>100 miliona €</b> godišnje</div>""",
    "Izvor: navodi EPS-a, preneli Srpske novine (3.12.2026) i Srpski ugao (2.12.2026). Ovo su tvrdnje EPS-a, ne nezavisna procena.",
    alt="Slajd 5/9, STANOLOGIJA. Naslov: Struju prodaje ispod cene koštanja. Dve kartice: građani plaćaju u proseku 52,3 evra po megavat-satu; proizvodnja EPS košta oko 70 evra po megavat-satu u 2026. Stavke: malo vode u Dunavu, Đerdap proizveo manje, 15 do 20 odsto struje kupljeno na tržištu po više od 300 evra po megavat-satu; taksa na CO2 oko 100 miliona evra godišnje. Izvor: navodi EPS-a, preneli Srpske novine 3.12.2026 i Srpski ugao 2.12.2026. Ovo su tvrdnje EPS-a, ne nezavisna procena.")

# 6 KADA
add("""<div class="kick">Kada bi važilo</div><h2>Ne odmah.<br>Evo redosleda</h2>
<div style="margin-top:36px">
<div class="step"><div class="d">30. nov.</div><div class="t">EPS predao zahtev AERS-u</div></div>
<div class="step"><div class="d">30–60 dana</div><div class="t">AERS odlučuje<small>60 dana ako traži dopunu ili odbije saglasnost</small></div></div>
<div class="step"><div class="d">Sl. glasnik</div><div class="t">Objava saglasnosti, ako je bude</div></div>
<div class="step"><div class="d">30 dana</div><div class="t">EPS mora da obavesti kupce pre primene</div></div>
</div>
<div class="card" style="font-size:31px"><b>Najranije: 2027.</b>Datum primene još nije objavljen.</div>""",
    "Izvori: Srpske novine (3.12.2026, N1, Tanjug); Srpski ugao (2.12.2026). „Najranije 2027.” je procena STANOLOGIJA: 30 dana obaveštenja posle saglasnosti.",
    alt="Slajd 6/9, STANOLOGIJA. Naslov: Ne odmah, evo redosleda. Koraci: 30. novembra EPS predao zahtev AERS-u; AERS odlučuje u roku od 30 do 60 dana, 60 ako traži dopunu ili odbije saglasnost; objava saglasnosti u Službenom glasniku, ako je bude; EPS mora da obavesti kupce 30 dana pre primene. Kartica: najranije 2027, datum primene još nije objavljen. Izvori: Srpske novine 3.12.2026, Srpski ugao 2.12.2026. Najranije 2027 je procena STANOLOGIJA zbog 30 dana obaveštenja posle saglasnosti.")

# 7 MOZE I BEZ
add("""<div class="kick">Nije gotova stvar</div><h2>Može i manje,<br>ili <span class="gold">nimalo</span></h2>
<div class="card" style="font-size:31px;padding:30px 40px"><b style="font-size:54px">127 miliona €</b>EPS je od Vlade tražio 15 mlrd din iz budžetske rezerve. Ako ih dobije, povlači zahtev za poskupljenje.</div>
<div class="card" style="font-size:31px;padding:30px 40px"><b style="font-size:54px">Manje od 21,8%?</b>Stručnjaci očekuju da AERS ne odobri ceo procenat. Plan iz aranžmana sa MMF-om bio je do 5%.</div>
<div class="note">Poslednje poskupljenje: <span class="gold">1. oktobar 2025, +6,6%</span>.</div>""",
    "Izvori: Srpske novine (3.12.2026; pismo predsednika NO EPS-a Vladi; S. Đogović); Bloomberg Adria (3.12.2026; procena da AERS verovatno neće odobriti ceo zahtev).",
    alt="Slajd 7/9, STANOLOGIJA. Naslov: Može i manje, ili nimalo. Kartica: 127 miliona evra, EPS je od Vlade tražio 15 milijardi dinara iz budžetske rezerve; ako ih dobije, povlači zahtev za poskupljenje. Kartica: manje od 21,8 odsto? Stručnjaci očekuju da AERS ne odobri ceo procenat; plan iz aranžmana sa MMF-om bio je do 5 odsto. Poslednje poskupljenje: 1. oktobar 2025, plus 6,6 odsto. Izvori: Srpske novine 3.12.2026, Bloomberg Adria 3.12.2026.")

# 8 STA MOZES
add(f"""<div class="kick">Šta možeš već sada</div><h2>Svaki kWh u zelenoj<br>je jeftiniji kWh</h2>
<div style="margin-top:30px">
<div class="li">Drži mesečnu potrošnju do <b>350 kWh</b>: iznad toga kWh je <b>1,5×</b> skuplji (plava zona)</div>
<div class="li">Dvotarifno brojilo: noću kWh <b>4,15</b> umesto <b>13,45 din</b>. Bojler i veš mašinu prebaci na noć</div>
<div class="li">Bojler na <b>55–60 °C</b>: na 75 °C isti pun bojler troši oko <b>30% više</b> struje</div>
<div class="li">Grejalica od 2 kW, 4 sata dnevno = <b>240 kWh</b> mesečno, dve trećine zelene zone</div>
</div>""",
    "Cene EPS sa naknadama, akcizom i PDV-om (BlokVolt, 1.12.2026); zone i grejalica: STANOLOGIJA 19.11.2026; bojler: STANOLOGIJA 1.12.2026 (obračun).",
    alt="Slajd 8/9, STANOLOGIJA. Naslov: Svaki kWh u zelenoj je jeftiniji kWh. Saveti: drži mesečnu potrošnju do 350 kilovat-sati, iznad toga je kilovat-sat 1,5 puta skuplji, plava zona; dvotarifno brojilo, noću kilovat-sat 4,15 umesto 13,45 dinara, bojler i veš mašinu prebaci na noć; bojler na 55 do 60 stepeni, na 75 stepeni isti pun bojler troši oko 30 odsto više struje; grejalica od 2 kilovata, 4 sata dnevno, je 240 kilovat-sati mesečno, dve trećine zelene zone. Cene EPS sa naknadama, akcizom i PDV-om, BlokVolt 1.12.2026.")

# 9 CTA
add("""<div style="margin-top:150px"><div class="kick">Pre nego što stigne račun</div>
<h1 style="font-size:92px">Pošalji ovo<br><span class="gold">onome ko plaća<br>struju</span></h1>
<div class="lead">Roditeljima, cimeru, ukućanima. Neka znaju šta je traženo, šta nije odlučeno i kako da ostanu u zelenoj zoni.</div>
<div class="tag">Prati @stanologija · sutra: rekordi gradnje ex-YU</div></div>""")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, os.environ.get("SHEET", os.path.join(HERE, "..", "..", "..", "sheet.jpg")))
