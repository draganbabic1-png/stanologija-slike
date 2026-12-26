import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from stanologija import Deck, contact_sheet

# Izvori (provereno 26.12.2026):
# P1 = Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, Sl. glasnik RS 58/2012, 74/2015, 82/2015
#   (prečišćen tekst, savskivenac.rs; ćirilica mgsi.gov.rs). Važi za zgrade sa 3+ stana (čl. 1a), primena od 1.6.2013 (čl. 53).
#   čl. 4: pešački pristup ulazu min 150 cm; čl. 5: ulazna vrata zgrade min svetle širine 120 cm, otvaraju se napolje;
#   čl. 6: zajednički hodnici min svetla širina 140 cm, visina 240; pomoćni/tehnički 120 / 220;
#   čl. 7: stepenišni krak 120, podest 120, prostor ispred stana ili lifta 150 cm; stepenik max 18 cm, gazište min 28 cm;
#   čl. 8: lift obavezan od 4 nadzemne etaže;
#   čl. 17: prostor za kretanje na ulazu u stan min 120 cm, ostali hodnici i degažmani 90 cm; unutr. stepenište 80 cm;
#     širine se mere između finalno obrađenih površina;
#   čl. 26: unutrašnji otvori min svetle širine: ulazna vrata stana 90, stambene prostorije 80, kuhinja 70, kupatilo i WC 70;
#     svi unutrašnji otvori min svetle visine 200 cm.
# P2 = Pravilnik o tehničkim standardima ... nesmetano kretanje i pristup osobama sa invaliditetom, deci i starim osobama,
#   Sl. glasnik RS 22/2015 (paragraf.rs, prečišćen tekst). Važi za stambene zgrade sa 10+ stanova (čl. 1).
#   čl. 22: u stanovima svetla širina svih unutrašnjih i balkonskih vrata min 81 cm, ulaznih min 91 cm;
#   čl. 17: vrata za kolica min 80 cm; manevarska površina ispred vrata min 150 cm; kvaka ~80 cm od poda; pragovi max 2 cm (čl. 18, 22);
#   čl. 19: hodnici i predsoblja min 150 cm (jednostavno prilagodljiv stan); krug za okretanje kolica prečnika 150 cm;
#   čl. 9: kabina lifta min 110 x 140 cm, vrata lifta min 80 cm.

def rbars(rows, maxv):
    out = ""
    for lab, v, on in rows:
        w = int(430 * v / maxv)
        out += f'<div class="row"><div class="lab">{lab}</div><div class="{"bar" if on else "bar dim"}" style="width:{w}px"></div><div class="val">{v} cm</div></div>'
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
table.t td.v{font-family:Oswald;font-weight:600;font-size:40px;color:var(--gold);white-space:nowrap}
table.t td.m{font-family:Oswald;font-weight:600;font-size:40px;color:var(--cream);white-space:nowrap}
"""
P1 = "Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova (Sl. glasnik RS 58/2012, 74/2015, 82/2015)"
P2 = "Pravilnik o nesmetanom kretanju i pristupu osobama sa invaliditetom, deci i starim osobama (Sl. glasnik RS 22/2015)"
N = 9
d = Deck(n=N); add = d.add

add("""<div style="margin-top:110px"><div class="kick">Stan u Srbiji · pravilnik</div>
<h1>Koliko široka<br><span class="gold">moraju biti vrata?</span></h1>
<div class="lead">Kupatilo 70 cm. Soba 80. Ulaz u stan 90. Hodnik najmanje 90 cm. A kolica traže krug od 150 cm.</div>
<div class="tag">Prevuci →</div></div>""",
    f"Izvori: {P1}, čl. 17 i 26; {P2}, čl. 19.",
    alt="Naslovni slajd, STANOLOGIJA: Koliko široka moraju biti vrata? Po pravilniku za stanove u Srbiji: vrata kupatila najmanje 70 cm, sobe 80 cm, ulaz u stan 90 cm, hodnik najmanje 90 cm. Invalidska kolica traže krug prečnika 150 cm. Izvori: Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova (čl. 17 i 26) i Pravilnik o nesmetanom kretanju osoba sa invaliditetom (čl. 19).")

add("""<div class="kick">Prvo: šta se meri</div><h2>Svetla širina,<br><span class="gold">ne širina krila</span></h2>
<div class="def"><b>Svetla širina</b>slobodan prolaz kroz otvor. Širine prostorija i hodnika mere se između gotovih, obrađenih zidova (sa malterom i pločicama).</div>
<div class="def"><b>Zgrade sa 3+ stana</b>Pravilnik važi za stambene zgrade sa tri i više stanova, za projekte od 1. juna 2013.</div>
<div class="note">Stanovi građeni ranije nisu morali da ga ispune. U starogradnji ćeš naći i uža vrata.</div>""",
    f"Izvor: {P1}, čl. 1a, 17 i 53.",
    alt="Slajd 2/9, STANOLOGIJA. Šta se meri: svetla širina, a ne širina krila vrata. Svetla širina je slobodan prolaz kroz otvor. Širine prostorija i hodnika mere se između gotovih, obrađenih zidova. Pravilnik važi za stambene zgrade sa tri i više stanova i primenjuje se od 1. juna 2013. Stanovi građeni ranije nisu morali da ga ispune, pa u starogradnji ima i užih vrata. Izvor: Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, Sl. glasnik RS 58/2012, 74/2015 i 82/2015, čl. 1a, 17 i 53.")

vb = [("Ulazna vrata stana", 90, True), ("Soba<small>dnevna, spavaća, dečja</small>", 80, False),
      ("Kuhinja", 70, False), ("Kupatilo i WC", 70, False)]
add(f"""<div class="kick">Vrata u stanu · minimum</div><h2>Najuža su vrata<br><span class="gold">kupatila: 70 cm</span></h2>
<div style="margin-top:40px">{rbars(vb, 90)}</div>
<div class="def"><b>200 cm</b>najmanja svetla visina svih unutrašnjih vrata i otvora.</div>""",
    f"Izvor: {P1}, čl. 26 (minimalne svetle mere unutrašnjih otvora).",
    alt="Slajd 3/9, STANOLOGIJA. Grafikon: minimalna svetla širina vrata u stanu po pravilniku. Ulazna vrata stana 90 cm (najšira), vrata sobe 80 cm, kuhinje 70 cm, kupatila i WC-a 70 cm (najuža). Svi unutrašnji otvori moraju imati svetlu visinu najmanje 200 cm. Izvor: Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, čl. 26.")

hb = [("Ulaz u stan<small>prostor za kretanje</small>", 120, True), ("Ostali hodnici<small>i degažmani</small>", 90, False),
      ("Stepenište u stanu<small>dupleks, krak</small>", 80, False)]
add(f"""<div class="kick">Hodnik u stanu · minimum</div><h2>Hodnik od 90 cm<br><span class="gold">je po propisu</span></h2>
<div style="margin-top:40px">{rbars(hb, 120)}</div>
<div class="note">Na ulazu u stan treba 120 cm: tu skidaš jaknu, ostavljaš cipele, unosiš kese. Dalje kroz stan dovoljno je 90.</div>""",
    f"Izvor: {P1}, čl. 17 (minimalne širine, između obrađenih površina).",
    alt="Slajd 4/9, STANOLOGIJA. Grafikon: minimalne širine hodnika u stanu po pravilniku. Prostor za kretanje na ulazu u stan najmanje 120 cm. Ostali hodnici i degažmani najmanje 90 cm. Krak unutrašnjeg stepeništa (na primer u dupleksu) najmanje 80 cm. Izvor: Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, čl. 17.")

rows = "".join(f'<tr><td>{a}</td><td class="v">{v}</td></tr>' for a, v in [
    ("Pešački prilaz ulazu", "150 cm"), ("Ulazna vrata zgrade<br><small style='font-size:22px;color:#9FB0C2'>otvaraju se napolje</small>", "120 cm"),
    ("Zajednički hodnik", "140 cm"), ("Krak stepeništa", "120 cm"), ("Ispred vrata stana i lifta", "150 cm")])
add(f"""<div class="kick">Zgrada · minimum</div><h2>Zajednički delovi<br><span class="gold">su širi</span></h2>
<table class="t"><tr><th>Mesto</th><th>Najmanje</th></tr>{rows}</table>
<div class="note">Zajednički hodnik je visok najmanje 240 cm. Lift je obavezan u zgradi od 4 nadzemne etaže.</div>""",
    f"Izvor: {P1}, čl. 4, 5, 6, 7 i 8.",
    alt="Slajd 5/9, STANOLOGIJA. Tabela: minimalne širine u zajedničkim delovima stambene zgrade po pravilniku. Pešački prilaz ulazu 150 cm. Ulazna vrata zgrade 120 cm svetle širine, otvaraju se napolje. Zajednički hodnik 140 cm. Krak stepeništa 120 cm. Prostor ispred vrata stana i lifta 150 cm. Zajednički hodnik visok najmanje 240 cm. Lift je obavezan u zgradi sa 4 i više nadzemnih etaža. Izvor: Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova, čl. 4 do 8.")

add("""<div class="kick">Zgrade sa 10+ stanova</div><h2>Drugi pravilnik<br><span class="gold">traži više</span></h2>
<div class="def"><b>91 i 81 cm</b>u stanovima: ulazna vrata najmanje 91 cm, sva unutrašnja i balkonska najmanje 81 cm.</div>
<div class="def"><b>Prag do 2 cm</b>i kvaka na oko 80 cm od poda.</div>
<div class="def"><b>Krug od 150 cm</b>slobodan prostor za okretanje invalidskih kolica u prostoriji.</div>""",
    f"Izvor: {P2}, čl. 1, 17, 18, 19 i 22.",
    alt="Slajd 6/9, STANOLOGIJA. Zgrade sa 10 i više stanova: Pravilnik o nesmetanom kretanju i pristupu osobama sa invaliditetom, deci i starim osobama (Sl. glasnik RS 22/2015) traži više. U stanovima ulazna vrata najmanje 91 cm, sva unutrašnja i balkonska vrata najmanje 81 cm svetle širine. Pragovi najviše 2 cm, kvaka na oko 80 cm od poda. U prostoriji slobodan krug prečnika 150 cm za okretanje invalidskih kolica. Izvor: čl. 1, 17, 18, 19 i 22 tog pravilnika.")

cmp = "".join(f'<tr><td>{a}</td><td class="m">{b}</td><td class="v">{c}</td></tr>' for a, b, c in [
    ("Vrata kupatila", "70", "81"), ("Vrata sobe", "80", "81"), ("Ulaz u stan", "90", "91"), ("Hodnik", "90", "150")])
add(f"""<div class="kick">Dva pravilnika, jedan stan</div><h2>Minimum vs<br><span class="gold">prilagodljiv stan</span></h2>
<table class="t"><tr><th>U cm</th><th>Stambeni<br>pravilnik</th><th>Pristupačnost<br>10+ stanova</th></tr>{cmp}</table>
<div class="note">Najveća razlika je hodnik: 60 cm. Hodnik od 150 cm traži se za jednostavno prilagodljiv stan.</div>""",
    f"Izvori: {P1}, čl. 17 i 26; {P2}, čl. 19 i 22. Obračun STANOLOGIJA: 150 − 90 = 60 cm.",
    alt="Slajd 7/9, STANOLOGIJA. Tabela, poređenje dva pravilnika, u centimetrima. Stambeni pravilnik (zgrade sa 3+ stana) prema pravilniku o pristupačnosti (zgrade sa 10+ stanova): vrata kupatila 70 prema 81; vrata sobe 80 prema 81; ulaz u stan 90 prema 91; hodnik 90 prema 150. Najveća razlika je hodnik, 60 cm (obračun STANOLOGIJA: 150 minus 90). Hodnik od 150 cm traži se za jednostavno prilagodljiv stan. Izvori: Sl. glasnik RS 58/2012, 74/2015, 82/2015, čl. 17 i 26; Sl. glasnik RS 22/2015, čl. 19 i 22.")

add("""<div class="kick">Obilazak stana · metar u džep</div><h2>Izmeri pre<br><span class="gold">nego što kupiš</span></h2>
<div class="chk"><b>Ulaz u stan:</b> slobodan otvor bar 90 cm, predsoblje bar 120 cm.</div>
<div class="chk"><b>Hodnik:</b> bar 90 cm od zida do zida, bez ormara.</div>
<div class="chk"><b>Kupatilo:</b> vrata bar 70 cm. Uža vrata znače mučenje pri svakoj zameni kade ili mašine.</div>
<div class="chk"><b>Roditelji, kolica, štake?</b> Traži 80+ cm vrata i prag do 2 cm.</div>""",
    f"Mere: {P1}, čl. 17 i 26; {P2}, čl. 17, 18 i 22. Saveti su mišljenje STANOLOGIJA.",
    alt="Slajd 8/9, STANOLOGIJA. Čeklista za obilazak stana, metar u džep. Ulaz u stan: slobodan otvor bar 90 cm, predsoblje bar 120 cm. Hodnik: bar 90 cm od zida do zida, bez ormara. Kupatilo: vrata bar 70 cm; uža vrata otežavaju zamenu kade ili mašine. Ako u stanu žive stariji, dete u kolicima ili neko na štakama: traži vrata od 80 cm i više i prag do 2 cm. Mere iz Pravilnika o projektovanju stanova (čl. 17 i 26) i Pravilnika o pristupačnosti (čl. 17, 18, 22); saveti su mišljenje STANOLOGIJA.")

add("""<div style="margin-top:110px"><div class="kick">Stan · mere</div>
<h1 style="font-size:100px">90 cm hodnika<br><span class="gold">je minimum.</span></h1>
<div class="lead">Pošalji ovo nekome ko kupuje stan za roditelje ili renovira kupatilo.</div>
<div class="tag">Prati @stanologija · sutra: šta poskupljuje stanarima od 1. januara</div></div>""",
    "Izvori: Sl. glasnik RS 58/2012, 74/2015, 82/2015 i 22/2015.",
    alt="90 cm hodnika je minimum. Pošalji ovo nekome ko kupuje stan za roditelje ili renovira kupatilo. Prati @stanologija, sutra: šta poskupljuje stanarima od 1. januara. Izvori: Pravilnik o uslovima i normativima za projektovanje stambenih zgrada i stanova (Sl. glasnik RS 58/2012, 74/2015, 82/2015) i Pravilnik o pristupačnosti (Sl. glasnik RS 22/2015).")

d.render(HERE, extra_css=EXTRA)
contact_sheet(HERE, N, sys.argv[1] if len(sys.argv) > 1 else "/tmp/sheet.jpg")
