import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, bars, contact_sheet

# Izvori:
# IstraIN, 12.12.2026 (Ana Totman): analiza platforme EstateIQ na osnovu podataka DZS o završenim stanovima 2021-2025
#   (na 1.000 stanovnika): Zadarska 78,7; Istarska 50,4; Splitsko-dalmatinska 24,7; Šibensko-kninska 24,2;
#   Ličko-senjska 23,1; Grad Zagreb 21,9; prosek HR 20,7; Karlovačka 7,7; Sisačko-moslavačka 7,7;
#   Virovitičko-podravska 6,1; Požeško-slavonska 5,9; Vukovarsko-srijemska 5,3. Razlika "gotovo petnaesterostruka".
#   Jadranske županije 33,9% stanovništva / 54,3% stanova; kontinent bez Grada Zagreba i Zagrebačke 38,3% / 18,2%.
#   Grad Zadar 769-943 stanova godišnje; Virovitičko-podravska 2023: 48; Vukovarsko-srijemska 5 god: 738.
#   HR: gotovo 80.000 u 5 godina; 2025: 18.338, najviše od 2009. Pad u odnosu na 2016-2020: Ličko-senjska -17%,
#   Vukovarsko-srijemska i Požeško-slavonska -6%. Medijalna starost prodatih stanova 2025 (Pregled tržišta nekretnina
#   2025, Ekonomski institut / MPGI): Vukovarsko-srijemska i Požeško-slavonska najmanje 45, Sisačko-moslavačka 51,
#   Zadarska 15, HR 19 godina. Napomene: kuća = 1 stan; uključeni stanovi za odmor; neformalno završene zgrade isključene.
# Pogled.ba / Hina, 12.12.2026 (Nada Burum, HGK ŽK Dubrovnik): cene stambenih nekretnina na Jadranu 2. kv. 2026
#   u proseku +9% g/g (DZS, privremeno); Gruž novogradnja 2021 ~3.000, danas 7.500-8.500 €/m²; luksuz ~12.000 €/m².

SRC = "Izvor: EstateIQ, analiza podataka DZS (završeni stanovi 2021–2025, na 1.000 stanovnika), preko IstraIN, 12.12.2026."

def d1(v): return f"{v:.1f}".replace(".", ",")

TOP = [("Zadarska", 78.7), ("Istarska", 50.4), ("Splitsko-dalm.", 24.7), ("Šibensko-kninska", 24.2),
       ("Ličko-senjska", 23.1), ("Grad Zagreb", 21.9), ("Prosek HR", 20.7)]
DNO = [("Prosek HR", 20.7), ("Karlovačka", 7.7), ("Sisačko-moslav.", 7.7), ("Virovitičko-podr.", 6.1),
       ("Požeško-slavon.", 5.9), ("Vukovarsko-srij.", 5.3)]

EXTRA = """
.compact .row{margin-bottom:20px}.compact .bar{height:58px}.compact .lab{width:330px;flex-shrink:0;font-size:31px}.compact .val{font-size:40px}
.duo{display:flex;gap:28px;margin-top:44px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:84px;color:var(--gold);line-height:1.05;margin-top:14px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.tb{width:100%;border-collapse:collapse;margin-top:40px}
.tb td{font-size:33px;padding:20px 6px;border-bottom:1px solid #2A4562;vertical-align:middle}
.tb td.v{font-family:Oswald;font-weight:600;font-size:54px;color:var(--gold);text-align:right;white-space:nowrap}
.tb td .s2{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.q{font-size:34px;line-height:1.45;font-style:italic;border-left:8px solid var(--gold);padding:10px 0 10px 36px;margin-top:40px}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add("""<div style="margin-top:120px"><div class="kick">Hrvatska · županije · 2021–2025.</div>
<h1>Zadar gradi<br><span class="gold">15× više</span><br>od Vukovara</h1>
<div class="lead">Gde se u Hrvatskoj stvarno grade stanovi, a gde skoro ništa. Nova analiza, podaci DZS-a.</div>
<div class="tag">Prevuci →</div></div>""",
    SRC,
    alt="Naslovni slajd: Zadar gradi 15 puta više od Vukovara. Gde se u Hrvatskoj stvarno grade stanovi, a gde skoro ništa: nova analiza završenih stanova 2021–2025 na osnovu podataka Državnog zavoda za statistiku. Poređenje je po županijama, na 1.000 stanovnika: Zadarska 78,7, Vukovarsko-srijemska 5,3.")

# 2 KONTEKST
add("""<div class="kick">Hrvatska gradi kao 2009.</div><h2>Gotovo <span class="gold">80.000</span><br>novih stanova<br>za 5 godina</h2>
<div class="card"><b>18.338</b>završenih stanova u 2025. Najviše od 2009. godine.</div>
<div class="card"><b>20,7</b>novih stanova na 1.000 stanovnika: prosek Hrvatske za 2021–2025.</div>""",
    SRC)

# 3 VRH
add(f"""<div class="kick">Gde se gradi</div><h2>Novi stanovi<br>na 1.000 stanovnika</h2>
<div class="compact" style="margin-top:50px">{bars(TOP, 78.7*540/470, d1, hi=lambda v: v > 20.7)}</div>
<div class="note">Pet primorskih županija i Grad Zagreb jedini su iznad proseka.</div>""",
    SRC + " Zbir 2021–2025.",
    alt="Grafikon: završeni stanovi 2021–2025 na 1.000 stanovnika, županije iznad proseka Hrvatske. Zadarska 78,7 (najviše), Istarska 50,4, Splitsko-dalmatinska 24,7, Šibensko-kninska 24,2, Ličko-senjska 23,1, Grad Zagreb 21,9. Prosek Hrvatske 20,7. Pet primorskih županija i Grad Zagreb jedini su iznad proseka. Izvor: EstateIQ, analiza podataka DZS, preko IstraIN, 12.12.2026.")

# 4 DNO
add(f"""<div class="kick">Gde se skoro ne gradi</div><h2>Dno liste:<br><span class="gold">Slavonija i Banovina</span></h2>
<div class="compact" style="margin-top:50px">{bars(DNO, 78.7*540/470, d1, hi=lambda v: v > 20)}</div>
<div class="note">Vukovarsko-srijemska i Požeško-slavonska grade i manje nego u 2016–2020. (−6%).</div>""",
    SRC + " Ista skala kao na prethodnom slajdu.",
    alt="Grafikon: županije sa najmanje novih stanova 2021–2025 na 1.000 stanovnika, u poređenju sa prosekom Hrvatske 20,7. Karlovačka 7,7, Sisačko-moslavačka 7,7, Virovitičko-podravska 6,1, Požeško-slavonska 5,9, Vukovarsko-srijemska 5,3 (najmanje). Vukovarsko-srijemska i Požeško-slavonska grade 6% manje nego u periodu 2016–2020. Izvor: EstateIQ, analiza podataka DZS, preko IstraIN, 12.12.2026.")

# 5 JADRAN VS KONTINENT
add("""<div class="kick">More protiv kontinenta</div><h2>Trećina ljudi,<br><span class="gold">više od pola stanova</span></h2>
<div class="duo">
<div class="c h"><div class="n">Jadranske<br>županije</div><div class="g">54,3%</div><div class="t">novih stanova<br>uz <b>33,9%</b> stanovništva</div></div>
<div class="c"><div class="n">Kontinent*</div><div class="g">18,2%</div><div class="t">novih stanova<br>uz <b>38,3%</b> stanovništva</div></div>
</div>
<div class="note" style="margin-top:30px">* bez Grada Zagreba i Zagrebačke županije</div>""",
    SRC,
    alt="More protiv kontinenta: jadranske županije imaju 33,9% stanovništva Hrvatske, a u njima je završeno 54,3% svih novih stanova 2021–2025. Kontinentalne županije bez Grada Zagreba i Zagrebačke županije imaju 38,3% stanovništva i samo 18,2% novih stanova. Izvor: EstateIQ, analiza podataka DZS, preko IstraIN, 12.12.2026.")

# 6 PRIMER
add("""<div class="kick">Jedan grad protiv cele županije</div><h2>Zadar za godinu<br>&gt; Vukovarsko-srijemska<br><span class="gold">za pet godina</span></h2>
<table class="tb">
<tr><td>Grad Zadar<span class="s2">svake godine 2021–2025.</span></td><td class="v">769–943</td></tr>
<tr><td>Vukovarsko-srijemska<span class="s2">cela županija, ukupno za 5 godina</span></td><td class="v">738</td></tr>
<tr><td>Virovitičko-podravska<span class="s2">cela županija, 2023.</span></td><td class="v">48</td></tr>
</table>""",
    "Broj završenih stanova. " + SRC,
    alt="Jedan grad protiv cele županije: Grad Zadar je svake godine od 2021. do 2025. završio između 769 i 943 stana. Cela Vukovarsko-srijemska županija završila je 738 stanova za svih pet godina, manje nego Zadar u najslabijoj godini. Cela Virovitičko-podravska županija završila je 48 stanova u 2023. Izvor: EstateIQ, analiza podataka DZS, preko IstraIN, 12.12.2026.")

# 7 STAROST
add("""<div class="kick">Šta to znači za kupca</div><h2>Gde se ne gradi,<br>kupuješ <span class="gold">stare stanove</span></h2>
<table class="tb" style="margin-top:30px">
<tr><td>Sisačko-moslavačka</td><td class="v">51 god.</td></tr>
<tr><td>Vukovarsko-srijemska, Požeško-slavonska</td><td class="v">45+ god.</td></tr>
<tr><td>Prosek Hrvatske</td><td class="v">19 god.</td></tr>
<tr><td>Zadarska</td><td class="v">15 god.</td></tr>
</table>
<div class="note">Medijalna starost stanova prodatih u 2025.</div>""",
    "Izvor: Pregled tržišta nekretnina za 2025. (Ekonomski institut Zagreb / Ministarstvo prostornoga uređenja), preko IstraIN, 12.12.2026.",
    alt="Šta to znači za kupca: gde se ne gradi, kupuju se stari stanovi. Medijalna starost stanova prodatih u 2025: Sisačko-moslavačka 51 godina, Vukovarsko-srijemska i Požeško-slavonska najmanje 45 godina, prosek Hrvatske 19 godina, Zadarska 15 godina. Izvor: Pregled tržišta nekretnina za 2025 (Ekonomski institut Zagreb i Ministarstvo prostornoga uređenja), preko IstraIN, 12.12.2026.")

# 8 VISE GRADNJE != JEFTINIJE
add("""<div class="kick">Zaključak</div><h2>Više gradnje<br>≠ <span class="gold">jeftiniji stan</span></h2>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">+9%</b>cene stanova na Jadranu za godinu (2. kv. 2026, DZS, privremeno).</div>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">3.000 → 8.500 €/m²</b>novogradnja u dubrovačkom Gružu 2021. vs danas (gornja granica, procena posrednika).</div>
<div class="note">Brojke o gradnji uključuju i stanove za odmor. Kuća = jedan stan.</div>""",
    "Izvori: Nada Burum (HGK ŽK Dubrovnik) za Hinu, preko Pogled.ba 12.12.2026 (DZS 2. kv. 2026, privremeno; Gruž: procena 7.500–8.500 €/m²); napomene o metodi: IstraIN / EstateIQ.",
    alt="Zaključak: više gradnje ne znači jeftiniji stan. Cene stambenih nekretnina na Jadranu porasle su u proseku 9% za godinu (drugi kvartal 2026, DZS, privremeni podaci). Novogradnja u dubrovačkom Gružu: oko 3.000 evra po kvadratu 2021, danas 7.500 do 8.500 evra po proceni posrednice Nade Burum (HGK). Napomena: brojke o gradnji uključuju i stanove za odmor, a kuća se računa kao jedan stan.")

# 9 CTA
add("""<div style="margin-top:120px"><div class="kick">Hrvatska gradi na moru</div>
<h1 style="font-size:100px">Zadar 78,7.<br>Vukovar <span class="gold">5,3.</span></h1>
<div class="lead">Pošalji ovo onome ko traži stan u Hrvatskoj ili se vraća iz inostranstva.</div>
<div class="tag">Prati @stanologija · sutra: kirije u regionu</div></div>""",
    "Novi stanovi na 1.000 stanovnika, 2021–2025. " + SRC,
    alt="Hrvatska gradi na moru: Zadarska županija 78,7 novih stanova na 1.000 stanovnika, Vukovarsko-srijemska 5,3 (2021–2025). Pošalji ovo onome ko traži stan u Hrvatskoj ili se vraća iz inostranstva. Prati @stanologija, sutra: kirije u regionu.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
