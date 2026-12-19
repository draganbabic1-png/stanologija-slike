import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, bars, contact_sheet

# Izvori (sve provereno 19.12.2026):
# RGZ godišnji izveštaj 2025 (Beta preko 021.rs, 2.5.2026): najskuplji kvadrat stana u Srbiji 15.298 €/m², Savski venac;
#   najskuplji stan ukupno 1,8 mil. € (Beograd na vodi).
# RGZ 1. polugodište 2026 (Glas Srpske / Nova.rs, 7.9.2026): najviša cena 12.000 €/m², najskuplji stan 2,6 mil. €, Beograd.
#   (Lokacija 2,6 mil. €: N1 20.6.2026 kaže Savski venac, Nova.rs telo teksta Stari grad -> na slajdu samo "Beograd".)
# RGZ 3. kvartal 2026 (B92 3.12.2026, Telegraf, Kurir 2.12.2026): najviše ~10.850 €/m², Savski venac; najskuplji stan 2,3 mil. €.
# GURS, izveštaj o tržištu 2025 (RTV SLO 14.5.2026; gov.si 17.4.2026): Ljubljana srednja cena polovnih stanova prvi put > 5.000 €/m²;
#   relativno najskuplji polovni stan: Trnovo, 106 m² + 2 garažna mesta, 12.300 €/m²; najveća vrednost ugovora 1,9 mil. €
#   (150 m², 2 garažna mesta, Vila Schellenburg).
# Coreside (na osnovu NBS/RGZ/RZS), Kurir 21.10.2026: Beograd 1. polugodište 2026 prosečna realizovana cena 3.219 €/m².
# Ministarstvo PGDI preko Hina/tportal 30.4.2026: medijana prodatih stanova/apartmana 2025: Split 4.068, Dubrovnik 3.921,
#   Opatija 3.830, Zagreb 2.229, Hrvatska 2.587 €/m².
# Monstat, cene stanova u novogradnji 2. kv. 2026 (prelim., 20.8.2026): CG 2.557, primorje 2.838, Podgorica 2.510 €/m².
# Klix preko B92 24.6.2026: Sarajevo prosečno 4.500-5.000 KM/m² (izjava agenata) ≈ 2.301-2.556 €.
# RZS RS preko Klix/B92 31.5.2026: Banja Luka 1. kv. 2026 prosek prodatih 3.881 KM/m² ≈ 1.984 €.
# Novosti 15.9.2026 (agent): luksuzni stanovi u Banjaluci do 10.000 KM/m² ≈ 5.113 €.
# Al Jazeera Balkans preko Kurira 25.11.2026: Split stan 70 m² traženo 1,3 mil. € = preko 18.500 €/m² (oglas, ne prodaja).
# KM: fiksni kurs 1 € = 1,95583 KM.
#
# Obračun STANOLOGIJA: odnos rekord/prosek: Beograd 15.298 / 3.219 = 4,75; Ljubljana 12.300 / 5.000 = 2,46 (prosek je >5.000,
#   pa je odnos najviše 2,46). Stan 50 m²: Beograd 3.219 × 50 = 160.950 €, 15.298 × 50 = 764.900 €;
#   Ljubljana 5.000 × 50 = 250.000 €, 12.300 × 50 = 615.000 €.

def th(v): return f"{v:,.0f}".replace(",", ".")

REK = [("Beograd 2025", 15298), ("Ljubljana 2025", 12300), ("Beograd 1–6/2026", 12000), ("Beograd 7–9/2026", 10850)]
AVG = [("Ljubljana*", 5000), ("Split", 4068), ("Dubrovnik", 3921), ("Beograd", 3219), ("CG primorje", 2838),
       ("Podgorica", 2510), ("Sarajevo**", 2429), ("Zagreb", 2229), ("Banja Luka", 1984)]

def fmt_rek(v): return f"{th(v)} €"
def fmt_avg(v):
    if v == 5000: return "5.000+ €"
    if v == 2429: return "~2.300–2.560 €"
    return f"{th(v)} €"

EXTRA = """
.compact .row{margin-bottom:22px}.compact .bar{height:62px;flex-shrink:0}.compact .lab{width:300px;flex-shrink:0;font-size:30px}.compact .val{font-size:42px}
.tight .row{margin-bottom:12px}.tight .bar{height:42px;flex-shrink:0}.tight .lab{width:250px;flex-shrink:0;font-size:29px}.tight .val{font-size:33px}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:28px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:76px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.tb{width:100%;border-collapse:collapse;margin-top:36px}
.tb td{font-size:32px;padding:18px 6px;border-bottom:1px solid #2A4562;vertical-align:middle}
.tb td.v{font-family:Oswald;font-weight:600;font-size:48px;color:var(--gold);text-align:right;white-space:nowrap}
.tb td .s2{display:block;font-size:24px;color:var(--muted);margin-top:4px}
.chk{font-size:33px;line-height:1.45;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
"""

N = 9
d = Deck(n=N)
add = d.add

SRC_REK = "Izvori: RGZ godišnji izveštaj 2025 (Beta/021.rs, 2.5.2026); RGZ 1. pol. 2026 (Glas Srpske, 7.9.2026); RGZ 3. kv. 2026 (B92, 3.12.2026); GURS izveštaj 2025 (RTV SLO, 14.5.2026). Plaćene cene iz ugovora."

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Beograd · Ljubljana · Split · Banja Luka</div>
<h1>Gde je<br>najskuplji kvadrat<br><span class="gold">u regionu?</span></h1>
<div class="lead">Nije u Ljubljani. Nije ni u Dubrovniku. Rekord plaćen u 2025. je u Beogradu: 15.298 € za jedan kvadrat.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvori: RGZ (2025, 2026), GURS (2025), Ministarstvo PGDI HR (2025), Monstat (2. kv. 2026), Coreside (1. pol. 2026).",
    alt="Naslovni slajd: Gde je najskuplji kvadrat u regionu? Nije u Ljubljani, nije ni u Dubrovniku. Rekord plaćen u 2025. godini je u Beogradu: 15.298 evra za jedan kvadrat (RGZ, godišnji izveštaj 2025).")

# 2 REKORDI
add(f"""<div class="kick">Najviša plaćena cena stana po m²</div><h2>Beograd tuče<br><span class="gold">Ljubljanu</span></h2>
<div class="compact" style="margin-top:46px">{bars(REK, 15298*560/420, fmt_rek)}</div>
<div class="note">Beograd 2025: Savski venac. Ljubljana 2025: polovan stan od 106 m² sa 2 garažna mesta, Trnovo. Beograd 3. kv. 2026: Savski venac.</div>""",
    SRC_REK,
    alt="Grafikon: najviša plaćena cena stana po kvadratu, iz kupoprodajnih ugovora. Beograd 2025, Savski venac: 15.298 evra (najviše). Ljubljana 2025, polovan stan od 106 m² sa dva garažna mesta u Trnovu: 12.300 evra. Beograd, prvo polugodište 2026: 12.000 evra. Beograd, treći kvartal 2026, Savski venac: oko 10.850 evra. Izvori: RGZ izveštaji za 2025, prvo polugodište i treći kvartal 2026; GURS izveštaj za 2025.")

# 3 CEO STAN
add("""<div class="kick">Najskuplji stanovi, ukupna cena</div><h2>Stan od<br><span class="gold">2,6 miliona €</span></h2>
<table class="tb">
<tr><td>Beograd<span class="s2">1. polugodište 2026 (RGZ)</span></td><td class="v">2,6 mil. €</td></tr>
<tr><td>Beograd, Savski venac<span class="s2">3. kvartal 2026 (RGZ)</span></td><td class="v">2,3 mil. €</td></tr>
<tr><td>Ljubljana, Vila Schellenburg<span class="s2">2025, 150 m² + 2 garažna mesta (GURS)</span></td><td class="v">1,9 mil. €</td></tr>
<tr><td>Beograd na vodi<span class="s2">2025 (RGZ)</span></td><td class="v">1,8 mil. €</td></tr>
</table>
<div class="note">Najskuplja kuća u Srbiji 2025: 3,8 mil. €, Savski venac (RGZ).</div>""",
    "Izvori: RGZ preko Glas Srpske (7.9.2026), Kurir (2.12.2026), Beta/021.rs (2.5.2026); GURS preko RTV SLO (14.5.2026).",
    alt="Tabela: najskuplji stanovi po ukupnoj ceni. Beograd, prvo polugodište 2026: 2,6 miliona evra (RGZ). Beograd, Savski venac, treći kvartal 2026: 2,3 miliona evra (RGZ). Ljubljana, Vila Schellenburg, 2025: 1,9 miliona evra za 150 kvadrata sa dva garažna mesta (GURS). Beograd na vodi, 2025: 1,8 miliona evra (RGZ). Najskuplja kuća u Srbiji 2025: 3,8 miliona evra, Savski venac.")

# 4 PROSEK
add(f"""<div class="kick">Ali prosečan kvadrat, €/m²</div><h2>Tu Ljubljana<br><span class="gold">vodi ubedljivo</span></h2>
<div class="tight" style="margin-top:34px">{bars(AVG, 5000*560/400, fmt_avg)}</div>
<div class="note">* srednja cena polovnih stanova 2025. ** procena agenata. Različite metode: medijana ili prosek, polovni ili novi, vidi izvore.</div>""",
    "Ljubljana: GURS 2025. Split, Dubrovnik, Zagreb: medijana prodatih 2025 (Min. PGDI / Hina). Beograd: Coreside, 1. pol. 2026. CG: Monstat novogradnja 2. kv. 2026. Sarajevo: agenti (Klix, 6/2026), 4.500–5.000 KM. Banja Luka: RZS RS 1. kv. 2026, 3.881 KM. 1 € = 1,95583 KM.",
    alt="Grafikon: prosečna ili srednja cena kvadrata stana. Ljubljana preko 5.000 evra (srednja cena polovnih stanova 2025, GURS, najviše), Split 4.068, Dubrovnik 3.921 (medijane prodatih stanova u Hrvatskoj 2025), Beograd 3.219 (prosečna realizovana cena, prvo polugodište 2026, Coreside), Crnogorsko primorje 2.838 i Podgorica 2.510 (novogradnja, Monstat, drugi kvartal 2026), Sarajevo oko 2.300 do 2.560 evra (4.500–5.000 KM, procena agenata), Zagreb 2.229 (medijana 2025), Banja Luka 1.984 evra (3.881 KM, prvi kvartal 2026, najniže). Metode se razlikuju: medijana ili prosek, polovni ili novi stanovi.")

# 5 REKORD VS PROSEK
add("""<div class="kick">Rekord ÷ prosek</div><h2>U Beogradu je rekord<br><span class="gold">skoro 5× prosek</span></h2>
<div class="duo">
<div class="c h"><div class="n">Beograd</div><div class="g">4,75×</div><div class="t">15.298 ÷ 3.219 €/m²<br>50 m²: <b>160.950 €</b> po proseku,<br><b>764.900 €</b> po rekordu</div></div>
<div class="c"><div class="n">Ljubljana</div><div class="g">≤2,5×</div><div class="t">12.300 ÷ 5.000+ €/m²<br>50 m²: <b>250.000+ €</b> po proseku,<br><b>615.000 €</b> po rekordu</div></div>
</div>
<div class="note" style="margin-top:28px">Beograd ima veći raspon: nekoliko luksuznih projekata i mnogo jeftinijih stanova.</div>""",
    "Obračun STANOLOGIJA: rekord ÷ prosek; stan 50 m² = €/m² × 50. Izvori: RGZ 2025, Coreside 1. pol. 2026, GURS 2025. Različiti periodi, okvirno poređenje.",
    alt="Rekord podeljen prosekom. Beograd: 15.298 podeljeno sa 3.219 evra po kvadratu = 4,75 puta; stan od 50 kvadrata košta 160.950 evra po proseku, a 764.900 evra po rekordnoj ceni. Ljubljana: 12.300 podeljeno sa više od 5.000 evra = najviše oko 2,5 puta; 50 kvadrata više od 250.000 evra po proseku, 615.000 evra po rekordu. Beograd ima veći raspon cena. Obračun STANOLOGIJA, različiti periodi, okvirno poređenje.")

# 6 OGLAS
add("""<div class="kick">Oglas nije prodaja</div><h2>Split: 70 m²<br>za <span class="gold">1,3 miliona €</span></h2>
<div class="card" style="font-size:31px;padding:28px 38px"><b style="font-size:58px">18.500+ €/m²</b>traženo u oglasu, novembar 2026. Agencija kaže da prodaja po toj ceni nije verovatna.</div>
<div class="card" style="font-size:31px;padding:28px 38px"><b style="font-size:58px">4.068 €/m²</b>medijana stvarno prodatih stanova u Splitu 2025: oglas je oko 4,5× viši.</div>
<div class="card" style="font-size:31px;padding:28px 38px"><b style="font-size:58px">do 10.000 KM</b>luksuzni stanovi u Banjaluci po agentima (≈5.113 €), a prosek prodatih 3.881 KM.</div>""",
    "Izvori: Al Jazeera Balkans preko Kurira (25.11.2026); Min. PGDI / Hina preko tportal (30.4.2026); Novosti (15.9.2026); RZS RS preko Klix/B92 (31.5.2026). Obračun: 18.500 ÷ 4.068 = 4,5.",
    alt="Oglas nije prodaja. U Splitu se stan od 70 kvadrata oglašava za 1,3 miliona evra, preko 18.500 evra po kvadratu (novembar 2026), a agencija kaže da prodaja po toj ceni nije verovatna. Medijana stvarno prodatih stanova u Splitu 2025: 4.068 evra po kvadratu, pa je oglas oko 4,5 puta viši. U Banjaluci luksuzni stanovi po agentima dostižu 10.000 KM po kvadratu (oko 5.113 evra), a prosek prodatih u prvom kvartalu 2026 bio je 3.881 KM.")

# 7 ZAŠTO
add("""<div class="kick">Šta rekord znači za tebe</div><h2>Rekord je<br><span class="gold">jedan stan</span></h2>
<div class="chk">Rekord pravi nekoliko luksuznih projekata, ne tvoj kraj.</div>
<div class="chk">Za procenu stana gledaj prosek ili medijanu prodatih u istoj opštini, ne naslove.</div>
<div class="chk">Proveri plaćene cene: RGZ (Srbija), Porezna uprava (HR), GURS (SI).</div>
<div class="chk">Oglas je želja prodavca, ugovor je cena tržišta.</div>""",
    "Saveti: STANOLOGIJA. Javne evidencije: RGZ Registar cena nepokretnosti, Porezna uprava HR evidencija prometa, GURS ETN.",
    alt="Šta rekord znači za tebe: rekord je jedan stan. Rekord pravi nekoliko luksuznih projekata, ne tvoj kraj. Za procenu stana gledaj prosek ili medijanu prodatih u istoj opštini, ne naslove. Proveri plaćene cene u javnim evidencijama: RGZ u Srbiji, Porezna uprava u Hrvatskoj, GURS u Sloveniji. Oglas je želja prodavca, ugovor je cena tržišta.")

# 8 ZAKLJUČAK
add("""<div class="kick">Zaključak</div><h2>Najskuplji kvadrat:<br><span class="gold">Beograd.</span><br>Najskuplji grad:<br><span class="gold">Ljubljana.</span></h2>
<div class="lead" style="margin-top:36px">Rekord 2025: 15.298 €/m² u Beogradu protiv 12.300 u Ljubljani. Prosek: 5.000+ u Ljubljani protiv 3.219 u Beogradu.</div>""",
    SRC_REK + " Coreside 1. pol. 2026.",
    alt="Zaključak: najskuplji kvadrat je u Beogradu, a najskuplji grad je Ljubljana. Rekord 2025: 15.298 evra po kvadratu u Beogradu protiv 12.300 u Ljubljani. Prosek: preko 5.000 evra u Ljubljani protiv 3.219 u Beogradu.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Najskuplji kvadrat u regionu</div>
<h1 style="font-size:104px">15.298 €<br><span class="gold">za 1 m²</span></h1>
<div class="lead">Pošalji ovo onome ko misli da je Ljubljana najskuplja u svemu.</div>
<div class="tag">Prati @stanologija · sutra: koliko struje troši rerna za praznični ručak</div></div>""",
    "Beograd, Savski venac, najskuplji kvadrat stana u Srbiji 2025 (RGZ preko Beta/021.rs, 2.5.2026).",
    alt="Najskuplji kvadrat u regionu: 15.298 evra za jedan kvadrat, Beograd, Savski venac, 2025 (RGZ). Pošalji ovo onome ko misli da je Ljubljana najskuplja u svemu. Prati @stanologija, sutra: koliko struje troši rerna za praznični ručak.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
