import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, bars, eur, contact_sheet

KURS = 117.6203                      # NBS srednji kurs EUR, 13.11.2026.
CENA, KREDIT = 100_000, 80_000
POREZ = CENA * 0.025                 # 2.500
AGENCIJA = CENA * 0.02 * 1.2         # 2% + 20% PDV = 2.400
NOTAR = (36_288 + 1_728) / KURS      # solemnizacija 10-14M din + troškovi
RGZ = 7_010 / KURS                   # upis promene imaoca prava
NKOSK = KREDIT * 0.0275              # primer NLB Komercijalna (2,75%)
HIPOTEKA = 73_490 / KURS             # upis hipoteke, potraživanje 6-30M din
PROCENA = 12_000 / KURS              # primer NLB Komercijalna
ZALOZNA = 25_920 / KURS              # 50% tarife za 7-10M din
GOT = POREZ + AGENCIJA + NOTAR + RGZ
KRED = NKOSK + HIPOTEKA + PROCENA + ZALOZNA
UK = GOT + KRED

def e(v): return eur(round(v))
def pc(v): return f"{v:.1f}%".replace(".", ",")

ROWS = [("Porez 2,5%", POREZ), ("Agencija", AGENCIJA), ("NKOSK", NKOSK), ("Hipoteka", HIPOTEKA),
        ("Notar ugovor", NOTAR), ("Založna izj.", ZALOZNA), ("Procena", PROCENA), ("Katastar", RGZ)]

EXTRA = """
.tight .row{margin-bottom:12px}.tight .bar{height:46px}.tight .lab{width:270px;flex-shrink:0;font-size:31px}.tight .val{font-size:34px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:76px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
"""

N = 9
d = Deck(n=N)
add = d.add
ZPI = "Zakon o porezima na imovinu (čl. 24a, 25, 30, 31a, 36, 42)"
JBT = "Javnobeležnička tarifa, tabelarni prikaz Paragraf, važi od 19.7.2025."
RAT = "Zakon o republičkim administrativnim taksama, tarifni br. 215b"
NLB = "NLB Komercijalna banka, reprezentativni primer stambenog kredita osiguranog kod NKOSK (30.12.2024)"

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Kupovina stana · Srbija</div>
<h1>Stan od 100.000 €<br><span class="gold">nije 100.000 €</span></h1>
<div class="lead">Porez, agencija, notar, katastar, a uz kredit i osiguranje. Evo koliko realno treba preko cene.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvori: " + ZPI + "; " + JBT + "; " + RAT + "; " + NLB + ".")

# 2 PROBLEM
add(f"""<div class="kick">Primer koji pratimo</div><h2>Stan iz starogradnje,<br><span class="gold">100.000 €</span></h2>
<div class="li">Kupuješ preko <b>agencije</b>, ugovor overava <b>notar</b>.</div>
<div class="li">Porez na prenos ugovorom preuzimaš <b>ti</b> (uobičajena praksa).</div>
<div class="li">Varijanta B: <b>kredit 80.000 €</b>, učešće 20.000 €.</div>
<div class="li">Svi troškovi ispod idu <b>preko</b> cene i <b>preko</b> učešća.</div>""",
    f"Primer STANOLOGIJA. Preračun po srednjem kursu NBS 13.11.2026: 1 € = {str(KURS).replace('.', ',')} din.")

# 3 POREZ
add(f"""<div class="kick">Najveća stavka (starogradnja)</div><h2>Porez na prenos:<br><span class="gold">2,5% = {e(POREZ)}</span></h2>
<div class="li">Po zakonu ga duguje <b>prodavac</b>, ali ugovor ga skoro uvek prebacuje na kupca. Ti onda jemčiš solidarno.</div>
<div class="li">Prijava u roku od <b>30 dana</b> od overe ugovora.</div>
<div class="li"><b>Novogradnja:</b> nema ovog poreza, PDV 10% je već u ceni.</div>
<div class="li"><b>Prvi stan:</b> oslobođenje za 40 m² + 15 m² po članu domaćinstva.</div>""",
    ZPI + ". Praksa prebacivanja poreza na kupca: biznis.rs (31.10.2024). PDV 10%: Zakon o PDV, čl. 23. Uslovi za oslobođenje: čl. 31a ZPI.")

# 4 AGENCIJA
add(f"""<div class="kick">Agencija za nekretnine</div><h2>Provizija:<br><span class="gold">{e(AGENCIJA)}</span></h2>
<div class="duo">
<div class="c"><div class="n">Uobičajeno</div><div class="g">2–3%</div><div class="t">+ PDV 20% ako je agencija u sistemu PDV</div></div>
<div class="c h"><div class="n">Naš primer</div><div class="g">2,4%</div><div class="t">2% + PDV na 100.000 €</div></div>
</div>
<div class="card" style="font-size:31px"><b>Iznos nije propisan.</b>Piše u ugovoru o posredovanju. Plaća onaj ko ga je potpisao, pa pitaj pre prvog razgledanja.</div>""",
    "Zakon o posredovanju u prometu i zakupu nepokretnosti (čl. 15, 20); raspon 2–3% + PDV: Paragraf dnevne vesti 13.8.2026. Procena tržišta, ne propis. Obračun STANOLOGIJA: 100.000 × 2% × 1,2.")

# 5 NOTAR + KATASTAR
add(f"""<div class="kick">Papiri</div><h2>Notar i katastar:<br><span class="gold">oko {e(NOTAR + RGZ)}</span></h2>
<div class="duo">
<div class="c"><div class="n">Notar<br>(solemnizacija)</div><div class="g">38.016</div><div class="t">din sa PDV ≈ {e(NOTAR)}, za ugovor 10–14 mil. din</div></div>
<div class="c h"><div class="n">Katastar<br>(upis vlasništva)</div><div class="g">7.010</div><div class="t">din ≈ {e(RGZ)}, isti iznos za svaku cenu</div></div>
</div>
<div class="card" style="font-size:31px"><b>Mali iznosi, puno papira.</b>Notar raste sa cenom stana, katastar ne.</div>""",
    JBT + " (solemnizacija = 60% tarife: 36.288 din + 1.728 din troškovi). " + RAT + ". Preračun po kursu NBS 13.11.2026.")

# 6 KREDIT
add(f"""<div class="kick">Varijanta B: kredit 80.000 €</div><h2>Kredit dodaje<br><span class="gold">još ~{e(KRED)}</span></h2>
<div class="li"><b>NKOSK osiguranje</b>: 1,5–3,5% kredita, jednokratno. Primer banke 2,75% = <b>{e(NKOSK)}</b>.</div>
<div class="li"><b>Upis hipoteke</b> u katastru: 73.490 din ≈ <b>{e(HIPOTEKA)}</b>.</div>
<div class="li"><b>Založna izjava</b> kod notara: 25.920 din ≈ <b>{e(ZALOZNA)}</b>.</div>
<div class="li"><b>Procena stana</b>: primer banke 12.000 din ≈ <b>{e(PROCENA)}</b>.</div>""",
    "NKOSK raspon: N1 (9.7.2021, može biti zastareo); 2,75% i procena: " + NLB + ". Ne traže sve banke NKOSK. Hipoteka: " + RAT + " (potraživanje 6–30 mil. din). Založna izjava: 50% tarife za 7–10 mil. din, " + JBT + ".")

# 7 GRAFIKON
add(f"""<div class="kick">Sve stavke · stan 100.000 €, kredit 80.000 €</div><h2>Gde odlazi<br><span class="gold">{e(UK)}</span></h2>
<div class="tight" style="margin-top:36px">{bars(ROWS, POREZ*560/470, e, hi=lambda v: v >= 2000)}</div>""",
    "Obračun STANOLOGIJA na osnovu izvora sa prethodnih slajdova. NKOSK, procena i provizija su primeri, ne fiksni iznosi.",
    alt=f"Stubičasti grafikon, Obračun STANOLOGIJA: dodatni troškovi kupovine stana od 100.000 € u Srbiji uz kredit od 80.000 €. Porez na prenos 2,5%: 2.500 €. Agencija 2% + PDV: 2.400 €. NKOSK osiguranje (primer 2,75%): 2.200 €. Upis hipoteke: {e(HIPOTEKA)}. Notar za ugovor: {e(NOTAR)}. Založna izjava: {e(ZALOZNA)}. Procena: {e(PROCENA)}. Katastar upis vlasništva: {e(RGZ)}. Ukupno oko {e(UK)}. Najveće stavke su porez, agencija i NKOSK, najmanja katastar.")

# 8 ZAKLJUCAK
add(f"""<div class="kick">Šta da spremiš</div><h2>Preko cene, odvoji<br><span class="gold">5–8%</span></h2>
<div class="duo">
<div class="c"><div class="n">Gotovinom</div><div class="g">{e(GOT)}</div><div class="t">{pc(GOT/CENA*100)} cene stana</div></div>
<div class="c h"><div class="n">Na kredit</div><div class="g">{e(UK)}</div><div class="t">{pc(UK/CENA*100)} cene stana</div></div>
</div>
<div class="li" style="margin-top:30px">Pre potpisa proveri: <b>ko plaća porez</b>, <b>koliko je provizija</b> i da li imaš pravo na <b>oslobođenje za prvi stan</b>.</div>""",
    "Obračun STANOLOGIJA: zbir stavki sa slajdova 3–6. Starogradnja, sa agencijom; bez selidbe, opremanja i godišnjih osiguranja.")

# 9 CTA
add("""<div style="margin-top:120px"><div class="kick">Cena iz oglasa nije kraj računa</div>
<h1 style="font-size:96px">Spremi još<br><span class="gold">5–8%</span></h1>
<div class="lead">Pošalji ovo nekome ko štedi za stan (ili baš sad pregovara sa agencijom).</div>
<div class="tag">Prati @stanologija · sutra: koliko struje troši bojler</div></div>""")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "..", "sheet.jpg"))
