import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, bars, contact_sheet

# RGZ indeks cena stanova, 3. kvartal 2026 (saopštenje RGZ, 1.12.2026; N1, B92, Glas javnosti, Alo, Danas)
IDX = 203.96                      # Srbija, baza 1. kv. 2019 = 100
KUP, I_KUP, I_DANAS = 150000, 116.62, 184.46   # RGZ primer: novogradnja Beograd, kupljen 3. kv. 2020
DANAS = KUP * I_DANAS / I_KUP      # 237.258,6 € (RGZ navodi 237.258 €)
REG = [("Južna i Ist. Srbija", 5.63), ("Beograd", 5.04), ("Vojvodina", 4.54), ("Šumadija i Zap.", 4.26)]

def n(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
SRC = "Izvor: RGZ indeks cena stanova, 3. kvartal 2026 (saopštenje RGZ, 1.12.2026; preneli N1, B92, Glas javnosti)."

EXTRA = """
.compact .row{margin-bottom:24px}.compact .bar{height:62px}.compact .lab{width:330px;flex-shrink:0;font-size:32px}.compact .val{font-size:44px}
.tbl{margin-top:40px;width:100%;border-collapse:collapse;font-size:34px}
.tbl td{padding:20px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:54px;white-space:nowrap;padding-left:20px;color:var(--gold)}
.tbl td.r.dim{color:var(--muted)}
.tbl small{display:block;font-size:25px;color:var(--muted);margin-top:4px}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:96px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.formula{background:#16304A;border:3px solid var(--gold);padding:40px 40px;margin-top:44px;font-family:Oswald;font-weight:600;font-size:50px;line-height:1.35;text-align:center}
.formula .ln{border-top:3px solid var(--cream,#F4EFE6);margin:14px 60px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add("""<div style="margin-top:120px"><div class="kick">Srbija · RGZ · novi podaci</div>
<h1>Koliko danas<br>vredi <span class="gold">tvoj stan?</span></h1>
<div class="lead">Republički geodetski zavod je objavio indeks cena stanova za 3. kvartal 2026. Uz njega i formulu: tvoj stan, tvoja godina kupovine.</div>
<div class="tag">Prevuci →</div></div>""")

# 2 DUPLO OD 2019
add(f"""<div class="kick">Srbija, svi stanovi</div><h2>Od 2019. kvadrat<br>je <span class="gold">duplo skuplji</span></h2>
<div class="big" style="margin-top:50px">{n(IDX, 2)}</div>
<div class="lead" style="margin-top:10px">RGZ indeks cena stanova, 3. kvartal 2026.<br>Početak 2019. = <span class="gold">100</span></div>
<div class="card" style="font-size:32px"><b>+104%</b>Prosečan stan koji je u prvom kvartalu 2019. vredeo 100.000 €, po indeksu danas vredi oko 204.000 €.</div>""",
    SRC + " Obračun STANOLOGIJA: 203,96 ÷ 100 = 2,04 (prosek za Srbiju, ne cena konkretnog stana).",
    alt="Slajd 2/9, STANOLOGIJA. Naslov: Od 2019. kvadrat je duplo skuplji. Veliki broj 203,96: RGZ indeks cena stanova za Srbiju u 3. kvartalu 2026, gde je prvi kvartal 2019. jednak 100. Kartica: plus 104 odsto, prosečan stan koji je u prvom kvartalu 2019. vredeo 100.000 evra, po indeksu danas vredi oko 204.000 evra. Izvor: RGZ, saopštenje 1.12.2026. Obračun STANOLOGIJA: 203,96 podeljeno sa 100, prosek za Srbiju, ne cena konkretnog stana.")

# 3 FORMULA
add("""<div class="kick">Formula RGZ</div><h2>Izračunaj sam<br>za 10 sekundi</h2>
<div class="formula">Cena kupovine × indeks danas<div class="ln"></div>indeks iz perioda kupovine</div>
<div class="li" style="margin-top:34px">Indeks <b>danas</b> = poslednji objavljeni (3. kvartal 2026)</div>
<div class="li">Indeks <b>tada</b> = kvartal kada si kupio stan</div>
<div class="li">Indeksi po kvartalima od 2019. su u <b>tabeli u izveštaju RGZ</b> (rgz.gov.rs)</div>""",
    "Izvor: RGZ, saopštenje uz indeks cena stanova za 3. kvartal 2026 (1.12.2026). Rezultat je procena tržišne vrednosti po proseku, ne ponuda kupca.",
    alt="Slajd 3/9, STANOLOGIJA. Naslov: Izračunaj sam za 10 sekundi. Formula RGZ u okviru: cena kupovine puta indeks danas, podeljeno indeksom iz perioda kupovine. Indeks danas je poslednji objavljeni, za 3. kvartal 2026. Indeks tada je kvartal kada si kupio stan. Indeksi po kvartalima od 2019. su u tabeli u izveštaju RGZ na rgz.gov.rs. Izvor: RGZ, saopštenje 1.12.2026. Rezultat je procena po proseku, ne ponuda kupca.")

# 4 PRIMER RGZ
add(f"""<div class="kick">Primer RGZ · novogradnja, Beograd</div><h2>Kupljen 2020.<br>za 150.000 €</h2>
<table class="tbl">
<tr><td>Cena kupovine<small>3. kvartal 2020.</small></td><td class="r dim">150.000 €</td></tr>
<tr><td>Indeks tada<small>Beograd, novogradnja</small></td><td class="r dim">{n(I_KUP, 2)}</td></tr>
<tr><td>Indeks danas<small>3. kvartal 2026.</small></td><td class="r dim">{n(I_DANAS, 2)}</td></tr>
<tr><td>Vrednost danas</td><td class="r">237.258 €</td></tr>
</table>
<div class="card" style="font-size:31px"><b>+{n(DANAS-KUP)} €</b>ili oko {n((DANAS/KUP-1)*100)}% za šest godina.</div>""",
    f"{SRC} Računica: 150.000 × 184,46 ÷ 116,62. Neki mediji zaokružuju na „240.000 €”.",
    alt=f"Slajd 4/9, STANOLOGIJA. Naslov: Kupljen 2020. za 150.000 evra. Primer RGZ za novogradnju u Beogradu, tabela: cena kupovine u 3. kvartalu 2020. 150.000 evra; indeks tada 116,62; indeks danas, 3. kvartal 2026, 184,46; vrednost danas 237.258 evra. Kartica: plus {n(DANAS-KUP)} evra, oko {n((DANAS/KUP-1)*100)} odsto za šest godina. Računica: 150.000 puta 184,46 podeljeno sa 116,62. Izvor: RGZ, saopštenje 1.12.2026.")

# 5 STARI VS NOVI
add("""<div class="kick">Rast za godinu dana</div><h2>Stari stanovi rastu<br><span class="gold">brže od novih</span></h2>
<div class="duo">
<div class="c h"><div class="n">Postojeći<br>stanovi</div><div class="g">+5,49%</div><div class="t">starogradnja i već prodavani stanovi</div></div>
<div class="c"><div class="n">Novi<br>stanovi</div><div class="g">+3,55%</div><div class="t">prva prodaja, od investitora</div></div>
</div>
<div class="card" style="font-size:31px"><b>+4,83%</b>sve zajedno za godinu. Samo u poslednjem kvartalu: +1,13%.</div>""",
    SRC + " Godišnja promena: 3. kv. 2026 prema 3. kv. 2025.",
    alt="Slajd 5/9, STANOLOGIJA. Naslov: Stari stanovi rastu brže od novih. Dve kartice, rast cena za godinu dana: postojeći stanovi, starogradnja i već prodavani, plus 5,49 odsto; novi stanovi, prva prodaja od investitora, plus 3,55 odsto. Ispod: plus 4,83 odsto svi stanovi zajedno za godinu, a u poslednjem kvartalu plus 1,13 odsto. Izvor: RGZ indeks cena stanova, 3. kvartal 2026, saopštenje 1.12.2026.")

# 6 REGIONI
add(f"""<div class="kick">Rast cena za godinu, po regionu</div><h2>Najbrže ne raste<br><span class="gold">Beograd</span></h2>
<div class="compact" style="margin-top:60px">{bars(REG, 5.63, lambda v: "+" + n(v, 2) + "%", hi=lambda v: v >= 5.6)}</div>
<div class="note">Najveći godišnji rast imaju južna i istočna Srbija. Beograd je drugi, Šumadija i zapadna Srbija poslednji.</div>""",
    SRC + " Godišnja stopa rasta indeksa, 3. kv. 2026 prema 3. kv. 2025.",
    alt="Slajd 6/9, STANOLOGIJA. Naslov: Najbrže ne raste Beograd. Horizontalni stubičasti grafikon, godišnji rast cena stanova po regionu u 3. kvartalu 2026: Južna i Istočna Srbija plus 5,63 odsto, najviše; Grad Beograd plus 5,04; Vojvodina plus 4,54; Šumadija i Zapadna Srbija plus 4,26, najmanje. Izvor: RGZ indeks cena stanova, saopštenje 1.12.2026.")

# 7 PROMET
add("""<div class="kick">3. kvartal 2026 · Srbija</div><h2>Ko je kupovao</h2>
<table class="tbl">
<tr><td>Kupoprodaja stanova<small>+3,2% u odnosu na 3. kv. 2025.</small></td><td class="r">12.137</td></tr>
<tr><td>Ukupna vrednost<small>+18,2% za godinu</small></td><td class="r">1,3 mlrd €</td></tr>
<tr><td>Stanovi kupljeni na kredit<small>udeo u ugovorima za stanove</small></td><td class="r">36%</td></tr>
<tr><td>Najskuplji kvadrat<small>Savski venac, Beograd</small></td><td class="r">10.850 €</td></tr>
</table>""",
    "Izvori: RGZ, saopštenje 1.12.2026 (N1, B92); kredit i rekord: RGZ preko agencije Beta (Danas, 2.12.2026). Najskuplji kvadrat: „oko 10.850 €”.")

# 8 ZAKLJUCAK
add("""<div class="kick">Pre nego što okačiš oglas</div><h2>Indeks nije<br>cena <span class="gold">tvog</span> stana</h2>
<div class="li" style="margin-top:40px">Indeks je <b>prosek</b> za region i tip stana. Sprat, stanje, lift i ulica menjaju cenu.</div>
<div class="li">Pokazuje cene iz <b>stvarnih ugovora</b>, ne iz oglasa. Oglasne cene su obično više.</div>
<div class="li">Dobar je za <b>proveru</b>: da li te agent potcenjuje ili precenjuje.</div>
<div class="li">Rast vrednosti nije zarada dok ne prodaš, a i sledeći stan je poskupeo.</div>""",
    "Metod RGZ: hedonička regresija nad cenama iz Registra cena nepokretnosti (overeni ugovori). Ostale tvrdnje: mišljenje STANOLOGIJA.")

# 9 CTA
add("""<div style="margin-top:120px"><div class="kick">Formula u jednom redu</div>
<h1 style="font-size:92px">Cena × indeks danas<br><span class="gold">÷ indeks tada</span></h1>
<div class="lead">Pošalji ovo roditeljima (ili komšiji) koji su kupili stan pre 2020. i misle da „ništa ne vredi”.</div>
<div class="tag">Prati @stanologija · sutra: kuriozitet iz gradnje</div></div>""",
    "Izvor formule: RGZ, 1.12.2026.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
print(DANAS, DANAS-KUP, (DANAS/KUP-1)*100)
