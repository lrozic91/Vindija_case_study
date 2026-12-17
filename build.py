#!/usr/bin/env python3
"""Gradi public/index.html za analizu Vindije.

Pokretanje:  python3 build.py
Stil (src/style.css) preuzet je iz Monile/Galileo analize da obje stranice izgledaju isto.
Svi podaci su u rječnicima ispod; svaki broj ima izvor u popisu SRC.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).parent

# ---------------------------------------------------------------- pomoćne funkcije

def f(v, d=1):
    """Hrvatski zapis broja: 1.234,5"""
    s = f"{v:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def pct(v, d=1):
    return f(v, d) + " %"


def esc(t):
    return html.escape(t, quote=True)


# ---------------------------------------------------------------- izvori

SRC = [
    ("wiki", "Wikipedia: Vindija (company)", "https://en.wikipedia.org/wiki/Vindija_(company)"),
    ("grupa", "Vindija: O nama, Vindija grupa", "https://vindija.hr/en/about-us/vindija-group"),
    ("odr", "Izvještaj o održivosti Grupe Vindija za 2024. godinu (PDF)", "https://www.vindija.hr/datastore/filestore/13/Izvjestaj-o-odrzivosti-Grupe-Vindija-za-2024.godinu.pdf"),
    ("lider22", "Lider, 19. 8. 2022.: Veći dio udjela u Vindiji naslijedila udovica Božena", "https://lidermedia.hr/tvrtke-i-trzista/veci-dio-vlasnickog-udjela-u-vindiji-od-dragutina-drka-naslijedila-je-njegova-udovica-bozena-144536/"),
    ("forbes24", "Forbes Hrvatska, 25. 6. 2024.: Vindija isključivo u vlasništvu obitelji Drk", "https://forbes.dnevnik.hr/aktualno/vindija-se-u-potpunosti-rijesila-malih-dionicara-sada-je-iskljucivo-u-vlasnistvu-obitelji-drk/"),
    ("danica6", "Danica.hr, 25. 6. 2024.: Nove vlasničke promjene u Vindiji", "https://danica.hr/nove-vlasnicke-promjene-pripremaju-li-to-vindiju-na-prodaju/"),
    ("danica9", "Danica.hr, 14. 9. 2024.: Novoosnovano poduzeće vlasnik 97 % dionica Vindije", "https://danica.hr/novoosnovano-poduzece-postalo-vlasnik-97-posto-dionica-vindije/"),
    ("danica25", "Danica.hr, 8. 5. 2025.: Drkov sin prodao sve dionice; prijenos dionica manjinskih dioničara", "https://danica.hr/nova-vlasnicka-promjena-u-vindiji-drkov-sin-prodao-sve-dionice/"),
    ("fina", "Fina Info.BIZ: VINDIJA d.o.o. (OIB 44138062462)", "https://infobiz.fina.hr/tvrtka/vindija-d-o-o/OIB-44138062462"),
    ("finag", "Fina Info.BIZ: VINDIJA GRUPA d.o.o. (OIB 77350538156)", "https://infobiz.fina.hr/tvrtka/vindija-grupa-d-o-o/OIB-77350538156"),
    ("cw", "CompanyWall: VINDIJA d.o.o. (bilanca 2023.–2025., izvor Fina)", "https://www.companywall.hr/tvrtka/vindija-doo/MM1KE7OC"),
    ("crobiz", "Crobiz: VINDIJA d.o.o. Varaždin (2021.–2025.)", "https://crobiz.net/info/vindija-varazdin/3DEpLx2A"),
    ("koka", "Crobiz: KOKA d.o.o. Varaždin (2021.–2025.)", "https://crobiz.net/info/koka-varazdin/knYbovjr"),
    ("vindon", "Reputacija.hr: Vindon d.o.o.", "https://reputacija.hr/tvrtka/vindon"),
    ("trg", "Crobiz: VINDIJA trgovina d.o.o. (2021.–2025.)", "https://crobiz.net/info/vindija-trgovina-varazdin/JrMZZ3mA"),
    ("sa", "CompanyWall BiH: VINDIJA d.o.o. Sarajevo", "https://www.companywall.ba/firma/vindija-doo-sarajevo/MMEitzzR"),
    ("danica26", "Danica.hr, 3. 5. 2026.: Vindija digla plaće radnicima ključnih poduzeća", "https://danica.hr/vindija-digla-place-radnicima-kljucnih-poduzeca/"),
    ("marx", "Marx.ba, 4. 5. 2024.: Dobit Vindije skočila za 743 posto (rezultati 2023.)", "https://marx.ba/dobit-vindije-skocila-za-cak-743-posto/20748/"),
    ("bloom", "Bloomberg Adria, 24. 9. 2024.: Koka ulaže 20 milijuna eura u valionicu", "https://hr.bloombergadria.com/biznis/kompanije/67015/vindija-grupa-i-koka-ulazu-20-milijuna-eura-u-najmoderniju-valionicu-u-ovom-dijelu-europe/news"),
    ("valionica", "Zvornik danas, 16. 9. 2026.: Koka uložila 20 miliona eura u novi pogon", "https://www.zvornikdanas.com/2026/09/koka-ulozila-20-miliona-eura-u-novi-pogon-radice-u-njemu-samo-39-ljudi/"),
    ("pivac", "Danica.hr, 2. 6. 2024.: Pivci najveća prehrambena grupa u RH", "https://danica.hr/pivci-su-najveca-prehrambena-grupa-u-rh-pretekli-vindiju-i-podravku/"),
    ("kons", "Vindija Grupa d.o.o.: Godišnje konsolidirano izvješće za 2025. (revizor BDO Croatia), Fina RGFI javna objava", "https://rgfi.fina.hr/JavnaObjava-web/"),
    ("holding", "Vindija Grupa d.o.o.: Bilješke uz financijske izvještaje 2025. (pojedinačno), Fina RGFI", "https://rgfi.fina.hr/JavnaObjava-web/"),
    ("odluka", "Vindija d.o.o.: Odluka o upotrebi dobiti za 2025., Fina RGFI", "https://rgfi.fina.hr/JavnaObjava-web/"),
    ("vdd", "Vindija d.o.o.: Godišnje izvješće za 2025. (konsolidirano i pojedinačno), Fina RGFI", "https://rgfi.fina.hr/JavnaObjava-web/"),
    ("vdd24", "Vindija d.d.: Godišnje izvješće za 2024. (konsolidirano i pojedinačno), Fina RGFI", "https://rgfi.fina.hr/JavnaObjava-web/"),
    ("vdd23", "Vindija d.d.: Godišnje izvješće za 2023. (konsolidirano i pojedinačno), Fina RGFI", "https://rgfi.fina.hr/JavnaObjava-web/"),
    ("cwvir", "CompanyWall: V i R 1898. d.o.o. (podaci Fine)", "https://www.companywall.hr/tvrtka/v-i-r-1898-doo/MM14ieHq"),
    ("cwlaj", "CompanyWall Srbija: Vindija d.o.o. Lajkovac (podaci APR-a)", "https://www.companywall.rs/firma/privredno-drustvo-za-proizvodnju-i-trgovinu-vindija-doo-lajkovac/MMhKh0dR"),
    ("cwfsh", "CompanyWall Srbija: FSH Unip+ d.o.o. Valjevo (podaci APR-a)", "https://www.companywall.rs/firma/fsh-unip--doo-valjevo/MMfWk1jY"),
    ("cwvet", "CompanyWall Srbija: Veterinarska služba Vindija Vet d.o.o. Plandište (podaci APR-a)", "https://www.companywall.rs/firma/veterinarska-sluzba-vindija-vet-doo-plandiste/MMDjOX1Y"),
    ("cwmk", "CompanyWall Makedonija: Vindija Internacional DOOEL Skopje", "https://www.companywall.com.mk/kompanija/%D0%B2%D0%B8%D0%BD%D0%B4%D0%B8%D1%98%D0%B0-%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%B0%D0%BB-%D0%B5%D0%BA%D1%81%D0%BF%D0%BE%D1%80%D1%82-%D0%B8%D0%BC%D0%BF%D0%BE%D1%80%D1%82-%D0%B4%D0%BE%D0%BE%D0%B5%D0%BB-%D1%81%D0%BA%D0%BE%D0%BF%D1%98%D0%B5/MM3g7X0C"),
    ("cwbrc", "CompanyWall BiH: Vindija d.o.o. Brčko distrikt", "https://www.companywall.ba/firma/vindija-doo-brcko-distrikt-bih/MMddc7R"),
    ("vdd21", "Vindija d.d.: Godišnji financijski izvještaji za 2021. s izvješćem revizora (Revidicon), u kunama, Fina RGFI", "https://rgfi.fina.hr/JavnaObjava-web/"),
    ("vdd22", "Vindija d.d.: Revizorsko izvješće za 2022. s konsolidiranim izvještajima, u kunama (revizor BDO Croatia), Fina RGFI", "https://rgfi.fina.hr/JavnaObjava-web/"),
]
SRC_NUM = {k: i + 1 for i, (k, _, _) in enumerate(SRC)}


def r(*keys):
    return "".join(f'<sup><a class="ref" href="#src-{k}">{SRC_NUM[k]}</a></sup>' for k in keys)


# ---------------------------------------------------------------- podaci

YRS = [2021, 2022, 2023, 2024, 2025]
V = {  # VINDIJA d.o.o. (prije d.d.), M €
    "prihod": [427.26, 459.68, 473.51, 492.00, 519.98],
    "dobit": [0.60, 2.43, 20.74, 30.02, 18.05],
    "aktiva": [252.49, 250.84, 249.17, 274.46, 287.96],
}
B = {  # bilanca 2023.–2025., M € (CompanyWall / Fina)
    "yrs": [2023, 2024, 2025],
    "rashodi": [448.11, 456.31, 498.00],
    "kapital": [96.61, 116.41, 124.13],
    "kro": [107.19, 112.87, 118.32],
    "dro": [40.12, 35.89, 26.94],
    "aktiva": [249.17, 274.46, 287.96],
    "potr": [43.95, 45.65, 49.82],
    "zap": [1311, 1329, 1355],
    "bruto": [1622, 1828, 2061],
}
K = {  # KOKA d.o.o.
    "prihod": [184.19, 202.83, 214.43, 216.23, 247.28],
    "dobit": [0.93, 3.32, 8.61, 14.12, 17.92],
    "aktiva": [146.45, 150.88, 151.72, 160.77, 174.25],
}
T = {  # VINDIJA trgovina d.o.o.
    "prihod": [20.79, 22.89, 23.10, 23.60, 23.83],
    "dobit": [0.26, 0.11, -0.76, -0.83, -0.83],
}
VD = {"prihod": [31.25, 35.00, 36.51, 31.81, 38.13]}  # VINDON d.o.o., ukupni prihodi
KM = 1.95583
SA = {"yrs": [2023, 2024, 2025], "prihod": [68.113 / KM, 69.559 / KM, 74.203 / KM], "dobit": [2.470 / KM, 2.962 / KM, 2.368 / KM]}

# konsolidirano, Vindija Grupa d.o.o., tisuće € -> M €
C = {
    "ukupni": (555.257, 580.042), "poslovni": (554.169, 578.612), "prodaja": (528.924, 562.234), "ostali": (25.245, 16.378),
    "rashodi": (501.398, 533.681), "materijal": (382.123, 383.968), "osoblje": (74.051, 86.457), "amort": (19.623, 22.254),
    "ostalo_tr": (24.082 - 0.034, 42.590 - 3.030),
    "dpp": (53.859, 46.361), "porez": (9.705, 8.827), "dobit": (44.154, 37.534),
    "ebitda": (73.879, 68.626), "ebitda_n": (65.5, 80.0),
    "dug_imov": (156.547, 169.020), "zalihe": (62.868, 67.682), "potr_kupci": (63.656, 70.117), "fin_kr": (11.871, 31.332), "novac": (49.200, 35.334),
    "kr_imov": (196.339, 213.764), "aktiva": (352.885, 382.784),
    "kapital": (175.848, 212.095), "krediti": (76.951, 64.684), "dobavljaci": (63.337, 58.925), "dug_obv": (67.975, 55.403), "kr_obv": (105.884, 110.527), "rezerv": (3.177, 4.759),
    "ocf": (60.296, 51.255), "capex": (27.342, 34.410), "div": (7.059, 0.0), "zap": (4240, 4320),
    "neto_dug": (21.566, 25.634),
    "pr_tuz": (269.309, 275.320), "pr_ino": (55.488, 58.067), "roba_tuz": (199.378, 222.856), "roba_ino": (4.750, 5.991),
}
c_roe = C["dobit"][1] / ((C["kapital"][0] + C["kapital"][1]) / 2) * 100
c_exp = [(C["pr_ino"][i] + C["roba_ino"][i]) / C["prodaja"][i] * 100 for i in (0, 1)]

# izvedeni pokazatelji 2025.
pre_tax = [B["aktiva"][0] * 0 + 473.51 - 448.11, 492.00 - 456.31, 519.98 - 498.00]
avgA25 = (B["aktiva"][1] + B["aktiva"][2]) / 2
avgE25 = (B["kapital"][1] + B["kapital"][2]) / 2
avgA24 = (B["aktiva"][0] + B["aktiva"][1]) / 2
avgE24 = (B["kapital"][0] + B["kapital"][1]) / 2
nm25 = 18.05 / 519.98 * 100
nm24 = 30.02 / 492.00 * 100
at25 = 519.98 / avgA25
at24 = 492.00 / avgA24
lev25 = avgA25 / avgE25
lev24 = avgA24 / avgE24
roe25 = nm25 * at25 * lev25
roe24 = nm24 * at24 * lev24
cagr = ((519.98 / 427.26) ** 0.25 - 1) * 100
koka_cagr = ((247.28 / 184.19) ** 0.25 - 1) * 100
SHARES = 46379 / 0.5984  # ukupan broj dionica izveden iz Liderovih podataka
PRICE = 5287.78
implied = SHARES * PRICE / 1e6

# ---------------------------------------------------------------- grafovi (inline SVG)

def bar_chart(labels, vals, unit_label, aria, d=1, h=300, neg_ok=False, color_cls="bar"):
    W, L, R, TOP, BOT = 500, 44, 10, 22, 28
    vmax = max(vals)
    vmin = min(0, min(vals))
    step = nice_step((vmax - vmin) / 4)
    top = step * (int(vmax / step) + (0 if vmax % step == 0 else 1))
    bottom = -step * (int(-vmin / step) + (0 if vmin == 0 or (-vmin) % step == 0 else 1)) if vmin < 0 else 0
    ph = h - TOP - BOT

    def y(v):
        return TOP + (top - v) / (top - bottom) * ph

    out = [f'<svg viewBox="0 0 {W} {h}" class="chart" role="img" aria-label="{esc(aria)}">']
    t = bottom
    while t <= top + 1e-9:
        out.append(f'<line x1="{L}" x2="{W-R}" y1="{y(t):.1f}" y2="{y(t):.1f}" class="gl"/>'
                   f'<text x="{L-8}" y="{y(t)+4:.1f}" class="ax" text-anchor="end">{f(t, 0 if step >= 1 else 1)}</text>')
        t += step
    n = len(vals)
    slot = (W - L - R) / n
    bw = min(56, slot * 0.62)
    for i, (lab, v) in enumerate(zip(labels, vals)):
        cx = L + slot * (i + .5)
        y0, y1 = y(max(v, 0)), y(min(v, 0))
        cls = color_cls if v >= 0 else "bar negbar"
        out.append(f'<g class="hit"><title>{esc(str(lab))}: {f(v, d)} {esc(unit_label)}</title>'
                   f'<rect x="{cx-slot/2:.1f}" y="{TOP}" width="{slot:.1f}" height="{ph}" fill="transparent"/>'
                   f'<rect x="{cx-bw/2:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{max(y1-y0,1):.1f}" class="{cls}" rx="3"/></g>')
        ty = y0 - 6 if v >= 0 else y1 + 15
        out.append(f'<text x="{cx:.1f}" y="{ty:.1f}" class="bv" text-anchor="middle">{f(v, d)}</text>')
        out.append(f'<text x="{cx:.1f}" y="{h-8}" class="ax" text-anchor="middle">{esc(str(lab))}</text>')
    out.append('</svg>')
    return "".join(out)


def nice_step(raw):
    import math
    if raw <= 0:
        return 1
    e = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * e:
            return m * e
    return 10 * e


def hbars(rows, unit, d=1):
    """rows: (naziv, opis, vrijednost)"""
    vmax = max(abs(v) for _, _, v in rows)
    out = ['<div class="hbars">']
    for name, sub, v in rows:
        w = abs(v) / vmax * 100
        cls = "ret" if v >= 0 else "hos"
        out.append(f'<div class="hb" title="{esc(name)}: {f(v, d)} {esc(unit)}"><span><b>{esc(name)}</b><br><small class="cap">{esc(sub)}</small></span>'
                   f'<div class="ht"><i class="{cls}" style="width:{max(w,1):.1f}%"></i></div><span class="hv">{f(v, d)} {esc(unit)}</span></div>')
    out.append('</div>')
    return "".join(out)


def stack_rows(rows, cats):
    """rows: (oznaka, [vrijednosti po kategoriji]) ; cats: (naziv, css var)"""
    out = ['<div class="legend" style="margin-top:12px">']
    for name, col in cats:
        out.append(f'<span><i class="sw" style="background:var({col})"></i>{esc(name)}</span>')
    out.append('</div><div class="mix">')
    for lab, vals in rows:
        tot = sum(vals)
        out.append(f'<div class="row"><b>{esc(lab)}</b><div class="stack">')
        for (name, col), v in zip(cats, vals):
            if v <= 0:
                continue
            w = v / tot * 100
            txt = pct(w, 1 if w < 10 else 0) if w > 7 else ""
            out.append(f'<i style="width:{w:.2f}%;background:var({col})" title="{esc(lab)} · {esc(name)}: {pct(w, 2)}">{txt}</i>')
        out.append('</div></div>')
    out.append('</div>')
    return "".join(out)


def table(head, rows, cls="num"):
    o = [f'<div class="tw"><table class="{cls}"><thead><tr>']
    o += [f"<th>{h}</th>" for h in head]
    o.append("</tr></thead><tbody>")
    for row in rows:
        trc = ""
        if isinstance(row, tuple) and row and row[0] == "__cls":
            trc, row = row[1], row[2]
        o.append(f'<tr class="{trc}">' + "".join(f"<td>{c}</td>" for c in row) + "</tr>")
    o.append("</tbody></table></div>")
    return "".join(o)


def card(id_, title, body, span="s12"):
    return f'<section class="card {span}" id="{id_}"><h2 class="ttl">{title}</h2>{body}</section>'


def kpi(cap, big, up):
    return f'<section class="card s3 kpi"><div class="cap">{cap}</div><div class="big num">{big}</div><div class="up">{up}</div></section>'


def p(*paras):
    return '<div class="lb">' + "".join(f"<p>{x}</p>" for x in paras) + "</div>"


def ul(items):
    return '<ul class="ul">' + "".join(f"<li><span>{x}</span></li>" for x in items) + "</ul>"


def sources_card(pid, keys):
    items = "".join(f'<li id="src-{k}" value="{SRC_NUM[k]}"><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>'
                    for k, t, u in SRC if k in keys)
    return f'<section class="card s12" id="izvori-{pid}"><h2 class="ttl">Izvori</h2><ol class="src">{items}</ol></section>'


# ---------------------------------------------------------------- stranica: O nama

o_nama = []
o_nama.append(f'''<section class="card s12" id="o-pregled"><div class="hero"><div><div class="eyebrow">Case study</div><h1>Vindija</h1><div class="lead">
<p>Vindija je hrvatska prehrambena kompanija iz Varaždina, poznata po mlijeku i mliječnim proizvodima, sokovima te, preko društava Koka i Vindon, po piletini i puretini. Počela je 1959. kao gradska mljekara s petnaestak zaposlenih{r("wiki")}. Danas grupa ima 12 društava (holding, Vindija i 10 ovisnih), 4.320 zaposlenih, 580 M € konsolidiranih prihoda, više od 1.400 proizvoda i prodaje u 19 zemalja EU i CEFTA-e{r("grupa", "odr", "kons")}.</p>
<p>Matično društvo je Prehrambena industrija Vindija d.o.o. (do lipnja 2025. dioničko društvo). Od 2025. u cijelosti je u vlasništvu holdinga Vindija Grupa d.o.o., kojim upravljaju kćeri osnivača Dragutina Drka{r("odr", "fina", "finag")}.</p>
<p class="note">Konsolidirani podaci grupe za 2024. i 2025. preuzeti su iz revidiranog godišnjeg izvješća Vindija Grupe d.o.o. (Fina RGFI). Ostali podaci su iz pojedinačnih izvješća društava.</p></div></div>
<div class="art" aria-hidden="true">{"".join('<i class="%s"></i>' % c for c in "e e e e y e e e e l y y e e l _ _ l e l _ _ _ o l _ _ _ _ _".split()).replace(' class="_"', '')}</div></div></section>''')
o_nama.append(kpi("Prihod Vindije 2025.", f"{f(519.98,0)} M €", f"+{f((519.98/492-1)*100,1)} % u odnosu na 2024.{r('crobiz','fina')}"))
o_nama.append(kpi("Neto dobit 2025.", f"{f(18.05,1)} M €", f"neto marža {pct(nm25)}{r('fina')}"))
o_nama.append(kpi("Zaposleni u grupi", "4.320", f"31. 12. 2025., u Vindiji oko 1.300{r('kons','danica26')}"))
o_nama.append(kpi("Grupa konsolidirano 2025.", "580 M €", f"ukupni prihodi, dobit 37,5 M €{r('kons')}"))

TL = [
    ("1959.", "Osnovana mljekara", "Gradska mljekara u Varaždinu počinje s oko 15 zaposlenih, za opskrbu grada svježim mlijekom.", "k", "wiki"),
    ("1965.", "Dragutin Drk preuzima vodstvo", "Mljekara ulazi u ZPPK Kalnik, a direktor postaje Dragutin Drk, koji tvrtku vodi do smrti 2021.", "", "wiki"),
    ("1970.", "Ime Vindija", "Prvi put se koristi ime Vindija, po špilji Vindiji kod Ivanca. Mesni dio Kalnika postaje PPK Koka.", "", "wiki"),
    ("1977.", "Tetra Pak i 'z bregov", "Staklene boce zamijenjene su Tetra Pak ambalažom i nastaje brend 'z bregov.", "m", "grupa"),
    ("1983.", "Pudinzi i deserti", "Počinje proizvodnja pudinga, fermentiranih proizvoda i deserta.", "", "wiki"),
    ("1990.", "Velika investicija", "Ulaganje koje Vindiju svrstava među najmodernije mljekare u Europi tog vremena.", "", "wiki"),
    ("1992.", "Dioničko društvo", "Upisano društvo Vindija d.d.; iste godine proglašena najboljom tvrtkom u Hrvatskoj.", "", "crobiz"),
    ("1994.–2001.", "Širenje grupe", "Osnovane Koka (1994.), Vindija trgovina (1995.) i Vindija d.o.o. Sarajevo (2001.). Kasnije se pridružuju ViR 1898 (Rijeka) i Vindon (Slavonski Brod).", "", ("koka", "trg", "sa")),
    ("2021.", "Smrt osnivača", "Umire Dragutin Drk, vlasnik 95,74 % dionica. Kćeri Tamara Drk-Vojnović i Dubravka Drk-Mravlinčić ulaze u upravu.", "m", "lider22"),
    ("2024.", "Okrupnjavanje vlasništva", "Osnovan holding Vindija Grupa d.o.o., koji preuzima 97,37 % dionica.", "k", "danica9"),
    ("2025.", "Prijenos dionica i d.o.o.", "Dionice manjinskih dioničara prenesene su na glavnog dioničara (5.287,78 € po dionici), a 3. 6. 2025. Vindija postaje d.o.o.", "k", "danica25"),
    ("2025.", "Nova valionica Koke", "Koka dovršava valionicu vrijednu više od 19 M € kapaciteta 45 milijuna pilića godišnje. Gradnja od srpnja 2024. do lipnja 2025., puni rad od kolovoza 2025.", "", "kons"),
]
tl = '<ol class="tl">' + "".join(
    f'<li class="{c}"><span class="yr">{y}</span><span class="dot"></span><div><h3>{h}</h3><p>{t}{r(*s) if isinstance(s, tuple) else r(s)}</p></div></li>' for y, h, t, c, s in TL) + "</ol>"
o_nama.append(card("o-razvoj", "Razvoj kroz godine", tl, "s7"))

model = p(
    f"Grupa radi kao integrirani proizvođač hrane. Vindija otkupljuje mlijeko od domaćih farmi i prerađuje ga u mlijeko, jogurte, sireve, deserte, a proizvodi i sokove i napitke{r('grupa')}. Koka i Vindon pokrivaju cijeli lanac peradi, od proizvodnje stočne hrane i valionice do farmi, klanja i prerade{r('bloom')}.",
    f"Prodaja ide preko trgovačkih lanaca u Hrvatskoj, vlastitih prodavaonica Vindija trgovine te distribucijskih društava u BiH, Srbiji i Sjevernoj Makedoniji{r('odr','trg')}.",
)
model += ul([
    f"Oko 1.000 kooperanata: proizvođači mlijeka, uzgajivači peradi i prijevoznici{r('odr')}",
    f"Najveći otkupljivač kozjeg i ovčjeg mlijeka u Hrvatskoj i drugi po kravljem{r('odr')}",
    f"Sedam proizvodnih lokacija u Hrvatskoj i dvije u Srbiji{r('odr')}",
    f"Oko 72 % dobavljača Vindije i 71 % dobavljača Koke su domaći{r('odr')}",
])
o_nama.append(f'<div class="colstack s5">{card("o-model", "Poslovni model", model, "")}</div>')

vl = p(
    f"Vindija je obiteljska kompanija. Osnivač Dragutin Drk do smrti je imao oko 96 % dionica{r('lider22','forbes24')}. Nasljedstvom su dionice podijeljene između udovice i troje djece, a zatim su se tijekom 2023. i 2024. okrupnile u rukama dviju kćeri{r('lider22','danica6')}.",
    f"Danas je jedini član Vindije d.o.o. holding Vindija Grupa d.o.o. (temeljni kapital 343,2 M €), čije su članice Tamara Drk-Vojnović i Dubravka Drk-Mravlinčić{r('fina','finag')}.",
)
ppl = [
    ("TD", "Tamara Drk-Vojnović", "vlasnica i članica uprave Vindija Grupe; nadzorni odbor Vindije", "var(--green)"),
    ("DD", "Dubravka Drk-Mravlinčić", "vlasnica i članica uprave Vindija Grupe; nadzorni odbor Vindije", "var(--green)"),
    ("NK", "Nenad Klepač", "predsjednik uprave Vindije d.o.o.", "var(--yellow)"),
    ("BĐ", "Biljana Đilas", "članica uprave Vindije d.o.o. (od 2025.)", "var(--yellow)"),
    ("SS", "Stjepan Sabljak", "predsjednik uprave Koke d.o.o.", "var(--orange)"),
    ("ZB", "Zvonimir Buterin", "predsjednik nadzornih odbora Vindije, Koke i Vindona", "var(--bar)"),
]
people = '<div class="people">' + "".join(
    f'<div class="person"><span class="av" style="background:{c}">{i}</span><div><b>{n}</b><span>{d}</span></div></div>' for i, n, d, c in ppl) + "</div>"
o_nama.append(card("o-vlasnici", "Vlasnici", vl, "s6"))
o_nama.append(card("o-ljudi", "Ljudi na čelu", people + f'<p class="note">Izvori: registarski podaci{r("crobiz","koka","finag","vindon")}; Saša Vojnović i Alan Mravlinčić članovi su uprave Vindija Grupe i nadzornih odbora društava.</p>', "s6"))
o_nama.append(sources_card("o-nama", {"kons", "wiki", "grupa", "odr", "fina", "finag", "crobiz", "danica26", "lider22", "forbes24", "danica6", "danica9", "danica25", "valionica", "koka", "bloom", "trg", "vindon"}))

# ---------------------------------------------------------------- stranica: Grupa

g = []
RSD, MKD = 117.1, 61.5  # približni prosječni tečajevi 2025. (€)
FIN25 = {  # ukupni prihodi i neto dobit 2025., M €
    "holding": (10.33, 10.15), "vindija": (519.98, 18.05), "koka": (247.28, 17.92), "vindon": (38.13, 3.0),
    "vir": (4.09, 0.047), "trg": (23.83, -0.83), "sa": (SA["prihod"][2], SA["dobit"][2]), "brcko": (0.0, -0.013 / 1.95583),
    "rs": (5704.067 / RSD, 321.246 / RSD), "fsh": (1133.008 / RSD, 8.426 / RSD), "vet": (32.62 / RSD, 1.23 / RSD),
    "mk": (685.685 / MKD, 24.389 / MKD),
}
def _fm(v):
    return f(v, 2 if 0 < abs(v) < 1 else 1)
def nd(key, cls, name, sub):
    fin = ""
    if key in FIN25:
        pr, db = FIN25[key]
        fin = f'<span class="nf">prihod&nbsp;{_fm(pr)}<br>dobit&nbsp;{_fm(db)}</span>'
    return f'<button type="button" class="n {cls}" data-node="{key}"><b>{name}</b><span>{sub}</span>{fin}</button>'
tree = ('<div class="treewrap"><div class="tree"><ul><li>' + nd("sestre", "own", "Tamara Drk-Vojnović & Dubravka Drk-Mravlinčić", "kćeri osnivača")
        + '<ul><li>' + nd("holding", "hold", "VINDIJA GRUPA d.o.o.", "holding · osn. 2024.")
        + '<ul><li>' + nd("vindija", "ret big", "VINDIJA d.o.o.", "mliječni program")
        + '<ul>'
        + '<li>' + nd("koka", "hos", "KOKA d.o.o.", "piletina Cekin") + '</li>'
        + '<li>' + nd("vindon", "hos", "VINDON d.o.o.", "puretina") + '</li>'
        + '<li>' + nd("vir", "srv", "ViR 1898 d.o.o.", "mesna industrija, Rijeka") + '</li>'
        + '<li>' + nd("trg", "re", "VINDIJA trgovina", "maloprodaja") + '</li>'
        + '<li class="nstack">' + nd("sa", "re", "Vindija Sarajevo", "BiH · 50 %") + nd("brcko", "re off", "Vindija Brčko", "ne posluje") + '</li>'
        + '<li class="nstack">' + nd("rs", "ret", "Vindija Lajkovac", "Srbija · piletina") + nd("fsh", "srv", "FSH Unip+", "Srbija · krmne smjese") + nd("vet", "srv", "Vindija Vet", "Srbija · veterina") + '</li>'
        + '<li>' + nd("mk", "re", "Vindija Internacional", "Skopje, S. Makedonija") + '</li>'
        + '</ul></li></ul></li></ul></li></ul></div></div>')
ND = {
    "sestre": ("Vlasnice", f"Tamara Drk-Vojnović i Dubravka Drk-Mravlinčić osnovale su 2024. Vindija Grupu d.o.o. i preko nje drže Vindiju. Obje su članice uprave holdinga, zajedno sa suprugima Sašom Vojnovićem i Alanom Mravlinčićem{r('danica9','finag')}."),
    "holding": ("Vindija Grupa d.o.o.", f"OIB 77350538156, Međimurska 6, Varaždin. Temeljni kapital 343,2 M € unesen je 25. 7. 2024. kao udjeli u Vindiji. Nema zaposlenih. U 2025. primila je 10,33 M € dividende od Vindije i ostvarila 10,15 M € dobiti (2024.: bez prihoda, gubitak 0,10 M € koji se pokriva iz budućih dobiti; krajem 2024. imala je 6,19 M € bankovnog kredita i 0,1 M € zajma od Vindije, a udjel u Vindiji knjižen je na 349,4 M €). Na kraju 2025. ima 4,95 M € bankovnog kredita, 2,6 M € depozita i 6,13 M € potraživanja za zajmove dane vlasnicama{r('holding','finag')}."),
    "vindija": ("Vindija d.o.o.", f"Matično društvo grupe: mljekara, sirevi, sokovi i napici. 2025.: 519,98 M € prihoda, 18,05 M € neto dobiti, oko 1.300 zaposlenih. Treća u svojoj djelatnosti u Hrvatskoj po prihodu{r('fina')}."),
    "koka": ("Koka d.o.o.", f"Peradarska industrija (brend Cekin). 2025.: 247,28 M € prihoda, 17,92 M € dobiti, 1.595 zaposlenih. Deset farmi tovnih pilića, više od 70 kooperanata, tvornica stočne hrane Blagodar (200.000 t godišnje){r('koka','bloom')}."),
    "vindon": ("Vindon d.o.o.", f"Puretina, Slavonski Brod. 2025.: 38,13 M € ukupnih prihoda (+20 %) i gotovo 3 M € neto dobiti{r('vindon','danica26')}."),
    "vir": ("ViR 1898 d.o.o.", f"Mesna industrija iz Rijeke{r('odr')}. 2025.: 4,09 M € prihoda (2023.: 5,11 M €), 0,05 M € dobiti (2023.: 0,41 M €), 37 zaposlenih{r('cwvir')}."),
    "trg": ("Vindija trgovina d.o.o.", f"Vlastite prodavaonice. Prihod raste sporo (23,8 M € u 2025.), a od 2023. posluje s gubitkom od oko 0,8 M € godišnje{r('trg')}."),
    "sa": ("Vindija d.o.o. Sarajevo", f"Distribucija i maloprodaja u BiH od 2001. Prema registru vlasnici su Koka i Vindija, a konsolidirano izvješće navodi udio od 50 %{r('kons')}. 2025.: 74,2 M KM (oko 37,9 M €) prihoda i 2,37 M KM (1,21 M €) dobiti, 154 zaposlena{r('sa')}."),
    "brcko": ("Vindija d.o.o. Brčko", f"Prema izvještaju o održivosti ne obavlja djelatnost{r('odr')}. Nema prihoda; troškovi su oko 13.000 KM godišnje, a kapital 8,2 M KM (vlasništvo nad imovinom){r('cwbrc')}."),
    "rs": ("Vindija d.o.o. Lajkovac", f"Tov brojlera, proizvodnja svježeg i smrznutog pilećeg mesa te prerađevina od piletine i puretine, s vlastitom distribucijom u Srbiji{r('kons')}. Najveći potrošač vode u grupi (556.334 m³ u 2024.){r('odr')}. Jedini je član društva Vindija Vet. 2025.: 5.704 M RSD (oko 48,7 M €) prihoda, 321 M RSD (oko 2,7 M €) dobiti, 458 zaposlenih{r('cwlaj')}."),
    "fsh": ("FSH Unip+ d.o.o. Valjevo", f"Otkup žitarica i proizvodnja krmnih smjesa, udio 99,36 %{r('kons')}. 2025.: 1.133 M RSD (oko 9,7 M €) prihoda i 8,4 M RSD (0,07 M €) dobiti, 39 zaposlenih{r('cwfsh')}."),
    "vet": ("Vindija Vet d.o.o. Plandište", f"Veterinarske usluge za Vindiju Lajkovac, koja mu je jedini član{r('kons')}. 2025.: 32,6 M RSD (0,28 M €) prihoda i 1,2 M RSD (0,01 M €) dobiti, 3 zaposlena{r('cwvet')}."),
    "mk": ("Vindija Internacional Skopje", f"Uvoz i distribucija u Sjevernoj Makedoniji{r('odr')}. 2025.: 685,7 M MKD (oko 11,1 M €) prihoda i 24,4 M MKD (0,40 M €) dobiti, 25 do 30 zaposlenih{r('cwmk')}."),
}
panel = '<div class="nodepanel"><p class="hint">Kliknite društvo u stablu za detalje.</p>' + "".join(
    f'<div class="nd" data-for="{k}" hidden><h4>{t}</h4><p>{d}</p></div>' for k, (t, d) in ND.items()) + "</div>"
g.append(card("g-struktura", "Stablo vlasništva grupe Vindija",
              p(f"Prikazana su društva koja izvještaj o održivosti navodi kao članice grupe{r('odr')}. Ispod naziva su ukupni prihodi i neto dobit 2025. u M € iz pojedinačnih izvješća; dobit Vindona je približna, a strane valute preračunate su kao u grafovima ispod. Vindija Sarajevo je u vlasništvu Koke i Vindije{r('sa')}; za ostala društva struktura se prikazuje pojednostavljeno ispod Vindije.") + tree + panel))

own_rows = [
    ("2022. (nasljedstvo)", [59.84, 11.97 + 11.97, 11.96, 0, 4.26]),
    ("lipanj 2024.", [0, 84.0, 0, 14.0, 2.0]),
    ("rujan 2024.", [0, 97.37, 0, 0, 2.63]),
    ("svibanj 2025.", [0, 97.94, 0, 0, 2.06]),
]
own_cats = [("Božena Drk (udovica)", "--c4"), ("Kćeri (izravno, zatim preko Vindija Grupe)", "--c1"), ("Nenad Drk (sin)", "--c2"), ("Račun u OTP banci", "--c3"), ("Vlastite dionice i ostali", "--cx")]
SHOW_VLASNISTVO = False  # Luka 17. 12. 2026.: za sada skriveno, možda za sastanak
if SHOW_VLASNISTVO:
  g.append(card("g-vlasnistvo", "Kako se mijenjalo vlasništvo",
              p(f"Nakon smrti Dragutina Drka 2021. udovica Božena naslijedila je 59,84 %, a troje djece po oko 12 %{r('lider22')}. Do lipnja 2024. kćeri su imale po 42 %, 14 % bilo je na računu u OTP banci, a Vindija je imala 2 % vlastitih dionica{r('forbes24','danica6')}. U rujnu 2024. novi holding Vindija Grupa preuzeo je 97,37 %{r('danica9')}, a u svibnju 2025. dionice preostalih malih dioničara prenesene su na njega uz otpremninu od 5.287,78 € po dionici{r('danica25')}. Sin Nenad Drk svoj je udio prodao za oko 49 M €{r('danica25')}.")
              + stack_rows(own_rows, own_cats)
              + '<p class="note">Za 2022. kćeri su prikazane zajedno (2 × 11,97 %). U lipnju 2024. ostatak do 100 % (jedna dionica Nenada Drka) je zanemariv. Od 3. 6. 2025. Vindija je d.o.o. s jedinim članom Vindija Grupom.</p>'))

g.append(card("g-velicina", "Veličina društava (ukupni prihodi 2025.)",
              hbars([("Vindija d.o.o.", "mljekara, sokovi", 519.98), ("Koka d.o.o.", "piletina", 247.28), ("Vindija Lajkovac", "piletina, Srbija", 5704.067 / RSD),
                     ("Vindon d.o.o.", "puretina", 38.13), ("Vindija Sarajevo", "distribucija BiH", SA["prihod"][2]), ("Vindija trgovina", "maloprodaja", 23.83),
                     ("Vindija Internacional", "distribucija, Skopje", 685.685 / MKD), ("Vindija Grupa d.o.o.", "holding, dividende", 10.33),
                     ("FSH Unip+", "krmne smjese, Srbija", 1133.008 / RSD), ("ViR 1898 d.o.o.", "mesna industrija, Rijeka", 4.09),
                     ("Vindija Vet", "veterina, Srbija", 32.62 / RSD), ("Vindija Brčko", "ne posluje", 0.0)], "M €")
              + f'<p class="note">Iznosi iz pojedinačnih izvješća{r("crobiz","koka","vindon","sa","trg","holding","cwlaj","cwmk","cwfsh","cwvir","cwvet","cwbrc")}; zbroj nije prihod grupe jer uključuje prodaju između društava. Preračun po tečaju 1,95583 KM/€ te približnim prosječnim tečajevima za 2025. od 117,1 RSD/€ i 61,5 MKD/€. Prihod holdinga čine dividende Vindije.</p>', "s7"))
g.append(card("g-dobit", "Neto dobit društava 2025.",
              hbars([("Vindija d.o.o.", "", 18.05), ("Koka d.o.o.", "", 17.92), ("Vindija Grupa d.o.o.", "holding, iz dividendi", 10.15), ("Vindon d.o.o.", "približno", 3.0),
                     ("Vindija Lajkovac", "", 321.246 / RSD), ("Vindija Sarajevo", "", SA["dobit"][2]), ("Vindija Internacional", "", 24.389 / MKD),
                     ("FSH Unip+", "", 8.426 / RSD), ("ViR 1898 d.o.o.", "", 0.047), ("Vindija Vet", "", 1.23 / RSD),
                     ("Vindija Brčko", "gubitak", -0.013 / 1.95583), ("Vindija trgovina", "gubitak", -0.83)], "M €", d=2)
              + f'<p class="note">Koka je u 2025. zaradila gotovo jednako kao Vindija, uz upola manji prihod{r("koka","fina","danica26","sa","trg")}. Dobit holdinga potječe od dividende Vindije, pa se u konsolidaciji isključuje{r("holding")}. Srpska društva zajedno su zaradila oko 2,8 M €{r("cwlaj","cwfsh","cwvet")}.</p>', "s5"))
g.append(sources_card("grupa", {"kons", "holding", "odr", "sa", "lider22", "forbes24", "danica6", "danica9", "danica25", "finag", "fina", "koka", "bloom", "vindon", "danica26", "trg", "crobiz", "cwvir", "cwlaj", "cwfsh", "cwvet", "cwmk", "cwbrc"}))

# ---------------------------------------------------------------- stranica: Djelatnosti

dj = []
brands = ["'z bregov", "Fortia", "Vivis", "Fino mi je", "Vindino", "Protein", "'z bregov osmijeh", "Vindija sirevi", "Dar", "Vindi", "Uragan", "ISO Sport", "Cekin", "Vindon"]
dj.append(card("d-asortiman", "Asortiman i brendovi",
               p(f"Grupa ima više od 1.400 proizvoda pod 12 do 14 brendova (stranica grupe navodi 12, a izbornik prikazuje 14){r('grupa')}. Prema navodima kompanije, mlijeko 'z bregov, piletina Cekin i puretina Vindon prvi su izbor potrošača u Hrvatskoj u svojim kategorijama{r('grupa')}.")
               + '<div class="chips">' + "".join(f'<span class="chip">{esc(b)}</span>' for b in brands) + "</div>"
               + ul(["Mlijeko i mliječni proizvodi, proteinski i proizvodi bez laktoze", "Sirevi", "Biljni napici", "Sokovi, ledeni čajevi i kava, energetska i funkcionalna pića", "Dječji program", "Piletina (Cekin) i puretina (Vindon)"]), "s7"))
dj.append(card("d-mreza", "Tržišta i prodaja",
               p(f"Grupa je u 2025. prodala proizvoda i robe za 562,2 M € (+6,3 %). Oko {pct(c_exp[1],0)} prodaje ostvaruje se u inozemstvu{r('kons')}. Vindija d.o.o. prodaje i proizvode ostalih društava grupe: njezina prodaja od 506,0 M € sastoji se od 49,3 % mliječnog, 40,6 % mesnog asortimana, 4,3 % sokova i napitaka te 5,9 % ostalog{r('kons')}.")
               + stack_rows([("Vindija d.o.o., prodaja 2025.", [49.3, 40.6, 4.3, 5.9])], [("Mliječni", "--c1"), ("Mesni", "--c2"), ("Sokovi i napitci", "--c3"), ("Pekarski i ostalo", "--c4")])
               + ul([f"Prodaja u 19 zemalja EU i CEFTA-e; u regiji rastu deseri te svježa i smrznuta piletina i puretina{r('odr','kons')}",
                   f"Prema NielsenIQ podacima 'z bregov vodi u mlijeku i proteinskim mliječnim proizvodima, Cekin u bijelom mesu, a Vindon u puretini{r('kons')}",
                   f"53 nova proizvoda u 2025.: 32 mliječna, 12 mesnih i 9 sokova i napitaka{r('kons')}",
                   f"Koka izvozi na 13 stranih tržišta i posluje na više od 30 lokacija{r('valionica')}",
                   f"Vlastite distribucijske tvrtke u BiH (Sarajevo), Srbiji i Sjevernoj Makedoniji{r('odr')}",
                   f"Vlastita maloprodaja preko Vindija trgovine (225 zaposlenih u 2025.){r('trg')}",
                   f"Više od 1.000 poslovnih partnera i dobavljača{r('grupa')}"]), "s5"))
dj.append(card("d-proizvodnja", "Otkup i proizvodnja",
               p(f"Vindija je drugi najveći otkupljivač kravljeg mlijeka u Hrvatskoj i najveći otkupljivač kozjeg i ovčjeg. U 2024. zaustavljen je višegodišnji pad otkupa mlijeka{r('odr')}. Više od 40 % otkupljenog mlijeka dolazi s farmi koje imaju bioplinska postrojenja{r('odr')}.",
                 f"Koka ima deset farmi tovnih pilića i više od 70 kooperanata, vlastitu tvornicu stočne hrane Blagodar (200.000 t godišnje), veterinarsku ambulantu i laboratorij{r('bloom')}. Nova valionica u Varaždinu (više od 19 M €, vlastita sredstva, u punom radu od kolovoza 2025.){r('kons')} ima kapacitet 45 milijuna jednodnevnih pilića godišnje, sortira do 30.000 jaja na sat i zapošljava 39 ljudi{r('valionica')}. Stara valionica proizvela je kroz desetljeća oko 1,5 milijardi pilića{r('valionica')}."), "s7"))
dj.append(card("d-ulaganja", "Ulaganja",
               table(["Ulaganje", "Iznos"], [
                   [f"Sva društva grupe, 2025. (novčani izdaci){r('kons')}", "34,4 M €"],
                   [f"Sva društva grupe, 2024.{r('odr')}", "27,3 M €"],
                   [f"Valionica Koke, 7/2024.–8/2025.{r('kons')}", "> 19 M €"],
                   [f"Vindija, nova aseptična PET linija (pokrenuto 2025.){r('kons')}", "15,3 M €"],
                   [f"Vindija, Tetra Pak Prisma linija (2025.){r('kons')}", "2,4 M €"],
                   [f"Koka, linija za panirani program{r('valionica')}", "6,5 M €"],
                   [f"Koka, linija za mljeveno meso, ćevape i pljeskavice{r('valionica')}", "1,2 M €"],
                   [f"Koka, ulaganja 2022.–2024.{r('bloom')}", "oko 20 M €"],
               ]), "s5"))
dj.append(card("d-okolis", "Okoliš i energija (2024.)",
               '<div class="sum">'
               f'<div><b>52.625 t</b><span>CO₂e opseg 1 (grupa){r("odr")}</span></div>'
               f'<div><b>18.153 t</b><span>CO₂e opseg 2, po lokaciji{r("odr")}</span></div>'
               f'<div><b>700 kW</b><span>solarna elektrana Vindije u Varaždinu{r("odr")}</span></div>'
               f'<div><b>100 %</b><span>obnovljiva struja za Vindiju i ViR (HEP Zelen){r("odr")}</span></div></div>'
               + p(f"Najveći dio emisija Vindije je u opsegu 3, u kupljenim sirovinama (oko 260.662 t CO₂e), dakle prije svega u mlijeku s farmi{r('odr')}. Potrošnja vode najveća je u mljekari u Lajkovcu (556.334 m³) i u Varaždinu (417.830 m³){r('odr')}.")))
dj.append(sources_card("djelatnosti", {"grupa", "odr", "valionica", "trg", "bloom", "kons"}))

# ---------------------------------------------------------------- stranica: Financije

fi = []
fi.append(card("f-pregled", "Vindija d.o.o.: prihod i dobit 2021.–2025.",
               p(f"Ukupni prihodi Vindije porasli su s 427,3 M € u 2021. na 520,0 M € u 2025., što je prosječni godišnji rast od {pct(cagr)}{r('crobiz')}. Neto dobit je u 2021. i 2022. bila niska (0,6 i 2,4 M €), u 2023. i 2024. porasla je na 20,7 i 30,0 M €, a u 2025. pala na 18,05 M €{r('crobiz','fina')}.")
               + '<div class="fduo"><figure class="chartbox">' + bar_chart([f"{y}." for y in YRS], V["prihod"], "M €", "Ukupni prihodi Vindije, M €", d=0)
               + '<figcaption class="note">Ukupni prihodi, M €</figcaption></figure><figure class="chartbox">'
               + bar_chart([f"{y}." for y in YRS], V["dobit"], "M €", "Neto dobit Vindije, M €", d=1, color_cls="bar alt")
               + '<figcaption class="note">Neto dobit, M €</figcaption></figure></div>'
               + table(["M €"] + [f"{y}." for y in YRS], [
                   ["Ukupni prihodi"] + [f(v) for v in V["prihod"]],
                   ["Rast prihoda", "–"] + [("+" if b > a else "") + pct((b / a - 1) * 100) for a, b in zip(V["prihod"], V["prihod"][1:])],
                   ["Neto dobit"] + [f(v, 2) for v in V["dobit"]],
                   ["Neto marža"] + [pct(d / pr * 100) for d, pr in zip(V["dobit"], V["prihod"])],
                   ["Ukupna aktiva"] + [f(v) for v in V["aktiva"]],
               ])
               + f'<p class="note">Neto dobit 2025. od 18,05 M € potvrđena je Odlukom o upotrebi dobiti{r("odluka")}; Crobiz i Danica navode oko 17,0 M €{r("crobiz","danica26")}. Ukupna aktiva 2025. od 288,0 M € preuzeta je iz godišnjeg izvješća{r("vdd")}.</p>'))

fi.append(kpi("Prosječni rast prihoda", pct(cagr), "godišnje, 2021.–2025."))
fi.append(kpi("EBITDA 2025.", "27,4 M €", f"EBITDA marža {pct(27.40/519.98*100)}{r('fina')}"))
fi.append(kpi("Povrat na kapital 2025.", pct(roe25), f"2024.: {pct(roe24)}"))
fi.append(kpi("Udio kapitala u izvorima", pct(124.13/287.96*100), f"2023.: {pct(96.61/249.17*100)}{r('cw')}"))

fi.append(card("f-rdg", "Prihodi, rashodi i porez 2023.–2025.",
               p(f"U 2025. prihodi su porasli za 5,7 %, a ukupni rashodi za 9,1 % (s 456,3 na 498,0 M €). Zato je dobit prije poreza pala s 35,7 na 22,0 M €{r('cw','vdd')}. Rashodi uključuju 5,9 M € jednokratnih stavki: 4,0 M € naknade za prijevremeni raskid ugovora s dobavljačem radi sklapanja povoljnijeg ugovora i rezerviranja za sudske sporove. Bez njih je EBITDA Vindije 33,4 M € (2024.: 31,0 M €, +7,4 %){r('vdd')}.",
                 f"Vindija je holdingu isplatila 10,3 M € dividende u 2025. i 7,1 M € u 2024., a od ovisnih društava primila 3,3 i 4,7 M €{r('vdd')}.")
               + table(["M €", "2023.", "2024.", "2025."], [
                   ["Ukupni prihodi", "473,51", "492,00", "519,98"],
                   ["Ukupni rashodi"] + [f(v, 2) for v in B["rashodi"]],
                   ("__cls", "tot", ["Dobit prije poreza"] + [f(v, 2) for v in pre_tax]),
                   ["Neto dobit", "20,75", "30,02", "18,05"],
                   ("__cls", "sub", ["Implicirani porez (stopa)"] + [f"{f(pt-nd,2)} ({pct((pt-nd)/pt*100,0)})" for pt, nd in zip(pre_tax, [20.75, 30.02, 18.05])]),
                   ["EBITDA iskazana / normalizirana", "–", "– / 31,0", "27,4 / 33,4"],
                   ("__cls", "sub", ["Troškovi osoblja", "–", "29,15", "33,51"]),
                   ("__cls", "sub", ["Materijalni troškovi (uklj. robu iz grupe)", "–", "408,11", "437,94"]),
               ], cls="num fin")
               + f'<p class="note">Izvori: CompanyWall (podaci Fine){r("cw")}, Fina Info.BIZ za EBIT i EBITDA{r("fina")}. Normalizirana EBITDA, troškovi i dividende iz godišnjeg izvješća{r("vdd")}.</p>', "s6"))

fi.append(card("f-bilanca", "Bilanca i likvidnost",
               stack_rows([(f"{y}.", [e, d, k, a - e - d - k]) for y, e, d, k, a in zip(B["yrs"], B["kapital"], B["dro"], B["kro"], B["aktiva"])],
                          [("Kapital", "--c1"), ("Dugoročne obveze", "--c2"), ("Kratkoročne obveze", "--c3"), ("Ostalo (rezerviranja, PVR)", "--cx")])
               + table(["M €", "2023.", "2024.", "2025."], [
                   ["Kapital i rezerve"] + [f(v, 2) for v in B["kapital"]],
                   ["Dugoročne obveze"] + [f(v, 2) for v in B["dro"]],
                   ["Kratkoročne obveze"] + [f(v, 2) for v in B["kro"]],
                   ["Ukupna aktiva"] + [f(v, 2) for v in B["aktiva"]],
                   ["Potraživanja od kupaca"] + [f(v, 2) for v in B["potr"]],
                   ("__cls", "sub", ["Dani naplate (potraživanja / prihod × 365)"] + [f(pv / pr * 365, 0) for pv, pr in zip(B["potr"], [473.51, 492.00, 519.98])]),
               ], cls="num fin")
               + p(f"Udio kapitala u izvorima financiranja porastao je s {pct(96.61/249.17*100)} na {pct(124.13/287.96*100)}, a dugoročne obveze smanjile su se s 40,1 na 26,9 M €{r('cw')}. Kratkoročne obveze su porasle na 118,3 M €. Tekuća likvidnost Vindije je 0,92, ispod 1, jer ima 70,4 M € obveza prema društvima unutar grupe (2024.: 58,7 M €). To su vjerojatno obveze za proizvode Koke i Vindona koje Vindija prodaje kupcima{r('vdd')}. Neto dug Vindije d.o.o. je 12,5 M €, a grupe bez holdinga 29,0 M €{r('vdd')}."), "s6"))

fi.append(card("f-dupont", "DuPont analiza povrata na kapital",
               p("Povrat na kapital (ROE) rastavlja se na tri dijela: koliko dobiti ostaje od svakog eura prihoda, koliko prihoda donosi svaki euro imovine i koliko je imovina financirana tuđim izvorima. Prosjeci imovine i kapitala računaju se iz početnog i završnog stanja.")
               + "".join(f'<h3>{yr}.</h3><div class="dup"><div class="t"><b>{pct(nm)}</b><span>neto marža</span></div><span class="op">×</span><div class="t"><b>{f(at,2)}</b><span>obrtaj imovine</span></div><span class="op">×</span><div class="t"><b>{f(lv,2)}</b><span>financijska poluga</span></div><span class="op">=</span><div class="t r"><b>{pct(roe)}</b><span>ROE</span></div></div>'
                         for yr, nm, at, lv, roe in [(2024, nm24, at24, lev24, roe24), (2025, nm25, at25, lev25, roe25)])
               + p(f"Pad ROE-a u 2025. gotovo je u cijelosti posljedica niže neto marže ({pct(nm24)} → {pct(nm25)}). Obrtaj imovine se malo poboljšao, a poluga se smanjila jer je kapital rastao brže od imovine."), "s6"))

fi.append(card("f-zaposleni", "Zaposleni i plaće",
               table(["", "2023.", "2024.", "2025."], [
                   ["Zaposleni (Vindija)"] + [f(v, 0) for v in B["zap"]],
                   ["Prosječna bruto plaća (€)"] + [f(v, 0) for v in B["bruto"]],
                   ["Prosječna neto plaća (€)", "1.046", "1.146", "1.288"],
                   ["Prihod po zaposlenom (k €)"] + [f(pr / z * 1000, 0) for pr, z in zip([473.51, 492.00, 519.98], B["zap"])],
               ])
               + p(f"Prosječna bruto plaća porasla je za 27 % u dvije godine{r('cw','marx')}. Grupa je u 2024. povećala plaće nominalno za 14,2 %, što je ukupno 11,7 M € više primanja{r('odr')}. Fina po satima rada za 2025. navodi 1.282 zaposlena{r('fina')}."), "s6"))

fi.append(card("f-koka", "Koka d.o.o.: rast peradarskog dijela",
               p(f"Koka je u četiri godine povećala prihode s 184,2 na 247,3 M € (prosječno {pct(koka_cagr)} godišnje), a dobit s 0,9 na 17,9 M €{r('koka')}. Neto marža porasla je s 0,5 % na 7,2 %, dvostruko više od Vindije.")
               + '<div class="fduo"><figure class="chartbox">' + bar_chart([f"{y}." for y in YRS], K["prihod"], "M €", "Prihodi Koke, M €", d=0, color_cls="bar hosbar")
               + '<figcaption class="note">Koka, ukupni prihodi, M €</figcaption></figure><figure class="chartbox">'
               + bar_chart([f"{y}." for y in YRS], K["dobit"], "M €", "Neto dobit Koke, M €", d=1, color_cls="bar alt")
               + '<figcaption class="note">Koka, neto dobit, M €</figcaption></figure></div>'))

def yoy(a, b):
    return ("+" if b >= a else "") + pct((b / a - 1) * 100)

fi.append(card("f-konsolidirano", "Grupa Vindija konsolidirano: 2024. i 2025.",
               p(f"Revidirano konsolidirano izvješće Vindija Grupe d.o.o. (holding, Vindija i ovisna društva) prvi put daje brojke cijele grupe. Revizor BDO Croatia izrazio je nemodificirano mišljenje{r('kons')}. Grupa je u 2025. ostvarila 580,0 M € ukupnih prihoda (+4,5 %) i 37,5 M € neto dobiti (−15,0 %){r('kons')}.",
                 f"Pad dobiti uglavnom je posljedica jednokratnih rashoda od 11,3 M €. Najveća stavka su kazne, penali i štete od 9,4 M € (2024.: 0,02 M €), a porezi i naknade koji ne ovise o rezultatu porasli su s 0,5 na 5,3 M €{r('kons')}. Bez tih stavki uprava iskazuje normaliziranu EBITDA od 80,0 M € (2024.: 65,5 M €){r('kons')}. Prema bilješkama, 9,36 M € te stavke je jednokratna naknada za prijevremeni raskid ugovora s dobavljačem radi sklapanja povoljnijeg ugovora; dio je plaćen u 2025., a ostatak će se plaćati sljedećih godina{r('vdd')}.")
               + table(["M €", "2024.", "2025.", "Promjena"], [
                   ["Ukupni prihodi", f(C["ukupni"][0]), f(C["ukupni"][1]), yoy(*C["ukupni"])],
                   ("__cls", "sub", ["od toga prihodi od prodaje", f(C["prodaja"][0]), f(C["prodaja"][1]), yoy(*C["prodaja"])]),
                   ("__cls", "sub", ["ostali poslovni prihodi", f(C["ostali"][0]), f(C["ostali"][1]), yoy(*C["ostali"])]),
                   ["Materijalni troškovi", f(C["materijal"][0]), f(C["materijal"][1]), yoy(*C["materijal"])],
                   ["Troškovi osoblja", f(C["osoblje"][0]), f(C["osoblje"][1]), yoy(*C["osoblje"])],
                   ["Amortizacija", f(C["amort"][0]), f(C["amort"][1]), yoy(*C["amort"])],
                   ["Ostali poslovni rashodi (neto)", f(C["ostalo_tr"][0]), f(C["ostalo_tr"][1]), yoy(*C["ostalo_tr"])],
                   ("__cls", "tot", ["EBITDA (iskazana)", f(C["ebitda"][0]), f(C["ebitda"][1]), yoy(*C["ebitda"])]),
                   ("__cls", "sub", ["EBITDA normalizirana (uprava)", f(C["ebitda_n"][0]), f(C["ebitda_n"][1]), yoy(*C["ebitda_n"])]),
                   ["Dobit prije poreza", f(C["dpp"][0]), f(C["dpp"][1]), yoy(*C["dpp"])],
                   ("__cls", "tot", ["Neto dobit", f(C["dobit"][0]), f(C["dobit"][1]), yoy(*C["dobit"])]),
                   ["Neto marža", pct(C["dobit"][0] / C["ukupni"][0] * 100), pct(C["dobit"][1] / C["ukupni"][1] * 100), ""],
                   ["EBITDA marža (iskazana / normalizirana)", f"{pct(C['ebitda'][0]/C['poslovni'][0]*100)} / {pct(C['ebitda_n'][0]/C['poslovni'][0]*100)}", f"{pct(C['ebitda'][1]/C['poslovni'][1]*100)} / {pct(C['ebitda_n'][1]/C['poslovni'][1]*100)}", ""],
               ], cls="num fin")
               + f'<p class="note">Godišnje izvješće Vindije d.o.o. konsolidira istu grupu bez holdinga i daje gotovo iste brojke: 579,9 M € prihoda, 37,7 M € dobiti i 208,2 M € kapitala{r("vdd")}. Razlike potječu od troškova, kredita i zajmova holdinga.</p><p class="note">EBITDA = dobit prije poreza + financijski rashodi − financijski prihodi + amortizacija. Ostali poslovni rashodi (neto) uključuju ostale troškove, vrijednosna usklađenja, rezerviranja i ostale poslovne rashode, umanjeno za promjenu zaliha.</p>'))

fi.append(kpi("Grupa: prihodi 2025.", "580,0 M €", f"+4,5 %; prodaja 562,2 M € (+6,3 %){r('kons')}"))
fi.append(kpi("Grupa: neto dobit", "37,5 M €", f"2024.: 44,2 M €{r('kons')}"))
fi.append(kpi("Grupa: ROE 2025.", pct(c_roe), f"udio kapitala {pct(C['kapital'][1]/C['aktiva'][1]*100)}{r('kons')}"))
fi.append(kpi("Grupa: neto dug", "25,6 M €", f"0,3 × normalizirana EBITDA{r('kons')}"))

fi.append(card("f-kons-troskovi", "Struktura rashoda i prodaje grupe",
               stack_rows([(f"{y}.", [C["materijal"][i], C["osoblje"][i], C["amort"][i], C["ostalo_tr"][i]]) for i, y in enumerate((2024, 2025))],
                          [("Materijal i usluge", "--c1"), ("Osoblje", "--c2"), ("Amortizacija", "--c3"), ("Ostalo", "--c4")])
               + p(f"Materijalni troškovi gotovo se nisu promijenili (+0,5 %) iako je prodaja porasla 6,3 %, pa je bruto marža na sirovinama porasla. Troškovi osoblja porasli su 16,8 % uz 1,9 % više zaposlenih, a trošak po zaposlenom s {f(C['osoblje'][0]/C['zap'][0]*1000,1)} na {f(C['osoblje'][1]/C['zap'][1]*1000,1)} tisuća € godišnje{r('kons')}.")
               + stack_rows([(f"Prodaja {y}.", [C["pr_tuz"][i], C["roba_tuz"][i], C["pr_ino"][i], C["roba_ino"][i]]) for i, y in enumerate((2024, 2025))],
                            [("Proizvodi, Hrvatska", "--c1"), ("Roba, Hrvatska", "--c4"), ("Proizvodi, inozemstvo", "--c2"), ("Roba, inozemstvo", "--c3")])
               + f'<p class="note">Postoci su udio u ukupnim rashodima, odnosno prihodima od prodaje{r("kons")}.</p>', "s6"))

fi.append(card("f-kons-bilanca", "Konsolidirana bilanca i novčani tok",
               table(["M €", "31. 12. 2024.", "31. 12. 2025."], [
                   ["Dugotrajna imovina", f(C["dug_imov"][0]), f(C["dug_imov"][1])],
                   ["Zalihe", f(C["zalihe"][0]), f(C["zalihe"][1])],
                   ["Potraživanja od kupaca", f(C["potr_kupci"][0]), f(C["potr_kupci"][1])],
                   ["Novac i dani depoziti", f(C["novac"][0] + C["fin_kr"][0]), f(C["novac"][1] + C["fin_kr"][1])],
                   ("__cls", "tot", ["Ukupna aktiva", f(C["aktiva"][0]), f(C["aktiva"][1])]),
                   ["Kapital i rezerve", f(C["kapital"][0]), f(C["kapital"][1])],
                   ["Bankovni krediti (ukupno)", f(C["krediti"][0]), f(C["krediti"][1])],
                   ["Obveze prema dobavljačima", f(C["dobavljaci"][0]), f(C["dobavljaci"][1])],
                   ("__cls", "sub", ["Tekuća / ubrzana likvidnost", "1,85 / 1,25", "1,93 / 1,32"]),
                   ("__cls", "sub", ["Dani naplate (kupci / prodaja × 365)", f(C['potr_kupci'][0]/C['prodaja'][0]*365,0), f(C['potr_kupci'][1]/C['prodaja'][1]*365,0)]),
               ], cls="num fin")
               + table(["Novčani tok, M €", "2024.", "2025."], [
                   ["Iz poslovnih aktivnosti", f(C["ocf"][0]), f(C["ocf"][1])],
                   ["Ulaganja u imovinu", f(-C["capex"][0]), f(-C["capex"][1])],
                   ("__cls", "tot", ["Slobodni novčani tok", f(C["ocf"][0] - C["capex"][0]), f(C["ocf"][1] - C["capex"][1])]),
                   ["Isplaćene dividende", f(-C["div"][0]), "0,0"],
                   ["Otkup manjinskih udjela", "−9,4", "0,0"],
                   ["Otplata kredita (neto)", f(6.193 - 11.334), f(0.351 - 12.618)],
               ], cls="num fin")
               + p(f"Krediti su kod Zagrebačke banke, PBZ-a, OTP banke i Erste banke, uz kamate od 1,2 % do 4,3 %, a smanjuju se redovnom otplatom{r('kons')}. Grupa je u 2025. dio novca (oko 26 M €) oročila kao depozite, pa je stanje novca palo s 49,2 na 35,3 M €, a dani depoziti porasli s 11,9 na 31,3 M €{r('kons')}. Dobit Vindije d.o.o. za 2025. (18,05 M €) u cijelosti je raspoređena u zadržanu dobit{r('odluka')}."), "s6"))

fi.append(card("f-grupa", "Društva grupe pojedinačno",
               table(["Društvo", "2023.", "2024.", "2025.", "Napomena"], [
                   [f"Vindija d.o.o.{r('crobiz')}", "473,5", "492,0", "520,0", "mljekara, sokovi"],
                   [f"Koka d.o.o.{r('koka')}", "214,4", "216,2", "247,3", "piletina"],
                   [f"Vindon d.o.o.{r('vindon')}", "36,5", "31,8", "38,1", "puretina"],
                   [f"Vindija Sarajevo{r('sa')}"] + [f(v) for v in SA["prihod"]] + ["distribucija BiH"],
                   [f"Vindija trgovina{r('trg')}", "23,1", "23,6", "23,8", "maloprodaja, gubitak"],
               ], cls="num")
               + p(f"Zbroj ukupnih prihoda pojedinih društava u 2025. je oko 870 M €, a konsolidirani prihod grupe 580 M €{r('kons')}. Razlika od oko 290 M € je prodaja unutar grupe, ponajprije Kokinih i Vindonovih proizvoda koje Vindija d.o.o. preprodaje kupcima. Mediji su ranije navodili 750 M € (2023.) i više od 800 M € (2025.){r('pivac','danica26')}, što odgovara zbroju pojedinačnih društava, a ne konsolidiranom iznosu.")
               + '<p class="note">Iznosi su ukupni prihodi u M €. Zbroj pojedinačnih društava nije prihod grupe jer uključuje prodaju unutar grupe.</p>'))

fi.append(card("f-vrijednost", "Vrijednost kompanije",
               p(f"Pri prijenosu dionica u svibnju 2025. manjinski dioničari dobili su 5.287,78 € po dionici{r('danica25')}. Iz Liderovih podataka (46.379 dionica = 59,84 %) slijedi da Vindija ima oko {f(SHARES,0)} dionica{r('lider22')}, pa ta cijena odgovara vrijednosti cijelog društva od oko {f(implied,0)} M €. Danica za 98 % udjela navodi oko 401 M €{r('danica25')}. U odnosu na konsolidirane brojke grupe to je oko {f(implied/C['dobit'][0],0)} puta dobit iz 2024. i oko {f((implied+C['neto_dug'][1])/C['ebitda_n'][1],1)} puta normalizirana EBITDA{r('kons')}.")
               + table(["Pokazatelj (vlastiti izračun)", "Vrijednost"], [
                   ["Implicirana vrijednost 100 % dionica", f"{f(implied,0)} M €"],
                   ["Cijena / neto dobit 2024.", f"{f(implied/30.02,1)} ×"],
                   ["Cijena / neto dobit 2025.", f"{f(implied/18.05,1)} ×"],
                   ["Cijena / knjigovodstveni kapital Vindije 2024.", f"{f(implied/116.41,1)} ×"],
                   ["Cijena / konsolidirana dobit grupe 2024.", f"{f(implied/C['dobit'][0],1)} ×"],
                   ["Cijena / konsolidirani kapital grupe 2025.", f"{f(implied/C['kapital'][1],1)} ×"],
                   ["(Cijena + neto dug) / normalizirana EBITDA 2025.", f"{f((implied+C['neto_dug'][1])/C['ebitda_n'][1],1)} ×"],
               ])
               + f'<p class="note">Mediji su ranije navodili procjene od 700 M € do 1 mlrd. € za cijelu Vindiju{r("danica9","bloom")}; one se vjerojatno odnose na cijelu grupu i nisu službene.</p>', "s6"))

fi.append(card("f-pitanja", "Teme za daljnju analizu",
               '<ul class="q">' + "".join(f"<li>{x}</li>" for x in [
                   "Koliko će novi, povoljniji ugovor s dobavljačem uštedjeti u odnosu na jednokratnu naknadu od 9,4 M € za raskid starog?",
                   "Koliko rast troškova osoblja (+16,8 %) dugoročno smanjuje maržu ako cijene ostanu pod Vladinim ograničenjem?",
                   "Kakvi su rezultati srpskih društava (Lajkovac, Valjevo, Plandište) i ViR-a 1898?",
                   "Kako će se koristiti 31 M € depozita i hoće li holding nastaviti s dividendama (10,3 M € u 2025.)?",
                   "Može li Vindija trgovina doći do pozitivnog rezultata ili je njezina uloga prvenstveno marketinška?",
                   "Konsolidirana izvješća Vindije d.d. za 2021.–2023. omogućila bi petogodišnji niz za cijelu grupu.",
               ]) + "</ul>", "s6"))

fi.append(card("f-formule", "Kako se računaju pokazatelji",
               table(["Pokazatelj", "Formula"], [
                   ["Neto marža", "neto dobit / ukupni prihodi"],
                   ["EBITDA marža", "EBITDA / ukupni prihodi"],
                   ["Prosječni godišnji rast (CAGR)", "(prihod 2025. / prihod 2021.)^(1/4) − 1"],
                   ["Obrtaj imovine", "prihodi / prosječna ukupna aktiva"],
                   ["Financijska poluga", "prosječna aktiva / prosječni kapital"],
                   ["ROE", "neto marža × obrtaj imovine × poluga = neto dobit / prosječni kapital"],
                   ["Dani naplate", "potraživanja od kupaca / prihodi × 365"],
                   ["Udio kapitala", "kapital i rezerve / ukupna pasiva"],
               ], cls="kvt")))
fi.append(sources_card("financije", {"vdd", "crobiz", "fina", "cw", "danica26", "marx", "odr", "koka", "vindon", "sa", "trg", "pivac", "bloom", "danica25", "lider22", "danica9", "kons", "odluka", "vdd21", "vdd22", "vdd23", "vdd24"}))

# konsolidirani blok (kartica, 4 KPI-ja, 2 kartice) odmah iza pregleda Vindije
_i = next(i for i, x in enumerate(fi) if 'id="f-konsolidirano"' in x)
_blk = fi[_i:_i + 7]
del fi[_i:_i + 7]
fi[1:1] = _blk

# ---- višegodišnji niz konsolidirano (Vindija d.d./d.o.o. s ovisnim društvima, bez holdinga)
HRK = 7.5345
NY = [2021, 2022, 2023, 2024, 2025]
N = {
    "ukupni":  [(3172464 + 3874) / HRK / 1000, 514.069, 538.606, 555.259, 579.924],
    "prodaja": [3097195 / HRK / 1000, 499.850, 524.518, 528.925, 562.234],
    "osoblje": [406781 / HRK / 1000, 60.902, 64.863, 74.051, 86.457],
    "ebitda":  [(36322 + 124906) / HRK / 1000, 35.080, 64.600, 73.9, 68.7],
    "dpp":     [13424 / HRK / 1000, 15.755, 44.233, 53.954, 46.541],
    "dobit":   [12222 / HRK / 1000, 13.494, 36.479, 44.249, 37.714],
    "aktiva":  [2293423 / HRK / 1000, 2368872 / HRK / 1000, 328.689, 352.978, 373.964],
    "kapital": [784427 / HRK / 1000, 884612 / HRK / 1000, 148.105, 182.135, 208.232],
    "neto_dug": [(715364 + 31825 + 34426 + 9723 + 2907 - 179454) / HRK / 1000, (633002 + 103039 + 31099 + 11602 - 226595) / HRK / 1000, 38.297, 27.859, 28.954],
    "v_prodaja": [2869828 / HRK / 1000, 448.574, 461.882, 470.081, 505.979],
    "v_dobit": [4623 / HRK / 1000, 2.460, 20.754, 30.019, 18.050],
}
NSRC = r("vdd", "vdd24", "vdd23", "vdd22")
n_cagr = ((N["prodaja"][-1] / N["prodaja"][0]) ** (1 / 4) - 1) * 100
_row = lambda lab, k, d=1, cls=None: (("__cls", cls, [lab] + [f(v, d) for v in N[k]]) if cls else [lab] + [f(v, d) for v in N[k]])
niz = card("f-kons-niz", "Grupa konsolidirano 2021.–2025.",
           p(f"Godišnja izvješća Vindije d.d. (od 2025. d.o.o.) sadrže konsolidirane izvještaje grupe bez holdinga, pa se rezultat grupe može pratiti pet godina{NSRC}. Prihodi od prodaje porasli su s {f(N['prodaja'][0])} na {f(N['prodaja'][-1])} M €, prosječno {pct(n_cagr)} godišnje. Neto dobit porasla je s {f(N['dobit'][0])} M € u 2021. na 44,2 M € u 2024., a u 2025. iznosi 37,7 M € zbog jednokratnih rashoda opisanih gore{NSRC}.",
             f"Najveći skok bio je u 2023., kada je EBITDA porasla s 35,1 na 64,6 M €, a EBITDA marža sa 6,8 na 12,0 %{r('vdd23')}. Iste godine dobit Vindije kao matice porasla je s 2,5 na 20,8 M €. Kapital grupe se u četiri godine udvostručio, a neto dug pao je s oko {f(N['neto_dug'][0],0)} M € na manje od 30 M €{NSRC}.")
           + '<div class="fduo"><figure class="chartbox">' + bar_chart([f"{y}." for y in NY], N["prodaja"], "M €", "Prihodi od prodaje grupe, M €", d=0)
           + '<figcaption class="note">Grupa, prihodi od prodaje, M €</figcaption></figure><figure class="chartbox">'
           + bar_chart([f"{y}." for y in NY], N["dobit"], "M €", "Neto dobit grupe, M €", d=1)
           + '<figcaption class="note">Grupa, neto dobit, M €</figcaption></figure></div>'
           + '<div class="fduo"><figure class="chartbox">' + bar_chart([f"{y}." for y in NY], N["ebitda"], "M €", "EBITDA grupe, M €", d=1, color_cls="bar hosbar")
           + '<figcaption class="note">Grupa, EBITDA (iskazana), M €</figcaption></figure><figure class="chartbox">'
           + bar_chart([f"{y}." for y in NY], N["neto_dug"], "M €", "Neto dug grupe, M €", d=1, color_cls="bar hosbar")
           + '<figcaption class="note">Grupa, neto dug, M €</figcaption></figure></div>'
           + table(["M €"] + [f"{y}." for y in NY], [
               _row("Ukupni prihodi", "ukupni"),
               ("__cls", "sub", ["od toga prihodi od prodaje"] + [f(v) for v in N["prodaja"]]),
               _row("Troškovi osoblja", "osoblje"),
               _row("EBITDA (iskazana)", "ebitda", cls="tot"),
               ["EBITDA marža"] + [pct(e / u * 100) for e, u in zip(N["ebitda"], N["ukupni"])],
               _row("Dobit prije poreza", "dpp"),
               _row("Neto dobit", "dobit", cls="tot"),
               _row("Ukupna imovina (31. 12.)", "aktiva"),
               _row("Kapital i rezerve", "kapital"),
               ["Udio kapitala"] + [pct(k / a * 100) for k, a in zip(N["kapital"], N["aktiva"])],
               ["ROE (na kapital na kraju godine)"] + [pct(d / k * 100) for d, k in zip(N["dobit"], N["kapital"])],
               _row("Neto dug", "neto_dug"),
               ("__cls", "sub", ["Vindija kao matica: prihodi od prodaje"] + [f(v) for v in N["v_prodaja"]]),
               ("__cls", "sub", ["Vindija kao matica: neto dobit"] + [f(v, 2) for v in N["v_dobit"]]),
           ], cls="num fin")
           + f'<p class="note">Izvješća za 2021. i 2022. predana su u kunama (Fina prikazuje GFI za 2022. u valuti predaje). Iznosi su preračunati po fiksnom tečaju konverzije 7,53450 HRK/EUR{r("vdd22")}. Za 2021. uzeti su prepravljeni iznosi iz izvješća za 2022. Za 2024. i 2025. uzete su brojke iz izvješća Vindije, koje se malo razlikuju od izvješća Vindija Grupe u tablici gore (holding){r("vdd", "vdd24")}.</p>'
           + f'<p class="note">Neto dug za 2023.–2025. preuzet je iz izvješća uprave; za 2024. uzet je prepravljeni iznos iz izvješća za 2025. (27,9 M €; izvješće za 2024. navodi 21,6 M €). Za 2021. i 2022. neto dug je izračunat ovdje kao krediti banaka, zajmovi i obveze za najmove umanjeno za novac, pa nije potpuno usporediv{NSRC}. EBITDA za 2021. i 2022. = poslovni prihodi − poslovni rashodi + amortizacija.</p><p class="note">Izvorno izvješće za 2021. iskazivalo je 451,4 M € prihoda od prodaje, 1,41 M € neto dobiti i 111,0 M € kapitala. Izvješće za 2022. prepravilo je usporedne iznose za 2021., pa su u tablici prepravljeni iznosi radi usporedivosti s kasnijim godinama{r("vdd21", "vdd22")}. Za 2020. izvorno izvješće navodi 415,6 M € prihoda od prodaje, 23,7 M € EBITDA, 4,35 M € neto dobiti, 288,4 M € imovine i 110,8 M € kapitala{r("vdd21")}. Te brojke nisu prepravljene pa nisu u nizu.</p>')
fi.insert(1 + len(_blk), niz)

# ---------------------------------------------------------------- stranica: Zaključci

zk = []
zk.append(card("r-zakljucci", "Glavni nalazi",
               '<div class="cards3">' + "".join(f'<div class="mini"><h4>{h}</h4><p>{t}</p></div>' for h, t in [
                   ("Grupa veća od matice", f"Konsolidirano grupa ima 580 M € prihoda i 37,5 M € dobiti, dvostruko više dobiti od Vindije d.o.o. Prihodi Vindije rastu oko {pct(cagr,0)} godišnje."),
                   ("Jednokratni rashodi u 2025.", "Dobit grupe pala je 15 % zbog 11,3 M € jednokratnih rashoda (najviše 9,4 M € naknade za raskid ugovora s dobavljačem radi povoljnijeg ugovora). Normalizirana EBITDA porasla je 22 % na 80 M €."),
                   ("Jaka bilanca", "Kapital grupe čini 55 % izvora, neto dug je 25,6 M € (0,3 × EBITDA), a tekuća likvidnost 1,93. Krediti se redovno otplaćuju."),
                   ("Koka kao drugi stup", "Peradarski dio grupe raste brže od mliječnog i u 2025. donosi gotovo jednaku dobit kao Vindija, uz upola manji prihod."),
                   ("Okrupnjeno vlasništvo", "Od 2025. grupu u cijelosti drže dvije kćeri osnivača preko holdinga, a Vindija je d.o.o. Uprava je 2024. izjavila da prodaja nije u planu."),
                   ("Ulaganja iz vlastitih sredstava", "Ulaganja su porasla s 27,3 na 34,4 M €, a slobodni novčani tok i dalje je pozitivan (16,8 M € u 2025.). Valionica je financirana vlastitim sredstvima."),
               ]) + "</div>" + f'<p class="note">Nalazi se temelje na podacima iz izvora navedenih na ostalim stranicama{r("crobiz","cw","koka","odr","bloom","kons")}.</p>'))
zk.append(card("r-kontroling", "Teme za kontroling u prehrambenoj industriji",
               '<div class="cards2">' + "".join(f'<div class="mini"><h4>{h}</h4><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for h, li in [
                   ("Sirovina i marža", ["Osjetljivost dobiti na otkupnu cijenu mlijeka (npr. +1 cent po litri)", "Marža po kategoriji: mlijeko, jogurti, sirevi, sokovi", "Praćenje cijena hrane za životinje kod Koke"]),
                   ("Troškovi i učinkovitost", ["Trošak rada po litri ili kilogramu proizvoda", "Energija po jedinici proizvodnje i učinak solarnih elektrana", "Iskorištenost kapaciteta nove valionice"]),
                   ("Obrtni kapital", ["Dani naplate od trgovačkih lanaca (oko 35 dana)", "Rokovi plaćanja kooperantima", "Zalihe sireva koji dozrijevaju"]),
                   ("Grupa", ["Transferne cijene između Vindije, Koke i distributera", "Rezultat po tržištu (HR, BiH, Srbija, S. Makedonija)", "Gubitak maloprodaje u odnosu na njezin marketinški učinak"]),
               ]) + "</div>"))
zk.append(card("r-nedostaje", "Što još nedostaje",
               '<ol class="miss">' + "".join(f"<li>{x}</li>" for x in [
                   "Konsolidirana izvješća holdinga Vindija Grupe za godine prije 2024. (za Vindiju d.d. niz 2021.–2025. je na stranici Financije).",
                   "Pojedinačni puni GFI Vindije d.o.o.: struktura rashoda i zalihe matice.",
                   "Puni izvještaji srpskih društava iz APR-a i društva u Skopju (na stranici su sažeci s CompanyWalla).",
                                      "Količine otkupljenog mlijeka i proizvodnje mesa po godinama.",
               ]) + "</ol>"))
zk.append(sources_card("zakljucci", {"vdd", "crobiz", "cw", "koka", "odr", "bloom", "kons"}))

# ---------------------------------------------------------------- sklapanje

PAGES = [
    ("o-nama", "O Vindiji", '<circle cx="12" cy="12" r="9"/><path d="M12 8v4l3 2"/>', o_nama,
     [("o-pregled", "Vindija ukratko"), ("o-razvoj", "Razvoj kroz godine"), ("o-model", "Poslovni model"), ("o-vlasnici", "Vlasnici"), ("o-ljudi", "Ljudi na čelu")]),
    ("grupa", "Grupa", '<rect x="9" y="3" width="6" height="5" rx="1.2"/><rect x="3" y="16" width="6" height="5" rx="1.2"/><rect x="15" y="16" width="6" height="5" rx="1.2"/><path d="M12 8v4M6 16v-4h12v4"/>', g,
     [("g-struktura", "Stablo vlasništva"), ("g-velicina", "Veličina društava"), ("g-dobit", "Dobit društava")]),
    ("djelatnosti", "Djelatnosti", '<path d="M6 7h12l-1 13H7z"/><path d="M9 7a3 3 0 0 1 6 0"/>', dj,
     [("d-asortiman", "Asortiman i brendovi"), ("d-mreza", "Tržišta i prodaja"), ("d-proizvodnja", "Otkup i proizvodnja"), ("d-ulaganja", "Ulaganja"), ("d-okolis", "Okoliš i energija")]),
    ("financije", "Financije", '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>', fi,
     [("f-pregled", "Vindija 2021.–2025."), ("f-konsolidirano", "Grupa konsolidirano"), ("f-kons-troskovi", "Rashodi i prodaja grupe"), ("f-kons-bilanca", "Bilanca i novčani tok grupe"), ("f-kons-niz", "Grupa 2021.–2025."), ("f-rdg", "Prihodi i rashodi"), ("f-bilanca", "Bilanca i likvidnost"), ("f-dupont", "DuPont analiza"), ("f-zaposleni", "Zaposleni i plaće"), ("f-koka", "Koka"), ("f-grupa", "Društva pojedinačno"), ("f-vrijednost", "Vrijednost kompanije"), ("f-pitanja", "Teme za daljnju analizu"), ("f-formule", "Kako se računaju pokazatelji")]),
    ("zakljucci", "Zaključci", '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>', zk,
     [("r-zakljucci", "Glavni nalazi"), ("r-kontroling", "Teme za kontroling"), ("r-nedostaje", "Što još nedostaje")]),
]

nav = []
tabs = []
for pid, label, ico, _, subs in PAGES:
    nav.append(f'<a href="#{pid}" data-page="{pid}"><svg viewBox="0 0 24 24">{ico}</svg><span class="lbl">{label}</span></a>')
    nav.append('<div class="sub">' + "".join(f'<a href="#{pid}" data-jump="{sid}">{sl}</a>' for sid, sl in subs) + "</div>")
    tabs.append(f'<a href="#{pid}" data-page="{pid}">{label}</a>')

panels = "".join(f'<div class="grid" data-panel="{pid}" hidden>{"".join(body)}</div>' for pid, _, _, body, _ in PAGES)

EXTRA_CSS = """
:root{--c1:#257de0;--c2:#f47230;--c3:#00b894;--c4:#f2a600;--cx:var(--bar)}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--c1:#338ced;--c2:#e76624;--c3:#00a888;--c4:#d28e05}}
:root[data-theme="dark"]{--c1:#338ced;--c2:#e76624;--c3:#00a888;--c4:#d28e05}
.mix .stack i{color:#fff;text-shadow:0 1px 1px rgba(0,0,0,.25)}
.chart .bar.alt{fill:var(--green-d)}
.chart .bar.hosbar{fill:var(--orange)}
.chart .bar.negbar{fill:var(--orange)}
.chart .hit:hover rect:not([fill]){opacity:.82}
.hb small{font-size:11.5px}
.dup{margin-top:6px}
"""

JS = """<script>(function(){
  var tabs = Array.prototype.map.call(document.querySelectorAll('[data-panel]'), function(p){ return p.dataset.panel; });
  function show(t, sec){
    if (tabs.indexOf(t) < 0) t = tabs[0];
    document.querySelectorAll('[data-panel]').forEach(function(p){ p.hidden = p.dataset.panel !== t; });
    document.querySelectorAll('a[data-page]').forEach(function(a){ a.classList.toggle('on', a.dataset.page === t); });
    var cr = document.getElementById('crumb'), cur = document.querySelector('.nav a[data-page="' + t + '"]');
    if (cr && cur) cr.innerHTML = cur.querySelector('.lbl').innerHTML;
    if (sec) { var el = document.getElementById(sec); if (el) el.scrollIntoView({behavior:'smooth', block:'start'}); }
    else window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', function(){ show(location.hash.slice(1)); });
  document.addEventListener('click', function(e){
    var a = e.target.closest('a[data-jump]');
    if (a) { e.preventDefault(); var t = a.getAttribute('href').slice(1); if (location.hash.slice(1) !== t) history.replaceState(null, '', '#' + t); show(t, a.dataset.jump); return; }
    var r = e.target.closest('a.ref');
    if (r) { e.preventDefault(); var id = r.getAttribute('href').slice(1); var els = document.querySelectorAll('[data-panel]:not([hidden]) [id="' + id + '"]'); var el = els[0] || document.getElementById(id); if (el) { el.scrollIntoView({behavior:'smooth', block:'center'}); el.classList.add('hl'); setTimeout(function(){ el.classList.remove('hl'); }, 1800); } }
  });
  document.querySelectorAll('.n[data-node]').forEach(function(b){
    b.addEventListener('click', function(){
      document.querySelectorAll('.n.sel').forEach(function(x){ x.classList.remove('sel'); });
      b.classList.add('sel');
      var k = b.dataset.node; var hint = document.querySelector('.nodepanel .hint'); if (hint) hint.hidden = true;
      document.querySelectorAll('.nd').forEach(function(d){ d.hidden = d.dataset.for !== k; });
    });
  });
  show(location.hash.slice(1));
})();</script>"""

css = (ROOT / "src" / "style.css").read_text(encoding="utf-8")
LOGO = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M5 5l7 14 7-14"/></svg>'

page = f"""<!doctype html><html lang="hr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><link rel="icon" href="favicon.svg" type="image/svg+xml"><title>Vindija analiza</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&display=swap">
<style>{css}{EXTRA_CSS}</style></head>
<body><div class="app">
  <aside class="side">
    <a class="logo" href="#o-nama"><span class="mark">{LOGO}</span>Vindija<small>Varaždin</small></a>
    <nav class="nav" aria-label="Stranice">{"".join(nav)}</nav>
    <div class="pro"><h4>Javni podaci</h4><p>Analiza je izrađena iz javnih registara, medijskih članaka i izvještaja o održivosti. Stanje: prosinac 2026.</p></div>
  </aside>
  <main class="main">
    <div class="top"><div class="crumb"><span>Vindija</span><span>/</span><b id="crumb"></b></div><span class="sp"></span><nav class="tabs" aria-label="Stranice">{"".join(tabs)}</nav></div>
    {panels}
  </main>
</div>{JS}</body></html>"""

out = ROOT / "public" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding="utf-8")
print("zapisano", out, len(page), "znakova")
