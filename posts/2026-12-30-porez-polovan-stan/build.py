import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 30.12.2026):
# SR = Zakon o porezima na imovinu preko Biznis Kurir 6.7.2026 i 21.7.2026: stopa 2,5%, obveznik prodavac, ugovorom kupac
#   (rešenje glasi na prodavca, kupac solidarni jemac); osnova ugovorena cena, ne niža od tržišne (organ u 60 dana);
#   plaćanje 15 dana od rešenja; prvi stan 40 m2 + 15 m2 po članu domaćinstva, porez na razliku; novogradnja (PDV) ne.
# HR = Porezna uprava (porez na promet nekretnina, ažur. 1.4.2022; stranica kupac): 3% tržišne vrijednosti, obveznik stjecatelj (kupac);
#   notar prijavljuje u 30 dana; plaćanje 15 dana od rješenja; stjecanje uz PDV se ne oporezuje PPN.
# SI = FURS (osveženo 7.10.2026 i 14.4.2025): 2%, plačnik praviloma prodajalec, kupec ako se dogovore; napoved 15 dni po pogodbi.
# CG = KPMG mart 2023 / RSM 22.3.2023 (Sl. list CG 28/23), od 1.1.2024: do 150.000 € 3%, 150-500.000 € 5%, preko 500.000 € 6%.
# KS = Zakon KS, Sl. novine KS 28/2018: 5%, obveznik kupac; prijava 15 dana, plaćanje 30 dana od rješenja;
#   čl. 15(d) do 38 god., prvi stan, 30 m2 + 15 m2 po članu. Predlog izmena 2025 (paragraf.ba 1.10.2025), status neutvrđen.
# TK = Zakon TK (prečišćen 5/2021, 5/2023, 5/2025): 5%, obveznik prodavatelj, kupac jamči solidarno; mladi par do 35 god., stan do 70 m2.
# MK = Odluka opštine Kumanovo 09-6589/21 (31.8.2021): 4%, obveznik prodavac, kupac ako je ugovoreno.
# Obračun STANOLOGIJA: stan 100.000 €: 2% = 2.000; 2,5% = 2.500; 3% = 3.000; 4% = 4.000; 5% = 5.000 €.
#   Srbija 60 m2, 100.000 €: samac 40 m2 osl. -> 20/60 x 100.000 x 2,5% = 833 €; par 55 m2 -> 5/60 x 100.000 x 2,5% = 208 €.

def rbars(rows, maxv, unit=" €"):
    out = ""
    for lab, v, on in rows:
        w = int(400 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{f"{v:,}".replace(",", ".")}{unit}</div></div>'
    return out

EXTRA = """
h1{line-height:1.08}h2{line-height:1.16}
.row{margin:0 0 24px}
.lab{width:380px;min-width:380px;flex-shrink:0;font-size:31px;line-height:1.2}
.lab small{display:block;font-size:22px;color:var(--muted);font-weight:500}
.bar{height:56px}.val{font-size:40px}
.def{border-left:8px solid var(--gold);background:#16304A;padding:22px 36px;margin-top:22px;font-size:30px;line-height:1.42}
.def b{font-family:Oswald;font-weight:600;font-size:44px;color:var(--gold);display:block}
.chk{font-size:31px;line-height:1.42;margin-top:22px;padding-left:52px;position:relative}
.chk:before{content:"✓";position:absolute;left:0;color:var(--gold);font-weight:700}
.chk b{color:var(--gold)}
table.t{width:100%;border-collapse:collapse;margin-top:30px;font-size:29px}
table.t th{font-family:Oswald;font-weight:600;font-size:24px;line-height:1.2;text-align:left;color:var(--muted);padding:10px 8px;border-bottom:3px solid var(--gold);vertical-align:bottom}
table.t td{padding:14px 8px;border-bottom:1px solid #2A4562;line-height:1.25}
table.t td.v{font-family:Oswald;font-weight:600;font-size:36px;color:var(--gold);white-space:nowrap}
table.t small{color:var(--muted);font-size:22px}
"""
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Polovan stan · region</div>
<h1>Ko plaća porez<br><span class="gold">na polovan stan?</span></h1>
<div class="lead">Isti stan od 100.000 €: od 2.000 do 5.000 € poreza, zavisno od toga gde kupuješ. A kupac nije svuda taj koji plaća.</div>
<div class="tag">Prevuci →</div></div>""",
    "Izvori: Porezna uprava RH; FURS; Zakon o porezima na imovinu RS; zakoni KS i TK; KPMG CG 2023. Obračun STANOLOGIJA.",
    alt="Naslovni slajd, STANOLOGIJA: Ko plaća porez na polovan stan? Isti stan od 100.000 evra: od 2.000 do 5.000 evra poreza, zavisno od toga gde kupuješ. A kupac nije svuda taj koji plaća.")

add("""<div class="kick">Mit vs istina</div><h2>„Porez uvek<br><span class="gold">plaća kupac“</span></h2>
<div class="def"><b>Netačno.</b>U Srbiji, Sloveniji, Tuzlanskom kantonu i Kumanovu zakon kaže: plaća <b style="display:inline;font-size:30px">prodavac</b>.</div>
<div class="def"><b>Ali ugovor odlučuje.</b>Kupac plaća ako je to upisano u kupoprodajni ugovor. U Srbiji je to uobičajena praksa.</div>
<div class="note">U Hrvatskoj i Kantonu Sarajevo obveznik je kupac po zakonu.</div>""",
    "Izvori: Biznis Kurir 6.7.2026 (Zakon o porezima na imovinu RS); FURS 14.4.2025; Zakon TK (5/2025); Odluka Kumanovo 2021; Porezna uprava RH; Zakon KS 28/2018.",
    alt="Slajd 2/9, STANOLOGIJA. Mit: porez na polovan stan uvek plaća kupac. Netačno: u Srbiji, Sloveniji, Tuzlanskom kantonu i Kumanovu zakon kaže da plaća prodavac. Ali ugovor odlučuje: kupac plaća ako je to upisano u kupoprodajni ugovor; u Srbiji je to uobičajena praksa. U Hrvatskoj i Kantonu Sarajevo obveznik je kupac po zakonu.")

b = [("Slovenija<small>2%</small>", 2000, False), ("Srbija<small>2,5%</small>", 2500, False), ("Hrvatska<small>3%</small>", 3000, False),
     ("Crna Gora<small>3% (do 150.000 €)</small>", 3000, False), ("Kumanovo, S. Mak.<small>4%</small>", 4000, False),
     ("Kanton Sarajevo<small>5%</small>", 5000, True), ("Tuzlanski kanton<small>5%</small>", 5000, True)]
add(f"""<div class="kick">Obračun · stan od 100.000 €</div><h2>Isti stan,<br><span class="gold">2,5× razlike</span></h2>
<div style="margin-top:34px">{rbars(b, 5000)}</div>
<div class="note">Porez na promet / prenos polovnog stana, bez notara, agencije i katastra.</div>""",
    "Obračun STANOLOGIJA: 100.000 € × stopa. Stope: FURS 2026; Zakon o porezima na imovinu RS; Porezna uprava RH; KPMG CG 2023 (od 1.1.2024); Odluka Kumanovo 2021; Zakon KS 28/2018; Zakon TK 5/2025.",
    alt="Slajd 3/9, STANOLOGIJA. Grafikon, obračun STANOLOGIJA: porez na promet polovnog stana od 100.000 evra. Najmanje Slovenija, 2 odsto, 2.000 evra. Srbija 2,5 odsto, 2.500 evra. Hrvatska 3 odsto, 3.000 evra. Crna Gora 3 odsto za promet do 150.000 evra, 3.000 evra. Kumanovo u Severnoj Makedoniji 4 odsto, 4.000 evra. Najviše Kanton Sarajevo i Tuzlanski kanton, po 5 odsto, 5.000 evra. Razlika je 2,5 puta. Bez troškova notara, agencije i katastra.")

rows = "".join(f'<tr><td>{a}</td><td class="v">{b}</td><td>{c}</td></tr>' for a, b, c in [
    ("Srbija", "2,5%", "prodavac<br><small>u praksi kupac, ugovorom</small>"),
    ("Hrvatska", "3%", "kupac"),
    ("Slovenija", "2%", "prodavac<br><small>kupac ako se dogovore</small>"),
    ("Kanton Sarajevo", "5%", "kupac"),
    ("Tuzlanski kanton", "5%", "prodavac<br><small>kupac jamči solidarno</small>"),
    ("Kumanovo", "4%", "prodavac<br><small>kupac ako je ugovoreno</small>")])
add(f"""<div class="kick">Ko je obveznik po zakonu</div><h2>Ko dobija<br><span class="gold">rešenje</span></h2>
<table class="t"><tr><th>Gde</th><th>Stopa</th><th>Plaća po zakonu</th></tr>{rows}</table>""",
    "Izvori: Biznis Kurir 6.7.2026; Porezna uprava RH; FURS 14.4.2025; Zakon KS 28/2018 čl. 7; Zakon TK čl. 7 i 21; Odluka Kumanovo čl. 10.",
    alt="Slajd 4/9, STANOLOGIJA. Tabela: ko plaća porez na promet polovnog stana po zakonu. Srbija 2,5 odsto, prodavac, a u praksi kupac ako je to u ugovoru. Hrvatska 3 odsto, kupac. Slovenija 2 odsto, prodavac, kupac ako se dogovore. Kanton Sarajevo 5 odsto, kupac. Tuzlanski kanton 5 odsto, prodavac, a kupac jamči solidarno. Kumanovo 4 odsto, prodavac, kupac ako je ugovoreno.")

add("""<div class="kick">Srbija · zamka iz ugovora</div><h2>Platiš ti,<br><span class="gold">rešenje glasi na njega</span></h2>
<div class="def"><b>Solidarni jemac</b>Kad ugovor prebaci porez na kupca, rešenje i dalje glasi na prodavca, a kupac odgovara solidarno.</div>
<div class="def"><b>15 dana</b>rok za plaćanje od prijema rešenja. Posle toga ide zatezna kamata.</div>
<div class="note">Osnovica je ugovorena cena, ali ne niža od tržišne: poreska uprava može da je koriguje u roku od 60 dana.</div>""",
    "Izvor: Biznis Kurir 6.7.2026 i 21.7.2026 (Zakon o porezima na imovinu, izjave advokata).",
    alt="Slajd 5/9, STANOLOGIJA. Srbija, zamka iz ugovora: platiš ti, a rešenje glasi na prodavca. Kad ugovor prebaci porez na kupca, rešenje i dalje glasi na prodavca, a kupac odgovara kao solidarni jemac. Rok za plaćanje je 15 dana od prijema rešenja, posle toga ide zatezna kamata. Osnovica je ugovorena cena, ali ne niža od tržišne; poreska uprava može da je koriguje u roku od 60 dana. Izvor: Biznis Kurir, jul 2026.")

sr = [("Bez oslobođenja", 2500, False), ("Samac, prvi stan<small>40 m² oslobođeno</small>", 833, True), ("Par, prvi stan<small>40 + 15 = 55 m²</small>", 208, True)]
add(f"""<div class="kick">Srbija · prvi stan · primer</div><h2>Stan 60 m², 100.000 €:<br><span class="gold">2.500 ili 208 €</span></h2>
<div style="margin-top:34px">{rbars(sr, 2500)}</div>
<div class="note">Uslovi: punoletan državljanin sa prebivalištem u Srbiji, bez nepokretnosti od 1.7.2006. Porez se plaća samo na kvadrate preko limita. Oslobođenje se traži odmah, ne vraća se kasnije.</div>""",
    "Obračun STANOLOGIJA: (60 − 40) / 60 × 100.000 × 2,5% = 833 €; (60 − 55) / 60 × 100.000 × 2,5% = 208 €. Izvor uslova: Biznis Kurir 6.7. i 21.7.2026.",
    alt="Slajd 6/9, STANOLOGIJA. Grafikon, obračun STANOLOGIJA za Srbiju: stan od 60 kvadrata za 100.000 evra. Bez oslobođenja porez je 2.500 evra. Samac koji kupuje prvi stan ima oslobođenih 40 kvadrata, porez plaća na 20 kvadrata: oko 833 evra. Par ima oslobođenih 40 plus 15 kvadrata, porez na 5 kvadrata: oko 208 evra. Uslovi: punoletan državljanin sa prebivalištem u Srbiji, bez nepokretnosti od 1. jula 2006. Oslobođenje se traži odmah, ne vraća se kasnije.")

add("""<div class="kick">Oslobođenja u regionu</div><h2>Ko ne plaća<br><span class="gold">(ili plaća manje)</span></h2>
<div class="chk"><b>Hrvatska:</b> ko kupi stan na koji je plaćen PDV (novogradnja), ne plaća porez na promet. Mladi mogu da traže povrat poreza.</div>
<div class="chk"><b>Tuzlanski kanton:</b> mladi bračni ili vanbračni par do 35 godina, prvi stan do 70 m²: bez poreza.</div>
<div class="chk"><b>Kanton Sarajevo:</b> do 38 godina, prvi stan, 30 m² + 15 m² po članu domaćinstva (zakon iz 2018; predlog izmena iz 2025).</div>
<div class="chk"><b>Crna Gora:</b> preko 150.000 € stopa je 5%, preko 500.000 € 6%.</div>""",
    "Izvori: Porezna uprava RH; Zakon TK čl. 6 t. 15; Zakon KS 28/2018 čl. 15; paragraf.ba 1.10.2025; KPMG CG mart 2023 (Sl. list CG 28/23).",
    alt="Slajd 7/9, STANOLOGIJA. Oslobođenja u regionu. Hrvatska: ko kupi stan na koji je plaćen PDV, odnosno novogradnju, ne plaća porez na promet nekretnina; mladi mogu da traže povrat poreza. Tuzlanski kanton: mladi bračni ili vanbračni par do 35 godina koji kupuje prvi stan do 70 kvadrata ne plaća porez. Kanton Sarajevo: do 38 godina, prvi stan, oslobođeno 30 kvadrata plus 15 po članu domaćinstva, prema zakonu iz 2018; vlada je 2025. predložila izmene. Crna Gora: za promet preko 150.000 evra stopa je 5 odsto, preko 500.000 evra 6 odsto.")

add("""<div class="kick">Pre potpisa</div><h2>Jedna rečenica<br><span class="gold">vredi hiljade evra</span></h2>
<div class="chk"><b>U ugovor upiši ko plaća porez.</b> Ako ugovor ćuti, u Srbiji i Sloveniji plaća prodavac.</div>
<div class="chk"><b>Prvi stan?</b> Pripremi papire za oslobođenje pre potpisa kod notara.</div>
<div class="chk"><b>Pregovaraj.</b> Porez je deo cene: 2.500 € na stan od 100.000 € je argument za popust ili podelu 50/50.</div>""",
    "Izvori: Biznis Kurir 6.7. i 21.7.2026; FURS 14.4.2025. Saveti su mišljenje STANOLOGIJA, nisu pravni savet.",
    alt="Slajd 8/9, STANOLOGIJA. Pre potpisa: jedna rečenica vredi hiljade evra. Prvo, u ugovor upiši ko plaća porez; ako ugovor ćuti, u Srbiji i Sloveniji plaća prodavac. Drugo, ako je prvi stan, pripremi papire za oslobođenje pre potpisa kod notara. Treće, pregovaraj: porez je deo cene, 2.500 evra na stan od 100.000 evra je argument za popust ili podelu 50/50. Saveti su mišljenje STANOLOGIJA, nisu pravni savet.")

add("""<div style="margin-top:110px"><div class="kick">Polovan stan · porez</div>
<h1 style="font-size:100px">Pročitaj ugovor<br><span class="gold">pre potpisa.</span></h1>
<div class="lead">Pošalji ovo nekome ko upravo pregovara o polovnom stanu.</div>
<div class="tag">Prati @stanologija · sutra: koliko struje troši frižider</div></div>""",
    "Izvori: Porezna uprava RH; FURS; Biznis Kurir 2026; zakoni KS i TK; Odluka Kumanovo; KPMG CG.",
    alt="Pročitaj ugovor pre potpisa. Pošalji ovo nekome ko upravo pregovara o polovnom stanu. Prati @stanologija, sutra: koliko struje troši frižider.")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
