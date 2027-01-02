import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 2.1.2027):
# EPS cenovnik garantovanog snabdevanja od 1.10.2025, din/kWh BEZ akcize, PDV-a i naknada (N1, 19.8.2026):
#   zelena (do 350 kWh) JT 8,4119 / VT 9,6136 / NT 2,4034; plava JT 12,6178 / VT 14,4203 / NT 3,6051;
#   crvena (iznad 1.200 kWh) JT 25,2356 / VT 28,8407 / NT 7,2102. NT 8 h: BG 00-08, Vojvodina 23-07, centralna Srbija 22-06.
# Granica crvene zone spuštena sa 1.600 na 1.200 kWh od 1.10.2025 (Kurir, 11.11.2025; N1 19.8.2026).
# Zona se određuje po ukupnoj potrošnji VT+NT, a odnos VT/NT se zadržava u svakoj zoni (EPS preko Biznis.rs, 11.10.2022).
# Sa naknadama, akcizom 7,5% i PDV 20% (BlokVolt, 1.12.2026): zelena JT 11,90 / VT 13,45 / NT 4,15; plava JT 17,33.
# Obračun STANOLOGIJA za ostale: (cena + 0,813 din naknade) × 1,075 × 1,2; reprodukuje BlokVolt vrednosti (plava JT = 17,33).
#   -> plava VT 19,65 / NT 5,70; crvena JT 33,60 / VT 38,25 / NT 10,35.
# Efikasnost: električni grejač / TA COP 1,0 (Bosch Srbija, "Grejanje klimom"; Novosti 15.2.2026: 1 kWh struje = 1 kWh toplote);
#   klima 3-5 kWh toplote po kWh (Kurir 10.1.2026), 3-4 (Novosti 15.2.2026); efikasnost opada kad je spolja hladnije (Bosch).
#   Klasa A+ grejanje (prosečna klima) SCOP >= 4,00 (Delegirana uredba EU 626/2011, Prilog II).
#   Inverter ~12.000 BTU: 1,1-1,2 kWh/h na -5 do 0 °C, ~1,3 kWh/h na -10 do -5 °C (Kurir 10.1.2026, serviseri).
# Potreba za toplotom: stan 60 m², 20 °C, 180 dana, 16 h dnevno ≈ 9.000 kWh (B92 preko Kurir, 11.11.2025) -> 1.500 kWh/mes.
# TA 3 kW, 2 h dnevno mesec dana ≈ 180 kWh; dva sata dopune danju ≈ +40% godišnjeg troška (Kurir 24.10.2026 i 11.11.2025).
# AERS 24.12.2026 produžio metodologiju za cenu do 31.12.2028 (Kurir 29.12.2026, B92 28.12.2026); zahtev EPS bez objavljene odluke.
k = 1.075 * 1.2
c = 11.90 - k * 8.4119
P = {'z': (8.4119, 9.6136, 2.4034), 'p': (12.6178, 14.4203, 3.6051), 'c': (25.2356, 28.8407, 7.2102)}
T = {z: tuple(round(k * x + c, 2) for x in v) for z, v in P.items()}

def bill(vt, nt, tar):
    tot = vt + nt; rem = tot; s = 0
    for z, l in (('z', 350), ('p', 850), ('c', 1e9)):
        q = min(rem, l); rem -= q
        s += q * T[z][0] if tar == 'jt' else q * (vt / tot) * T[z][1] + q * (nt / tot) * T[z][2]
        if rem <= 0: break
    return s

BASE, HEAT = 300, 1500          # pretpostavka: ostala potrošnja 300 kWh; grejanje 60 m² 1.500 kWh toplote mesečno
TA = bill(BASE, HEAT, 'dt')     # TA puni samo noću, ostalo VT
KL = {cop: bill(BASE + HEAT / cop, 0, 'jt') for cop in (4, 3, 2.5, 2)}

def n(x, d=0):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def r100(x): return round(x / 100) * 100

def rbars(rows, maxv, unit=" din"):
    out = ""
    for lab, v, on in rows:
        w = int(380 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{n(v)}{unit}</div></div>'
    return out

EXTRA = """
h1{line-height:1.08}h2{line-height:1.16}
.row{margin:0 0 26px}
.lab{width:380px;min-width:380px;flex-shrink:0;font-size:31px;line-height:1.2}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:58px}.val{font-size:40px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:22px 36px;margin-top:22px;font-size:30px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:46px;color:var(--gold);display:block}
.chk{font-size:31px;line-height:1.42;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
table.t{width:100%;border-collapse:collapse;margin-top:30px;font-size:30px}
table.t th{font-family:Oswald;font-weight:600;font-size:24px;line-height:1.2;text-align:left;color:var(--muted);padding:10px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:16px 8px;border-bottom:1px solid #2A4562;line-height:1.25}
table.t td.v{font-family:Oswald;font-weight:600;font-size:40px;color:var(--gold);white-space:nowrap}
table.t td.m{font-family:Oswald;font-weight:600;font-size:40px;color:var(--cream);white-space:nowrap}
"""
CEN = "EPS cenovnik od 1.10.2025 (N1, 19.8.2026), sa naknadama, akcizom i PDV (BlokVolt 1.12.2026; plava NT i crvena: obračun STANOLOGIJA)."
N = 9
d = Deck(n=N); add = d.add

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Grejanje · struja · 2027.</div>
<h1>Klima ili TA peć:<br><span class="gold">šta je jeftinije?</span></h1>
<div class="lead">TA peć troši jeftinu noćnu struju. Klima troši 3–4 puta manje struje. Pobednika odlučuje jedan broj sa računa: 1.200 kWh.</div>
<div class="tag">Prevuci →</div></div>""",
    "Obračun STANOLOGIJA prema cenama EPS (cenovnik od 1.10.2025) i zonama potrošnje.",
    alt="Naslovni slajd, STANOLOGIJA: Klima ili TA peć, šta je jeftinije? TA peć troši jeftinu noćnu struju, klima troši tri do četiri puta manje struje. Pobednika odlučuje granica od 1.200 kWh na računu za struju. Obračun STANOLOGIJA prema cenama EPS.")

# 2 KAKO RADE
add("""<div class="kick">Dve različite mašine</div><h2>Ista struja,<br><span class="gold">različita toplota</span></h2>
<div class="def"><b>TA peć: 1 → 1</b>1 kWh struje = 1 kWh toplote. Puni se noću, 8 sati niže tarife (Beograd 00–08, Vojvodina 23–07, centralna Srbija 22–06).</div>
<div class="def"><b>Klima: 1 → 3 do 5</b>Toplotu „izvlači” iz spoljnog vazduha. Klasa A+ za grejanje znači sezonski prosek (SCOP) od najmanje 4.</div>
<div class="note">Kvaka: što je napolju hladnije, klima daje manje toplote po kWh.</div>""",
    "Izvori: Bosch Srbija, Grejanje klimom; Novosti, 15.2.2026; Kurir, 10.1.2026; Delegirana uredba (EU) 626/2011, Prilog II; N1, 19.8.2026 (termini NT).",
    alt="Slajd 2/9, STANOLOGIJA. TA peć: 1 kWh struje daje 1 kWh toplote, puni se noću tokom 8 sati niže tarife (Beograd od ponoći do 8, Vojvodina od 23 do 7, centralna Srbija od 22 do 6). Klima: 1 kWh struje daje 3 do 5 kWh toplote jer toplotu izvlači iz spoljnog vazduha; klasa A+ za grejanje znači sezonski prosek SCOP od najmanje 4. Kvaka: što je napolju hladnije, klima daje manje toplote po kWh. Izvori: Bosch Srbija, Novosti, Kurir, Uredba EU 626/2011, N1.")

# 3 CENA 1 kWh TOPLOTE
add(f"""<div class="kick">Cena 1 kWh toplote · sa PDV</div><h2>Po kilovatu toplote<br><span class="gold">klima je jeftinija</span></h2>
<table class="t"><tr><th>Zona</th><th>TA peć<br>noćna tarifa</th><th>Klima SCOP 4<br>jednotarifno</th></tr>
<tr><td>Zelena<br><small>do 350 kWh</small></td><td class="m">{n(T['z'][2],2)} din</td><td class="v">{n(T['z'][0]/4,2)} din</td></tr>
<tr><td>Plava<br><small>351–1.200 kWh</small></td><td class="m">{n(T['p'][2],2)} din</td><td class="v">{n(T['p'][0]/4,2)} din</td></tr>
<tr><td>Crvena<br><small>iznad 1.200 kWh</small></td><td class="m">{n(T['c'][2],2)} din</td><td class="v">{n(T['c'][0]/4,2)} din</td></tr></table>
<div class="note">Noćni kWh je skoro 3× jeftiniji od dnevnog, ali klima od istog kWh napravi 4 puta više toplote.</div>""",
    "Obračun STANOLOGIJA: TA = cena NT; klima = jednotarifna cena ÷ 4. " + CEN,
    alt="Slajd 3/9, STANOLOGIJA. Tabela, cena jednog kWh toplote sa PDV-om. Zelena zona do 350 kWh: TA peć na noćnoj tarifi 4,15 dinara, klima sa SCOP 4 na jednotarifnom brojilu 2,98 dinara. Plava zona od 351 do 1.200 kWh: TA 5,70, klima 4,33 dinara. Crvena zona iznad 1.200 kWh: TA 10,35, klima 8,40 dinara. Noćni kWh je skoro tri puta jeftiniji od dnevnog, ali klima od istog kWh napravi četiri puta više toplote. Obračun STANOLOGIJA prema EPS cenovniku od 1.10.2025 i cenama sa naknadama, akcizom i PDV-om.")

# 4 GRANICA
add("""<div class="kick">Granica isplativosti</div><h2>Klima pobeđuje<br><span class="gold">dok je COP iznad 2,9</span></h2>
<div class="def"><b>11,90 ÷ 4,15 = 2,87</b>Dnevni kWh (zelena zona) je 2,87 puta skuplji od noćnog. Dok klima od 1 kWh daje više od 2,87 kWh toplote, jeftinija je od TA peći po kilovatu.</div>
<div class="def"><b>Po jakom mrazu</b>inverter klima od 12.000 BTU troši oko 1,1–1,2 kWh na sat na −5 do 0 °C, a oko 1,3 kWh na −10 do −5 °C (serviseri, Kurir).</div>
<div class="note">Na minus 10 klima i dalje greje, ali sa manje „viška”. Tada je po kilovatu blizu TA peći na noćnoj tarifi.</div>""",
    "Obračun STANOLOGIJA: 11,90 ÷ 4,15. Izvori: BlokVolt, 1.12.2026; Kurir, 10.1.2026; Bosch Srbija (efikasnost opada sa razlikom temperatura).",
    alt="Slajd 4/9, STANOLOGIJA. Granica isplativosti: dnevni kWh u zelenoj zoni, 11,90 dinara, je 2,87 puta skuplji od noćnog, 4,15 dinara. Dok klima od 1 kWh struje daje više od 2,87 kWh toplote, jeftinija je od TA peći po kilovatu. Po jakom mrazu inverter klima od 12.000 BTU troši oko 1,1 do 1,2 kWh na sat na temperaturi od minus 5 do 0 stepeni, i oko 1,3 kWh na minus 10 do minus 5 (serviseri, Kurir). Na minus 10 klima i dalje greje, ali je po kilovatu blizu TA peći na noćnoj tarifi. Obračun STANOLOGIJA.")

# 5 ZAMKA ZONA
add(f"""<div class="kick">Zamka: zone</div><h2>TA peć te gura<br><span class="gold">u crvenu zonu</span></h2>
<table class="t"><tr><th>Stan 60 m², mesec grejanja</th><th>TA peć</th><th>Klima SCOP 4</th></tr>
<tr><td>Toplota za stan</td><td class="m">1.500</td><td class="m">1.500</td></tr>
<tr><td>Struja za grejanje</td><td class="m">1.500</td><td class="v">375</td></tr>
<tr><td>+ ostalo u stanu</td><td class="m">300</td><td class="m">300</td></tr>
<tr><td>Ukupno, kWh</td><td class="m" style="color:#E07A5F">1.800</td><td class="v">675</td></tr></table>
<div class="note">Iznad 1.200 kWh sve preko granice ide po crvenoj ceni, i noćni i dnevni kWh. Zona se računa na ukupnu potrošnju, VT + NT zajedno.</div>""",
    "Obračun STANOLOGIJA: 9.000 kWh toplote za 60 m² i 180 dana (B92 preko Kurir, 11.11.2025) ÷ 6 = 1.500 kWh/mes; ostala potrošnja 300 kWh je pretpostavka. Crvena zona od 1.200 kWh od 1.10.2025; zona za VT+NT zajedno (EPS).",
    alt="Slajd 5/9, STANOLOGIJA. Tabela za stan od 60 kvadrata u jednom mesecu grejanja. Potrebna toplota 1.500 kWh u oba slučaja. TA peć za to troši 1.500 kWh struje, klima sa SCOP 4 troši 375 kWh. Uz pretpostavljenih 300 kWh ostale potrošnje, ukupno je 1.800 kWh sa TA peći, što je iznad granice crvene zone od 1.200 kWh, a 675 kWh sa klimom, što je plava zona. Zona se računa na ukupnu potrošnju više i niže tarife zajedno. Obračun STANOLOGIJA; potreba za toplotom 9.000 kWh po sezoni za 60 kvadrata prema B92, preko Kurira.")

# 6 MESEČNI RAČUN
rows = [("TA peć, sve noću<small>1.800 kWh, dvotarifno</small>", TA, False),
        ("Klima COP 2<small>jak mraz, 1.050 kWh</small>", KL[2], True),
        ("Klima COP 3<small>800 kWh</small>", KL[3], True),
        ("Klima SCOP 4<small>A+, 675 kWh</small>", KL[4], True)]
add(f"""<div class="kick">Obračun · stan 60 m² · mesec</div><h2>Račun za kWh:<br><span class="gold">{n(r100(TA))} vs {n(r100(KL[4]))} din</span></h2>
<div style="margin-top:34px">{rbars(rows, TA)}</div>
<div class="note">I kad mraz obori klimu na COP 2, račun je malo niži nego sa TA peći, jer TA gura potrošnju u crvenu zonu. Samo kWh, bez obračunske snage.</div>""",
    "Obračun STANOLOGIJA: zone 350 / 1.200 kWh, odnos VT/NT zadržan po zoni; TA puni samo u NT, ostalih 300 kWh u VT; klima na jednotarifnom brojilu. " + CEN,
    alt=f"Slajd 6/9, STANOLOGIJA. Grafikon: mesečni račun za kilovat-sate kada se greje stan od 60 kvadrata, uz 300 kWh ostale potrošnje. TA peć koja se puni samo noću, 1.800 kWh na dvotarifnom brojilu: oko {n(TA)} dinara, najviše. Klima sa COP 2 po jakom mrazu, 1.050 kWh: oko {n(KL[2])} dinara. Klima sa COP 3, 800 kWh: oko {n(KL[3])} dinara. Klima klase A+ sa SCOP 4, 675 kWh: oko {n(KL[4])} dinara, najmanje. I na COP 2 klima je malo jeftinija jer TA gura potrošnju u crvenu zonu. Obračun STANOLOGIJA, samo kilovat-sati bez obračunske snage, prema EPS cenovniku od 1.10.2025 sa naknadama, akcizom i PDV-om.")

# 7 KAD TA IMA SMISLA
add("""<div class="kick">Kad TA peć ima smisla</div><h2>Jedna soba,<br><span class="gold">samo noću</span></h2>
<table class="t"><tr><th>TA 3 kW · 2 h dnevno · 30 dana</th><th>kWh</th><th>Zelena zona</th></tr>
<tr><td>Puni se noću (NT)</td><td class="m">180</td><td class="v">747 din</td></tr>
<tr><td>Puni se danju (VT)</td><td class="m">180</td><td class="m">2.421 din</td></tr></table>
<div class="note">Dogrevanje jedne sobe, dok si ukupno ispod 350 kWh: TA na noćnoj tarifi je jeftina. Dva sata dopune danju dižu godišnji trošak TA grejanja za oko 40% (Kurir).</div>""",
    "Obračun STANOLOGIJA: 3 kW × 2 h × 30 dana = 180 kWh (isti primer: Kurir, 24.10.2026) × 4,15 / 13,45 din. Dopuna +40%: Kurir, 11.11.2025.",
    alt="Slajd 7/9, STANOLOGIJA. Tabela: TA peć od 3 kW, dva sata dnevno tokom 30 dana, troši 180 kWh. Ako se puni noću po nižoj tarifi, u zelenoj zoni to je 747 dinara; ako se puni danju po višoj tarifi, 2.421 dinar. Za dogrevanje jedne sobe, dok je ukupna potrošnja ispod 350 kWh, TA peć na noćnoj tarifi je jeftina. Dva sata dopune danju dižu godišnji trošak TA grejanja za oko 40 odsto (Kurir). Obračun STANOLOGIJA.")

# 8 ZAKLJUČAK
add("""<div class="kick">Zaključak</div><h2>Ko pobeđuje<br><span class="gold">u tvom stanu</span></h2>
<div class="chk"><b>Greješ ceo stan strujom?</b> Inverter klima A+ ili bolja: manje kWh, niža zona.</div>
<div class="chk"><b>Već imaš TA peć?</b> Puni je samo u nižoj tarifi, nikad danju.</div>
<div class="chk"><b>Prati ukupnu potrošnju:</b> 350 i 1.200 kWh su granice koje menjaju cenu svakog kWh.</div>
<div class="chk"><b>Mraz ispod −10 °C:</b> klima slabi, tada je TA noću dobar saveznik.</div>
<div class="note">Mišljenje STANOLOGIJA na osnovu obračuna. Nova cena struje: zahtev EPS još bez objavljene odluke AERS; metodologija za cenu produžena do kraja 2028.</div>""",
    "Izvori kao na slajdovima 2–7; AERS, odluka 24.12.2026 (Kurir 29.12.2026, B92 28.12.2026).",
    alt="Slajd 8/9, STANOLOGIJA. Ko pobeđuje: ako greješ ceo stan strujom, inverter klima klase A+ ili bolja troši manje kWh i drži te u nižoj zoni. Ako već imaš TA peć, puni je samo u nižoj tarifi, nikad danju. Prati ukupnu potrošnju, jer su 350 i 1.200 kWh granice koje menjaju cenu svakog kWh. Po mrazu ispod minus 10 klima slabi, pa je TA noću dobar saveznik. Mišljenje STANOLOGIJA na osnovu obračuna. Zahtev EPS za novu cenu još nema objavljenu odluku AERS, a metodologija za cenu produžena je do kraja 2028.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Grejanje · 2027.</div>
<h1 style="font-size:100px">Jeftin kWh<br><span class="gold">nije jeftina toplota.</span></h1>
<div class="lead">Pošalji ovo nekome ko greje ceo stan TA pećima.</div>
<div class="tag">Prati @stanologija · sutra: šta mora da piše u ugovoru o zakupu stana</div></div>""",
    "Izvori: EPS cenovnik (N1 19.8.2026, BlokVolt 1.12.2026), Uredba EU 626/2011, Bosch Srbija, Kurir (2025–2026), Novosti (2026), AERS (dec. 2026).",
    alt="Jeftin kWh nije jeftina toplota. Pošalji ovo nekome ko greje ceo stan TA pećima. Prati @stanologija, sutra: šta mora da piše u ugovoru o zakupu stana. Izvori: EPS cenovnik preko N1 i BlokVolt, Uredba EU 626/2011, Bosch Srbija, Kurir, Novosti, AERS.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
