import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet, bars, eur

# Izvor: Srbija Danas (sd.rs, 7.12.2026): medijalne TRAŽENE cene u oglasima, Domaliza, novembar 2026, €/m² (novo, staro)
OGL = {
 "Savski venac": (5500, 4417), "Stari grad": (5291, 4645), "Vračar": (4519, 4333),
 "Novi Beograd": (3998, 3621), "Voždovac": (3299, 3116), "Zvezdara": (3171, 3118),
 "Čukarica": (3163, 2949), "Zemun": (3000, 2969), "Palilula": (2800, 2764),
 "Rakovica": (2619, 2667), "Surčin": (2296, 2309), "Sopot": (2046, 2350),
 "Obrenovac": (1912, 1566), "Grocka": (1850, 1934), "Mladenovac": (1748, 1571),
}
AVG_NOVO, MED_NOVO = 3882, 3352      # Domaliza nov. 2026, novogradnja Beograd
# RGZ, kupoprodajni ugovori 2. kv. 2026, prosečne realizovane cene €/m² (staro, novo), katastarske opštine (Kaza.rs, preko sd.rs)
RGZ = {"Vračar": (3721, 3358), "Zvezdara": (3190, 2907), "Zemun": (2951, 2755), "Palilula": (3092, 3019)}
RGZ_BG, RGZ_MAX = 3230, 9300
M2 = 50

def n(x): return f"{x:,.0f}".replace(",", ".")
def st(o, i): return OGL[o][i] * M2

SRC_OGL = "Izvor: Domaliza, medijalne tražene cene u oglasima, novembar 2026 (Srbija Danas, 7.12.2026)."
SRC_RGZ = "Izvor: RGZ, kupoprodajni ugovori april–jun 2026, prosečne realizovane cene po katastarskim opštinama, obradio Kaza.rs (Srbija Danas, 7.12.2026)."

EXTRA = """
.compact .lab{width:300px;flex-shrink:0;font-size:30px}.row .bar{flex-shrink:0}
.compact .row{margin:0 0 8px}.compact .bar{height:40px}.compact .val{font-size:34px}
.tbl{margin-top:36px;width:100%;border-collapse:collapse;font-size:34px}
.tbl td{padding:16px 0;border-bottom:1px solid #2A4562;vertical-align:middle}
.tbl td.r{text-align:right;font-family:Oswald;font-weight:600;font-size:50px;white-space:nowrap;padding-left:20px;color:var(--gold)}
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
"""

N = 9
d = Deck(n=N)
add = d.add
razl = st("Savski venac", 0) - st("Mladenovac", 0)

# 1 HOOK
add(f"""<div style="margin-top:110px"><div class="kick">Beograd · oglasi · novembar 2026</div>
<h1>Koliko košta<br><span class="gold">50 m²</span><br>u Beogradu?</h1>
<div class="lead">Od {n(st("Obrenovac",1))} € do {n(st("Savski venac",0))} €. Ista kvadratura, drugi kraj grada.</div>
<div class="tag">Prevuci →</div></div>""",
    SRC_OGL + " Obračun STANOLOGIJA: 50 m² × medijalna cena €/m².",
    alt=f"Naslovni slajd: Koliko košta 50 m² u Beogradu? Po traženim cenama u oglasima iz novembra 2026, od {n(st('Obrenovac',1))} evra (starogradnja, Obrenovac) do {n(st('Savski venac',0))} evra (novogradnja, Savski venac).")

# 2 PROSEK VS MEDIJANA
add(f"""<div class="kick">Prvo: koji broj gledaš</div><h2>Prosek te<br><span class="gold">plaši</span> više<br>nego što treba</h2>
<div class="duo">
<div class="c"><div class="n">Prosečna<br>tražena cena</div><div class="g">{n(AVG_NOVO)} €</div><div class="t">po m², novogradnja<br>50 m² = {n(AVG_NOVO*M2)} €</div></div>
<div class="c h"><div class="n">Medijana<br>(srednji oglas)</div><div class="g">{n(MED_NOVO)} €</div><div class="t">po m², novogradnja<br>50 m² = {n(MED_NOVO*M2)} €</div></div>
</div>
<div class="note" style="margin-top:30px">Nekoliko luksuznih oglasa digne prosek. Medijana je oglas tačno na sredini: pola je jeftinije, pola skuplje. Zato dalje gledamo medijane.</div>""",
    "Izvor: Domaliza, oglasi za novogradnju u Beogradu, novembar 2026 (Srbija Danas, 7.12.2026). Obračun STANOLOGIJA: × 50 m².",
    alt=f"Poređenje za novogradnju u Beogradu, novembar 2026: prosečna tražena cena {n(AVG_NOVO)} evra po kvadratu, za 50 m² {n(AVG_NOVO*M2)} evra; medijalna tražena cena {n(MED_NOVO)} evra po kvadratu, za 50 m² {n(MED_NOVO*M2)} evra. Nekoliko luksuznih oglasa podiže prosek, medijana je srednji oglas.")

# 3 BARS NOVOGRADNJA €/m²
rows = [(o, OGL[o][0]) for o in OGL]
rows.sort(key=lambda r: -r[1])
add(f"""<div class="kick">Novogradnja · medijana oglasa</div><h2 style="font-size:60px">Kvadrat po opštinama</h2>
<div class="compact" style="margin-top:24px">{bars(rows, 5500*560/480, lambda v: n(v)+' €', hi=lambda v: v>=3500)}</div>""",
    SRC_OGL + " Tražena, ne realizovana cena.",
    alt="Grafikon: medijalna tražena cena kvadrata novogradnje po beogradskim opštinama, novembar 2026. Najskuplje: Savski venac 5.500, Stari grad 5.291, Vračar 4.519 i Novi Beograd 3.998 evra. Sredina: Voždovac 3.299, Zvezdara 3.171, Čukarica 3.163, Zemun 3.000, Palilula 2.800, Rakovica 2.619. Najjeftinije: Surčin 2.296, Sopot 2.046, Obrenovac 1.912, Grocka 1.850 i Mladenovac 1.748 evra po kvadratu. Izvor: Domaliza preko Srbija Danas.")

# 4 50 m2 NOVOGRADNJA
sel = ["Savski venac", "Stari grad", "Vračar", "Novi Beograd", "Voždovac", "Rakovica", "Mladenovac"]
tr = "".join(f'<tr><td>{o}<small>{n(OGL[o][0])} €/m²</small></td><td class="r{" dim" if OGL[o][0]<3000 else ""}">{n(st(o,0))} €</td></tr>' for o in sel)
add(f"""<div class="kick">Novogradnja · stan od 50 m²</div><h2>Isti stan,<br>sedam cena</h2>
<table class="tbl">{tr}</table>""",
    SRC_OGL + " Obračun STANOLOGIJA: 50 m² × medijalna cena; bez troškova kupovine.",
    alt="Tabela: stan od 50 m² u novogradnji po traženim cenama, novembar 2026: " + "; ".join(f"{o} {n(st(o,0))} evra" for o in sel) + ". Obračun STANOLOGIJA: 50 m² puta medijalna tražena cena po kvadratu.")

# 5 50 m2 STAROGRADNJA
sel2 = ["Stari grad", "Savski venac", "Vračar", "Novi Beograd", "Zvezdara", "Grocka", "Obrenovac"]
tr2 = "".join(f'<tr><td>{o}<small>{n(OGL[o][1])} €/m²</small></td><td class="r{" dim" if OGL[o][1]<3000 else ""}">{n(st(o,1))} €</td></tr>' for o in sel2)
add(f"""<div class="kick">Starogradnja · stan od 50 m²</div><h2>Stariji stan<br>nije uvek jeftin</h2>
<table class="tbl" style="font-size:32px">{tr2}</table>""",
    SRC_OGL + " Obračun STANOLOGIJA: 50 m² × medijalna cena.",
    alt="Tabela: stan od 50 m² u starogradnji po traženim cenama, novembar 2026: " + "; ".join(f"{o} {n(st(o,1))} evra" for o in sel2) + ". Obračun STANOLOGIJA.")

# 6 NOVO NIJE UVEK SKUPLJE (RGZ)
tr3 = "<tr><th class='l'>Prodato, €/m²</th><th>Staro</th><th>Novo</th></tr>" + "".join(
    f'<tr><td>{o}</td><td class="r">{n(RGZ[o][0])}</td><td class="r dim">{n(RGZ[o][1])}</td></tr>' for o in RGZ)
v = RGZ["Vračar"]
add(f"""<div class="kick">Stvarne prodaje · 2. kvartal 2026</div><h2>Mit: novo je<br><span class="gold">uvek skuplje</span></h2>
<table class="tbl">{tr3}</table>
<div class="note" style="margin-top:26px">Na Vračaru je stari stan od 60 m² u proseku prodat {n((v[0]-v[1])*60)} € skuplje od novog. Lokacija i veličina često pobede godinu gradnje.</div>""",
    SRC_RGZ + " Obračun STANOLOGIJA: (3.721 − 3.358) × 60 m².",
    alt="Tabela stvarnih prodaja po podacima RGZ za april–jun 2026, prosečna cena po kvadratu, starogradnja prema novogradnji: Vračar 3.721 prema 3.358, Zvezdara 3.190 prema 2.907, Zemun 2.951 prema 2.755, Palilula 3.092 prema 3.019 evra. U ovim opštinama stariji stanovi su prodavani skuplje po kvadratu. Na Vračaru je stari stan od 60 m² u proseku 21.780 evra skuplji od novog (obračun STANOLOGIJA).")

# 7 OGLAS NIJE CENA
add(f"""<div class="kick">Pre nego što ponudiš</div><h2>Oglas je<br>želja, ugovor<br>je <span class="gold">cena</span></h2>
<div style="margin-top:30px">
<div class="li">RGZ: prosečan prodat kvadrat u užem Beogradu u 2. kvartalu: <b>{n(RGZ_BG)} €</b>.</div>
<div class="li">Najskuplji prodat kvadrat: <b>oko {n(RGZ_MAX)} €</b>, Savski venac.</div>
<div class="li">Uporedi oglas sa <b>realizovanim cenama</b> za tu opštinu u kvartalnom izveštaju RGZ.</div>
<div class="li">Pitaj za <b>m² iz lista nepokretnosti</b>, ne „oko 50”.</div>
</div>""",
    "Izvor: RGZ, kupoprodajni ugovori april–jun 2026 (Srbija Danas, 7.12.2026). Prosek i medijana oglasa nisu direktno uporedivi sa prosekom ugovora (drugi period i metod).")

# 8 ZAKLJUCAK
add(f"""<div class="kick">Zaključak</div><h2>Razlika između<br>dva kraja grada</h2>
<div class="big" style="font-size:170px;margin-top:40px">{n(razl)} €</div>
<div class="lead" style="margin-top:20px">Toliko je novi stan od 50 m² na Savskom vencu skuplji od istog u Mladenovcu.</div>
<div class="card" style="font-size:32px"><b>2 stana</b>Za tu razliku dobiješ više od dva nova stana od 50 m² u Mladenovcu ({n(st("Mladenovac",0))} € po stanu).</div>""",
    SRC_OGL + f" Obračun STANOLOGIJA: 50 × 5.500 − 50 × 1.748 = {n(razl)} €; {n(razl)} ÷ {n(st('Mladenovac',0))} = {razl/st('Mladenovac',0):.2f}".replace(".", ",") + ".",
    alt=f"Zaključak: novi stan od 50 m² na Savskom vencu ({n(st('Savski venac',0))} evra) skuplji je {n(razl)} evra od istog u Mladenovcu ({n(st('Mladenovac',0))} evra). Za tu razliku dobije se više od dva nova stana od 50 m² u Mladenovcu. Obračun STANOLOGIJA po traženim cenama, novembar 2026.")

# 9 CTA
add(f"""<div style="margin-top:110px"><div class="kick">50 m² u Beogradu</div>
<h1 style="font-size:96px">{n(st("Obrenovac",1))} €<br>ili <span class="gold">{n(st("Savski venac",0))} €</span></h1>
<div class="lead">Pošalji ovo nekome ko traži stan u Beogradu i misli da je svuda „bar 3.000 evra kvadrat”.</div>
<div class="tag">Prati @stanologija · sutra: pravila za tvoj stan</div></div>""",
    "Obračun STANOLOGIJA po medijalnim traženim cenama, Domaliza, novembar 2026 (Srbija Danas, 7.12.2026).",
    alt=f"50 m² u Beogradu: {n(st('Obrenovac',1))} ili {n(st('Savski venac',0))} evra. Pošalji ovo nekome ko traži stan u Beogradu i misli da je svuda bar 3.000 evra kvadrat. Prati @stanologija.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
