import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, bars, eur, contact_sheet

# Evropska komisija, Alert Mechanism Report 2027, SWD(2026) 956 final (24.11.2026), Tabela 2.11 i sekcije po zemljama
GAP_HR = [("2023.", 11.0), ("2024.", 12.9), ("2025.", 14.7), ("2026.*", 19.0), ("2027.*", 19.2)]
GAP_EU_2026 = [("Španija", 27.0), ("Luksemburg", 23.7), ("Češka", 22.2), ("Grčka", 20.1),
               ("Hrvatska", 19.0), ("Bugarska", 18.2), ("Litvanija", 16.3), ("Belgija", 7.5), ("Francuska", 3.6)]
RAST_2026, RAST_2027 = 13.0, 10.0
PRIMER = 200_000
UKUPNO = (1 + RAST_2026 / 100) * (1 + RAST_2027 / 100)   # 1,243

def pct(v): return f"{v:.1f}%".replace(".", ",")

EXTRA = """
.compact .row{margin-bottom:20px}.compact .bar{height:58px}.compact .lab{width:250px;flex-shrink:0;font-size:34px}.compact .val{font-size:40px}
.tight .row{margin-bottom:12px}.tight .bar{height:44px}.tight .lab{width:250px;flex-shrink:0;font-size:31px}.tight .val{font-size:34px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
.duo{display:flex;gap:28px;margin-top:46px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:34px 32px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:32px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:84px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
"""

N = 9
d = Deck(n=N)
add = d.add
EK = "Evropska komisija, Alert Mechanism Report 2027, SWD(2026) 956 final, 24.11.2026 (podaci do 3.11.2026)"

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Hrvatska · Evropska komisija</div>
<h1>Stanovi u Hrvatskoj<br><span class="gold">19% preskupi?</span></h1>
<div class="lead">Toliko su, po proceni Brisela, cene stanova iznad onoga što opravdavaju prihodi i kirije. I neće stati.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvor: " + EK + ", sekcija Hrvatska, Tabela 2.11 (jaz precenjenosti 2026: 19,0%, procena).")

# 2 STA ZNACI
add("""<div class="kick">Šta znači „precenjeno”</div><h2>Cena koju plaćaš vs<br><span class="gold">cena koju „podnosi” tržište</span></h2>
<div class="li">Komisija poredi cene stanova sa <b>prihodima domaćinstava</b>, <b>kirijama</b> i dugoročnim prosecima.</div>
<div class="li">Razlika = <b>jaz precenjenosti</b>. Jaz od 19% = cena je 19% iznad nivoa koji bi te osnove opravdale.</div>
<div class="li">To je <b>procena modela</b>, ne prognoza pada cena.</div>""",
    "Izvor: " + EK + ". Objašnjenje metode: pojednostavljeni prikaz STANOLOGIJA.")

# 3 JAZ KROZ GODINE
add(f"""<div class="kick">Hrvatska · jaz precenjenosti</div><h2>Svake godine<br><span class="gold">sve veći</span></h2>
<div class="compact" style="margin-top:60px">{bars(GAP_HR, 19.2*560/470, pct, hi=lambda v: v >= 19)}</div>
<div class="note">* 2026. i 2027. su procena i prognoza Komisije. Još 2017–2019. cene su bile <span class="gold">7,6% ispod</span> „fer” nivoa.</div>""",
    "Izvor: " + EK + ", Tabela 2.11, red „House prices over/undervaluation gap” (2017–19 prosek −7,6).",
    alt="Stubičasti grafikon: procenjeni jaz precenjenosti cena stanova u Hrvatskoj po godinama, po Evropskoj komisiji. 2023: 11,0%. 2024: 12,9%. 2025: 14,7%. 2026: 19,0% (procena). 2027: 19,2% (prognoza). Najveći jaz je 2027, najmanji 2023. U proseku 2017–2019. cene su bile 7,6% ispod fer nivoa. Izvor: Evropska komisija, Alert Mechanism Report 2027, SWD(2026) 956, Tabela 2.11.")

# 4 RAST CENA
add(f"""<div class="kick">Koliko rastu cene</div><h2>I dalje<br><span class="gold">dvocifreno</span></h2>
<div class="duo">
<div class="c"><div class="n">2025.<br>stvarno</div><div class="g">+13,9%</div><div class="t">rast cena stanova</div></div>
<div class="c h"><div class="n">2. kv. 2026.<br>za godinu</div><div class="g">+12,7%</div><div class="t">rast cena stanova</div></div>
</div>
<div class="card" style="font-size:32px"><b>+13% pa +10%</b>prognoza Komisije za 2026. i 2027. godinu</div>""",
    "Izvor: " + EK + ", sekcija Hrvatska i Tabela 2.11 (nominalni indeks cena stanova). Prognoze 2026–2027 nisu činjenica.")

# 5 PRIMER STAN 200.000
add(f"""<div class="kick">Primer: stan od 200.000 €</div><h2>Ako prognoza<br><span class="gold">pogodi</span></h2>
<div class="duo">
<div class="c"><div class="n">Cena 2025.</div><div class="g">200.000 €</div><div class="t">početna cena</div></div>
<div class="c h"><div class="n">Cena 2027.</div><div class="g">{eur(PRIMER*UKUPNO).replace(' €','')} €</div><div class="t">+13% pa +10%</div></div>
</div>
<div class="card" style="font-size:32px"><b>+{eur(PRIMER*UKUPNO-PRIMER)}</b>za dve godine, ili +24,3%. Za isti stan.</div>""",
    "Obračun STANOLOGIJA: 200.000 € × 1,13 × 1,10 = 248.600 €. Stope rasta: prognoza " + EK + ". Nominalno, bez inflacije.",
    alt="Primer Obračun STANOLOGIJA: stan koji je 2025. koštao 200.000 € koštao bi 2027. 248.600 € ako se ostvari prognoza Evropske komisije za Hrvatsku (+13% u 2026, +10% u 2027). To je 48.600 € ili 24,3% više za dve godine, nominalno, bez inflacije. Formula: 200.000 × 1,13 × 1,10.")

# 6 EU POREDJENJE
add(f"""<div class="kick">Jaz precenjenosti 2026. · odabrane zemlje EU</div><h2>Hrvatska nije<br><span class="gold">najgora</span></h2>
<div class="tight" style="margin-top:40px">{bars(GAP_EU_2026, 27.0*560/470, pct, hi=lambda v: v == 19.0)}</div>""",
    "Izvor: " + EK + ", tabele po zemljama (procena za 2026). Prikazane su samo zemlje čije smo tabele proverili; nisu sve članice EU.",
    alt="Grafikon: procenjeni jaz precenjenosti cena stanova u 2026. u odabranim zemljama EU, po Evropskoj komisiji. Španija 27,0% (najviše), Luksemburg 23,7%, Češka 22,2%, Grčka 20,1%, Hrvatska 19,0%, Bugarska 18,2%, Litvanija 16,3%, Belgija 7,5%, Francuska 3,6% (najniže od prikazanih). Prikazane su samo proverene zemlje, ne sve članice EU. Izvor: Alert Mechanism Report 2027, SWD(2026) 956.")

# 7 ZASTO
add("""<div class="kick">Zašto cene rastu</div><h2>Ko gura<br><span class="gold">cenu kvadrata</span></h2>
<div class="li">Prihodi domaćinstava <b>+9%</b> u 2025, uz niže kamate: kreditna sposobnost <b>oko +16%</b>.</div>
<div class="li">Strani kupci: <b>više od četvrtine</b> vrednosti kupovina stanova (2022).</div>
<div class="li">Turizam i doseljavanje. Gradnja sporo prati: dozvole <b>+4%</b> u 2025.</div>
<div class="li">A kupuje se manje: transakcija <b>−33,3%</b> za godinu (2. kv. 2026, privremeno).</div>""",
    "Izvor: " + EK + ", sekcija Hrvatska (fusnota 19: OECD 2026). Transakcije: DZS, privremeni podaci, preneli Index.hr (25.11.2026) i Morski.hr (26.11.2026).")

# 8 ZAKLJUCAK
add("""<div class="kick">Šta to znači za kupca</div><h2>Precenjeno ne znači<br><span class="gold">„pada sutra”</span></h2>
<div class="li">Komisija i dalje <b>prognozira rast</b>, ne pad. Jaz je signal rizika.</div>
<div class="li">HNB je od jula 2025. ograničio kredite: rata do <b>45% primanja</b>, kredit do <b>90% cene</b>. U oktobru 2026. pravila su pooštrena.</div>
<div class="li">Kupuješ? Računaj sa ratom koju podnosiš i kad cene <b>stanu</b>, ne sa „sigurnom” zaradom.</div>""",
    "Izvor: " + EK + ", sekcija Hrvatska, fusnota 21 (HNB mere). Poslednja stavka je mišljenje STANOLOGIJA, nije finansijski savet.")

# 9 CTA
add("""<div style="margin-top:120px"><div class="kick">Brisel kaže: 19% iznad osnova</div>
<h1 style="font-size:96px">I dalje<br><span class="gold">poskupljuje</span></h1>
<div class="lead">Pošalji ovo nekome ko čeka da stanovi na moru pojeftine (ili ko kupuje stan u Hrvatskoj).</div>
<div class="tag">Prati @stanologija · sutra: skriveni troškovi kupovine stana</div></div>""")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "..", "sheet.jpg"))
