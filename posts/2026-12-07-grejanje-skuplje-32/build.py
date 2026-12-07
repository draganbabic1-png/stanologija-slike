import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Beograd: grejanje 153,94 din/m² mesečno (cenovnik JKP Infostan tehnologije, preneo Blic -> Republika/24sedam, 6.12.2026).
BG = 153.94
P_SEP, P_32 = 0.0944, 0.32      # neodobreni zahtev iz septembra / projekcija Udruženja toplana Srbije

def n(x, d=0):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def din(x): return n(x) + " din"

S55 = 55 * BG

EXTRA = """
.tbl{margin-top:40px;width:100%;border-collapse:collapse;font-size:32px}
.tbl td{padding:18px 0;border-bottom:1px solid #2A4562;vertical-align:middle;line-height:1.25}
.tbl td small{display:block;font-size:23px;color:var(--muted);margin-top:4px}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:46px;white-space:nowrap;padding-left:18px}
.tbl td.g{color:var(--gold)}
.tbl td.m{color:var(--muted)}
.tbl th{font-size:22px;color:var(--muted);font-weight:600;text-align:right;letter-spacing:2px;padding-bottom:6px}
.tbl th:first-child{text-align:left}
.li{font-size:31px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"■";position:absolute;left:4px;top:16px;color:var(--gold);font-size:26px}
.li small{display:block;font-size:23px;color:var(--muted);margin-top:4px}
.li b{color:var(--gold);font-weight:700}
"""

d = Deck(n=9)
add = d.add

# 1 HOOK
add("""<div style="margin-top:120px"><div class="kick">Vest ove nedelje · Srbija</div>
<h1>Grejanje<br>skuplje<br><span class="gold">za 32%?</span></h1>
<div class="lead">Toplane traže poskupljenje zbog gasa. Koliko bi to bilo za tvoj stan, i šta je stvarno odlučeno.</div>
<div class="tag">Prevuci →</div></div>""",
    alt="Slajd 1/9, STANOLOGIJA. Naslov: Grejanje skuplje za 32 odsto? Podnaslov: Toplane traže poskupljenje zbog gasa. Koliko bi to bilo za tvoj stan, i šta je stvarno odlučeno. Prevuci dalje.")

# 2 ŠTA SE DESILO
add("""<div class="kick">Odakle 32%</div><h2>Gas skače,<br>toplane računaju</h2>
<div class="card"><b>32%</b>Toliko bi grejanje moralo da poskupi ako gas za toplane do februara–marta skoči skoro 50%, kako projektuje Srbijagas. Računica Udruženja toplana Srbije.</div>
<div class="card" style="font-size:33px"><b>85% · +170%</b>Oko 85% toplote u Srbiji pravi se od gasa. Gas na evropskim berzama skuplji je 170% nego početkom godine.</div>""",
    "Izvori: Dejan Stojanović, Udruženje toplana Srbije, za RTS (NIN, Telegraf, 3.12.2026); Blic preko Republike i 24sedam (6.12.2026). 32% je projekcija, ne odluka.",
    alt="Slajd 2/9, STANOLOGIJA. Naslov: Gas skače, toplane računaju. Kartica: 32 odsto, toliko bi grejanje moralo da poskupi ako gas za toplane do februara ili marta skoči skoro 50 odsto, kako projektuje Srbijagas; računica Udruženja toplana Srbije. Kartica: oko 85 odsto toplote u Srbiji pravi se od gasa; gas na evropskim berzama skuplji je 170 odsto nego početkom godine. Izvori: Dejan Stojanović, Udruženje toplana Srbije, za RTS, preneli NIN i Telegraf 3.12.2026; Blic preko Republike i 24sedam 6.12.2026. 32 odsto je projekcija, ne odluka.")

# 3 BEOGRAD 55 m²
add(f"""<div class="kick">Beograd · stan od 55 m²</div><h2>Mesečni račun<br>za grejanje</h2>
<table class="tbl" style="margin-top:50px">
<tr><td>Danas<small>{n(BG, 2)} din po m²</small></td><td class="r">{din(S55)}</td></tr>
<tr><td>+9,44%<small>zahtev iz septembra, nije odobren</small></td><td class="r m">{din(S55*(1+P_SEP))}</td></tr>
<tr><td>+32%<small>projekcija Udruženja toplana</small></td><td class="r g">{din(S55*(1+P_32))}</td></tr></table>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">+{din(S55*P_32*12)}</b>godišnje više uz +32%, jer se grejanje po m² plaća svih 12 meseci.</div>""",
    "Cena po m²: cenovnik JKP Infostan tehnologije (Blic, 6.12.2026). Obračun STANOLOGIJA: 55 × 153,94 din × (1 + poskupljenje); godišnje = razlika × 12. Scenario, ne odluka.",
    alt=f"Slajd 3/9, STANOLOGIJA. Naslov: Mesečni račun za grejanje, Beograd, stan od 55 kvadrata. Tabela: danas, 153,94 dinara po kvadratu, {din(S55)} mesečno; uz plus 9,44 odsto, zahtev iz septembra koji nije odobren, {din(S55*(1+P_SEP))}; uz plus 32 odsto, projekcija Udruženja toplana, {din(S55*(1+P_32))}. Kartica: {din(S55*P_32*12)} godišnje više uz plus 32 odsto, jer se grejanje po kvadratu plaća svih 12 meseci. Cena po kvadratu iz cenovnika JKP Infostan tehnologije, preneo Blic 6.12.2026. Obračun STANOLOGIJA, scenario, ne odluka.")

# 4 TVOJ STAN
rows = "".join(f'<tr><td>{m} m²</td><td class="r m">{din(m*BG)}</td><td class="r">{din(m*BG*(1+P_32))}</td><td class="r g">+{n(m*BG*P_32)}</td></tr>' for m in (40, 55, 70, 85))
add(f"""<div class="kick">Beograd · scenario +32%</div><h2>Nađi svoj stan</h2>
<table class="tbl" style="margin-top:50px;font-size:34px"><tr><th></th><th>DANAS</th><th>+32%</th><th>RAZLIKA</th></tr>{rows}</table>
<div class="note">Brza formula za tvoj stan:<br><span class="gold">m² × 153,94 × 0,32 = koliko više mesečno</span></div>""",
    "Obračun STANOLOGIJA: m² × 153,94 din (Infostan, Blic 6.12.2026); scenario +32% je projekcija Udruženja toplana Srbije, ne usvojena cena. Iznosi mesečno.",
    alt="Slajd 4/9, STANOLOGIJA. Naslov: Nađi svoj stan, Beograd, scenario plus 32 odsto. Tabela mesečnog računa za grejanje, danas pa uz plus 32 odsto: 40 kvadrata 6.158 i 8.128 dinara, razlika 1.970; 55 kvadrata 8.467 i 11.176, razlika 2.709; 70 kvadrata 10.776 i 14.224, razlika 3.448; 85 kvadrata 13.085 i 17.272, razlika 4.187 dinara. Brza formula: kvadratura puta 153,94 puta 0,32 je koliko više mesečno. Obračun STANOLOGIJA; 32 odsto je projekcija Udruženja toplana Srbije, ne usvojena cena.")

# 5 NOVI SAD
add("""<div class="kick">Novi Sad · usvojeno</div><h2>Od 1. januara 2027.</h2>
<table class="tbl" style="margin-top:40px">
<tr><td>Grejanje po m²<small>paušalno, bez PDV-a</small></td><td class="r g">130,14 din</td><td class="r">+7,11%</td></tr>
<tr><td>Utrošena energija<small>po kWh, bez PDV-a</small></td><td class="r g">8,78 din</td><td class="r">+15,78%</td></tr>
<tr><td>Topla voda<small>po m³, bez PDV-a</small></td><td class="r g">278,81 din</td><td class="r">+5,51%</td></tr></table>
<div class="card" style="font-size:31px;padding:28px 40px"><b style="font-size:52px">+54,2%</b>Toplani struja od 1. januara poskupljuje sa 107,12 na 165 €/MWh. Gas je u oktobru bio 17,1% skuplji nego u septembru.</div>""",
    "Izvor: Gradsko veće Novog Sada dalo saglasnost na predlog JKP Novosadska toplana (Moj Beograd, 3.12.2026). Obrazloženje je navod toplane.",
    alt="Slajd 5/9, STANOLOGIJA. Naslov: Novi Sad, usvojeno, od 1. januara 2027. Tabela, cene bez PDV-a: grejanje po kvadratu paušalno 130,14 dinara, plus 7,11 odsto; utrošena energija 8,78 dinara po kilovat-satu, plus 15,78 odsto; topla voda 278,81 dinara po kubnom metru, plus 5,51 odsto. Kartica: plus 54,2 odsto, toplani struja od 1. januara poskupljuje sa 107,12 na 165 evra po megavat-satu; gas je u oktobru bio 17,1 odsto skuplji nego u septembru. Izvor: Gradsko veće Novog Sada dalo saglasnost na predlog JKP Novosadska toplana, Moj Beograd 3.12.2026.")

# 6 VALJEVO
add(f"""<div class="kick">Valjevo · zahtev</div><h2>Toplana traži<br>25–27% više</h2>
<table class="tbl" style="margin-top:40px"><tr><th></th><th>DANAS</th><th>PREDLOG</th></tr>
<tr><td>Paušal po m²</td><td class="r m">131,61</td><td class="r g">167,04</td></tr>
<tr><td>Fiksni deo po m²<small>uz merenje</small></td><td class="r m">30,42</td><td class="r g">38,49</td></tr>
<tr><td>Po kWh<small>varijabilni deo</small></td><td class="r m">8,91</td><td class="r g">11,14</td></tr></table>
<div class="card" style="font-size:31px;padding:28px 40px"><b style="font-size:52px">+{n((167.04-131.61)*55)} din</b>mesečno za 55 m² na paušalu (bez PDV-a): sa {n(131.61*55)} na {n(167.04*55)} din. Važi tek ako grad da saglasnost.</div>""",
    "Izvor: zahtev JKP Toplana Valjevo Gradskoj upravi (N1, 5.12.2026; Alo, 6.12.2026). Cene u dinarima, bez PDV-a. Obračun STANOLOGIJA: 55 × paušal po m².",
    alt="Slajd 6/9, STANOLOGIJA. Naslov: Valjevo, toplana traži 25 do 27 odsto više. Tabela, danas i predlog, dinari bez PDV-a: paušal po kvadratu 131,61 i 167,04; fiksni deo po kvadratu uz merenje 30,42 i 38,49; varijabilni deo po kilovat-satu 8,91 i 11,14. Kartica: plus 1.949 dinara mesečno za stan od 55 kvadrata na paušalu, bez PDV-a, sa 7.239 na 9.187 dinara; važi tek ako grad da saglasnost. Izvor: zahtev JKP Toplana Valjevo Gradskoj upravi, N1 5.12.2026 i Alo 6.12.2026. Obračun STANOLOGIJA.")

# 7 STRUJA + GREJANJE
add("""<div class="kick">Najgori scenario · Beograd 55 m²</div><h2>Struja i grejanje<br>zajedno</h2>
<table class="tbl" style="margin-top:40px">
<tr><td>Danas<small>grejanje 8.467 + struja ~4.500 din</small></td><td class="r m">12.967 din</td></tr>
<tr><td>Ako prođe sve<small>grejanje +32%, struja +21,8%</small></td><td class="r g">16.657 din</td></tr></table>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">+3.690 din</b>mesečno, oko 44.000 dinara godišnje. Ako oba zahteva prođu u punom iznosu, što još niko nije odobrio.</div>""",
    "Izvor: računica Blica (preneli Republika i 24sedam, 6.12.2026): struja 350–400 kWh mesečno. EPS-ov zahtev od +21,8% je kod AERS-a i ne može važiti pre 2027.",
    alt="Slajd 7/9, STANOLOGIJA. Naslov: Struja i grejanje zajedno, najgori scenario, Beograd, stan od 55 kvadrata. Tabela: danas grejanje 8.467 plus struja oko 4.500 dinara, ukupno 12.967 dinara mesečno; ako prođe sve, grejanje plus 32 odsto i struja plus 21,8 odsto, 16.657 dinara. Kartica: plus 3.690 dinara mesečno, oko 44.000 dinara godišnje, ako oba zahteva prođu u punom iznosu, što još niko nije odobrio. Izvor: računica Blica, preneli Republika i 24sedam 6.12.2026, struja 350 do 400 kilovat-sati mesečno. Zahtev EPS-a je kod AERS-a i ne može važiti pre 2027.")

# 8 STATUS
add("""<div class="kick">Šta je stvarno odlučeno</div><h2>Za sada samo<br>jedan grad</h2>
<div style="margin-top:34px">
<div class="li"><b>Novi Sad:</b> usvojeno, važi od 1.1.2027.<small>grejanje po m² +7,11%, energija +15,78%</small></div>
<div class="li"><b>Valjevo:</b> zahtev 25–27%, čeka saglasnost grada</div>
<div class="li"><b>Kraljevo:</b> pokrenut postupak korekcije cena</div>
<div class="li"><b>Beograd:</b> nema nove odluke<small>septembarski zahtev od 9,44% nije odobren</small></div>
<div class="li"><b>32%</b> je projekcija, ne cena<small>toplane traže da država ograniči gas na 40–45 €/MWh, a građani plate najviše 5–10% više</small></div></div>""",
    "Izvori: Moj Beograd (3.12.2026); N1 (5.12.2026); Blic preko Republike (6.12.2026); Udruženje toplana Srbije za RTS (3.12.2026). Stanje na dan 7.12.2026.",
    alt="Slajd 8/9, STANOLOGIJA. Naslov: Za sada samo jedan grad, šta je stvarno odlučeno. Novi Sad: usvojeno, važi od 1. januara 2027, grejanje po kvadratu plus 7,11 odsto, energija plus 15,78 odsto. Valjevo: zahtev 25 do 27 odsto, čeka saglasnost grada. Kraljevo: pokrenut postupak korekcije cena. Beograd: nema nove odluke, septembarski zahtev od 9,44 odsto nije odobren. 32 odsto je projekcija, ne cena; toplane traže da država ograniči cenu gasa na 40 do 45 evra po megavat-satu, a građani plate najviše 5 do 10 odsto više. Izvori: Moj Beograd 3.12.2026, N1 5.12.2026, Blic preko Republike 6.12.2026, Udruženje toplana Srbije za RTS 3.12.2026. Stanje na dan 7.12.2026.")

# 9 CTA
add("""<div style="margin-top:130px"><div class="kick">Tvoj red</div>
<h1 style="font-size:92px">Pošalji ovo<br><span class="gold">ukućaninu koji<br>plaća Infostan</span></h1>
<div class="lead">Neka zna koliko bi račun mogao da poraste, i da još ništa nije konačno u Beogradu.</div>
<div class="lead" style="font-size:32px;color:var(--muted)">Prati @stanologija · sutra: koliko struje troše lampice za jelku</div>
<div class="tag">Pošalji · Sačuvaj</div></div>""",
    alt="Slajd 9/9, STANOLOGIJA. Pošalji ovo ukućaninu koji plaća Infostan. Neka zna koliko bi račun mogao da poraste, i da još ništa nije konačno u Beogradu. Prati @stanologija, sutra: koliko struje troše lampice za jelku.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, 9, "/tmp/claude-0/-home-claude-stanologija-slike/4d62dabb-7a78-5875-880d-da4a3952db34/scratchpad/sheet.jpg")
