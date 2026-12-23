import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, bars, contact_sheet

# Izvori (provereno 23.12.2026), poslednji objavljeni godišnji rast cena stanova:
# Srbija: RGZ indeks cena stanova 3. kv. 2026 = 203,96; g/g +4,83% (postojeći +5,49, novi +3,55), kvartal +1,13%;
#   regioni JI Srbija +5,63, Grad Beograd +5,04, Vojvodina +4,54, Šumadija i Zap. Srbija +4,26 (Kurir 1.12.2026).
# Hrvatska: DZS indeksi cijena stambenih objekata 2. kv. 2026 (privremeni, 1.10.2026): g/g +12,7%, kvartal +2,7%;
#   novi +9,2, postojeći +14,1; Grad Zagreb +15,7, Jadran +9,0, ostalo +15,8; broj prodaja g/g −33,3%. 3. kv. izlazi 8.1.2027.
# Slovenija: Eurostat HPI 2. kv. 2026 (1.10.2026): g/g +9,1%, kvartal +3,0%; SURS 2. kv. 2026 (23.9.2026) preko win-estate.si
#   7.10.2026: rabljeni stanovi g/g +11,5%, novi stanovi g/g −6,9%.
# Crna Gora: Monstat cijene stanova u novogradnji 3. kv. 2026 (prelim., 19.11.2026): 2.604 €/m² vs 2.228 u 3. kv. 2025 = +16,9%;
#   primorje +29,9%, Podgorica +17,5%, sever +10,8% (objava STANOLOGIJA 27.11.2026).
# BiH: BHAS cijene prodatih novih stanova 3. kv. 2026: 3.238 KM/m²; 3. kv. 2025: 2.993 KM/m² (BHAS 20.11.2025).
#   Obračun STANOLOGIJA: 3.238 / 2.993 = +8,2%.
# EU: Eurostat 2. kv. 2026: EU +4,7%, evrozona +4,0%; Portugal +16,5, Bugarska +15,5, Litvanija +14,3; Nemačka +0,6; pad Finska −2,7.
# Obračun STANOLOGIJA: stan 100.000 € × (1 + rast).

def pc(v): return ("+" if v > 0 else "") + f"{v:.1f}".replace(".", ",") + "%"

YOY = [("Crna Gora*", 16.9), ("Hrvatska", 12.7), ("Slovenija", 9.1), ("BiH*", 8.2), ("Srbija", 4.8), ("EU prosek", 4.7)]

EXTRA = """
.compact .row{margin-bottom:24px}.compact .bar{height:64px;flex-shrink:0}.compact .lab{width:290px;flex-shrink:0;font-size:34px}.compact .val{font-size:46px}
.tb{width:100%;border-collapse:collapse;margin-top:36px}
.tb td{font-size:32px;padding:17px 6px;border-bottom:1px solid #2A4562;vertical-align:middle}
.tb td.v{font-family:Oswald;font-weight:600;font-size:46px;color:var(--gold);text-align:right;white-space:nowrap}
.tb td.p{font-family:Oswald;font-weight:500;font-size:34px;text-align:right;white-space:nowrap;color:var(--cream)}
.tb td .s2{display:block;font-size:23px;color:var(--muted);margin-top:4px}
.tb th{font-family:Oswald;font-weight:500;color:var(--muted);text-align:right;padding:8px 6px;font-size:24px;letter-spacing:1px;text-transform:uppercase}
.tb th:first-child{text-align:left}
.duo{display:flex;gap:28px;margin-top:40px}
.duo .c{flex:1;background:#16304A;border-top:8px solid #3A5470;padding:28px 30px}
.duo .c.h{border-top-color:var(--gold)}
.duo .c .n{font-family:Oswald;font-weight:600;font-size:30px;text-transform:uppercase;line-height:1.15}
.duo .c .g{font-family:Oswald;font-weight:700;font-size:76px;color:var(--gold);line-height:1.05;margin-top:12px}
.duo .c .t{font-size:27px;line-height:1.45;margin-top:8px}
.vs{display:flex;align-items:center;font-size:32px;padding:20px 0;border-bottom:1px solid #2A4562}
.vs .k{flex:1;font-family:Oswald;font-weight:600;font-size:36px;text-transform:uppercase}
.vs .a,.vs .b{width:220px;text-align:right;font-family:Oswald;font-weight:600;font-size:44px}
.vs .a{color:var(--gold)}.vs .b{color:var(--muted)}
.vh{display:flex;font-size:24px;color:var(--muted);letter-spacing:1px;text-transform:uppercase;margin-top:40px}
.vh .k{flex:1}.vh .a,.vh .b{width:220px;text-align:right}
"""

N = 9
d = Deck(n=N)
add = d.add

SRC_ALL = ("Izvori: RGZ 3. kv. 2026 (Kurir, 1.12.2026); DZS 2. kv. 2026 (1.10.2026); Eurostat HPI 2. kv. 2026 (1.10.2026); "
           "Monstat 3. kv. 2026 (prelim.); BHAS 3. kv. 2025 i 2026. *Samo novogradnja, prosečna cena m².")

# 1 HOOK
add("""<div style="margin-top:110px"><div class="kick">Srbija · Hrvatska · Slovenija · BiH · Crna Gora</div>
<h1>Koliko je<br>poskupeo kvadrat<br><span class="gold">u 2026?</span></h1>
<div class="lead">Isti stan, godinu dana kasnije. U Crnoj Gori +16,9%. U Srbiji +4,8%. Srbija je najsporija u regionu.</div>
<div class="tag">Prevuci →</div></div>""",
    SRC_ALL,
    alt="Naslovni slajd: Koliko je poskupeo kvadrat u 2026? Isti stan, godinu dana kasnije: u Crnoj Gori plus 16,9 odsto, u Srbiji plus 4,8 odsto. Srbija je najsporija u regionu. Poslednji zvanični podaci: RGZ, DZS, Eurostat, Monstat, BHAS.")

# 2 RANG
add(f"""<div class="kick">Rast cena stanova za godinu dana</div><h2>Crna Gora vodi,<br><span class="gold">Srbija na dnu</span></h2>
<div class="compact" style="margin-top:46px">{bars(YOY, 16.9*560/430, pc)}</div>
<div class="note">Srbija i Crna Gora: 3. kv. 2026. Hrvatska, Slovenija, EU: 2. kv. 2026. BiH: 3. kv. 2026 prema 3. kv. 2025 (obračun). * samo novi stanovi.</div>""",
    "Izvori: Monstat 3. kv. 2026 (prelim.); DZS i Eurostat 2. kv. 2026 (1.10.2026); BHAS 3. kv. 2025 i 2026, obračun STANOLOGIJA 3.238 ÷ 2.993 KM; RGZ 3. kv. 2026 (+4,83%).",
    alt="Grafikon: rast cena stanova za godinu dana, poslednji zvanični podaci. Crna Gora plus 16,9 odsto (novogradnja, Monstat, 3. kvartal 2026, najviše). Hrvatska plus 12,7 (DZS, 2. kvartal 2026). Slovenija plus 9,1 (Eurostat, 2. kvartal 2026). Bosna i Hercegovina plus 8,2 (novi stanovi, BHAS, obračun 3.238 prema 2.993 KM po kvadratu). Srbija plus 4,8 (RGZ, 3. kvartal 2026, najmanje u regionu). EU prosek plus 4,7 (Eurostat, 2. kvartal 2026).")

# 3 STAN 100.000 €
add("""<div class="kick">Stan koji je pre godinu koštao 100.000 €</div><h2>Danas bi<br><span class="gold">koštao</span></h2>
<table class="tb">
<tr><td>Crna Gora<span class="s2">novogradnja, +16,9%</span></td><td class="v">116.900 €</td></tr>
<tr><td>Hrvatska<span class="s2">+12,7%</span></td><td class="v">112.700 €</td></tr>
<tr><td>Slovenija<span class="s2">+9,1%</span></td><td class="v">109.100 €</td></tr>
<tr><td>BiH<span class="s2">novogradnja, +8,2%</span></td><td class="v">108.200 €</td></tr>
<tr><td>Srbija<span class="s2">+4,83%</span></td><td class="v">104.830 €</td></tr>
</table>
<div class="note">Razlika između vrha i dna: 12.070 € na istih 100.000 €.</div>""",
    "Obračun STANOLOGIJA: 100.000 € × (1 + godišnji rast). Rast: Monstat, DZS, Eurostat, BHAS, RGZ (vidi slajd 2). Prosečan stan, ne konkretan stan.",
    alt="Tabela: stan koji je pre godinu dana koštao 100.000 evra danas bi koštao: u Crnoj Gori 116.900 evra (novogradnja, plus 16,9 odsto), u Hrvatskoj 112.700 (plus 12,7), u Sloveniji 109.100 (plus 9,1), u BiH 108.200 (novogradnja, plus 8,2), u Srbiji 104.830 evra (plus 4,83). Razlika između vrha i dna je 12.070 evra. Obračun STANOLOGIJA: 100.000 puta jedan plus godišnji rast.")

# 4 SRBIJA
add("""<div class="kick">Srbija, RGZ, 3. kvartal 2026</div><h2>+4,83% za godinu,<br><span class="gold">+1,13% za kvartal</span></h2>
<table class="tb">
<tr><td>Jugoistočna Srbija</td><td class="v">+5,63%</td></tr>
<tr><td>Grad Beograd</td><td class="v">+5,04%</td></tr>
<tr><td>Vojvodina</td><td class="v">+4,54%</td></tr>
<tr><td>Šumadija i Zapadna Srbija</td><td class="v">+4,26%</td></tr>
</table>
<div class="note">Indeks 203,96: stanovi su u proseku duplo skuplji nego početkom 2019. Beograd ne raste najbrže.</div>""",
    "Izvor: RGZ, indeks cena stanova 3. kv. 2026 (Kurir, 1.12.2026). Indeks 1. kv. 2019 = 100.",
    alt="Tabela: Srbija, RGZ, 3. kvartal 2026. Cene stanova su za godinu veće 4,83 odsto, za kvartal 1,13 odsto. Po regionima: Jugoistočna Srbija plus 5,63 odsto (najviše), Grad Beograd plus 5,04, Vojvodina plus 4,54, Šumadija i Zapadna Srbija plus 4,26 (najmanje). Indeks 203,96 znači da su stanovi u proseku duplo skuplji nego početkom 2019.")

# 5 HRVATSKA
add("""<div class="kick">Hrvatska, DZS, 2. kvartal 2026</div><h2>Zagreb brži<br><span class="gold">od obale</span></h2>
<table class="tb">
<tr><td>Ostatak Hrvatske</td><td class="v">+15,8%</td></tr>
<tr><td>Grad Zagreb</td><td class="v">+15,7%</td></tr>
<tr><td>Jadran</td><td class="v">+9,0%</td></tr>
<tr><td>Hrvatska ukupno</td><td class="v">+12,7%</td></tr>
</table>
<div class="note">Broj prodaja je za godinu manji za trećinu (−33,3%), a cene i dalje rastu. Podaci su privremeni; 3. kvartal izlazi 8.1.2027.</div>""",
    "Izvor: DZS, Indeksi cijena stambenih objekata za 2. tromjesečje 2026, privremeni podaci (1.10.2026).",
    alt="Tabela: Hrvatska, DZS, 2. kvartal 2026, rast cena stanova za godinu: ostatak Hrvatske plus 15,8 odsto (najviše), Grad Zagreb plus 15,7, Jadran plus 9,0 (najmanje), Hrvatska ukupno plus 12,7. Broj prodaja je za godinu manji za 33,3 odsto, a cene i dalje rastu. Podaci su privremeni, 3. kvartal izlazi 8. januara 2027.")

# 6 POLOVNI VS NOVI
add("""<div class="kick">Iznenađenje godine</div><h2>Polovni stanovi<br><span class="gold">brže od novih</span></h2>
<div class="vh"><div class="k">Rast za godinu</div><div class="a">Postojeći</div><div class="b">Novi</div></div>
<div class="vs"><div class="k">Srbija</div><div class="a">+5,49%</div><div class="b">+3,55%</div></div>
<div class="vs"><div class="k">Hrvatska</div><div class="a">+14,1%</div><div class="b">+9,2%</div></div>
<div class="vs"><div class="k">Slovenija</div><div class="a">+11,5%</div><div class="b">−6,9%</div></div>
<div class="note" style="margin-top:30px">U sve tri zemlje stariji stan je poskupeo više od novog. Moguć razlog (naša procena): novogradnja je preskupa, pa kupci idu na starogradnju.</div>""",
    "Izvori: RGZ 3. kv. 2026; DZS 2. kv. 2026; SURS 2. kv. 2026 (23.9.2026, preko win-estate.si 7.10.2026), rabljeni i novi stanovi. Tumačenje: mišljenje STANOLOGIJA.",
    alt="Poređenje rasta cena za godinu, postojeći prema novim stanovima. Srbija (RGZ, 3. kvartal 2026): postojeći plus 5,49 odsto, novi plus 3,55. Hrvatska (DZS, 2. kvartal 2026): postojeći plus 14,1, novi plus 9,2. Slovenija (SURS, 2. kvartal 2026): rabljeni stanovi plus 11,5, novi stanovi minus 6,9 odsto. U sve tri zemlje stariji stan je poskupeo više od novog. Tumačenje da kupci prelaze na starogradnju je mišljenje STANOLOGIJA.")

# 7 CG I BIH
add("""<div class="kick">Novogradnja, prosečna cena m²</div><h2>Crna Gora i BiH:<br><span class="gold">skok u evrima i KM</span></h2>
<div class="duo">
<div class="c h"><div class="n">Crna Gora</div><div class="g">+16,9%</div><div class="t">2.228 → <b>2.604 €/m²</b><br>primorje +29,9%<br>Podgorica +17,5%<br>sever +10,8%</div></div>
<div class="c"><div class="n">BiH</div><div class="g">+8,2%</div><div class="t">2.993 → <b>3.238 KM/m²</b><br>≈ 1.530 → 1.656 €<br>prethodna godina:<br>samo +3,0%</div></div>
</div>
<div class="note" style="margin-top:28px">Prosek zavisi od toga koji su stanovi prodati u kvartalu: jedan skup projekat ga pomera.</div>""",
    "Izvori: Monstat, cijene stanova u novogradnji 3. kv. 2025 i 3. kv. 2026 (prelim.); BHAS, cijene prodanih novih stanova 3. kv. 2025 (20.11.2025) i 3. kv. 2026. Promena BiH i kurs 1 € = 1,95583 KM: obračun STANOLOGIJA.",
    alt="Dve kartice, novogradnja, 3. kvartal 2025 prema 3. kvartalu 2026. Crna Gora: plus 16,9 odsto, sa 2.228 na 2.604 evra po kvadratu; primorje plus 29,9, Podgorica plus 17,5, sever plus 10,8 odsto (Monstat, preliminarno). BiH: plus 8,2 odsto, sa 2.993 na 3.238 KM po kvadratu, oko 1.530 na 1.656 evra; godinu ranije rast je bio samo 3,0 odsto (BHAS; promena i kurs obračun STANOLOGIJA). Prosek zavisi od toga koji su stanovi prodati u kvartalu.")

# 8 EVROPA + ZAKLJUČAK
add("""<div class="kick">Zaključak</div><h2>Region raste<br><span class="gold">brže od Evrope</span></h2>
<div class="duo">
<div class="c"><div class="n">EU prosek</div><div class="g">+4,7%</div><div class="t">Nemačka +0,6%<br>Portugal +16,5%<br>Bugarska +15,5%</div></div>
<div class="c h"><div class="n">Srbija</div><div class="g">+4,83%</div><div class="t">tek oko EU proseka,<br>ali indeks 203,96:<br>duplo od 2019.</div></div>
</div>
<div class="lead" style="margin-top:34px">Cene ne padaju nigde u regionu. Samo u Srbiji rastu sporije.</div>""",
    "Izvori: Eurostat HPI 2. kv. 2026 (1.10.2026); RGZ 3. kv. 2026. Zaključak: STANOLOGIJA.",
    alt="Zaključak: region raste brže od Evrope. EU prosek plus 4,7 odsto (Eurostat, 2. kvartal 2026); Nemačka plus 0,6, Portugal plus 16,5, Bugarska plus 15,5 odsto. Srbija plus 4,83 odsto, tek oko EU proseka, ali je RGZ indeks 203,96, duplo od početka 2019. Cene ne padaju nigde u regionu, samo u Srbiji rastu sporije.")

# 9 CTA
add("""<div style="margin-top:110px"><div class="kick">Koliko je poskupeo kvadrat u 2026.</div>
<h1 style="font-size:100px">+4,8% do<br><span class="gold">+16,9%</span></h1>
<div class="lead">Pošalji ovo onome ko čeka da stanovi pojeftine.</div>
<div class="tag">Prati @stanologija · sutra: koliko svetla treba svakoj sobi</div></div>""",
    "Raspon godišnjeg rasta: Srbija +4,83% (RGZ 3. kv. 2026) do Crna Gora +16,9% (Monstat 3. kv. 2026, novogradnja).",
    alt="Koliko je poskupeo kvadrat u 2026: od plus 4,8 odsto u Srbiji do plus 16,9 odsto u Crnoj Gori. Pošalji ovo onome ko čeka da stanovi pojeftine. Prati @stanologija, sutra: koliko svetla treba svakoj sobi.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
