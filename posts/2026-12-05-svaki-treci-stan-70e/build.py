import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet, bars

# RZS, Popis 2022: "Broj stanova prema vrsti zgrade, godini izgradnje i spratu" (saopštenje 28.12.2023)
KUCE, ZGR, OST = 2360273, 1250361, 2718
UK = KUCE + ZGR + OST                      # 3.613.352 (zbir po vrsti zgrade)
S6180, PRE46, POSLE00, BG00 = 1217457, 290559, 644375, 231773
PRIZ, IZNAD4 = 2282483, 189175
# RZS "Stambene zgrade" (Popis 2022), preneli Tanjug/24sedam 9.5.2024 i Biznis.rs 11.5.2024
ZGRADE, Z7180, LIFT, Z10, Z10BG = 2261051, 417510, 15216, 1269, 720
# RZS završeni stanovi 2024 (preneli Biznis.rs 8.8.2025, Beta/021 9.8.2025); 2025 "preko 36.000" (Biznis.rs 10.8.2026)
GOD2024 = 35380
TEMPO = S6180 / 20                         # 60.873 (obračun)

def n(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def pct(a, b, d=1): return n(a / b * 100, d) + "%"

SRC = "Izvor: RZS, Popis 2022, Broj stanova prema vrsti zgrade, godini izgradnje i spratu (28.12.2023)."
SRCZ = "Izvor: RZS, Popis 2022, publikacija Stambene zgrade (preneli Tanjug/24sedam 9.5.2024 i Biznis.rs 11.5.2024)."

EXTRA = """
.row{display:flex;align-items:center;gap:22px;margin:30px 0}
.row .lab{width:250px;font-size:32px;line-height:1.25;flex-shrink:0}
.row .bar{height:64px;background:var(--gold)}
.row .bar.dim{background:#3A5470}
.row .val{font-family:Oswald;font-weight:600;font-size:44px;white-space:nowrap}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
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
add("""<div style="margin-top:120px"><div class="kick">Srbija · Popis 2022 · rekordi gradnje</div>
<h1>Svaki treći stan<br><span class="gold">je iz 60-ih i 70-ih</span></h1>
<div class="lead">Dve decenije u kojima smo gradili brže nego danas. Koliko je star stan u kom živiš?</div>
<div class="tag">Prevuci →</div></div>""")

# 2 BROJ
add(f"""<div class="kick">Rekordne dve decenije</div><h2>1961–1980.</h2>
<div class="big" style="font-size:170px;margin-top:30px">{n(S6180)}</div>
<div class="lead" style="margin-top:20px">stanova iz tog perioda i danas stoji. To je <span class="gold">{pct(S6180, UK)}</span> svih {n(UK)} popisanih stanova u Srbiji.</div>
<div class="note">Nijedan drugi period u popisu nema više stanova.</div>""",
    SRC + " Udeo: obračun STANOLOGIJA, ukupno = zbir stanova po vrsti zgrade.",
    alt=f"Slajd 2/9, STANOLOGIJA. Naslov: rekordne dve decenije, 1961. do 1980. Veliki broj: {n(S6180)} stanova iz tog perioda i danas stoji, to je {pct(S6180, UK)} svih {n(UK)} popisanih stanova u Srbiji. Nijedan drugi period u popisu nema više stanova. Izvor: RZS, Popis 2022, saopštenje od 28.12.2023. Udeo je obračun STANOLOGIJA.")

# 3 BARS
rows = [("Pre 1946.", PRE46), ("1961–1980.", S6180), ("Posle 2000.", POSLE00)]
add(f"""<div class="kick">Stanovi po godini izgradnje</div><h2>Koliko stanova je<br>iz kog vremena</h2>
<div style="margin-top:50px">{bars(rows, S6180, lambda v: n(v), hi=lambda v: v == S6180)}</div>
<div class="note" style="margin-top:36px">Udeo u svim stanovima: pre 1946. <span class="gold">{pct(PRE46, UK)}</span> · 1961–1980. <span class="gold">{pct(S6180, UK)}</span> · posle 2000. <span class="gold">{pct(POSLE00, UK)}</span>. Ostatak: ostali periodi (1946–1960, 1981–2000).</div>""",
    SRC + " Udeli: obračun STANOLOGIJA (broj ÷ " + n(UK) + ").",
    alt=f"Slajd 3/9, STANOLOGIJA. Trakasti grafikon, broj stanova u Srbiji po periodu izgradnje, Popis 2022: pre 1946. godine {n(PRE46)} stanova ({pct(PRE46, UK)}); od 1961. do 1980. {n(S6180)} ({pct(S6180, UK)}), najduža traka; posle 2000. godine {n(POSLE00)} ({pct(POSLE00, UK)}). Ostatak su stanovi iz ostalih perioda. Izvor: RZS, Popis 2022. Udeli su obračun STANOLOGIJA.")

# 4 TEMPO
add(f"""<div class="kick">Tada vs sada</div><h2>Gradili smo brže<br><span class="gold">nego danas</span></h2>
<div class="duo">
<div class="c h"><div class="n">1961–1980.<br>prosek godišnje</div><div class="g">{n(TEMPO)}</div><div class="t">stanova koji i danas stoje</div></div>
<div class="c"><div class="n">2024.<br>završeno</div><div class="g">{n(GOD2024)}</div><div class="t">stanova (2025: preko 36.000)</div></div>
</div>
<div class="card" style="font-size:31px"><b>Najmanje 1,7×</b>brže. „Najmanje”, jer popis broji samo stanove koji su do 2022. preživeli.</div>""",
    "Obračun STANOLOGIJA: " + n(S6180) + " ÷ 20 godina. Izvori: RZS Popis 2022; RZS završeni stanovi 2024 (Biznis.rs 8.8.2025, Beta/021 9.8.2025); 2025: Biznis.rs 10.8.2026.",
    alt=f"Slajd 4/9, STANOLOGIJA. Naslov: gradili smo brže nego danas. Dve kartice: od 1961. do 1980. u proseku {n(TEMPO)} stanova godišnje, računajući samo stanove koji i danas stoje; 2024. godine završeno {n(GOD2024)} stanova, a 2025. preko 36.000. Kartica: najmanje 1,7 puta brže, jer popis broji samo stanove koji su preživeli do 2022. Obračun STANOLOGIJA: {n(S6180)} podeljeno sa 20 godina. Izvori: RZS Popis 2022; RZS podaci o završenim stanovima preko Biznis.rs i Bete.")

# 5 ZGRADE 70-ih
add(f"""<div class="kick">Rekordna decenija</div><h2>Sedamdesete: rekordna<br>decenija zgrada</h2>
<div class="big" style="font-size:170px;margin-top:30px">{n(Z7180)}</div>
<div class="lead" style="margin-top:20px">stambenih zgrada podignuto je 1971–1980. To je <span class="gold">{pct(Z7180, ZGRADE)}</span> od {n(ZGRADE)} stambenih zgrada u Srbiji.</div>
<div class="note">Svaka peta zgrada u kojoj se danas živi je iz te jedne decenije.</div>""",
    SRCZ + " Udeo: obračun STANOLOGIJA.",
    alt=f"Slajd 5/9, STANOLOGIJA. Naslov: sedamdesete, rekordna decenija zgrada. Veliki broj: {n(Z7180)} stambenih zgrada podignuto je od 1971. do 1980, to je {pct(Z7180, ZGRADE)} od {n(ZGRADE)} stambenih zgrada u Srbiji, skoro svaka peta. Izvor: RZS, Popis 2022, publikacija Stambene zgrade, preneli Tanjug i Biznis.rs. Udeo je obračun STANOLOGIJA.")

# 6 KAKVE SU
add(f"""<div class="kick">Kako izgleda taj fond</div><h2>Niske kuće,<br>malo liftova</h2>
<div style="margin-top:30px">
<div class="li"><b>{pct(PRIZ, UK)}</b> stanova je u prizemlju zgrade, a samo <b>{pct(IZNAD4, UK)}</b> je iznad 4. sprata</div>
<div class="li"><b>87,7%</b> stambenih zgrada su kuće sa jednim stanom; zgrada sa 3+ stana je <b>4,0%</b></div>
<div class="li">Lift ima samo <b>{n(LIFT)}</b> od {n(ZGRADE)} stambenih zgrada</div>
<div class="li">Zgrada sa 10 i više spratova: <b>{n(Z10)}</b>, od toga <b>{Z10BG}</b> u Beogradu</div>
</div>""",
    SRC + " " + SRCZ.replace("Izvor: ", "Zgrade: "),
    alt=f"Slajd 6/9, STANOLOGIJA. Naslov: niske kuće, malo liftova. Stavke: {pct(PRIZ, UK)} stanova je u prizemlju zgrade, a samo {pct(IZNAD4, UK)} je iznad četvrtog sprata; 87,7 odsto stambenih zgrada su kuće sa jednim stanom, zgrada sa tri i više stanova je 4,0 odsto; lift ima samo {n(LIFT)} od {n(ZGRADE)} stambenih zgrada; zgrada sa 10 i više spratova ima {n(Z10)}, od toga {Z10BG} u Beogradu. Izvor: RZS, Popis 2022.")

# 7 POSLE 2000
add(f"""<div class="kick">A novogradnja?</div><h2>Posle 2000:<br>svaki treći u Beogradu</h2>
<div class="duo">
<div class="c h"><div class="n">Stanovi posle<br>2000. u Srbiji</div><div class="g">{n(POSLE00)}</div><div class="t">{pct(POSLE00, UK)} svih stanova</div></div>
<div class="c"><div class="n">Od toga<br>u Beogradu</div><div class="g">{n(BG00)}</div><div class="t">{pct(BG00, POSLE00, 0)} novih stanova</div></div>
</div>
<div class="card" style="font-size:31px"><b>{n(PRE46)}</b>stanova je starije od 1946, najviše u Vojvodini.</div>""",
    SRC + " Udeli: obračun STANOLOGIJA.",
    alt=f"Slajd 7/9, STANOLOGIJA. Naslov: posle 2000, svaki treći u Beogradu. Kartice: stanova izgrađenih posle 2000. godine u Srbiji ima {n(POSLE00)}, {pct(POSLE00, UK)} svih stanova; od toga u Beogradu {n(BG00)}, {pct(BG00, POSLE00, 0)} novih stanova. Kartica: {n(PRE46)} stanova je starije od 1946, najviše u Vojvodini. Izvor: RZS, Popis 2022. Udeli su obračun STANOLOGIJA.")

# 8 PRAKTICNO
add("""<div class="kick">Kupuješ stan iz 70-ih?</div><h2>Pre kapare<br>pitaj ovo</h2>
<div style="margin-top:30px">
<div class="li">Kada su poslednji put menjane <b>elektro i vodovodne instalacije</b>, u stanu i u zgradi?</div>
<div class="li">Kakvo je stanje <b>krova, fasade i vertikala</b>, i šta piše u programu održavanja?</div>
<div class="li">Koliko ima na <b>računu stambene zajednice</b> i da li se sprema zajednička popravka?</div>
<div class="li">Da li su <b>prozori</b> menjani? Staro staklo = hladnije okno i kondenzacija</div>
</div>
<div class="note">Odgovore traži od upravnika zgrade, ne samo od prodavca.</div>""",
    "Saveti STANOLOGIJA (bez brojeva). Prozori i vlaga: STANOLOGIJA 2.12.2026 (tačka rose). Stambena zajednica i upravnik: Zakon o stanovanju i održavanju zgrada (Srbija).",
    alt="Slajd 8/9, STANOLOGIJA. Naslov: kupuješ stan iz 70-ih? Pre kapare pitaj ovo. Pitanja: kada su poslednji put menjane elektro i vodovodne instalacije, u stanu i u zgradi; kakvo je stanje krova, fasade i vertikala i šta piše u programu održavanja; koliko ima na računu stambene zajednice i da li se sprema zajednička popravka; da li su prozori menjani, jer staro staklo znači hladnije okno i kondenzaciju. Odgovore traži od upravnika zgrade, ne samo od prodavca. Saveti STANOLOGIJA.")

# 9 CTA
add("""<div style="margin-top:150px"><div class="kick">Zna nekoga ko gleda stanove?</div>
<h1 style="font-size:92px">Pošalji ovo<br><span class="gold">onome ko kupuje<br>stan iz 70-ih</span></h1>
<div class="lead">Ili roditeljima, da pogode iz koje je decenije njihova zgrada.</div>
<div class="tag">Prati @stanologija · sutra: visina kuhinjskog pulta</div></div>""")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, os.environ.get("SHEET", os.path.join(HERE, "..", "..", "..", "sheet.jpg")))
