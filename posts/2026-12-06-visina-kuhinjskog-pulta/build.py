import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori:
# EN 1116:2018 (preko CATAS, "UNI EN 1116:2018 Coordinating sizes for kitchen furniture...", jun 2018):
#   visina radne ploče 850 / 900 / 950 mm; niša za ugradne uređaje min 820 / 870 / 920 mm;
#   radna ploča - donja ivica gornjih elemenata min 450 mm; cokla min 80 mm; dubina radne ploče min 600 mm.
# FIRA "Kitchen Layout Design Guide" (mart 2019), citira ISO 3055:1985 i "Ergonomics of the home" (1973):
#   jedinstvena visina 900 mm; stojeća priprema hrane 850-1000 mm; pranje sudova 900-1050 mm;
#   donja ivica gornjih elemenata 1300 mm (vidljivost), mašina za sudove gornja ivica max 1000 mm.
# BORA "The ergonomic kitchen" (14.5.2025) i Blum "Seven tips" : 10-15 cm ispod savijenog lakta (90°);
#   BORA: nezvanični standard ~92 cm; procena po visini tela neprecizna. Blum: min 80 cm radne površine sudopera-ploča.

def ploca(lakat): return f"{lakat-15}–{lakat-10} cm"

SRC_EN = "Izvor: EN 1116:2018, Coordinating sizes for kitchen furniture (prikaz CATAS, 2018)."
SRC_ISO = "Izvor: ISO 3055:1985 i Ergonomics of the home (1973), preko FIRA Kitchen Layout Design Guide (2019)."
SRC_LAK = "Izvor: BORA, The ergonomic kitchen (2025); Blum, Seven tips for fewer steps in the kitchen."

EXTRA = """
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
.trio{display:flex;gap:24px;margin-top:50px}
.trio .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 20px;text-align:center}
.trio .c.h{border-top-color:var(--gold)}
.trio .c .g{font-family:Oswald;font-weight:700;font-size:110px;color:var(--gold);line-height:1}
.trio .c .t{font-size:28px;margin-top:10px}
table.t{width:100%;border-collapse:collapse;margin-top:40px;font-size:36px}
table.t th{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;text-align:left;color:var(--muted);padding:14px 10px;border-bottom:3px solid var(--gold)}
table.t td{padding:22px 10px;border-bottom:1px solid #2A4562}
table.t td.v{font-family:Oswald;font-weight:600;font-size:46px;color:var(--gold)}
table.t tr.h td{background:#16304A}
.step{display:flex;gap:26px;align-items:flex-start;margin:26px 0}
.step .k{font-family:Oswald;font-weight:700;font-size:70px;color:var(--gold);line-height:1;width:60px;flex-shrink:0}
.step .x{font-size:34px;line-height:1.4}
.zone{display:flex;gap:24px;margin-top:40px}
.zone .c{flex:1;background:#16304A;border-top:8px solid var(--gold);padding:30px 28px}
.zone .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase}
.zone .c .g{font-family:Oswald;font-weight:700;font-size:72px;color:var(--gold);line-height:1.1;margin-top:10px}
.zone .c .t{font-size:27px;line-height:1.4;margin-top:8px}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add("""<div style="margin-top:120px"><div class="kick">Kuhinja · mere · ergonomija</div>
<h1>Koliko visok<br><span class="gold">treba da bude pult?</span></h1>
<div class="lead">Odgovor nije „90 cm za svakoga”. Meri se od tvog lakta, i to pre nego što naručiš kuhinju.</div>
<div class="tag">Prevuci →</div></div>""")

# 2 STANDARD
add("""<div class="kick">Šta kaže standard</div><h2>Evropski standard<br>zna tri visine</h2>
<div class="trio">
<div class="c"><div class="g">85</div><div class="t">cm</div></div>
<div class="c h"><div class="g">90</div><div class="t">cm</div></div>
<div class="c"><div class="g">95</div><div class="t">cm</div></div>
</div>
<div class="card" style="font-size:31px"><b>90 cm</b>je „jedinstvena” visina još od ergonomskih preporuka iz 1973. Proizvođač BORA zove ~92 cm nezvaničnim standardom.</div>""",
    SRC_EN + " 1973: Ergonomics of the home, preko FIRA (2019). ~92 cm: BORA (2025).",
    alt="Slajd 2/9, STANOLOGIJA. Naslov: evropski standard zna tri visine. Tri kartice: 85, 90 i 95 centimetara, srednja istaknuta, to su visine radne ploče po standardu EN 1116. Kartica: 90 cm je jedinstvena visina još od ergonomskih preporuka iz 1973. godine, a proizvođač BORA oko 92 cm zove nezvaničnim standardom. Izvor: EN 1116:2018 (prikaz CATAS), Ergonomics of the home 1973 preko FIRA vodiča 2019, BORA 2025.")

# 3 PROBLEM
add("""<div class="kick">Problem</div><h2>Isti pult,<br>različita leđa</h2>
<div class="lead" style="margin-top:40px">Kuhinja se naruči „standardna”, a kuva u njoj neko ko je niži ili viši od onoga za koga je ta mera zamišljena.</div>
<div class="card" style="font-size:31px"><b>Prenizak pult</b>znači da se saginješ nad daskom za seckanje. Previsok znači da podižeš ramena dok mesiš ili seckaš.</div>
<div class="note">Proizvođač BORA: procena po visini tela je neprecizna, jer ljudi imaju različite proporcije. Pouzdanija mera je lakat.</div>""",
    "Ergonomski opis i stav o visini tela: BORA, The ergonomic kitchen (2025).",
    alt="Slajd 3/9, STANOLOGIJA. Naslov: isti pult, različita leđa. Tekst: kuhinja se naruči standardna, a kuva u njoj neko ko je niži ili viši od onoga za koga je ta mera zamišljena. Kartica: prenizak pult znači da se saginješ nad daskom za seckanje, previsok znači da podižeš ramena dok mesiš ili seckaš. Napomena: prema proizvođaču BORA, procena po visini tela je neprecizna jer ljudi imaju različite proporcije, pouzdanija mera je lakat. Izvor: BORA 2025.")

# 4 PRAVILO LAKTA
add("""<div class="kick">Pravilo lakta</div><h2>Izmeri za<br><span class="gold">30 sekundi</span></h2>
<div style="margin-top:36px">
<div class="step"><div class="k">1</div><div class="x">Stani uspravno u papučama u kojima kuvaš i savij ruku u laktu pod <b class="gold">90°</b>.</div></div>
<div class="step"><div class="k">2</div><div class="x">Izmeri od poda do <b class="gold">donje ivice lakta</b>.</div></div>
<div class="step"><div class="k">3</div><div class="x">Oduzmi <b class="gold">10–15 cm</b>. To je visina tvoje radne ploče.</div></div>
</div>""",
    SRC_LAK,
    alt="Slajd 4/9, STANOLOGIJA. Naslov: izmeri za 30 sekundi, pravilo lakta. Koraci: 1, stani uspravno u papučama u kojima kuvaš i savij ruku u laktu pod 90 stepeni; 2, izmeri od poda do donje ivice lakta; 3, oduzmi 10 do 15 centimetara, to je visina tvoje radne ploče. Izvor: BORA, The ergonomic kitchen 2025; Blum, Seven tips for fewer steps in the kitchen.")

# 5 TABELA
rows = [(100, False), (105, True), (110, False), (115, False)]
tr = "".join(f'<tr class="{"h" if h else ""}"><td>{l} cm</td><td class="v">{ploca(l)}</td></tr>' for l, h in rows)
add(f"""<div class="kick">Primer</div><h2>Tvoj lakat →<br>tvoj pult</h2>
<table class="t"><tr><th>Lakat od poda</th><th>Radna ploča</th></tr>{tr}</table>
<div class="note">Standardnih 90 cm upada u opseg samo ako ti je lakat na 100–105 cm. Lakat na 110 cm traži 95–100 cm.</div>""",
    "Obračun STANOLOGIJA: visina lakta − 10 do 15 cm (pravilo: BORA 2025; Blum). Visine lakta su primeri, ne prosek.",
    alt="Slajd 5/9, STANOLOGIJA. Tabela: visina lakta od poda i preporučena visina radne ploče. Lakat 100 cm: ploča 85 do 90 cm. Lakat 105 cm, istaknut red: 90 do 95 cm. Lakat 110 cm: 95 do 100 cm. Lakat 115 cm: 100 do 105 cm. Napomena: standardnih 90 cm upada u opseg samo ako ti je lakat na 100 do 105 cm; lakat na 110 cm traži 95 do 100 cm. Obračun STANOLOGIJA: visina lakta minus 10 do 15 cm, pravilo BORA i Blum. Visine lakta su primeri, ne prosek.")

# 6 ZONE
add("""<div class="kick">Jedna visina ne odgovara svemu</div><h2>Sudopera viša,<br>ploča niža</h2>
<div class="zone">
<div class="c"><div class="n">Priprema hrane</div><div class="g">85–100</div><div class="t">cm, rad stojeći</div></div>
<div class="c"><div class="n">Pranje sudova</div><div class="g">90–105</div><div class="t">cm, više od pripreme</div></div>
</div>
<div class="card" style="font-size:30px"><b>Ploča za kuvanje</b>može malo niže: bolje vidiš u šerpu. Viša sudopera dozvoljava i dublju kadu.</div>""",
    SRC_ISO + " Kuvanje i sudopera: BORA (2025).",
    alt="Slajd 6/9, STANOLOGIJA. Naslov: sudopera viša, ploča niža. Dve kartice po ISO 3055: priprema hrane stojeći 85 do 100 cm; pranje sudova 90 do 105 cm, više od pripreme. Kartica: ploča za kuvanje može malo niže jer bolje vidiš u šerpu, a viša sudopera dozvoljava i dublju kadu. Izvor: ISO 3055:1985 preko FIRA vodiča 2019; BORA 2025.")

# 7 OSTALE MERE
add("""<div class="kick">Mere koje majstor mora da zna</div><h2>Pre nego što<br>potpišeš ponudu</h2>
<div style="margin-top:24px">
<div class="li">Dubina radne ploče: najmanje <b>60 cm</b></div>
<div class="li">Od pulta do gornjih elemenata: najmanje <b>45 cm</b></div>
<div class="li">Cokla (donja maska): najmanje <b>8 cm</b></div>
<div class="li">Niša za ugradni uređaj: min <b>82 / 87 / 92 cm</b> za pult od 85 / 90 / 95</div>
<div class="li">Između sudopere i ploče: bar <b>80 cm</b> slobodne površine</div>
</div>""",
    SRC_EN + " 80 cm: Blum, Seven tips for fewer steps in the kitchen.",
    alt="Slajd 7/9, STANOLOGIJA. Naslov: pre nego što potpišeš ponudu, mere koje majstor mora da zna. Stavke: dubina radne ploče najmanje 60 cm; od pulta do gornjih elemenata najmanje 45 cm; cokla, odnosno donja maska, najmanje 8 cm; niša za ugradni uređaj najmanje 82, 87 ili 92 cm za pult od 85, 90 ili 95 cm; između sudopere i ploče za kuvanje bar 80 cm slobodne površine. Izvor: EN 1116:2018 (prikaz CATAS); 80 cm: Blum.")

# 8 ZAKLJUCAK
add("""<div class="kick">Zaključak</div><h2>Kuhinju ne menjaš<br><span class="gold">svake godine</span></h2>
<div class="lead" style="margin-top:40px">Pet centimetara razlike ne vidi se na slici iz salona. Oseti se svaki dan, na leđima.</div>
<div class="card" style="font-size:31px"><b>Savet</b>Izmeri lakat onoga ko najviše kuva. Ako je između dve standardne visine, pitaj stolara za višu coklu ili nogice.</div>""",
    "Mišljenje i savet STANOLOGIJA (bez izvornih brojeva).",
    alt="Slajd 8/9, STANOLOGIJA. Naslov: kuhinju ne menjaš svake godine. Tekst: pet centimetara razlike ne vidi se na slici iz salona, a oseti se svaki dan, na leđima. Savet: izmeri lakat onoga ko najviše kuva; ako je između dve standardne visine, pitaj stolara za višu coklu ili nogice. Mišljenje i savet STANOLOGIJA.")

# 9 CTA
add("""<div style="margin-top:150px"><div class="kick">Neko naručuje kuhinju?</div>
<h1 style="font-size:92px">Pošalji ovo<br><span class="gold">onome ko upravo<br>bira kuhinju</span></h1>
<div class="lead">Ili ukućaninu koji se žali na leđa posle seckanja.</div>
<div class="tag">Prati @stanologija · sutra: koliko poskupljuje grejanje</div></div>""")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, os.environ.get("SHEET", os.path.join(HERE, "..", "..", "..", "sheet.jpg")))
