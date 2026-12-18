"""Páginas «X € brutos: cuánto es neto en 2026» + tabla resumen. Mismo cálculo que la calculadora de la web (assets/js/site.js)."""
from layout import page, write, cta

TRAMOS = [(12450, .19), (20200, .24), (35200, .30), (60000, .37), (300000, .45), (float("inf"), .47)]
BASE_MAX = 61214.40


def escala(b):
    q = prev = 0
    for lim, t in TRAMOS:
        if b <= prev:
            break
        q += (min(b, lim) - prev) * t
        prev = lim
    return q


def calc(bruto):
    ss = min(bruto, BASE_MAX) * 0.065
    rn = max(0, bruto - ss)
    if rn <= 14852:
        red = 7302
    elif rn <= 17673.52:
        red = 7302 - 1.75 * (rn - 14852)
    elif rn <= 19747.5:
        red = 2364.34 - 1.14 * (rn - 17673.52)
    else:
        red = 0
    base = max(0, rn - 2000 - red)
    cuota = max(0, escala(base) - escala(min(5550, base)))
    ded = 590.89 if bruto <= 17094 else max(0, 590.89 - 0.2 * (bruto - 17094))
    irpf = max(0, cuota - ded)
    return dict(bruto=bruto, ss=ss, rn=rn, red=red, base=base, cuota=cuota, ded=min(ded, cuota), irpf=irpf, neto=bruto - ss - irpf)


def e(x, dec=0):
    s = f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s + "\u00a0€"


def pct(x):
    return f"{x * 100:.1f}".replace(".", ",") + " %"


MENSUALES = [1200, 1300, 1400, 1500, 1600, 1700, 1800, 2000, 2200, 2500, 3000]
ANUALES = [18000, 20000, 22000, 25000, 28000, 30000, 35000, 40000, 45000, 50000, 60000]


def slug_m(m):
    return f"sueldo-neto-{m}-euros-brutos-al-mes.html"


def slug_a(a):
    return f"sueldo-neto-{a}-euros-brutos-al-ano.html"


def desglose(r, titulo):
    filas = [("Sueldo bruto anual", e(r["bruto"])), ("Seguridad Social (6,5 %)", "−" + e(r["ss"])), ("IRPF del año", "−" + e(r["irpf"]))]
    rows = "".join(f'<div class="row"><span>{a}</span><span>{b}</span></div>' for a, b in filas)
    return (f'<div class="answer"><div class="label">{titulo}</div><div class="big">{e(r["neto"] / 12)}</div>'
            f'<div class="sub">netos al mes en 12 pagas · {e(r["neto"] / 14)} por paga en 14 pagas</div>{rows}'
            f'<div class="row total"><span>Neto al año</span><span>{e(r["neto"])}</span></div>'
            f'<div class="row"><span>Tipo efectivo de IRPF</span><span>{pct(r["irpf"] / r["bruto"]) if r["bruto"] else "0 %"}</span></div></div>')


def pasos(r):
    li = [f"<li><strong>Seguridad Social:</strong> el 6,5 % de {e(r['bruto'])} son {e(r['ss'])} al año.</li>",
          f"<li><strong>Rendimiento neto:</strong> {e(r['bruto'])} − {e(r['ss'])} = {e(r['rn'])}.</li>"]
    gastos = f"2.000 € de gastos generales"
    if r["red"] > 0:
        li.append(f"<li><strong>Gastos y reducción:</strong> se restan {gastos} y, por ser un sueldo bajo, una reducción de {e(r['red'])}. "
                  f"Queda una base de {e(r['base'])}.</li>")
    else:
        li.append(f"<li><strong>Gastos:</strong> se restan {gastos}. Queda una base de {e(r['base'])}.</li>")
    li.append(f"<li><strong>Tramos:</strong> a esa base se le aplica la escala del IRPF, descontando los primeros 5.550 € (mínimo personal), que no tributan. "
              f"Sale una cuota de {e(r['cuota'])}.</li>")
    if r["ded"] > 0:
        li.append(f"<li><strong>Deducción para sueldos bajos:</strong> como el bruto no llega a 20.048,45 €, se restan {e(r['ded'])} "
                  f"(deducción de hasta 590,89 € aprobada en 2026). IRPF final: {e(r['irpf'])}.</li>")
    li.append(f"<li><strong>Resultado:</strong> {e(r['bruto'])} − {e(r['ss'])} − {e(r['irpf'])} = <strong>{e(r['neto'])} netos al año</strong>.</li>")
    return "<ol>" + "".join(li) + "</ol>"


def reparto(neto_mes):
    return (f"<h2>Cómo repartir {e(neto_mes)} al mes</h2>"
            f"<p>Con la regla 50/30/20, de {e(neto_mes)} netos irían unos <strong>{e(neto_mes * .5)}</strong> a gastos fijos (alquiler, comida, facturas), "
            f"<strong>{e(neto_mes * .3)}</strong> a caprichos y ocio y <strong>{e(neto_mes * .2)}</strong> al ahorro. "
            f'Puedes ajustar el reparto en la <a href="/presupuesto-50-30-20.html">calculadora 50/30/20</a>.</p>')


NOTA = ('<p class="note">Estimación para 2026: contrato indefinido, soltero, sin hijos ni discapacidad, menor de 65 años, con un solo pagador '
        'y la escala general del IRPF. El IRPF que se muestra es el que pagas en el año completo, ya con la declaración de la renta. '
        'La retención de cada nómina la calcula tu empresa con el algoritmo de Hacienda y puede ser algo distinta: la diferencia se ajusta en la renta. '
        'En el País Vasco y Navarra el IRPF es distinto.</p>')


def vecinos(lista, x, slug, unidad):
    i = lista.index(x)
    out = []
    for j in (i - 1, i + 1):
        if 0 <= j < len(lista):
            out.append(f'<li><a href="/{slug(lista[j])}">{e(lista[j])} brutos {unidad}<small>Ver cuánto es neto</small></a></li>')
    out.append('<li><a href="/sueldos-netos-2026.html">Tabla completa<small>Todos los sueldos 2026</small></a></li>')
    out.append('<li><a href="/calculadora-sueldo-neto.html">Calculadora<small>Con tu sueldo exacto</small></a></li>')
    return '<h2>Otros sueldos</h2><ul class="links">' + "".join(out) + "</ul>"


pages = []

for m in MENSUALES:
    r12, r14 = calc(m * 12), calc(m * 14)
    slug = slug_m(m)
    h1 = f"{e(m)} brutos al mes: cuánto es neto en 2026"
    title = f"{e(m)} brutos al mes, ¿cuánto es neto en 2026? | DineroVa"
    desc = (f"Con {e(m)} brutos al mes en 12 pagas cobras unos {e(r12['neto'] / 12)} netos en 2026. "
            f"Desglose de Seguridad Social e IRPF y qué pasa si son 14 pagas.")
    body = (desglose(r12, f"{e(m)} brutos × 12 pagas = {e(m * 12)} al año") +
            f"<h2>¿Y si son 14 pagas?</h2><p>Si cobras {e(m)} brutos en cada una de 14 pagas, tu bruto anual sube a {e(m * 14)}. "
            f"Entonces te quedarían unos <strong>{e(r14['neto'] / 14)} netos por paga</strong> ({e(r14['neto'])} al año). "
            f"Ojo: no es lo mismo que «{e(m * 12)} al año en 14 pagas», que serían {e(r12['neto'] / 14)} por paga.</p>"
            f"<h2>Cómo se calcula, paso a paso</h2>{pasos(r12)}" + NOTA + reparto(r12["neto"] / 12) +
            cta(f"Con {e(r12['neto'] / 12)} al mes, cada ticket cuenta. DineroVa te dice cuánto te queda con una foto.", slug.replace(".html", "")) +
            vecinos(MENSUALES, m, slug_m, "al mes"))
    faqs = [(f"¿Cuánto es {e(m)} brutos al mes en neto en 2026?",
             f"En 12 pagas, unos {e(r12['neto'] / 12)} netos al mes (soltero, sin hijos, contrato indefinido). Si son 14 pagas de {e(m)}, unos {e(r14['neto'] / 14)} por paga."),
            (f"¿Cuánto IRPF se paga con {e(m)} brutos al mes?",
             f"Con {e(m * 12)} brutos al año, el IRPF del año sale en unos {e(r12['irpf'])}, un {pct(r12['irpf'] / r12['bruto'])} del bruto. La retención mensual de tu nómina puede variar algo."),
            ("¿Por qué mi nómina no da exactamente esto?",
             "Tu empresa calcula la retención con tus datos del modelo 145 (hijos, comunidad, tipo de contrato…) y el algoritmo de Hacienda. Lo que se retenga de más o de menos se ajusta en la declaración de la renta.")]
    pages.append((slug, page(slug, title, desc, h1,
                             f"Lo que te queda de {e(m)} brutos al mes después de la Seguridad Social y el IRPF, con el cálculo explicado paso a paso.",
                             body, [("Sueldos netos 2026", "/sueldos-netos-2026.html")], faqs)))

for a in ANUALES:
    r = calc(a)
    slug = slug_a(a)
    h1 = f"{e(a)} brutos al año: cuánto es neto al mes en 2026"
    title = f"{e(a)} brutos al año, ¿cuánto es neto al mes en 2026? | DineroVa"
    desc = (f"{e(a)} brutos anuales son unos {e(r['neto'] / 12)} netos al mes en 12 pagas o {e(r['neto'] / 14)} en 14 pagas en 2026. "
            "Desglose de IRPF y Seguridad Social.")
    body = (desglose(r, f"{e(a)} brutos al año") +
            f"<h2>12 o 14 pagas</h2><p>Al año cobras lo mismo: {e(r['neto'])} netos. Con 12 pagas son {e(r['neto'] / 12)} cada mes; "
            f"con 14, {e(r['neto'] / 14)} por paga y dos pagas extra en verano y Navidad.</p>"
            f"<h2>Cómo se calcula, paso a paso</h2>{pasos(r)}" + NOTA + reparto(r["neto"] / 12) +
            cta(f"Saber lo que cobras es el primer paso. El segundo, saber en qué se va: DineroVa lo apunta con una foto del ticket.", slug.replace(".html", "")) +
            vecinos(ANUALES, a, slug_a, "al año"))
    faqs = [(f"¿Cuánto es {e(a)} brutos al año en neto al mes?",
             f"Unos {e(r['neto'] / 12)} netos al mes en 12 pagas o {e(r['neto'] / 14)} por paga en 14 pagas (2026, soltero, sin hijos, contrato indefinido)."),
            (f"¿Cuánto IRPF se paga con {e(a)} brutos?",
             f"Unos {e(r['irpf'])} al año, un {pct(r['irpf'] / a)} del bruto. Además pagas {e(r['ss'])} de Seguridad Social."),
            ("¿Por qué mi nómina no da exactamente esto?",
             "Tu empresa calcula la retención con tus datos del modelo 145 (hijos, comunidad, tipo de contrato…) y el algoritmo de Hacienda. Lo que se retenga de más o de menos se ajusta en la declaración de la renta.")]
    pages.append((slug, page(slug, title, desc, h1,
                             f"Lo que te queda de {e(a)} brutos al año cada mes, en 12 o 14 pagas, con el cálculo explicado paso a paso.",
                             body, [("Sueldos netos 2026", "/sueldos-netos-2026.html")], faqs)))

# Tabla resumen
def fila_m(m):
    r = calc(m * 12)
    return f'<tr><td><a href="/{slug_m(m)}">{e(m)}</a></td><td class="num"><strong>{e(r["neto"] / 12)}</strong></td><td class="num">{e(r["irpf"] / 12)}</td><td class="num">{e(m * 12)}</td></tr>'


def fila_a(a):
    r = calc(a)
    return f'<tr><td><a href="/{slug_a(a)}">{e(a)}</a></td><td class="num">{e(r["neto"] / 12)}</td><td class="num">{e(r["neto"] / 14)}</td><td class="num">{pct(r["irpf"] / a)}</td></tr>'


body = ('<h2>Si te dicen el sueldo al mes (12 pagas)</h2><div class="table-wrap"><table><thead><tr><th>Bruto al mes</th><th class="num">Neto al mes</th><th class="num">IRPF al mes</th><th class="num">Bruto al año</th></tr></thead><tbody>'
        + "".join(fila_m(m) for m in MENSUALES) + "</tbody></table></div>"
        '<h2>Si te dicen el sueldo al año</h2><div class="table-wrap"><table><thead><tr><th>Bruto al año</th><th class="num">Neto (12 pagas)</th><th class="num">Neto (14 pagas)</th><th class="num">IRPF</th></tr></thead><tbody>'
        + "".join(fila_a(a) for a in ANUALES) + "</tbody></table></div>" + NOTA +
        '<p>¿Tu sueldo no está? Escríbelo en la <a href="/calculadora-sueldo-neto.html">calculadora de sueldo neto</a>.</p>'
        '<h2>Por qué subir 100 € no siempre se nota igual</h2><p>Entre unos 17.000 y 20.000 € brutos al año, al subir el sueldo se pierden a la vez la reducción y la deducción para sueldos bajos. '
        'Por eso en esa franja una subida se nota menos en el neto de lo que parece. A partir de ahí, cada euro de más tributa solo a su tramo.</p>'
        + cta("¿Ya sabes lo que cobras? Ahora mira en qué se va: DineroVa ordena tus tickets por categorías.", "sueldos-netos-2026"))
faqs = [("¿Cuánto es el sueldo neto del salario mínimo en 2026?",
         f"El SMI de 2026 son 17.094 € brutos al año (1.221 € en 14 pagas). Con la deducción aprobada en 2026 no paga IRPF en la renta: quedan unos {e(calc(17094)['neto'] / 14)} netos por paga en 14 pagas."),
        ("¿Esta tabla vale para toda España?", "Usa la escala general. En el País Vasco y Navarra el IRPF es distinto, y algunas comunidades tienen tramos algo diferentes. La diferencia suele ser pequeña.")]
pages.append(("sueldos-netos-2026.html", page("sueldos-netos-2026.html", "Tabla de sueldos netos 2026: de bruto a neto en España | DineroVa",
                                              "Tabla con el sueldo neto de 2026 para los sueldos brutos más habituales en España, al mes y al año, en 12 y 14 pagas. Con IRPF y Seguridad Social.",
                                              "Tabla de sueldos netos 2026",
                                              "Cuánto queda de los sueldos brutos más habituales después de la Seguridad Social y el IRPF.",
                                              body, [("Calculadoras", "/herramientas.html")], faqs, og_type="website")))

for slug, html in pages:
    write(slug, html)
print(len(pages), "páginas")
for m in (1600, 1800):
    r = calc(m * 12); print(m, round(r["neto"] / 12), round(r["irpf"] / 12))
