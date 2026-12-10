import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet, bars

# Izvor A: Lika Express, 27.11.2026 (podaci Ministarstva prostornoga uređenja, graditeljstva i državne imovine objavljeni 27.11.2026)
PRIMLJENO, OBRADJENO, ODOBRENO, ODBIJENO, DOPUNA = 9120, 7802, 6107, 1350, 345
CENA_ODB = 387                       # odbijeno jer je cena >50% iznad službenog proseka
UKUPNO_MIL = "46,6"
PROSEK_POTPORA, PROSEK_PDV, N_PDV, PROSEK_PPN, N_PPN = 7642, 14816, 2233, 3507, 3874
ZG, LSZ = 2457, 32                   # Grad Zagreb (~40%), Ličko-senjska (najmanje)
GOS_PROSEK, GOS_GRANICA = 1280, 1920  # Gospić, službena prosečna cena 2026 i granica (+50%)
# Izvor B: Index.hr, 25.11.2026 (podaci do 20.11.2026)
PR_CENA, PR_M2, PR_GOD = 2179, 73, 32
assert ODOBRENO + ODBIJENO + DOPUNA == OBRADJENO
assert N_PDV + N_PPN == ODOBRENO

M2, CENA, PPN = 65, 1500, 0.03       # primer Lika Express: dve osobe, 65 m², 1.500 €/m², Gospić
PLACENO = round(M2 * CENA * PPN)      # 2.925
POVRAT = round(M2 * GOS_PROSEK * PPN) # 2.496
assert (PLACENO, POVRAT) == (2925, 2496)

def n(x): return f"{x:,.0f}".replace(",", ".")
def pct(a, b): return f"{100*a/b:.1f}".replace(".", ",")

SRC_A = "Izvor: Ministarstvo prostornoga uređenja, graditeljstva i državne imovine RH, podaci od 27.11.2026 (Lika Express, 27.11.2026)."
SRC_B = "Izvor: Ministarstvo PGDI, podaci do 20.11.2026 (Index.hr, 25.11.2026)."

EXTRA = """
.compact .lab{width:300px;flex-shrink:0;font-size:32px}.row .bar{flex-shrink:0}
.compact .row{margin:0 0 22px}.compact .bar{height:60px}.compact .val{font-size:42px}
.tbl{margin-top:36px;width:100%;border-collapse:collapse;font-size:34px}
.tbl td{padding:16px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:46px;white-space:nowrap;padding-left:20px;color:var(--gold)}
.tbl td.r.dim{color:var(--muted)}
.tbl small{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.tbl th{font-size:24px;color:var(--muted);font-weight:600;text-align:right;padding-bottom:8px;letter-spacing:2px;text-transform:uppercase}
.tbl th.l{text-align:left}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:76px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
.li small{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.x .li:before{content:"✕";color:#E07A5F;font-size:38px;top:14px;left:4px}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add(f"""<div style="margin-top:100px"><div class="kick">Hrvatska · prvi stan · podaci 27.11.2026.</div>
<h1>Država vraća<br>porez. <span class="gold">Svakom<br>šestom ne.</span></h1>
<div class="lead">Odobreno je {UKUPNO_MIL} miliona € povrata za prvi stan. Ali od {n(OBRADJENO)} obrađenih zahteva, {n(ODBIJENO)} je odbijeno. Evo zašto.</div>
<div class="tag">Prevuci →</div></div>""",
    SRC_A,
    alt=f"Naslovni slajd: Država vraća porez. Svakom šestom ne. U Hrvatskoj je za povrat poreza pri kupovini prvog stana odobreno {UKUPNO_MIL} miliona evra, ali od {n(OBRADJENO)} obrađenih zahteva {n(ODBIJENO)} je odbijeno (oko {pct(ODBIJENO, OBRADJENO)} odsto, skoro svaki šesti). Podaci Ministarstva od 27.11.2026.")

# 2 STA JE MERA
add(f"""<div class="kick">Kako mera radi</div><h2>Prvi stan,<br>deo poreza nazad</h2>
<div class="duo">
<div class="c h"><div class="n">Novi stan<br>(plaćen PDV)</div><div class="g">½ PDV-a</div><div class="t">prosečno vraćeno<br><b class="gold">{n(PROSEK_PDV)} €</b> · {n(N_PDV)} odobrenih</div></div>
<div class="c h"><div class="n">Polovan stan<br>(porez na promet)</div><div class="g">ceo porez</div><div class="t">prosečno vraćeno<br><b class="gold">{n(PROSEK_PPN)} €</b> · {n(N_PPN)} odobrenih</div></div>
</div>
<div class="note" style="margin-top:30px">Uslovi: mlađi od 45 godina, prva nekretnina, ugovor potpisan posle 1.1.2025, zahtev u roku od 24 meseca od sticanja vlasništva. Povrat se računa do zakonske osnovice, ne od cene koju si platio.</div>""",
    SRC_A + " Zahteve obrađuje APN.",
    alt=f"Kako mera radi: kupac prvog novog stana dobija nazad polovinu plaćenog PDV-a (prosečno {n(PROSEK_PDV)} evra, {n(N_PDV)} odobrenih zahteva), kupac polovnog stana ceo porez na promet nekretnina (prosečno {n(PROSEK_PPN)} evra, {n(N_PPN)} odobrenih). Uslovi: mlađi od 45 godina, prva nekretnina, ugovor posle 1.1.2025, zahtev u roku od 24 meseca. Povrat je ograničen zakonskom osnovicom.")

# 3 BROJKE
rows = [("Odobreno", ODOBRENO), ("Odbijeno", ODBIJENO), ("Vraćeno na dopunu", DOPUNA)]
add(f"""<div class="kick">{n(PRIMLJENO)} zahteva · {n(OBRADJENO)} obrađeno</div><h2>Šta se desilo<br>sa zahtevima</h2>
<div class="compact" style="margin-top:44px">{bars(rows, ODOBRENO*560/470, n, hi=lambda v: v == ODOBRENO)}</div>
<div class="card" style="font-size:31px;padding:28px 40px"><b style="font-size:52px">{pct(ODBIJENO, OBRADJENO)}% odbijeno</b>Tipičan dobitnik: {PR_GOD} godine, stan od {PR_M2} m², {n(PR_CENA)} € po m². Prosečno vraćeno po domaćinstvu {n(PROSEK_POTPORA)} €.</div>""",
    SRC_A + f" Prosek godina, m² i €/m²: {SRC_B[7:]} Obračun STANOLOGIJA: {n(ODBIJENO)} ÷ {n(OBRADJENO)}.",
    alt=f"Grafikon zahteva za povrat poreza na prvi stan u Hrvatskoj: stiglo {n(PRIMLJENO)}, obrađeno {n(OBRADJENO)}. Od obrađenih: odobreno {n(ODOBRENO)}, odbijeno {n(ODBIJENO)}, vraćeno na dopunu {n(DOPUNA)}. Odbijeno je {pct(ODBIJENO, OBRADJENO)} odsto obrađenih zahteva. Tipičan dobitnik ima {PR_GOD} godine, stan od {PR_M2} m² po {n(PR_CENA)} evra po kvadratu; prosečno vraćeno po domaćinstvu {n(PROSEK_POTPORA)} evra.")

# 4 RAZLOG 1: CENA
add(f"""<div class="kick">Razlog odbijanja br. 1</div><h2>Stan je bio<br><span class="gold">preskup</span></h2>
<div class="big" style="font-size:180px;margin-top:30px">{CENA_ODB}</div>
<div class="lead" style="margin-top:14px">zahteva odbijeno jer je cena po m² bila više od 50% iznad službenog proseka za tu opštinu. To je skoro 29% svih odbijenih.</div>
<div class="card" style="font-size:31px;padding:28px 40px"><b style="font-size:52px">Gospić</b>Službeni prosek {n(GOS_PROSEK)} €/m² → granica {n(GOS_GRANICA)} €/m². Kupiš skuplje: nema povrata.</div>""",
    SRC_A + f" Obračun STANOLOGIJA: {CENA_ODB} ÷ {n(ODBIJENO)} = {pct(CENA_ODB, ODBIJENO)}%; {n(GOS_PROSEK)} × 1,5 = {n(GOS_GRANICA)}.",
    alt=f"Razlog odbijanja broj 1: stan je bio preskup. {CENA_ODB} zahteva odbijeno je jer je cena po kvadratu bila više od 50 odsto iznad službene prosečne cene za opštinu, što je skoro 29 odsto svih odbijenih. Primer Gospić: službeni prosek {n(GOS_PROSEK)} evra po m², granica {n(GOS_GRANICA)} evra po m²; ko kupi skuplje, nema pravo na povrat.")

# 5 PRIMER
add(f"""<div class="kick">Primer · Gospić · dve osobe</div><h2>Platiš jedno,<br>vrate ti manje</h2>
<table class="tbl">
<tr><td>Stan {M2} m² × {n(CENA)} €<small>ispod granice od {n(GOS_GRANICA)} €/m²</small></td><td class="r dim">{n(M2*CENA)} €</td></tr>
<tr><td>Porez na promet 3%<small>od stvarne cene</small></td><td class="r dim">{n(PLACENO)} €</td></tr>
<tr><td>Povrat<small>3% od {M2} m² × službeni prosek {n(GOS_PROSEK)} €</small></td><td class="r">{n(POVRAT)} €</td></tr>
<tr><td>Ostaje na tebi</td><td class="r">{n(PLACENO-POVRAT)} €</td></tr>
</table>
<div class="note" style="margin-top:26px">Povrat se računa po službenoj prosečnoj ceni, ne po onoj iz ugovora. Što više preplatiš, veći deo poreza plaćaš sam.</div>""",
    "Primer: Lika Express, 27.11.2026. Obračun STANOLOGIJA: 65 × 1.500 × 3% = 2.925 €; 65 × 1.280 × 3% = 2.496 €; razlika 429 €.",
    alt=f"Primer, Gospić, dve osobe: stan od {M2} m² po {n(CENA)} evra po kvadratu košta {n(M2*CENA)} evra. Porez na promet nekretnina 3 odsto iznosi {n(PLACENO)} evra. Povrat se računa kao 3 odsto od {M2} m² puta službeni prosek {n(GOS_PROSEK)} evra i iznosi {n(POVRAT)} evra, pa kupcu ostaje {n(PLACENO-POVRAT)} evra. Povrat se računa po službenoj prosečnoj ceni, ne po ceni iz ugovora.")

# 6 KVADRATURA
kv = [(1, 50), (2, 65), (3, 80), (4, 90)]
tr = "<tr><th class='l'>Domaćinstvo</th><th>Povrat do</th><th>Kupiš max.</th></tr>" + "".join(
    f'<tr><td>{o} {"osoba" if o == 1 else "osobe"}</td><td class="r">{m} m²</td><td class="r dim">{str(m*1.5).replace(".0","").replace(".",",")} m²</td></tr>' for o, m in kv)
add(f"""<div class="kick">Zamka br. 2: kvadratura</div><h2>Veći stan,<br>isti povrat</h2>
<table class="tbl">{tr}</table>
<div class="note" style="margin-top:26px">Smeš da kupiš do 50% veći stan, ali povrat ide samo za priznate kvadrate. Četvoročlana porodica u stanu od 135 m² dobija povrat za 90 m². Preko 135 m²: ništa. Za kuće su površine veće za 50%.</div>""",
    SRC_B + " Obračun STANOLOGIJA: maksimum = priznata površina × 1,5.",
    alt="Tabela priznate površine po domaćinstvu: 1 osoba povrat do 50 m², može kupiti najviše 75 m²; 2 osobe 65 i 97,5 m²; 3 osobe 80 i 120 m²; 4 osobe 90 i 135 m². Povrat ide samo za priznate kvadrate: četvoročlana porodica u stanu od 135 m² dobija povrat za 90 m², a preko 135 m² nema prava. Za kuće su površine veće za 50 odsto.")

# 7 OSTALI RAZLOZI
add("""<div class="kick">Ostali razlozi odbijanja</div><h2>Gde još<br>ljudi padnu</h2>
<div class="x" style="margin-top:30px">
<div class="li">Ugovor potpisan pre 1.1.2025.</div>
<div class="li">Napunjeno 45 godina do podnošenja zahteva</div>
<div class="li">Već imaš drugu nekretninu</div>
<div class="li">Više zahteva iz istog domaćinstva</div>
<div class="li">Prodaš, izdaješ ili se odseliš u roku od 5 godina<small>tada se novac po pravilu vraća, sa kamatom</small></div>
</div>""",
    "Izvori: Index.hr, 25.11.2026; Lika Express, 27.11.2026. Ministarstvo za ove razloge nije objavilo broj odbijenih.")

# 8 ZAKLJUCAK
add(f"""<div class="kick">Zaključak</div><h2>Pre nego što<br>potpišeš, proveri</h2>
<div style="margin-top:30px">
<div class="li"><b>Službeni prosek €/m²</b> za tu opštinu × 1,5 = tvoja granica cene.</div>
<div class="li"><b>Priznate kvadrate</b> za tvoje domaćinstvo (50 / 65 / 80 / 90 m²).</div>
<div class="li"><b>Rok:</b> 24 meseca od sticanja vlasništva. Obrada 60 dana, isplata 90 dana od konačnog rešenja.</div>
<div class="li"><b>5 godina</b> stan mora da ostane tvoj dom.</div>
</div>
<div class="note">Od {n(ODBIJENO)} odbijenih, {CENA_ODB} je moglo da se izbegne proverom cene pre ugovora.</div>""",
    "Izvori: Index.hr, 25.11.2026; Lika Express, 27.11.2026. Poslednja rečenica je mišljenje STANOLOGIJA.")

# 9 CTA
add(f"""<div style="margin-top:110px"><div class="kick">Prvi stan u Hrvatskoj</div>
<h1 style="font-size:100px">Proveri cenu<br><span class="gold">pre ugovora</span></h1>
<div class="lead">Pošalji ovo nekome ko kupuje prvi stan u Hrvatskoj, pre nego što potpiše.</div>
<div class="tag">Prati @stanologija · sutra: mere za tvoj stan</div></div>""",
    "Podaci: Ministarstvo PGDI, 27.11.2026 (Lika Express); Index.hr, 25.11.2026.",
    alt="Prvi stan u Hrvatskoj: proveri cenu pre ugovora. Pošalji ovo nekome ko kupuje prvi stan u Hrvatskoj, pre nego što potpiše. Prati @stanologija.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
