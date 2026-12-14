import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, bars, contact_sheet

# Izvori:
# N1 Hrvatska, 29.11.2026: tražene najamnine po oglasima (Njuškalo, Nekretnine.hr, FB grupa), raspon €/mes:
#   Zagreb 20-50 m² 600-900, 50-70 m² 700-1.100, 70-90 m² 900-1.400; Split 500-900 / 900-1.300 / 1.000-1.400;
#   Rijeka 500-800 / 600-900 / 800-1.200; Osijek 400-600 / 500-700 / 700-1.000. Bez proseka (samo rasponi).
# Nekretnine.rs (Indomio), oglašene kirije mart 2026, €/m² mesečno: Srbija 12,39 (-3,88% g/g), Beograd 14,45,
#   Novi Sad 9,98, Kragujevac 7,82, Niš 7,33 (Kurir 11.5.2026; Novine Toronto 21.4.2026);
#   centar Beograda ~16,7 €/m² (Nekretnine.rs, analiza mart 2026). Depozit 1-2 kirije uobičajen.
# UIRS (Urbanistički institut Slovenije) preko Forbes Slovenija 21.8.2026: Ljubljana oglasi 17,7-17,9 €/m²
#   (nepremicnine.net, okt 2024 - sep 2025), ugovori u službenoj evidenciji ETN (GURS, okt-dec 2024) 9,7-11,2 €/m²;
#   u svih 10 opština ugovorna srednja vrednost ispod 80% oglašene.
# Tradingpedia 2026 (preko N1/Nova.rs, Kamatica 24.6.2026): namešten studio 45 m² sa režijama i internetom, samac:
#   Lisabon 1.226 € = 91,3% prosečne plate; Varšava 1.303 € (68,2%); Tirana 504 € (66,3%); Rim 62,6%;
#   Beograd 61,5% (5. mesto); Sarajevo 337 € (najjeftinija prestonica; ukupno 584 €); Podgorica 443 € (ukupno 760 €).
# RZS, 25.11.2026: prosečna neto zarada septembar 2026 = 119.335 din, medijana 94.829 din.
# NBS srednji kurs 14.12.2026: 117,7475 din/€ (preko Novosti 11.12.2026).
# Telegraf Biznis 7.10.2026 (RTV Budva, agenti): Budva stanovi ranije 700-750 €, sada oko 500-550 €.
#
# Obračun STANOLOGIJA: kirija 50 m² = €/m² × 50; BG 14,45 × 50 = 722,5 € ≈ 723 €; × 117,7475 = 85.073 din;
#   85.073 / 119.335 = 71,3%; 85.073 / 94.829 = 89,7%. Ljubljana 50 m²: oglas 885-895 €, ugovor 485-560 €.

def d2(v): return f"{v:.2f}".replace(".", ",")

SR = [("BG centar", 16.7), ("Beograd", 14.45), ("Novi Sad", 9.98), ("Kragujevac", 7.82), ("Niš", 7.33)]
def fmt_sr(v):
    num = "16,7" if v == 16.7 else d2(v)
    return f"{num} €<span style='color:var(--muted);font-size:30px'> · 50 m² ≈ {int(v*50 + 0.5)} €</span>"

EXTRA = """
.compact .row{margin-bottom:22px}.compact .bar{height:58px}.compact .lab{width:250px;flex-shrink:0;font-size:31px}.compact .val{font-size:40px}
.duo{display:flex;gap:28px;margin-top:44px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:72px;color:var(--gold);line-height:1.05;margin-top:14px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.tb{width:100%;border-collapse:collapse;margin-top:36px}
.tb th{font-size:24px;color:var(--muted);font-weight:600;text-align:right;padding:0 6px 10px;text-transform:uppercase;letter-spacing:2px}
.tb th:first-child{text-align:left}
.tb td{font-size:33px;padding:20px 6px;border-bottom:1px solid #2A4562;vertical-align:middle}
.tb td.v{font-family:Oswald;font-weight:600;font-size:46px;color:var(--gold);text-align:right;white-space:nowrap}
.tb td.w{font-family:Oswald;font-weight:500;font-size:40px;text-align:right;white-space:nowrap}
.tb td .s2{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.chk{font-size:33px;line-height:1.45;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
"""

N = 9
d = Deck(n=N)
add = d.add

SRC_HR = "Izvor: N1 Hrvatska, 29.11.2026: tražene najamnine po oglasima (Njuškalo, Nekretnine.hr), rasponi bez proseka."
SRC_SR = "Izvor: Nekretnine.rs (Indomio), prosečne oglašene kirije, mart 2026. Obračun STANOLOGIJA: €/m² × 50 m²."
SRC_SI = "Izvor: Urbanistički institut Slovenije (UIRS) preko Forbes Slovenija, 21.8.2026: oglasi okt. 2024 – sep. 2025, ugovori ETN (GURS) okt–dec 2024. Obračun STANOLOGIJA: €/m² × 50."
SRC_TP = "Izvor: Tradingpedia 2026 (preko N1 / Nova.rs, 24.6.2026): namešten studio 45 m² sa režijama i internetom, samac."

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Ljubljana · Zagreb · Beograd · Sarajevo</div>
<h1>Koliko košta<br>kirija za<br><span class="gold">50 m²?</span></h1>
<div class="lead">Kirije u regionu, grad po grad. I zašto cena iz oglasa nije cena koju ljudi stvarno plaćaju.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvori: N1 Hrvatska (nov. 2026), Nekretnine.rs (mart 2026), UIRS (avg. 2026), Tradingpedia (jun 2026), RZS (sep. 2026).",
    alt="Naslovni slajd: Koliko košta kirija za 50 kvadrata? Kirije u regionu, grad po grad: Ljubljana, Zagreb, Beograd, Sarajevo. I zašto cena iz oglasa nije cena koju ljudi stvarno plaćaju.")

# 2 HRVATSKA
add("""<div class="kick">Hrvatska · oglasi, novembar 2026.</div><h2>Split skuplji<br>od <span class="gold">Zagreba</span></h2>
<table class="tb">
<tr><th>Grad</th><th>20–50 m²</th><th>50–70 m²</th></tr>
<tr><td>Split</td><td class="w">500–900 €</td><td class="v">900–1.300 €</td></tr>
<tr><td>Zagreb</td><td class="w">600–900 €</td><td class="v">700–1.100 €</td></tr>
<tr><td>Rijeka</td><td class="w">500–800 €</td><td class="v">600–900 €</td></tr>
<tr><td>Osijek</td><td class="w">400–600 €</td><td class="v">500–700 €</td></tr>
</table>
<div class="note">Mesečno, tražene cene. Za stan od 50–70 m² Split traži više od Zagreba.</div>""",
    SRC_HR,
    alt="Tabela: tražene mesečne najamnine u Hrvatskoj po oglasima, novembar 2026. Stan 20–50 m² / 50–70 m²: Split 500–900 / 900–1.300 evra, Zagreb 600–900 / 700–1.100, Rijeka 500–800 / 600–900, Osijek 400–600 / 500–700. Za stan od 50–70 kvadrata Split traži više od Zagreba. Izvor: N1 Hrvatska, 29.11.2026, oglasi sa Njuškala i Nekretnine.hr, rasponi bez proseka.")

# 3 SRBIJA
add(f"""<div class="kick">Srbija · €/m² mesečno</div><h2>Beograd: 50 m²<br>≈ <span class="gold">723 € po oglasu</span></h2>
<div class="compact" style="margin-top:46px">{bars(SR, 16.7*560/330, fmt_sr)}</div>
<div class="note">Niš je za isti kvadrat skoro upola jeftiniji od Beograda.</div>""",
    SRC_SR,
    alt="Grafikon: prosečne oglašene kirije u Srbiji, mart 2026, u evrima po kvadratu mesečno, i obračun za stan od 50 kvadrata. Centar Beograda 16,7 evra (50 m² oko 835 evra, najskuplje), Beograd 14,45 (oko 723 evra), Novi Sad 9,98 (oko 499), Kragujevac 7,82 (oko 391), Niš 7,33 (oko 367 evra, najjeftinije). Izvor: Nekretnine.rs, mart 2026; obračun STANOLOGIJA: cena po kvadratu puta 50.")

# 4 LJUBLJANA
add("""<div class="kick">Ljubljana · oglas vs ugovor</div><h2>Oglas traži<br><span class="gold">i do 85% više</span></h2>
<div class="duo">
<div class="c h"><div class="n">U oglasu</div><div class="g">17,7–17,9</div><div class="t">€/m²<br>50 m² ≈ <b>885–895 €</b></div></div>
<div class="c"><div class="n">U ugovoru*</div><div class="g">9,7–11,2</div><div class="t">€/m²<br>50 m² ≈ <b>485–560 €</b></div></div>
</div>
<div class="note" style="margin-top:28px">* službena evidencija zakupa (ETN). U svih 10 analiziranih opština ugovorne kirije bile su ispod 80% oglašenih.</div>""",
    SRC_SI,
    alt="Ljubljana, oglas protiv ugovora: oglas traži i do 85% više. Oglašene kirije 17,7 do 17,9 evra po kvadratu (stan 50 m² oko 885 do 895 evra), a kirije iz ugovora u službenoj evidenciji ETN 9,7 do 11,2 evra po kvadratu (50 m² oko 485 do 560 evra). U svih 10 analiziranih slovenačkih opština ugovorne kirije bile su ispod 80% oglašenih. Izvor: Urbanistički institut Slovenije preko Forbes Slovenija, 21.8.2026; oglasi oktobar 2024 – septembar 2025, ugovori oktobar–decembar 2024. Obračun STANOLOGIJA: cena po kvadratu puta 50.")

# 5 PRESTONICE
add("""<div class="kick">Namešten studio 45 m², sa režijama</div><h2>Najjeftinija prestonica<br>u Evropi: <span class="gold">Sarajevo</span></h2>
<table class="tb">
<tr><td>Sarajevo<span class="s2">najniže među evropskim prestonicama</span></td><td class="v">337 €</td></tr>
<tr><td>Podgorica</td><td class="v">443 €</td></tr>
<tr><td>Tirana<span class="s2">66,3% prosečne plate</span></td><td class="v">504 €</td></tr>
<tr><td>Lisabon<span class="s2">91,3% prosečne plate, najgore</span></td><td class="v">1.226 €</td></tr>
</table>
<div class="note">Beograd: stanovanje = <b style="color:var(--gold)">61,5%</b> prosečne plate, 5. najgore u Evropi.</div>""",
    SRC_TP,
    alt="Tabela: mesečni trošak nameštenog studija od 45 kvadrata sa režijama i internetom, za samca, studija Tradingpedia 2026. Sarajevo 337 evra, najniže među evropskim prestonicama; Podgorica 443 evra; Tirana 504 evra, 66,3% prosečne plate; Lisabon 1.226 evra, 91,3% prosečne plate, najgore. Beograd: stanovanje odnosi 61,5% prosečne plate, peto najgore mesto u Evropi. Izvor: Tradingpedia 2026, preko N1 i Nova.rs, 24.6.2026.")

# 6 PLATA
add("""<div class="kick">Primer: 50 m² u Beogradu</div><h2>Kirija po oglasu<br>= <span class="gold">71% plate</span></h2>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">≈ 85.073 din</b>kirija 50 m² po oglasu (722,5 € × 117,75 din)</div>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">119.335 din</b>prosečna neto plata u Srbiji (sep. 2026) → kirija = <b style="display:inline;font-size:32px">71%</b></div>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">94.829 din</b>medijalna plata (pola zarađuje manje) → kirija = <b style="display:inline;font-size:32px">90%</b></div>""",
    "Obračun STANOLOGIJA: 14,45 €/m² × 50 m² × 117,7475 din (NBS, 14.12.2026) ÷ plata. Izvori: Nekretnine.rs (mart 2026), RZS (25.11.2026). Plate u Beogradu su više od proseka Srbije.",
    alt="Primer, stan od 50 kvadrata u Beogradu: kirija po oglasu oko 85.073 dinara (722,5 evra puta 117,75 dinara). To je 71% prosečne neto plate u Srbiji od 119.335 dinara (septembar 2026) i 90% medijalne plate od 94.829 dinara, a pola zaposlenih zarađuje manje od medijane. Obračun STANOLOGIJA: 14,45 evra po kvadratu puta 50 puta srednji kurs NBS 117,7475 (14.12.2026), podeljeno platom. Izvori: Nekretnine.rs mart 2026, RZS 25.11.2026. Plate u Beogradu su više od proseka Srbije.")

# 7 TREND
add("""<div class="kick">Da li kirije padaju?</div><h2>Negde da,<br><span class="gold">polako</span></h2>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">−3,88%</b>oglašene kirije u Srbiji za godinu (mart 2026: 12,39 €/m²). Cene stanova u istom periodu +7,97%.</div>
<div class="card" style="font-size:32px;padding:30px 40px"><b style="font-size:58px">700–750 → 500–550 €</b>stanovi u Budvi, do 200 € manje mesečno (procena agenata, okt. 2026).</div>""",
    "Izvori: Nekretnine.rs preko Novine Toronto, 21.4.2026 (oglasi, mart 2026 vs mart 2025); Telegraf Biznis 7.10.2026 prema RTV Budva (izjave agenata).",
    alt="Da li kirije padaju? Negde da, polako. Oglašene kirije u Srbiji pale su 3,88% za godinu (mart 2026: 12,39 evra po kvadratu), dok su oglašene cene stanova u istom periodu porasle 7,97%. U Budvi stanovi koji su se izdavali za 700 do 750 evra sada idu za oko 500 do 550 evra, do 200 evra manje mesečno, prema procenama agenata iz oktobra 2026. Izvori: Nekretnine.rs preko Novine Toronto 21.4.2026; Telegraf Biznis 7.10.2026 prema RTV Budva.")

# 8 ZAKLJUČAK
add("""<div class="kick">Zaključak</div><h2>Oglas je<br><span class="gold">početna cena</span></h2>
<div class="chk">Uporedi 5–10 sličnih oglasa u istom kraju pre nego što ponudiš cenu.</div>
<div class="chk">Pitaj šta ulazi u kiriju: režije, internet, nameštaj, parking.</div>
<div class="chk">Depozit je obično 1–2 kirije: traži da piše u ugovoru kad se vraća.</div>
<div class="chk">Ugovor u pisanom obliku, sa rokom i uslovima otkaza.</div>""",
    "Ljubljana: ugovorne kirije ispod 80% oglašenih (UIRS, 2026). Depozit 1–2 kirije: Nekretnine.rs. Saveti: STANOLOGIJA.",
    alt="Zaključak: oglas je početna cena. Uporedi 5 do 10 sličnih oglasa u istom kraju pre nego što ponudiš cenu. Pitaj šta ulazi u kiriju: režije, internet, nameštaj, parking. Depozit je obično 1 do 2 kirije, traži da u ugovoru piše kad se vraća. Ugovor u pisanom obliku, sa rokom i uslovima otkaza. U Ljubljani su ugovorne kirije bile ispod 80% oglašenih (UIRS, 2026).")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Kirije u regionu</div>
<h1 style="font-size:100px">Oglas 890 €.<br>Ugovor <span class="gold">~520 €.</span></h1>
<div class="lead">Pošalji ovo cimeru ili onome ko upravo traži stan za kiriju.</div>
<div class="tag">Prati @stanologija · sutra: kapara</div></div>""",
    "Ljubljana, 50 m², sredine raspona: oglas 885–895 €, ugovor 485–560 € (UIRS preko Forbes Slovenija, 21.8.2026; obračun STANOLOGIJA).",
    alt="Kirije u regionu: u Ljubljani stan od 50 kvadrata po oglasu oko 890 evra, po ugovoru oko 520 evra (sredine raspona 885–895 i 485–560 evra, UIRS preko Forbes Slovenija 21.8.2026, obračun STANOLOGIJA). Pošalji ovo cimeru ili onome ko upravo traži stan za kiriju. Prati @stanologija, sutra: kapara.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
