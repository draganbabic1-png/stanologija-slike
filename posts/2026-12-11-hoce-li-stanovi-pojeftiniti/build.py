import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet, bars, eur

# Izvori: Belgrade Property Forum 2026, izveštaji Nedeljnik / Telegraf Biznis / B92 (Tanjug) 9.12.2026, Kamatica 10.12.2026
# RGZ 3. kv. 2026: cene +4,83% god. (staro +5,49, novo +3,55); 9 meseci 2026: promet 6,3 mlrd € (+12,5%), broj transakcija +1%; dozvole +5,3% (9 mes.)
# CBRE (J. Jovanović): Beograd 2025 ~11.000 izgrađenih, ~17.000 prodatih stanova. NBS nov. 2026: BDP 2027 +4%.
STAN = 150000
SCEN = [("Pad 10%", STAN * 0.90), ("Pad 5%", STAN * 0.95), ("Stagnacija", STAN), ("Rast 4,83%", STAN * 1.0483)]

def n(x): return f"{x:,.0f}".replace(",", ".")

SRC_BPF = "Izvor: Belgrade Property Forum 2026 (Nedeljnik, Telegraf Biznis, B92/Tanjug, 9.12.2026)."
SRC_RGZ = "Izvor: RGZ, 3. kvartal 2026, preneto na Belgrade Property Forum 2026 (Nedeljnik, 9.12.2026); Bloomberg Adria, 2.12.2026."

EXTRA = """
.compact .lab{width:330px;flex-shrink:0;font-size:32px}.row .bar{flex-shrink:0}
.compact .row{margin:0 0 18px}.compact .bar{height:64px}.compact .val{font-size:40px}
.who{margin-top:34px;padding:26px 30px;background:#16304A;border-left:8px solid var(--gold)}
.who .nm{font-family:Oswald;font-weight:600;font-size:38px;text-transform:uppercase}
.who .rl{font-size:26px;color:var(--muted);margin-top:4px}
.li{font-size:32px;line-height:1.4;padding:16px 0 16px 54px;border-bottom:1px solid #2A4562;position:relative}
.li:before{content:"•";position:absolute;left:10px;top:8px;font-family:Oswald;font-weight:700;font-size:48px;color:var(--gold)}
.li b{color:var(--gold)}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:30px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:84px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.verdict{font-family:Oswald;font-weight:700;font-size:80px;line-height:1.0;margin-top:20px;color:var(--gold)}
"""

N = 9
d = Deck(n=N)
add = d.add

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Srbija · prognoze za 2027.</div>
<h1>Hoće li stanovi<br><span class="gold">pojeftiniti</span><br>2027?</h1>
<div class="lead">Tri stručnjaka na Belgrade Property Forumu, tri različita odgovora.</div>
<div class="tag">Prevuci →</div></div>""",
    SRC_BPF,
    alt="Naslovni slajd: Hoće li stanovi pojeftiniti 2027? Tri stručnjaka na Belgrade Property Forumu 2026 dala su tri različita odgovora.")

# 2 DANAS
add("""<div class="kick">Gde smo sada</div><h2>Cene još rastu,<br>ali <span class="gold">sporije</span></h2>
<div class="duo">
<div class="c h"><div class="n">Starogradnja</div><div class="g">+5,49%</div><div class="t">za godinu dana<br>3. kvartal 2026</div></div>
<div class="c"><div class="n">Novogradnja</div><div class="g">+3,55%</div><div class="t">za godinu dana<br>3. kvartal 2026</div></div>
</div>
<div class="note" style="margin-top:30px">Ukupno <b>+4,83%</b> za godinu. Rast je usporio u sva četiri regiona Srbije. Zato se sve češće pita: da li sledi pad?</div>""",
    SRC_RGZ,
    alt="Gde smo sada, po RGZ za 3. kvartal 2026: cene stanova u Srbiji za godinu dana porasle su 4,83 odsto; starogradnja 5,49 odsto, novogradnja 3,55 odsto. Rast je usporio u sva četiri regiona.")

# 3 NOVKOVIC
add("""<div class="kick">Odgovor 1</div><h2>„Da, pad<br>od <span class="gold">5 do 10%</span>”</h2>
<div class="who"><div class="nm">Uroš Novković</div><div class="rl">generalni direktor, Data Investment</div></div>
<div style="margin-top:24px">
<div class="li">Očekuje <b>prosečan pad</b> cena od 5 do 10% u 2027.</div>
<div class="li">Razlozi: demografija, <b>obim nove gradnje</b>, moguća korekcija marži investitora.</div>
<div class="li">I: transparentnije dozvole i ravnopravniji uslovi na tržištu.</div>
</div>""",
    SRC_BPF + " Prognoza, ne podatak.",
    alt="Odgovor 1: Uroš Novković, generalni direktor Data Investment, očekuje prosečan pad cena nekretnina od 5 do 10 odsto u 2027. Razlozi koje navodi: demografski trendovi, obim nove gradnje, moguća korekcija marži investitora, transparentnije građevinske i upotrebne dozvole i ravnopravniji uslovi. Ovo je prognoza, ne podatak.")

# 4 JOVANOVIC
add("""<div class="kick">Odgovor 2</div><h2>„Ne, samo<br><span class="gold">sporiji rast</span>”</h2>
<div class="who"><div class="nm">Jana Jovanović</div><div class="rl">istraživanje tržišta za JI Evropu, CBRE</div></div>
<div class="duo" style="margin-top:28px">
<div class="c"><div class="n">Beograd 2025<br>izgrađeno</div><div class="g">~11.000</div><div class="t">stanova</div></div>
<div class="c h"><div class="n">Beograd 2025<br>prodato</div><div class="g">~17.000</div><div class="t">stanova</div></div>
</div>
<div class="note" style="margin-top:24px">„Aktuelni statistički pokazatelji još ne ukazuju na pad cena.”</div>""",
    SRC_BPF + " Brojke za Beograd 2025 navela J. Jovanović (CBRE); prognoza, ne podatak.",
    alt="Odgovor 2: Jana Jovanović iz CBRE ne očekuje pad cena stanova u 2027, već usporavanje rasta. Navodi da je u Beogradu 2025. izgrađeno oko 11.000 stanova, a prodato oko 17.000. Citat: Aktuelni statistički pokazatelji još ne ukazuju na pad cena.")

# 5 ILIC
add("""<div class="kick">Odgovor 3</div><h2>„Nema drastičnog<br>pada, <span class="gold">prodaja staje</span>”</h2>
<div class="who"><div class="nm">Danijela Ilić</div><div class="rl">predsednica, Nacionalno udruženje procenitelja Srbije</div></div>
<div style="margin-top:24px">
<div class="li">Ne očekuje <b>drastičan pad</b> cena.</div>
<div class="li">Rastu cene <b>zemljišta, materijala, energije i rada</b>: troškovi gradnje idu gore.</div>
<div class="li">Verovatniji scenario: <b>stagnacija kupoprodaje</b>.</div>
</div>""",
    SRC_BPF + " Prognoza, ne podatak.",
    alt="Odgovor 3: Danijela Ilić, predsednica Nacionalnog udruženja procenitelja Srbije, ne očekuje drastičan pad cena jer rastu troškovi zemljišta, materijala, energije i rada. Kao verovatniji scenario navodi stagnaciju kupoprodaje.")

# 6 SCENARIJI
add(f"""<div class="kick">Stan od 150.000 € danas</div><h2 style="font-size:64px">Koliko bi vredeo<br>krajem 2027?</h2>
<div class="compact" style="margin-top:40px">{bars([(a, round(v)) for a, v in SCEN], 157245*1.4, lambda v: n(v)+' €', hi=lambda v: v>=150000)}</div>
<div class="note" style="margin-top:20px">Razlika između najgoreg i najboljeg scenarija: <b>{n(SCEN[3][1]-SCEN[0][1])} €</b>. „Rast 4,83%” = ako se nastavi današnji godišnji tempo.</div>""",
    f"Obračun STANOLOGIJA: 150.000 × 0,90 / 0,95 / 1 / 1,0483. Scenariji, ne prognoza. Pad 5–10%: U. Novković; 4,83%: RGZ, 3. kv. 2026.",
    alt=f"Grafikon, obračun STANOLOGIJA za stan koji danas vredi 150.000 evra, četiri scenarija: pad 10 odsto 135.000 evra; pad 5 odsto 142.500 evra; stagnacija 150.000 evra; rast 4,83 odsto kao danas 157.245 evra. Razlika između najgoreg i najboljeg scenarija {n(SCEN[3][1]-SCEN[0][1])} evra. Scenariji, ne prognoza.")

# 7 STA KAZU BROJEVI
add("""<div class="kick">Šta kažu brojevi, ne ljudi</div><h2>Novac raste,<br>broj kupovina <span class="gold">stoji</span></h2>
<div style="margin-top:30px">
<div class="li">Promet stanova, jan–sep 2026: <b>6,3 mlrd €</b>, +12,5%.</div>
<div class="li">Broj kupoprodaja: samo <b>+1%</b>.</div>
<div class="li">Građevinske dozvole, jan–sep: <b>+5,3%</b>.</div>
<div class="li">Više od <b>30%</b> stanova kupuje se na kredit.</div>
<div class="li">NBS za 2027. očekuje rast BDP-a od <b>4%</b>.</div>
</div>""",
    "Izvor: RGZ i NBS (projekcija nov. 2026), kako je prenela Banca Intesa (S. Đokić) na Belgrade Property Forumu 2026 (Nedeljnik, Kamatica, 9–10.12.2026).",
    alt="Šta kažu brojevi: promet stanova u Srbiji od januara do septembra 2026. iznosio je 6,3 milijarde evra, 12,5 odsto više nego godinu ranije, a broj kupoprodaja porastao je samo 1 odsto. Građevinske dozvole plus 5,3 odsto. Više od 30 odsto stanova kupuje se na kredit. NBS za 2027. očekuje rast BDP-a od 4 odsto.")

# 8 ZAKLJUCAK
add("""<div class="kick">Zaključak</div><h2>Prognoza<br>nije cena</h2>
<div class="verdict">Jedan kaže: pad.<br>Dvoje: bez većeg pada.</div>
<div class="lead" style="margin-top:24px">Niko ne zna sigurno. Ako kupuješ da živiš u stanu, računaj sa sva tri scenarija: rata mora da bude podnošljiva i ako cene ne padnu.</div>""",
    SRC_BPF + " Zaključak: mišljenje STANOLOGIJA, nije finansijski savet.",
    alt="Zaključak: prognoza nije cena. Od tri stručnjaka, jedan očekuje pad, dvoje ne očekuju veći pad. Niko ne zna sigurno; ako kupuješ stan za život, računaj sa sva tri scenarija, tako da rata bude podnošljiva i ako cene ne padnu. Mišljenje STANOLOGIJA, nije finansijski savet.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Stanovi 2027.</div>
<h1 style="font-size:104px">Pad 10%<br>ili <span class="gold">+4,83%</span>?</h1>
<div class="lead">Pošalji ovo onome ko već godinu dana „čeka da stanovi pojeftine”.</div>
<div class="tag">Prati @stanologija · sutra: mere za tvoje kupatilo</div></div>""",
    SRC_BPF + " RGZ, 3. kv. 2026.",
    alt="Stanovi 2027: pad 10 odsto ili rast 4,83 odsto? Pošalji ovo onome ko već godinu dana čeka da stanovi pojeftine. Prati @stanologija.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
