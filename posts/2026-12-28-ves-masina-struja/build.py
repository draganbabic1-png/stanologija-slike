import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 28.12.2026):
# B = Beko CM 9102 BMG (9 kg), uputstvo, "Programme and Consumption Table" (documents.beko.com, Beko 2023):
#   Pamuk 90 °C 2,75 kWh / 60 °C 2,00 / 40 °C 1,10; Eko 40-60: 9 kg 0,690 kWh, 55 l, 3:48 h; 4,5 kg 0,490, 2:53; 2,5 kg 0,320;
#   Pamuk 20 °C 9 kg 0,750 kWh, 3:40; Pamuk 60 °C 9 kg 2,000 kWh, 3:40 h. "Values for programs other than Eco 40-60 are indicative only."
#   Eko 40-60 = test program po EU 2019/2014 i EN 60456:2016/A11:2020.
# EU = Evropska komisija, Energy Efficient Products - Washing machines: nalepnica A-G od 1.3.2021, kWh na 100 ciklusa, program Eko 40-60
#   (normalno zaprljan pamuk za 40 ili 60 °C, podrazumevani program); prosečna temperatura pranja 56 °C (1990) -> 40 °C (2020); 174 ciklusa godišnje.
# W1 = Which? 7.12.2026 (Energy-efficient washing machines): 40 -> 30 °C -38% troška energije, 40 -> 20 °C -62%.
# W2 = Which? 25.11.2026: veće normalno pranje 4x nedeljno 17% manje energije od proseka tri brza dnevna pranja.
# S = Samsung Srbija, vodič: "Najveći deo struje mašina potroši za zagrevanje vode".
# EPS garantovano snabdevanje (cenovnik od 1.10.2025) sa naknadama, akcizom i PDV: zelena 11,90 / plava 17,33 / NT 4,15 din/kWh (BlokVolt 1.12.2026).
# Zahtev EPS +21,8% (30.11.2026), AERS bez odluke: zelena 14,49 (scenario).
# Obračun STANOLOGIJA: kWh × cena; mesec = 15 pranja (EU 174/god ≈ 14,5/mes).
ZEL, PLA, NT = 11.90, 17.33, 4.15

def n(x, d=0):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def rbars(rows, maxv, unit=" din"):
    out = ""
    for lab, v, on in rows:
        w = int(400 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{n(v)}{unit}</div></div>'
    return out

EXTRA = """
h1{line-height:1.08}h2{line-height:1.16}
.row{margin:0 0 28px}
.lab{width:360px;min-width:360px;flex-shrink:0;font-size:32px;line-height:1.2}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:60px}.val{font-size:42px}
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
CEN = "EPS cene sa naknadama, akcizom i PDV (BlokVolt 1.12.2026): zelena 11,90 din/kWh."
BEKO = "Beko CM 9102 BMG, 9 kg, tabela potrošnje iz uputstva (osim Eko 40-60 vrednosti su okvirne)."
N = 9
d = Deck(n=N); add = d.add

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Veš mašina · struja</div>
<h1>Jedno pranje:<br><span class="gold">8 ili 33 dinara?</span></h1>
<div class="lead">Isti veš, ista mašina. Razliku pravi program koji izabereš. I nije onaj koji misliš.</div>
<div class="tag">Prevuci →</div></div>""",
    "Obračun STANOLOGIJA: " + BEKO + " " + CEN,
    alt="Naslovni slajd, STANOLOGIJA: Jedno pranje veša: 8 ili 33 dinara? Isti veš, ista mašina, razliku pravi program. Obračun STANOLOGIJA prema tabeli potrošnje iz uputstva mašine Beko od 9 kilograma i ceni struje EPS u zelenoj zoni od 11,90 dinara po kilovat-satu.")

# 2 PROBLEM
add("""<div class="kick">Gde ide struja</div><h2>Ne plaćaš okretanje.<br><span class="gold">Plaćaš grejanje vode.</span></h2>
<div class="def"><b>Najveći deo struje</b>mašina troši na zagrevanje vode, ne na motor (Samsung).</div>
<div class="def"><b>56 °C → 40 °C</b>prosečna temperatura pranja u EU, od 1990. do 2020. Mašine su naučile da peru hladnije.</div>
<div class="note">Zato je svaki stepen na dugmetu za temperaturu novac.</div>""",
    "Izvori: Samsung Srbija, vodič za energetski efikasne mašine; Evropska komisija, Energy Efficient Products: Washing machines.",
    alt="Slajd 2/9, STANOLOGIJA. Gde ide struja: najveći deo struje veš mašina troši na zagrevanje vode, ne na motor (Samsung). Prosečna temperatura pranja u EU pala je sa 56 stepeni 1990. na 40 stepeni 2020. Zato je svaki stepen novac. Izvori: Samsung Srbija, Evropska komisija.")

# 3 PROGRAMI
pr = [("Pamuk 90 °C<small>2,75 kWh</small>", 2.75*ZEL, False), ("Pamuk 60 °C<small>2,00 kWh</small>", 2.00*ZEL, False),
      ("Pamuk 40 °C<small>1,10 kWh</small>", 1.10*ZEL, False), ("Pamuk 20 °C<small>0,75 kWh</small>", 0.75*ZEL, False),
      ("Eko 40-60<small>0,69 kWh</small>", 0.69*ZEL, True)]
add(f"""<div class="kick">Jedno pranje · 9 kg · zelena zona</div><h2>Koliko košta<br><span class="gold">svaki program</span></h2>
<div style="margin-top:36px">{rbars(pr, 2.75*ZEL)}</div>
<div class="note">Jedno pranje na 90 °C = četiri Eko 40-60 pranja.</div>""",
    "Obračun STANOLOGIJA: kWh × 11,90 din, zaokruženo. " + BEKO,
    alt="Slajd 3/9, STANOLOGIJA. Grafikon: cena jednog pranja punog bubnja od 9 kilograma u zelenoj zoni EPS. Pamuk 90 stepeni 2,75 kWh, oko 33 dinara. Pamuk 60 stepeni 2,00 kWh, oko 24 dinara. Pamuk 40 stepeni 1,10 kWh, oko 13 dinara. Pamuk 20 stepeni 0,75 kWh, oko 9 dinara. Eko 40-60 0,69 kWh, oko 8 dinara, najjeftiniji. Jedno pranje na 90 stepeni košta kao četiri Eko pranja. Obračun STANOLOGIJA prema tabeli iz uputstva Beko CM 9102 BMG i ceni 11,90 dinara po kWh.")

# 4 PARADOKS
add("""<div class="kick">Iznenađenje</div><h2>Najduži program<br><span class="gold">troši najmanje</span></h2>
<table class="t"><tr><th>9 kg</th><th>Trajanje</th><th>Struja</th></tr>
<tr><td>Pamuk 60 °C</td><td class="m">3:40 h</td><td class="v">2,00 kWh</td></tr>
<tr><td>Pamuk 20 °C</td><td class="m">3:40 h</td><td class="v">0,75 kWh</td></tr>
<tr><td>Eko 40-60</td><td class="m">3:48 h</td><td class="v">0,69 kWh</td></tr></table>
<div class="note">Eko 40-60 je program po kom se meri energetska nalepnica: pere normalno zaprljan pamuk za 40 i za 60 °C, zajedno. Manje greje, duže pere. Po EU pravilima treba da bude podrazumevani program.</div>""",
    "Izvori: " + BEKO + " Evropska komisija: nalepnica A–G od 1.3.2021, program Eko 40-60 (Uredba EU 2019/2014).",
    alt="Slajd 4/9, STANOLOGIJA. Tabela, mašina od 9 kilograma: Pamuk 60 stepeni traje 3 sata i 40 minuta i troši 2,00 kWh. Pamuk 20 stepeni traje 3:40 i troši 0,75 kWh. Eko 40-60 traje 3 sata i 48 minuta i troši 0,69 kWh, najmanje. Eko 40-60 je program po kom se meri energetska nalepnica: pere normalno zaprljan pamuk predviđen za 40 i za 60 stepeni zajedno, manje greje a duže pere, i po EU pravilima treba da bude podrazumevani program. Izvori: uputstvo Beko CM 9102 BMG, Evropska komisija, Uredba EU 2019/2014.")

# 5 PUN BUBANJ
add("""<div class="kick">Pola bubnja</div><h2>Dva pola pranja<br><span class="gold">= +42% struje</span></h2>
<table class="t"><tr><th>Eko 40-60</th><th>Struja</th><th>Po kilogramu</th></tr>
<tr><td>Pun bubanj, 9 kg</td><td class="m">0,69 kWh</td><td class="v">0,077 kWh</td></tr>
<tr><td>Pola, 4,5 kg</td><td class="m">0,49 kWh</td><td class="v">0,109 kWh</td></tr>
<tr><td>Četvrtina, 2,5 kg</td><td class="m">0,32 kWh</td><td class="v">0,128 kWh</td></tr></table>
<div class="note">9 kg u dva navrata: 2 × 0,49 = 0,98 kWh, umesto 0,69 odjednom. Which? test: jedno veće normalno pranje troši 17% manje energije od proseka tri brza.</div>""",
    "Obračun STANOLOGIJA: kWh ÷ kg; 0,98 ÷ 0,69 = 1,42. " + BEKO + " Which?, 25.11.2026.",
    alt="Slajd 5/9, STANOLOGIJA. Tabela za program Eko 40-60: pun bubanj od 9 kilograma 0,69 kWh, odnosno 0,077 kWh po kilogramu; pola bubnja, 4,5 kilograma, 0,49 kWh, 0,109 po kilogramu; četvrtina, 2,5 kilograma, 0,32 kWh, 0,128 po kilogramu. Isti veš od 9 kilograma u dva pola pranja troši 0,98 kWh umesto 0,69, to je 42 odsto više. Test časopisa Which?: jedno veće normalno pranje troši 17 odsto manje energije od proseka tri brza pranja. Obračun STANOLOGIJA.")

# 6 TEMPERATURA
tp = [("40 °C<small>polazna tačka</small>", 100, False), ("30 °C<small>−38%</small>", 62, True), ("20 °C<small>−62%</small>", 38, True)]
add(f"""<div class="kick">Test Which? · decembar 2026.</div><h2>Spusti na 30 °C:<br><span class="gold">38% manje</span></h2>
<div style="margin-top:40px">{rbars(tp, 100, " %")}</div>
<div class="note">Trošak energije pamučnog programa, 40 °C = 100. Britanski potrošački test na mašinama koje su testirali; tvoja mašina može da odstupa.</div>""",
    "Izvor: Which?, Energy-efficient washing machines, 7.12.2026 (prelazak sa 40 na 30 °C −38%, na 20 °C −62%).",
    alt="Slajd 6/9, STANOLOGIJA. Grafikon: trošak energije pamučnog programa kada je 40 stepeni jednako 100. Na 30 stepeni 62, odnosno 38 odsto manje. Na 20 stepeni 38, odnosno 62 odsto manje. Izvor: britanski potrošački test Which?, 7.12.2026; konkretna mašina može da odstupa.")

# 7 MESEC
ms = [("Pamuk 60 °C<small>30 kWh</small>", 15*2.00*ZEL, False), ("Pamuk 40 °C<small>16,5 kWh</small>", 15*1.10*ZEL, False),
      ("Eko 40-60<small>10,35 kWh</small>", 15*0.69*ZEL, True), ("Eko 40-60 noću<small>niža tarifa 4,15 din</small>", 15*0.69*NT, True)]
add(f"""<div class="kick">Obračun · 15 pranja mesečno</div><h2>Od 357 do 43<br><span class="gold">dinara mesečno</span></h2>
<div style="margin-top:36px">{rbars(ms, 15*2.00*ZEL)}</div>
<div class="note">60 °C umesto Eko: oko 234 din više mesečno, oko 2.800 din godišnje. Noćna tarifa samo uz dvotarifno brojilo. U plavoj zoni (17,33 din) pranje na 60 °C je ~35 din.</div>""",
    "Obračun STANOLOGIJA: 15 pranja (EU prosek 174 godišnje ≈ 14,5 mesečno) × kWh × cena. Zelena 11,90 / plava 17,33 / niža tarifa 4,15 din/kWh (BlokVolt 1.12.2026).",
    alt="Slajd 7/9, STANOLOGIJA. Grafikon, obračun STANOLOGIJA za 15 pranja mesečno po 9 kilograma. Pamuk 60 stepeni 30 kWh, oko 357 dinara. Pamuk 40 stepeni 16,5 kWh, oko 196 dinara. Eko 40-60 10,35 kWh, oko 123 dinara. Eko 40-60 noću po nižoj tarifi od 4,15 dinara, oko 43 dinara. Pranje na 60 umesto Eko programa košta oko 234 dinara više mesečno, oko 2.800 dinara godišnje. Noćna tarifa važi samo uz dvotarifno brojilo. U plavoj zoni pranje na 60 stepeni je oko 35 dinara.")

# 8 PRAVILA
add("""<div class="kick">Zaključak</div><h2>Četiri navike,<br><span class="gold">isti čist veš</span></h2>
<div class="chk"><b>Eko 40-60 za svakodnevni veš.</b> Dugo traje, ali je najjeftiniji.</div>
<div class="chk"><b>Pun bubanj.</b> Pola bubnja po kilogramu troši 42% više.</div>
<div class="chk"><b>30 umesto 40 °C</b> za malo zaprljan veš: oko 38% manje (Which?).</div>
<div class="chk"><b>Dvotarifno brojilo?</b> Pusti mašinu noću: ista struja ~3× jeftinija.</div>
<div class="note">Ako AERS usvoji zahtev EPS-a od +21,8%, Eko pranje bi bilo ~10 umesto ~8 din. Saveti su mišljenje STANOLOGIJA, prati uputstvo i etiketu na odeći.</div>""",
    "Izvori kao na slajdovima 3–7; EPS zahtev 30.11.2026 (zelena 11,90 → 14,49 din/kWh, scenario).",
    alt="Slajd 8/9, STANOLOGIJA. Četiri navike: Eko 40-60 za svakodnevni veš, dugo traje ali je najjeftiniji. Pun bubanj, jer pola bubnja po kilogramu troši 42 odsto više. 30 umesto 40 stepeni za malo zaprljan veš, oko 38 odsto manje po testu Which?. Uz dvotarifno brojilo pusti mašinu noću, ista struja je oko tri puta jeftinija. Ako AERS usvoji zahtev EPS-a od 21,8 odsto, Eko pranje bi bilo oko 10 umesto oko 8 dinara. Saveti su mišljenje STANOLOGIJA; prati uputstvo mašine i etiketu na odeći.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Veš · struja · 2027.</div>
<h1 style="font-size:100px">Duži program,<br><span class="gold">manji račun.</span></h1>
<div class="lead">Pošalji ovo ukućanu koji sve pere na 60 °C.</div>
<div class="tag">Prati @stanologija · sutra: koliko visok mora da bude plafon</div></div>""",
    "Izvori: Beko (uputstvo CM 9102 BMG), Evropska komisija, Which? (nov. i dec. 2026), Samsung Srbija, BlokVolt/EPS (dec. 2026).",
    alt="Duži program, manji račun. Pošalji ovo ukućanu koji sve pere na 60 stepeni. Prati @stanologija, sutra: koliko visok mora da bude plafon. Izvori: uputstvo Beko CM 9102 BMG, Evropska komisija, Which?, Samsung Srbija, BlokVolt i EPS, decembar 2026.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
