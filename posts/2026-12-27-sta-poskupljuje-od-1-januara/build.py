import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 27.12.2026):
# V = Beogradska voda: palilula.info 7.12.2026 (NO BVK 25.9.2026, rešenje gradonačelnika 38-5498/26-G od 20.11.2026, od 1.1.2027):
#   voda 95,52 -> 106,51 din/m3, kanalizacija 38,60 -> 43,04, pogonska spremnost 209,96 -> 234,10 din/mes; +11,5%;
#   tročlano domaćinstvo 15 m3: ~255 din/mes, ~3.060/god (Alo preko palilula.info, srpske.rs 3.12.2026); B92 3.12.2026 "oko 250".
# G = BG grejanje (PREDLOG): Danas/RTS 11.12.2026: NO Beogradskih elektrana usvojio predlog, upućen Gradu na odobrenje;
#   po m2 +12,94%, varijabilni deo (po potrošnji) +17,41%; gas okt +18%, nov +17%; dug Srbijagasu ~5,1 mlrd din.
#   Alo i 24sedam 14.12.2026: sada 153,94 din/m2 sa PDV (Infostan), predlog ~173,86; 60 m2 9.236 -> 10.432 (+1.195/mes, >14.300/god).
# NS = nsreporter.rs 4.12.2026: Gradsko veće dalo saglasnost, od januara: po m2 +7,11%, topla voda +5,51%, cena toplote +15,7%, snaga +4,68%.
# S = struja (ZAHTEV): EPS AERS-u 30.11.2026 +21,8% (GS ~22,2%) (bif.rs 12.12.2026, Republika 26.12.2026);
#   AERS deo troškova precenjen, traži podatke (srpske.rs 8.12.2026); rok 30 / 60 dana (Republika); najranije februar (bif.rs);
#   račun 5.000 -> ~6.090 din (bif.rs); alternativa 15 mlrd din iz budžetske rezerve (Kurir 26.12.2026).
# P = porez na imovinu BG 2027 ~5-6% prosečno (procena Kamatica preko bif.rs 12.12.2026); umanjenje 50% uz prijavu PPI-2 do 31.1.2027 (vidi objavu 17.12).
# Obračun STANOLOGIJA: 255 + 1.195 + 1.090 = 2.540 din/mes; x12 = 30.480 din.

def rbars(rows, maxv, unit=" din"):
    out = ""
    for lab, v, on in rows:
        w = int(430 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{f"{v:,}".replace(",", ".")}{unit}</div></div>'
    return out

EXTRA = """
h1{line-height:1.08}h2{line-height:1.16}
.row{margin:0 0 30px}
.lab{width:370px;min-width:370px;flex-shrink:0;font-size:32px;line-height:1.2}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:62px}.val{font-size:42px}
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
.ok{color:#8FD18B;font-weight:700}.no{color:#E6B256;font-weight:700}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Srbija · računi od januara</div>
<h1>Šta poskupljuje<br><span class="gold">od 1. januara?</span></h1>
<div class="lead">Voda u Beogradu i grejanje u Novom Sadu: odlučeno. Grejanje u Beogradu i struja: za sada samo zahtevi. Evo razlike za stan od 60 m².</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvori: palilula.info 7.12.2026; Danas/RTS 11.12.2026; bif.rs 12.12.2026; Republika 26.12.2026.",
    alt="Naslovni slajd, STANOLOGIJA: Šta poskupljuje od 1. januara? Voda u Beogradu i grejanje u Novom Sadu: odlučeno. Grejanje u Beogradu i struja: za sada samo zahtevi. U nastavku razlika u dinarima za stan od 60 kvadrata. Izvori: palilula.info, Danas/RTS, bif.rs, Republika, decembar 2026.")

rows = "".join(f'<tr><td>{a}</td><td class="v">{b}</td><td>{c}</td></tr>' for a, b, c in [
    ("Voda i kanalizacija, BG", "+11,5%", '<span class="ok">ODLUČENO</span><br><small>od 1.1.2027.</small>'),
    ("Grejanje, Novi Sad", "+7,11%", '<span class="ok">ODLUČENO</span><br><small>od januara, po m²</small>'),
    ("Grejanje, Beograd", "+12,94%", '<span class="no">PREDLOG</span><br><small>čeka Grad</small>'),
    ("Struja, domaćinstva", "+21,8%", '<span class="no">ZAHTEV</span><br><small>čeka AERS</small>'),
    ("Porez na imovinu, BG", "~5–6%", '<span class="no">PROCENA</span><br><small>prosek</small>')])
add(f"""<div class="kick">Prvo razdvoji</div><h2>Šta je sigurno,<br><span class="gold">a šta je zahtev</span></h2>
<table class="t"><tr><th>Račun</th><th>Rast</th><th>Status</th></tr>{rows}</table>""",
    "Izvori: palilula.info 7.12.; nsreporter.rs 4.12.; Danas/RTS 11.12.; bif.rs 12.12.; Republika 26.12.2026. Porez: procena Kamatica (bif.rs).",
    alt="Slajd 2/9, STANOLOGIJA. Tabela: šta poskupljuje i koji je status. Voda i kanalizacija u Beogradu plus 11,5 odsto, odlučeno, od 1. januara 2027. Grejanje u Novom Sadu plus 7,11 odsto po kvadratu, odlučeno, od januara. Grejanje u Beogradu plus 12,94 odsto, predlog, čeka odobrenje Grada. Struja za domaćinstva plus 21,8 odsto, zahtev EPS-a, čeka Agenciju za energetiku (AERS). Porez na imovinu u Beogradu oko 5 do 6 odsto u proseku, procena. Izvori: palilula.info, nsreporter.rs, Danas/RTS, bif.rs, Republika, decembar 2026.")

wr = "".join(f'<tr><td>{a}</td><td class="m">{b}</td><td class="v">{c}</td></tr>' for a, b, c in [
    ("Voda, din/m³", "95,52", "106,51"), ("Kanalizacija, din/m³", "38,60", "43,04"), ("Pogonska spremnost, din/mes", "209,96", "234,10")])
add(f"""<div class="kick">Voda · Beograd · odlučeno</div><h2>+255 dinara<br><span class="gold">mesečno</span></h2>
<table class="t"><tr><th>Sa PDV</th><th>2026.</th><th>Od 1.1.2027.</th></tr>{wr}</table>
<div class="note">Primer: tročlano domaćinstvo, 15 m³ mesečno. Oko 3.060 dinara više godišnje. Odluka: Nadzorni odbor BVK, saglasnost gradonačelnika 20.11.2026.</div>""",
    "Izvori: palilula.info 7.12.2026 (cenovnik, rešenje 38-5498/26-G); srpske.rs 3.12.2026; B92 3.12.2026.",
    alt="Slajd 3/9, STANOLOGIJA. Tabela: cene vode u Beogradu sa PDV-om, 2026. prema od 1. januara 2027. Voda 95,52 prema 106,51 dinara po kubiku. Kanalizacija 38,60 prema 43,04 dinara po kubiku. Pogonska spremnost 209,96 prema 234,10 dinara mesečno. Za tročlano domaćinstvo sa 15 kubika mesečno to je oko 255 dinara više mesečno, oko 3.060 godišnje. Odluku je doneo Nadzorni odbor Beogradskog vodovoda i kanalizacije uz saglasnost gradonačelnika od 20.11.2026. Izvori: palilula.info, srpske.rs, B92.")

gb = [("Sada<small>153,94 din/m², sa PDV</small>", 9236, False), ("Predlog<small>~173,86 din/m², +12,94%</small>", 10432, True)]
add(f"""<div class="kick">Grejanje · Beograd · predlog</div><h2>Stan od 60 m²:<br><span class="gold">+1.195 din mesečno</span></h2>
<div style="margin-top:40px">{rbars(gb, 10432)}</div>
<div class="note">Ko plaća po potrošnji: varijabilni deo +17,41%. Predlog je usvojio Nadzorni odbor Beogradskih elektrana; odluku donosi Grad. Razlog: gas za toplane +18% u oktobru i +17% u novembru.</div>""",
    "Izvori: Danas/RTS 11.12.2026; Alo i 24sedam 14.12.2026 (cenovnik Infostan). Iznosi za 60 m² zaokruženi.",
    alt="Slajd 4/9, STANOLOGIJA. Grafikon: mesečni račun za grejanje stana od 60 kvadrata u Beogradu. Sada oko 9.236 dinara (153,94 dinara po kvadratu sa PDV-om). Po predlogu oko 10.432 dinara (oko 173,86 po kvadratu, plus 12,94 odsto), to je oko 1.195 dinara više mesečno. Za one koji plaćaju po potrošnji varijabilni deo raste 17,41 odsto. Ovo je predlog Nadzornog odbora Beogradskih elektrana, odluku donosi Grad. Razlog: gas za toplane poskupeo 18 odsto u oktobru i 17 odsto u novembru. Izvori: Danas/RTS, Alo, 24sedam, decembar 2026.")

add("""<div class="kick">Grejanje · Novi Sad · odlučeno</div><h2>Novi Sad je<br><span class="gold">već rešio</span></h2>
<div class="def"><b>+7,11%</b>grejanje za stanove koji plaćaju po kvadratu, od januara.</div>
<div class="def"><b>+5,51%</b>topla potrošna voda.</div>
<div class="def"><b>+15,7% i +4,68%</b>po potrošnji: cena toplotne energije i deo za instalisanu snagu.</div>
<div class="note">Saglasnost je dalo Gradsko veće, na predlog Novosadske toplane.</div>""",
    "Izvor: nsreporter.rs 4.12.2026 (potvrda gradske uprave za RTV).",
    alt="Slajd 5/9, STANOLOGIJA. Grejanje u Novom Sadu, odlučeno. Od januara grejanje za stanove koji plaćaju po kvadratu skuplje 7,11 odsto, topla potrošna voda 5,51 odsto. Za one koji plaćaju po potrošnji cena toplotne energije raste 15,7 odsto, a deo za instalisanu snagu 4,68 odsto. Saglasnost je dalo Gradsko veće na predlog Novosadske toplane. Izvor: nsreporter.rs, 4.12.2026.")

add("""<div class="kick">Struja · cela Srbija · zahtev</div><h2>Struja +21,8%?<br><span class="gold">Još nije odlučeno</span></h2>
<div class="def"><b>5.000 → ~6.090 din</b>prosečan račun, ako AERS usvoji ceo zahtev EPS-a od 30. novembra.</div>
<div class="def"><b>AERS: deo troškova precenjen</b>Agencija je tražila dodatne podatke od EPS-a. Rok je 30, odnosno 60 dana.</div>
<div class="note">Nove cene najranije od februara (bif.rs). EPS je od države tražio i 15 milijardi dinara iz budžetske rezerve kao alternativu.</div>""",
    "Izvori: bif.rs 12.12.2026; srpske.rs 8.12.2026; Republika 26.12.2026; Kurir 26.12.2026.",
    alt="Slajd 6/9, STANOLOGIJA. Struja u celoj Srbiji: zahtev za poskupljenje od 21,8 odsto, još nije odlučeno. Ako Agencija za energetiku (AERS) usvoji ceo zahtev EPS-a od 30. novembra, prosečan račun od 5.000 dinara postaje oko 6.090 dinara. AERS je ocenio da je deo troškova EPS-a precenjen i tražio dodatne podatke; rok je 30, odnosno 60 dana. Nove cene najranije od februara. EPS je od države tražio i 15 milijardi dinara iz budžetske rezerve kao alternativu. Izvori: bif.rs, srpske.rs, Republika, Kurir, decembar 2026.")

ob = [("Voda<small>odlučeno</small>", 255, True), ("Grejanje<small>ako Grad usvoji</small>", 1195, False),
      ("Struja<small>ako AERS usvoji sve</small>", 1090, False)]
add(f"""<div class="kick">Obračun · Beograd · 60 m², 3 člana</div><h2>Do +2.540 din<br><span class="gold">mesečno</span></h2>
<div style="margin-top:40px">{rbars(ob, 1195)}</div>
<div class="note">Sigurno je samo 255 dinara. Najgori scenario: oko 30.480 dinara više godišnje. Struja: primer računa od 5.000 din.</div>""",
    "Obračun STANOLOGIJA: 255 + 1.195 + 1.090 = 2.540 din; × 12 = 30.480 din. Scenario, ne prognoza. Izvori kao na slajdovima 3, 4 i 6.",
    alt="Slajd 7/9, STANOLOGIJA. Grafikon, obračun STANOLOGIJA za stan od 60 kvadrata u Beogradu sa tri člana domaćinstva, mesečno više: voda 255 dinara (odlučeno), grejanje 1.195 dinara (ako Grad usvoji predlog), struja 1.090 dinara (ako AERS usvoji ceo zahtev, za primer računa od 5.000 dinara). Ukupno do 2.540 dinara mesečno, oko 30.480 godišnje u najgorem scenariju. Sigurno je samo 255 dinara. Ovo je scenario, ne prognoza.")

add("""<div class="kick">Šta možeš već sad</div><h2>Tri stvari<br><span class="gold">pre januara</span></h2>
<div class="chk"><b>Pogledaj račun za grejanje:</b> plaćaš po m² ili po potrošnji? Od toga zavisi da li ti raste 12,94% ili 17,41% (predlog).</div>
<div class="chk"><b>Porez na imovinu:</b> ako živiš u stanu, prijava PPI-2 do 31. januara za umanjenje 50%.</div>
<div class="chk"><b>Struja:</b> drži potrošnju u zelenoj zoni. Plava zona je 1,5× skuplja po kWh.</div>""",
    "Izvori: Danas/RTS 11.12.2026; Zakon o porezima na imovinu, čl. 13 i 33g; EPS tarife (zelena 8,41 / plava 12,62 din/kWh bez taksi). Saveti su mišljenje STANOLOGIJA.",
    alt="Slajd 8/9, STANOLOGIJA. Tri stvari pre januara. Prvo, pogledaj račun za grejanje: plaćaš li po kvadratu ili po potrošnji; po predlogu u Beogradu to je razlika između 12,94 i 17,41 odsto rasta. Drugo, porez na imovinu: ako živiš u stanu, podnesi prijavu PPI-2 do 31. januara za umanjenje od 50 odsto. Treće, struja: drži potrošnju u zelenoj zoni, jer je kilovat-sat u plavoj zoni 1,5 puta skuplji. Izvori: Danas/RTS, Zakon o porezima na imovinu čl. 13 i 33g; saveti su mišljenje STANOLOGIJA.")

add("""<div style="margin-top:110px"><div class="kick">Računi · 2027.</div>
<h1 style="font-size:100px">Pre panike,<br><span class="gold">proveri status.</span></h1>
<div class="lead">Pošalji ovo ukućanu koji plaća račune, pre nego što stigne januarski.</div>
<div class="tag">Prati @stanologija · sutra: koliko struje troši veš mašina</div></div>""",
    "Izvori: palilula.info, nsreporter.rs, Danas/RTS, bif.rs, srpske.rs, Republika, Kurir (decembar 2026).",
    alt="Pre panike, proveri status: odlučeno, predlog ili zahtev. Pošalji ovo ukućanu koji plaća račune, pre nego što stigne januarski. Prati @stanologija, sutra: koliko struje troši veš mašina. Izvori: palilula.info, nsreporter.rs, Danas/RTS, bif.rs, srpske.rs, Republika, Kurir, decembar 2026.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
