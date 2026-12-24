import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 24.12.2026):
# Ledkia, "Recommended lighting levels in dwellings" (objavljeno 8.11.2022, izmenjeno 10.7.2025), okvirne vrednosti
#   (za stanove nema standarda kao UNE-EN 12464): kuhinja opšte 200 lx, pult/ostrvo 500; kupatilo opšte 100, ogledalo 300;
#   hodnik i stepenice u stanu 100; spavaća opšte 50-100, čitanje uz uzglavlje 150-300; dečja soba opšte 200, radni sto 500;
#   dnevna/trpezarija opšte 100, TV 50, čitanje 150-300, trpezarijski sto 150.
# Česke stavby, "Lux, lumen a osvětlení..." (4.1.2022, ažurirano 22.11.2024): WC, garderober, predsoblje, kupatilo, trpezarija ~200 lx;
#   hodnici 100; stepenice 150; dečja soba i dnevna sa kutkom za čitanje ~300; seckanje u kuhinji 500 lx; nijedna boravišna
#   prostorija ispod 200 lx, idealno ~300; lumeni = luksi x m²; LED 70-180 lm/W, sijalica sa vlaknom 10-15 lm/W.
# Calex (16.10.2025): lux = lumen po m².
# Uredba (EZ) 244/2009, Prilog II, tačka 3.1(i), Tabela 6 (legislation.gov.uk): LED 25 W = 249 lm, 40 W = 470, 60 W = 806,
#   75 W = 1.055, 100 W = 1.521 lm.
# LEDVANCE (beta-q.ledvance.com, bez datuma): preporuke 2-5x više od ostalih (dnevna 108-215 lx, kuhinja 215-538).
# Obračun STANOLOGIJA: lumeni = luksi x m² (gornja vrednost opsega), broj sijalica = lumeni / 806.
LED60 = 806
ROOMS = [("Dnevna soba", 20, 100), ("Kuhinja", 10, 200), ("Spavaća soba", 12, 100),
         ("Dečja soba", 12, 200), ("Hodnik", 6, 100), ("Kupatilo", 5, 100)]
def n(x): return f"{x:,.0f}".replace(",", ".")
def f1(x): return f"{x:.1f}".replace(".", ",")
for r, a, lx in ROOMS:
    print(r, a * lx, f1(a * lx / LED60))
print("kuhinja pult", 1.8 * 500, 10 * 200 + 1.8 * 500)

def rbars(rows, maxv):
    out = ""
    for lab, v, txt, on in rows:
        w = int(520 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{txt}</div></div>'
    return out

EXTRA = """
h1{line-height:1.12}h2{line-height:1.18}
.row{margin:0 0 26px}
.lab{width:330px;min-width:330px;flex-shrink:0;font-size:32px}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:60px}.val{font-size:40px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:24px 36px;margin-top:24px;font-size:31px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:48px;color:var(--gold);display:block}
.chk{font-size:32px;line-height:1.42;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
.formula{font-family:Oswald;font-weight:600;font-size:64px;color:var(--gold);margin-top:34px;text-transform:uppercase}
table.t{width:100%;border-collapse:collapse;margin-top:30px;font-size:33px}
table.t th{font-family:Oswald;font-weight:600;font-size:26px;line-height:1.2;text-align:left;color:var(--muted);padding:10px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:15px 8px;border-bottom:1px solid #2A4562}
table.t td.v{font-family:Oswald;font-weight:600;font-size:40px;color:var(--gold)}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Rasveta · mere za stan</div>
<h1>Koliko svetla<br><span class="gold">traži tvoja soba?</span></h1>
<div class="lead">Vati ti ne govore ništa. Kuhinjskom pultu treba 5 puta više svetla nego dnevnoj sobi. Evo brojki po prostoriji.</div>
<div class="tag">Prevuci →</div></div>""",
    "Okvirne vrednosti: Ledkia (jul 2025): pult 500 lx, dnevna opšte 100 lx. Obračun STANOLOGIJA.",
    alt="Naslovni slajd, STANOLOGIJA: Koliko svetla traži tvoja soba? Vati ti ne govore ništa. Kuhinjskom pultu treba 5 puta više svetla nego dnevnoj sobi: okvirno 500 luksa na pultu prema 100 luksa opšteg svetla u dnevnoj sobi (Ledkia, 2025). Brojke po prostoriji na sledećim slajdovima.")

add("""<div class="kick">Tri reči sa kutije</div><h2>Lumen, luks<br><span class="gold">i vat</span></h2>
<div class="def"><b>Lumen (lm)</b>koliko svetla daje sijalica. Ovo gledaš na pakovanju.</div>
<div class="def"><b>Luks (lx)</b>koliko svetla padne na površinu: 1 lx = 1 lumen po m².</div>
<div class="def"><b>Vat (W)</b>koliko struje troši. LED daje 70–180 lm po vatu, stara sijalica sa vlaknom 10–15.</div>""",
    "Izvori: Calex (okt. 2025); České stavby (ažurirano nov. 2024).")

gen = [("Spavaća soba<small>opšte</small>", 100, "50–100 lx", False), ("Dnevna soba<small>opšte</small>", 100, "100 lx", False),
       ("Kupatilo<small>opšte</small>", 100, "100 lx", False), ("Hodnik<small>u stanu</small>", 100, "100 lx", False),
       ("Trpezarijski sto<small>na stolu</small>", 150, "150 lx", False), ("Kuhinja<small>opšte</small>", 200, "200 lx", True),
       ("Dečja soba<small>opšte</small>", 200, "200 lx", True)]
add(f"""<div class="kick">Opšte svetlo · okvirno</div><h2>Koliko luksa<br><span class="gold">po prostoriji</span></h2>
<div style="margin-top:36px">{rbars(gen, 200)}</div>
<div class="note">Za stanove nema obaveznog standarda. Ovo su okvirne preporuke, merene uglavnom na podu.</div>""",
    "Izvor: Ledkia, Recommended lighting levels in dwellings (izmenjeno jul 2025), okvirne vrednosti.",
    alt="Slajd 3/9, STANOLOGIJA. Grafikon: okvirno opšte svetlo po prostoriji u luksima, prema Ledkia (2025). Spavaća soba 50 do 100 lx. Dnevna soba 100 lx. Kupatilo 100 lx. Hodnik u stanu 100 lx. Trpezarijski sto 150 lx na stolu. Kuhinja 200 lx. Dečja soba 200 lx. Za stanove nema obaveznog standarda, ovo su okvirne preporuke.")

task = [("TV<small>ambijent</small>", 50, "50 lx", False), ("Čitanje<small>uz krevet, fotelju</small>", 300, "150–300 lx", False),
        ("Ogledalo<small>u visini lica</small>", 300, "300 lx", False), ("Radni sto<small>dečja soba</small>", 500, "500 lx", True),
        ("Kuhinjski pult<small>radna površina</small>", 500, "500 lx", True)]
add(f"""<div class="kick">Svetlo za zadatak</div><h2>Gde treba<br><span class="gold">najviše svetla</span></h2>
<div style="margin-top:36px">{rbars(task, 500)}</div>
<div class="note">Pult i radni sto traže 2,5 puta više od kuhinje u celini. Zato luster nije dovoljan: treba lampa iznad zadatka.</div>""",
    "Izvor: Ledkia (jul 2025). Pult 500 lx potvrđuje i České stavby (nov. 2024). Obračun STANOLOGIJA: 500 ÷ 200.",
    alt="Slajd 4/9, STANOLOGIJA. Grafikon: koliko svetla treba za pojedine zadatke, prema Ledkia (2025). Uz televizor 50 lx ambijentalnog svetla. Čitanje uz krevet ili fotelju 150 do 300 lx. Ogledalo u kupatilu 300 lx u visini lica. Radni sto u dečjoj sobi 500 lx. Kuhinjski pult 500 lx. Pult i radni sto traže 2,5 puta više svetla od opšteg svetla u kuhinji, zato treba posebna lampa iznad radne površine.")

add("""<div class="kick">Jedna formula</div><h2>Koliko lumena<br><span class="gold">da kupiš?</span></h2>
<div class="formula">lumeni = luksi × m²</div>
<div class="def"><b>Kuhinja 10 m²</b>200 lx × 10 m² = 2.000 lm za plafon.</div>
<div class="def"><b>Pult 3 × 0,6 m</b>500 lx × 1,8 m² = 900 lm samo iznad pulta. Ukupno 2.900 lm.</div>
<div class="note">Pojednostavljeno: deo svetla upiju zidovi i nameštaj, pa je ovo donja granica.</div>""",
    "Formula: České stavby (nov. 2024). Luksi: Ledkia (jul 2025). Obračun STANOLOGIJA, primer kuhinje.")

tr = "".join(f'<tr><td>{r}</td><td>{a} m²</td><td>{lx} lx</td><td class="v">{n(a * lx)} lm</td><td>{f1(a * lx / LED60)}</td></tr>' for r, a, lx in ROOMS)
add(f"""<div class="kick">Primer stana · sačuvaj</div><h2>Lumeni<br><span class="gold">po sobi</span></h2>
<table class="t"><tr><th>Prostorija</th><th>Površina</th><th>Opšte</th><th>Lumeni</th><th>Sijalica<br>„60 W”</th></tr>{tr}</table>
<div class="note">„60 W” = LED od 806 lm. Bez lampi za čitanje, pult i ogledalo.</div>""",
    "Obračun STANOLOGIJA: luksi (Ledkia, jul 2025; gornja vrednost) × m²; ÷ 806 lm (Uredba EZ 244/2009, Prilog II, tabela 6).",
    alt="Slajd 6/9, STANOLOGIJA. Tabela, obračun STANOLOGIJA: lumeni opšteg svetla po sobi = luksi puta kvadrati, i broj LED sijalica jačine kao stara od 60 W (806 lumena). Dnevna soba 20 m², 100 lx: 2.000 lm, 2,5 sijalice. Kuhinja 10 m², 200 lx: 2.000 lm, 2,5. Spavaća soba 12 m², 100 lx: 1.200 lm, 1,5. Dečja soba 12 m², 200 lx: 2.400 lm, 3,0. Hodnik 6 m², 100 lx: 600 lm, 0,7. Kupatilo 5 m², 100 lx: 500 lm, 0,6. Bez lampi za čitanje, pult i ogledalo.")

w = [("25 W", 249), ("40 W", 470), ("60 W", 806), ("75 W", 1055), ("100 W", 1521)]
wr = "".join(f'<tr><td>Stara sijalica {a}</td><td class="v">{n(b)} lm</td></tr>' for a, b in w)
add(f"""<div class="kick">Prevodilac za radnju</div><h2>Vati u<br><span class="gold">lumene</span></h2>
<table class="t"><tr><th>Ako si navikao na</th><th>LED najmanje</th></tr>{wr}</table>
<div class="note">Na pakovanju traži lumene. „Kao 60 W” znači bar 806 lm, a LED pri tome troši višestruko manje struje.</div>""",
    "Izvor: Uredba (EZ) 244/2009, Prilog II, tačka 3.1(i), tabela 6 (ekvivalentna snaga, LED).",
    alt="Slajd 7/9, STANOLOGIJA. Tabela: koliko lumena mora da ima LED sijalica da bi se prodavala kao zamena za staru sijalicu, prema Uredbi EZ 244/2009, Prilog II, tabela 6. Kao 25 W: 249 lm. Kao 40 W: 470 lm. Kao 60 W: 806 lm. Kao 75 W: 1.055 lm. Kao 100 W: 1.521 lm. Na pakovanju traži lumene.")

add("""<div class="kick">Pre nego što kupiš luster</div><h2>Svetlo<br><span class="gold">u slojevima</span></h2>
<div class="chk"><b>Plafon za opšte</b>, lampa za zadatak: pult, ogledalo, sto, čitanje.</div>
<div class="chk"><b>Brojevi se razlikuju:</b> češki izvor traži da nijedna soba za boravak ne bude ispod 200 lx, idealno ~300.</div>
<div class="chk"><b>Prigušivač (dimer)</b> rešava razliku: jače za rad, slabije za TV.</div>
<div class="chk"><b>Na kutiji:</b> lumeni, ne vati.</div>""",
    "Izvori: České stavby (nov. 2024); Ledkia (jul 2025). Preporuke, ne propis; LEDVANCE navodi i 2–5× više vrednosti.")

add("""<div style="margin-top:110px"><div class="kick">Rasveta</div>
<h1 style="font-size:104px">Prvo lumeni.<br><span class="gold">Pa luster.</span></h1>
<div class="lead">Pošalji ovo onome ko oprema novi stan ili se žali da mu je kuhinja mračna.</div>
<div class="tag">Prati @stanologija · sutra: koliko vode troši tuš, a koliko kada</div></div>""",
    "Okvirne preporuke proizvođača i stručnih tekstova; za stanove nema obaveznog standarda.",
    alt="Prvo lumeni, pa luster. Pošalji ovo onome ko oprema novi stan ili se žali da mu je kuhinja mračna. Prati @stanologija, sutra: koliko vode troši tuš, a koliko kada. Okvirne preporuke proizvođača i stručnih tekstova; za stanove nema obaveznog standarda.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
