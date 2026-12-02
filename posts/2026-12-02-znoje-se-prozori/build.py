import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Tačka rose (Magnus, a=17,62, b=243,12 °C). Provera: 20 °C / 55% = 10,7 °C, isto kao tabela 3.3.1.1 Pravilnika o EE zgrada.
def es(t): return 6.112 * math.exp(17.62 * t / (243.12 + t))
def rosa(t, rh):
    g = math.log(rh / 100) + 17.62 * t / (243.12 + t)
    return 243.12 * g / (17.62 - g)
# Temperatura unutrašnje površine stakla: θsi = θi − U · Rsi · (θi − θe), Rsi = 0,13 m²K/W (unutrašnji površinski otpor).
TI, RSI = 20, 0.13
def staklo(u, te): return TI - u * RSI * (TI - te)
def max_rh(ts): return 100 * es(ts) / es(TI)
STAKLA = [("Jednostruko staklo", "U ≈ 6", 6), ("Staro dvostruko", "U ≈ 3", 3), ("Nov prozor, max po pravilniku", "U = 1,5", 1.5)]
# East Devon Council: "Extra Water" po aktivnosti dnevno (pinte; UK pinta = 0,568 l)
PINT = 0.568
VODA = [("Veš se suši u stanu", 9), ("Kuvanje i čajnik", 6), ("Dvoje ljudi ceo dan kod kuće", 3), ("Kupanje ili tuširanje", 2), ("Pranje sudova", 2)]
UKUPNO = 22

def n(x, d=0): return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def l(p): return n(p * PINT, 1) + " l"

OBR_STAKLO = ("Obračun STANOLOGIJA: temp. stakla = 20 − U × 0,13 × (20 − spolja); sredina stakla, bez okvira i ivica (tamo je hladnije). "
              "U vrednosti: Engineering ToolBox (jednostruko ~6, dvostruko ~3 W/m²K); 1,50 = Umax, Pravilnik o EE zgrada (Sl. glasnik RS 61/2011), tab. 3.4.1.3.")

EXTRA = """
.tbl{margin-top:36px;width:100%;border-collapse:collapse;font-size:33px}
.tbl td{padding:17px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:50px;white-space:nowrap;padding-left:18px;color:var(--gold)}
.tbl td.r.dim{color:var(--muted)}
.tbl th{font-size:22px;color:var(--muted);font-weight:600;text-align:right;letter-spacing:2px;padding-bottom:6px}
.tbl th:first-child{text-align:left}
.tbl small{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.li{font-size:31px;line-height:1.4;padding:15px 0 15px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:7px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add("""<div style="margin-top:120px"><div class="kick">Zima · stan · vlaga</div>
<h1>Zašto ti se<br>znoje <span class="gold">prozori?</span></h1>
<div class="lead">Nije kvar prozora. To je voda iz tvog stana: koliko je ima, na kojoj temperaturi se pretvara u kapi i kako da prestane.</div>
<div class="tag">Prevuci →</div></div>""")

# 2 TACKA ROSE
rows = "".join(f'<tr><td>Vlažnost {rh}%</td><td class="r{"" if rh == 55 else " dim"}">{n(rosa(20, rh), 1)} °C</td></tr>' for rh in (40, 50, 55, 60, 70))
add(f"""<div class="kick">Soba 20 °C</div><h2>Svaka površina<br>hladnija od ovoga<br>se <span class="gold">orosi</span></h2>
<table class="tbl"><tr><th>VLAŽNOST VAZDUHA</th><th>TAČKA ROSE</th></tr>{rows}</table>
<div class="note" style="margin-top:26px">Što je vazduh vlažniji, kapi se javljaju na toplijem staklu.</div>""",
    "Obračun STANOLOGIJA: tačka rose (Magnus formula). Vrednost za 55% (10,7 °C) je i u tabeli 3.3.1.1 Pravilnika o energetskoj efikasnosti zgrada (Sl. glasnik RS 61/2011).",
    alt="Slajd 2/9, STANOLOGIJA. Naslov: Svaka površina hladnija od ovoga se orosi. Tabela tačke rose za sobu od 20 °C: vlažnost 40% = 6,0 °C, 50% = 9,3 °C, 55% = 10,7 °C, 60% = 12,0 °C, 70% = 14,4 °C. Što je vazduh vlažniji, kapi se javljaju na toplijem staklu. Obračun STANOLOGIJA po Magnus formuli; vrednost za 55% je i u tabeli 3.3.1.1 Pravilnika o energetskoj efikasnosti zgrada Srbije.")

# 3 ODAKLE VODA
rows = "".join(f'<tr><td>{t}</td><td class="r{"" if p >= 6 else " dim"}">{l(p)}</td></tr>' for t, p in VODA)
add(f"""<div class="kick">Odakle voda, dnevno</div><h2>Stan ispusti<br>oko <span class="gold">{l(UKUPNO)}</span> vode</h2>
<table class="tbl">{rows}</table>
<div class="note" style="margin-top:24px">Najveći izvor: <span class="gold">veš na sušilici ili radijatoru</span>.</div>""",
    f"Izvor: East Devon District Council (UK), tabela \"Extra Water\": 9 / 6 / 3 / 2 / 2 pinte, ukupno 22 pinte. Preračun STANOLOGIJA: 1 pinta = 0,568 l. Četvoročlano domaćinstvo: 6–12 l dnevno (Dnevnik.hr, prema Fenix magazinu).",
    alt=f"Slajd 3/9, STANOLOGIJA. Naslov: Stan ispusti oko {l(UKUPNO)} vode dnevno. Tabela: veš se suši u stanu {l(9)}, kuvanje i čajnik {l(6)}, dvoje ljudi ceo dan kod kuće {l(3)}, kupanje ili tuširanje {l(2)}, pranje sudova {l(2)}. Najveći izvor je veš na sušilici ili radijatoru. Izvor: East Devon District Council (UK), tabela Extra Water u pintama, preračun STANOLOGIJA (1 pinta = 0,568 l). Četvoročlano domaćinstvo 6 do 12 litara dnevno prema Dnevnik.hr.")

# 4 TEMPERATURA STAKLA
rows = "".join(f'<tr><td>{t}<small>{u}</small></td><td class="r{" dim" if uu == 6 else ""}">{n(staklo(uu, 0), 1)} °C</td><td class="r{" dim" if uu == 6 else ""}">{n(staklo(uu, -5), 1)} °C</td></tr>' for t, u, uu in STAKLA)
add(f"""<div class="kick">Unutra 20 °C</div><h2>Koliko je hladno<br>tvoje <span class="gold">staklo</span></h2>
<table class="tbl"><tr><th>PROZOR</th><th>NAPOLJU 0 °C</th><th>−5 °C</th></tr>{rows}</table>
<div class="note" style="margin-top:24px">Jednostruko staklo je hladnije od tačke rose već pri 40% vlage.</div>""",
    OBR_STAKLO,
    alt=f"Slajd 4/9, STANOLOGIJA. Naslov: Koliko je hladno tvoje staklo, kad je unutra 20 °C. Tabela, temperatura unutrašnje strane stakla kad je napolju 0 °C i −5 °C: jednostruko staklo (U oko 6) {n(staklo(6,0),1)} i {n(staklo(6,-5),1)} °C; staro dvostruko (U oko 3) {n(staklo(3,0),1)} i {n(staklo(3,-5),1)} °C; nov prozor po pravilniku (U 1,5) {n(staklo(1.5,0),1)} i {n(staklo(1.5,-5),1)} °C. Jednostruko staklo je hladnije od tačke rose već pri 40% vlage. Obračun STANOLOGIJA za sredinu stakla, bez okvira i ivica.")

# 5 GRANICA VLAGE
rows = "".join(f'<tr><td>{t}<small>{u}</small></td><td class="r{" dim" if uu == 6 else ""}">{n(max_rh(staklo(uu, 0)))}%</td><td class="r{" dim" if uu == 6 else ""}">{n(max_rh(staklo(uu, -5)))}%</td></tr>' for t, u, uu in STAKLA)
add(f"""<div class="kick">Granica pre kapi</div><h2>Najviša vlažnost<br><span class="gold">bez znoja</span></h2>
<table class="tbl"><tr><th>PROZOR</th><th>NAPOLJU 0 °C</th><th>−5 °C</th></tr>{rows}</table>
<div class="note" style="margin-top:24px">Preporuka za stan je 40–60%. Sa starim prozorom, gornja polovina tog raspona već kaplje kad zahladi.</div>""",
    OBR_STAKLO + " Preporuka 40–60%: BRANZ (NZ, 2026); Dnevnik.hr.",
    alt=f"Slajd 5/9, STANOLOGIJA. Naslov: Najviša vlažnost u sobi od 20 °C pri kojoj se staklo još ne znoji. Napolju 0 °C i −5 °C: jednostruko staklo {n(max_rh(staklo(6,0)))}% i {n(max_rh(staklo(6,-5)))}%; staro dvostruko {n(max_rh(staklo(3,0)))}% i {n(max_rh(staklo(3,-5)))}%; nov prozor po pravilniku {n(max_rh(staklo(1.5,0)))}% i {n(max_rh(staklo(1.5,-5)))}%. Preporučena vlažnost u stanu je 40 do 60%; sa starim prozorom gornja polovina tog raspona već kaplje kad zahladi. Obračun STANOLOGIJA, preporuka BRANZ i Dnevnik.hr.")

# 6 ZASTO DOLE I NA IVICAMA
add("""<div class="kick">Zašto baš dole i u uglovima</div><h2>Kapi kreću<br>od <span class="gold">dna stakla</span></h2>
<div class="li" style="margin-top:36px">Vazduh se uz staklo hladi i spušta, pa je <b>donji deo stakla nekoliko stepeni hladniji</b> od gornjeg.</div>
<div class="li">Ivice stakla i ram su slabija tačka od sredine. <b>Metalni ram bez prekida toplotnog mosta</b> znoji se skoro kao jednostruko staklo.</div>
<div class="li">Zavesa i duboka klupica drže topao vazduh dalje od stakla, pa ono ostaje hladnije.</div>""",
    "Izvor: National Research Council Canada, Canadian Building Digest 4, Condensation on Inside Window Surfaces (A. G. Wilson, 1960). Treća stavka je pojednostavljeno objašnjenje STANOLOGIJA.")

# 7 PROVETRAVANJE
add("""<div class="kick">Šta da radiš 1: provetri kratko</div><h2>Širom otvoreno,<br>ne <span class="gold">na kip</span> ceo dan</h2>
<table class="tbl">
<tr><td>Napolju ispod 0 °C</td><td class="r">5 min</td></tr>
<tr><td>Napolju 0–10 °C</td><td class="r">10 min</td></tr>
<tr><td>Napolju iznad 10 °C</td><td class="r">15 min</td></tr>
</table>
<div class="li" style="margin-top:26px"><b>3–4 puta dnevno</b>: posle spavanja, posle kuvanja i tuširanja. Radijator utišaj dok je otvoreno.</div>""",
    "Izvor: Dnevnik.hr, prema savetima udruženja Fenster + Fassade (Nemačka). Hladan spoljni vazduh nosi malo vode, pa kad se zagreje u stanu, vlažnost pada.")

# 8 MANJE VODE + ZAKLJUCAK
add("""<div class="kick">Šta da radiš 2: manje vode u vazduhu</div><h2>Znoj na staklu je<br>tvoj <span class="gold">higrometar</span></h2>
<div class="li" style="margin-top:30px">Poklopac na šerpu, aspirator tokom kuvanja i <b>još ~20 min posle</b>.</div>
<div class="li">Veš <b>ne na radijator</b>. Ako mora u stan: kupatilo, zatvorena vrata, odškrinut prozor ili ventilator.</div>
<div class="li">Ne zatvaraj ventilacione rešetke. Drži stan ravnomerno zagrejan, bez ledenih soba.</div>
<div class="li">Kupuješ prozor? Pravilnik dozvoljava <b>najviše U = 1,50 W/m²K</b>. Traži taj broj u ponudi.</div>""",
    "Izvori: East Devon District Council; Hinckley & Bosworth Borough Council (2026); Pravilnik o EE zgrada (Sl. glasnik RS 61/2011), tab. 3.4.1.3, za nove i renovirane zgrade.")

# 9 CTA
add("""<div style="margin-top:120px"><div class="kick">Veš koji se suši u stanu</div>
<h1 style="font-size:100px">= <span class="gold">5 litara</span><br>vode dnevno</h1>
<div class="lead">Pošalji ovo cimeru (ili ukućanu) koji suši veš na radijatoru i drži prozor zatvoren.</div>
<div class="tag">Prati @stanologija · sutra: koliko vredi tvoj stan</div></div>""",
    f"Veš sušen u stanu: 9 pinti ≈ {l(9)} dnevno (East Devon District Council).")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
