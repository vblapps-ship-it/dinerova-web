"""Guías «¿Cómo funciona…?» y páginas de la app. Cifras sacadas del mismo cálculo que la calculadora."""
from layout import page, write, cta
from gen_sueldos import calc, e, pct

YT = '<p>Bruno, el hámster de <a href="https://www.youtube.com/@salirdelarueda" rel="noopener">Salir de la Rueda</a>, explica estos temas en vídeos de menos de un minuto.</p>'
pages = []

# ---------- Guía: tramos del IRPF ----------
r30 = calc(30000)
b = r30["base"]
partes = []
prev = 0
for lim, t in [(12450, .19), (20200, .24), (35200, .30)]:
    if b > prev:
        tramo = min(b, lim) - prev
        partes.append((prev, min(b, lim), t, tramo * t))
    prev = lim
filas = "".join(f'<tr><td>{e(a)} – {e(z)}</td><td class="num">{int(t*100)} %</td><td class="num">{e(q)}</td></tr>' for a, z, t, q in partes)
mp = e(5550 * .19)
salto = [(17094, calc(18094)["neto"] - calc(17094)["neto"]), (19000, calc(20000)["neto"] - calc(19000)["neto"]), (25000, calc(26000)["neto"] - calc(25000)["neto"])]
body = f"""<h2>La idea en una frase</h2>
<p>El IRPF no se aplica de golpe a todo tu sueldo: tu base se corta en trozos y <strong>cada trozo paga su propio porcentaje</strong>. Subir de tramo solo encarece los euros que caen en el tramo nuevo, nunca los anteriores.</p>
<h2>Tramos del IRPF 2026 (escala general)</h2>
<table><thead><tr><th>Base liquidable</th><th class="num">Tipo</th></tr></thead><tbody>
<tr><td>Hasta 12.450 €</td><td class="num">19 %</td></tr><tr><td>12.450 € – 20.200 €</td><td class="num">24 %</td></tr>
<tr><td>20.200 € – 35.200 €</td><td class="num">30 %</td></tr><tr><td>35.200 € – 60.000 €</td><td class="num">37 %</td></tr>
<tr><td>60.000 € – 300.000 €</td><td class="num">45 %</td></tr><tr><td>Más de 300.000 €</td><td class="num">47 %</td></tr></tbody></table>
<p>Son los tipos sumando la parte estatal y la autonómica general. Cada comunidad puede cambiar su mitad, así que en algunas los porcentajes varían un poco.</p>
<h2>Ejemplo: 30.000 € brutos al año</h2>
<ol><li>Se resta la Seguridad Social ({e(r30['ss'])}) y 2.000 € de gastos generales: queda una base de {e(b)}.</li>
<li>Esa base se reparte por tramos:</li></ol>
<div class="table-wrap"><table><thead><tr><th>Trozo de la base</th><th class="num">Tipo</th><th class="num">Impuesto</th></tr></thead><tbody>{filas}</tbody></table></div>
<ol start="3"><li>A la suma se le restan {mp}: es lo que pagarían los primeros 5.550 € (el mínimo personal), que no tributan.</li>
<li>Resultado: <strong>{e(r30['irpf'])} de IRPF al año</strong>, un {pct(r30['irpf'] / 30000)} del bruto. Ese es tu <em>tipo efectivo</em>; tu <em>tipo marginal</em> (el del último euro) es del 30 %.</li></ol>
<p>Tu sueldo neto con 30.000 € sale en <a href="/sueldo-neto-30000-euros-brutos-al-ano.html">{e(r30['neto'] / 12)} al mes en 12 pagas</a>.</p>
<h2>Mito: «si me suben el sueldo y cambio de tramo, cobro menos»</h2>
<p>Falso. Como cada tramo solo afecta a su trozo, con más bruto siempre te queda más neto. Lo que sí pasa es que en algunas franjas la subida se nota menos de lo que esperas:</p>
<ul><li>De {e(salto[0][0])} a {e(salto[0][0] + 1000)} brutos: te quedan unos <strong>{e(salto[0][1])}</strong> de los 1.000 € más.</li>
<li>De {e(salto[1][0])} a {e(salto[1][0] + 1000)}: unos <strong>{e(salto[1][1])}</strong>.</li>
<li>De {e(salto[2][0])} a {e(salto[2][0] + 1000)}: unos <strong>{e(salto[2][1])}</strong>.</li></ul>
<p>Entre unos 17.000 y 20.000 € la subida se nota poco porque, a la vez, se van perdiendo la reducción por rendimientos del trabajo y la deducción para sueldos bajos de 2026. Aun así, el neto nunca baja.</p>
<p class="note">Cálculo de la declaración de la renta 2026 para un soltero sin hijos, menor de 65, con contrato indefinido y escala general. La retención de cada nómina puede ser algo distinta.</p>
{YT}
{cta("Saber cuánto te quitan está bien. Saber en qué se te va el resto, mejor: DineroVa lo apunta con una foto del ticket.", "guia-tramos-irpf-2026")}"""
faqs = [("¿Qué es el tipo marginal del IRPF?", "El porcentaje que paga tu último euro, el del tramo más alto al que llega tu base. Tu tipo efectivo (lo que pagas en total entre tu bruto) siempre es más bajo."),
        ("¿Puedo cobrar menos neto por subir de tramo?", "No. Cada tramo solo grava la parte de la base que cae dentro de él, así que con más bruto siempre queda más neto, aunque en algunas franjas la diferencia sea pequeña.")]
pages.append(("guia-tramos-irpf-2026.html", page("guia-tramos-irpf-2026.html", "Tramos del IRPF 2026 explicados con un ejemplo | DineroVa",
    "Cómo funcionan los tramos del IRPF en 2026, con un ejemplo de 30.000 € paso a paso y el mito de «si subo de tramo cobro menos».",
    "Cómo funcionan los tramos del IRPF en 2026", "Por qué cambiar de tramo nunca te hace cobrar menos, con un ejemplo de nómina paso a paso.",
    body, [("Guías", "/guias.html")], faqs)))

# ---------- Guía: 12 o 14 pagas ----------
r25 = calc(25000)
body = f"""<h2>Al año cobras lo mismo</h2>
<p>El sueldo bruto anual es el que fija tu contrato. Si son 25.000 €, cobras 25.000 € tanto en 12 como en 14 pagas. Lo único que cambia es <strong>cómo se reparte</strong>:</p>
<table><thead><tr><th>25.000 € brutos al año</th><th class="num">12 pagas</th><th class="num">14 pagas</th></tr></thead><tbody>
<tr><td>Neto de cada nómina normal</td><td class="num">{e(r25['neto'] / 12)}</td><td class="num">{e(r25['neto'] / 14)}</td></tr>
<tr><td>Pagas extra (junio y diciembre, normalmente)</td><td class="num">—</td><td class="num">2 × {e(r25['neto'] / 14)}</td></tr>
<tr><td>Neto al año</td><td class="num">{e(r25['neto'])}</td><td class="num">{e(r25['neto'])}</td></tr></tbody></table>
<h2>¿Y los impuestos?</h2>
<p>Tampoco cambian. El IRPF se calcula sobre lo que cobras en todo el año, y la Seguridad Social se paga cada mes sobre una base que ya incluye la parte proporcional de las pagas extra. Por eso en las pagas extra se suele ver menos descuento de Seguridad Social.</p>
<h2>«Prorrateadas» o no</h2>
<p>Las pagas extra prorrateadas se reparten en las 12 nóminas: es lo mismo que cobrar en 12 pagas. Si no están prorrateadas, las cobras de golpe en las fechas que marque tu convenio (lo más habitual es verano y Navidad).</p>
<h2>¿Qué conviene más?</h2>
<p>En dinero, ninguna. En organización, depende de ti:</p>
<ul><li><strong>12 pagas:</strong> más dinero cada mes, sin sorpresas. Te toca a ti apartar para gastos grandes (vacaciones, regalos, seguros).</li>
<li><strong>14 pagas:</strong> nóminas más pequeñas, pero dos «colchones» al año. El riesgo es gastarse la extra en cuanto llega.</li></ul>
<p>Si cobras en 14 pagas, haz el presupuesto con la nómina normal y trata las extras como dinero ya asignado. Con 12 pagas, puedes crear una hucha y apartar cada mes lo que sería la parte de las extras.</p>
<p>Mira tu caso en la <a href="/calculadora-sueldo-neto.html">calculadora de sueldo neto</a> o en la <a href="/sueldos-netos-2026.html">tabla de sueldos netos 2026</a>.</p>
{YT}
{cta("Con DineroVa puedes crear huchas para repartir las pagas extra (o hacerte las tuyas si cobras en 12).", "guia-12-o-14-pagas")}"""
faqs = [("¿Se cobra más en 14 pagas que en 12?", "No. El bruto anual es el mismo; solo cambia cómo se reparte. En 14 pagas cada nómina es más pequeña y hay dos pagas extra."),
        ("¿Las pagas extra pagan más impuestos?", "No. El IRPF se calcula sobre todo el año y la Seguridad Social ya se cotiza cada mes con la parte proporcional de las extras.")]
pages.append(("guia-12-o-14-pagas.html", page("guia-12-o-14-pagas.html", "¿12 o 14 pagas? Qué cambia en tu sueldo neto (2026) | DineroVa",
    "¿Se cobra más en 12 o en 14 pagas? Ejemplo con 25.000 € brutos, qué pasa con el IRPF y la Seguridad Social y cuál te conviene para organizarte.",
    "¿12 o 14 pagas? Qué cambia en tu sueldo", "Al año cobras lo mismo. Lo que cambia es cómo te llega, y eso sí afecta a cómo te organizas.",
    body, [("Guías", "/guias.html")], faqs)))

# ---------- Guía: deducción sueldos bajos 2026 ----------
ej = [(16000,), (17094,), (18000,), (19000,), (20000,)]
filas = "".join(f'<tr><td>{e(b)}</td><td class="num">{e(590.89 if b <= 17094 else max(0, 590.89 - 0.2 * (b - 17094)), 2)}</td><td class="num">{e(calc(b)["irpf"])}</td></tr>' for (b,) in ej)
body = f"""<h2>Qué es</h2>
<p>Es una rebaja en el IRPF para quien cobra el salario mínimo o algo más. En 2026 se amplió de 340 € a <strong>590,89 €</strong> para que quien cobra el salario mínimo (17.094 € brutos al año, 1.221 € en 14 pagas) no pague IRPF en la declaración de la renta.</p>
<h2>Cuánto te puedes deducir</h2>
<ul><li>Rendimientos íntegros del trabajo de hasta 17.094 €: <strong>590,89 €</strong>.</li>
<li>Entre 17.094 € y 20.048,45 €: 590,89 € menos el 20 % de lo que pase de 17.094 €.</li>
<li>Desde 20.048,45 €: nada.</li></ul>
<p>La deducción nunca puede dejarte con IRPF negativo: como mucho, lo deja en cero.</p>
<div class="table-wrap"><table><thead><tr><th>Bruto anual</th><th class="num">Deducción</th><th class="num">IRPF del año</th></tr></thead><tbody>{filas}</tbody></table></div>
<p class="note">IRPF calculado para un soltero sin hijos, con contrato indefinido, un solo pagador y escala general. Hay más requisitos (por ejemplo, sobre otras rentas): si tienes dudas, consulta la <a href="https://sede.agenciatributaria.gob.es/" rel="noopener">Agencia Tributaria</a>.</p>
<h2>Ojo: en la nómina de 2026 no se nota</h2>
<p>Durante 2026 tu empresa sigue reteniendo IRPF en la nómina. La deducción se aplica al hacer la declaración de la renta de 2026 (en primavera de 2027): si te han retenido de más, Hacienda te lo devuelve. Por eso conviene hacer la declaración aunque no estés obligado.</p>
<h2>¿Y en 2027?</h2>
<p>El salario mínimo sube en 2027 y se han anunciado cambios en esta deducción y en las retenciones. Actualizaremos esta guía y la <a href="/calculadora-sueldo-neto.html">calculadora</a> cuando estén publicados.</p>
{YT}
{cta("Si Hacienda te devuelve dinero, que no desaparezca: apártalo en una hucha de DineroVa.", "guia-deduccion-salario-minimo-2026")}"""
faqs = [("¿Quién puede aplicarse la deducción de 590,89 €?", "Quien tenga rendimientos íntegros del trabajo de hasta 17.094 € al año. Entre 17.094 € y 20.048,45 € la deducción es menor, y desde ahí desaparece."),
        ("¿Cuándo se cobra la deducción del salario mínimo?", "Al hacer la declaración de la renta de 2026, en 2027. Durante 2026 la nómina sigue teniendo retención de IRPF.")]
pages.append(("guia-deduccion-salario-minimo-2026.html", page("guia-deduccion-salario-minimo-2026.html",
    "Deducción de 590,89 € en el IRPF para sueldos bajos (2026) | DineroVa",
    "Quién puede aplicarse la deducción de hasta 590,89 € del IRPF en 2026, cuánto sale según tu sueldo y cuándo se nota (en la renta, no en la nómina).",
    "Deducción de 590,89 € para sueldos bajos en 2026", "La rebaja del IRPF que deja a cero a quien cobra el salario mínimo, explicada con ejemplos.",
    body, [("Guías", "/guias.html")], faqs)))

# ---------- Páginas de la app ----------
APP_FAQ = [("¿DineroVa se conecta a mi banco?", "No. No pide claves ni acceso a tus cuentas o tarjetas. Apuntas los gastos con una foto del ticket o a mano."),
           ("¿Dónde se guardan mis datos?", "Solo en tu móvil, en una base de datos cifrada. No hay servidores propios ni nube. Para cambiar de móvil puedes hacer una copia de seguridad cifrada con tu contraseña."),
           ("¿Cuánto cuesta?", "Los primeros 30 días son gratis, con todas las funciones y sin tarjeta. Después, 1,99 € al mes o 14,99 € al año. Sin anuncios. De momento, solo para Android.")]
body = f"""<h2>Por qué no conectar el banco</h2>
<p>Muchas apps de finanzas te piden las claves del banco para leer tus movimientos. Es cómodo, pero tus datos pasan por servidores de terceros. DineroVa funciona al revés:</p>
<ul><li><strong>Tu banco no se entera:</strong> no das claves ni conectas cuentas.</li>
<li><strong>Tus datos no salen del móvil:</strong> todo se guarda cifrado en tu teléfono, sin nube ni anuncios.</li>
<li><strong>Funciona sin internet</strong>, también el escaneo de tickets: el texto se lee en el propio móvil.</li></ul>
<h2>Entonces, ¿cómo se apuntan los gastos?</h2>
<ul><li><strong>Con una foto del ticket:</strong> la app lee el importe, separa el IVA cuando aparece y sugiere la categoría.</li>
<li><strong>A mano, en dos toques</strong>, para lo que no tiene ticket.</li>
<li><strong>Automáticos:</strong> nómina, alquiler y suscripciones se registran una vez y se repiten cada mes.</li></ul>
<p>Apuntar tú los gastos tiene una ventaja que no da la conexión automática: te das cuenta de en qué se va el dinero en el momento de gastarlo.</p>
<h2>Qué más hace</h2>
<ul><li>Presupuesto mensual por categoría, con aviso cuando te acercas al límite.</li>
<li>Huchas de ahorro para viajes o imprevistos.</li>
<li>Resúmenes semanales, mensuales y anuales, con una estimación orientativa de IVA e IRPF.</li>
<li>Bloqueo con huella o PIN.</li></ul>
<p>Si quieres empezar por los números, prueba las <a href="/herramientas.html">calculadoras gratis</a>: sueldo neto, presupuesto 50/30/20, fondo de emergencia e IVA.</p>
{cta("Pruébala 30 días gratis, sin tarjeta y sin conectar nada.", "app-control-gastos-sin-banco")}"""
pages.append(("app-control-gastos-sin-banco.html", page("app-control-gastos-sin-banco.html",
    "App de control de gastos sin conectar el banco | DineroVa",
    "DineroVa es una app de control de gastos que no pide las claves de tu banco: apuntas con una foto del ticket y tus datos se quedan cifrados en tu móvil.",
    "App de control de gastos sin conectar el banco", "Controla en qué se va tu dinero sin dar tus claves a nadie y sin que tus datos salgan del móvil.",
    body, [], APP_FAQ, og_type="website")))

body = f"""<h2>Cómo funciona</h2>
<ol><li><strong>Haces una foto al ticket</strong> del súper, la gasolinera o cualquier comercio.</li>
<li><strong>DineroVa lee el texto en el propio móvil</strong> (sin internet): el comercio, la fecha y el total.</li>
<li><strong>Separa el IVA</strong> cuando aparece en el ticket y te sugiere la categoría.</li>
<li>Lo revisas, lo guardas y <strong>ves al momento cuánto te queda</strong> este mes y en cada categoría.</li></ol>
<h2>Pensada para tickets de aquí</h2>
<p>Está hecha para los tickets españoles: supermercados, gasolineras y comercios, con sus tipos de IVA (21, 10 y 4 %). Si quieres comprobar alguno a mano, tienes la <a href="/calculadora-iva.html">calculadora de IVA</a>.</p>
<h2>Y la foto, ¿adónde va?</h2>
<p>A ningún sitio. El reconocimiento del texto se hace en tu teléfono y todo se guarda cifrado en él. No hay nube ni servidores propios, y DineroVa no se conecta a tu banco.</p>
<h2>Por qué escanear tickets ayuda a ahorrar</h2>
<p>Los gastos pequeños (el café, la compra rápida, la gasolina) son los que más se escapan. Apuntarlos al momento con una foto cuesta segundos y, a final de mes, ves exactamente a dónde se fueron. Combínalo con un <a href="/presupuesto-50-30-20.html">presupuesto 50/30/20</a> para saber cuánto puedes gastar en cada cosa.</p>
{cta("Haz la primera foto hoy: 30 días gratis, sin tarjeta.", "app-escanear-tickets")}"""
pages.append(("app-escanear-tickets.html", page("app-escanear-tickets.html",
    "App para escanear tickets y controlar tus gastos | DineroVa",
    "Haz una foto al ticket y DineroVa lee el importe, separa el IVA y lo clasifica. Funciona sin internet y sin conectar tu banco. 30 días gratis.",
    "App para escanear tickets y controlar tus gastos", "Una foto al ticket y DineroVa hace las cuentas: importe, IVA y categoría, sin salir de tu móvil.",
    body, [], APP_FAQ, og_type="website")))

body = f"""<p>Hay tres formas de llevar las cuentas. Ninguna es perfecta: depende de qué te importa más.</p>
<div class="table-wrap"><table><thead><tr><th></th><th>Conectar el banco</th><th>Hoja de cálculo o libreta</th><th>Escanear tickets</th></tr></thead><tbody>
<tr><td>Esfuerzo</td><td>Casi ninguno</td><td>Alto: todo a mano</td><td>Bajo: una foto</td></tr>
<tr><td>Privacidad</td><td>Das tus claves y tus movimientos pasan por terceros</td><td>Total</td><td>Total si la app guarda todo en el móvil</td></tr>
<tr><td>Detalle</td><td>Ves el comercio, no lo que compraste</td><td>El que tú apuntes</td><td>Ticket a ticket, con el IVA</td></tr>
<tr><td>Efectivo</td><td>No lo ve</td><td>Sí</td><td>Sí</td></tr>
<tr><td>Te hace consciente del gasto</td><td>Poco: todo llega solo</td><td>Mucho</td><td>Mucho</td></tr></tbody></table></div>
<h2>Conectar el banco</h2>
<p>Lo mejor es la comodidad: los movimientos aparecen solos. A cambio, tienes que autorizar a la app a leer tus cuentas y tus datos se guardan fuera de tu móvil. Además, como no tienes que hacer nada, es fácil no mirar nunca.</p>
<h2>Hoja de cálculo o libreta</h2>
<p>Gratis, privada y la puedes organizar a tu manera. El problema es la constancia: apuntar cada gasto a mano cansa, y casi todo el mundo lo deja en unas semanas. Si quieres empezar así, nuestra <a href="/presupuesto-50-30-20.html">calculadora 50/30/20</a> te da el reparto.</p>
<h2>Escanear tickets</h2>
<p>Es el punto medio: apuntas tú, pero en segundos. Es la forma que usa <a href="/app-escanear-tickets.html">DineroVa</a>: una foto al ticket, el texto se lee en el móvil y todo se queda cifrado en él, sin banco ni nube.</p>
<h2>Entonces, ¿cuál?</h2>
<ul><li>Si quieres cero esfuerzo y no te importa compartir tus datos bancarios: conectar el banco.</li>
<li>Si te gusta tener el control total y eres constante: hoja de cálculo.</li>
<li>Si quieres privacidad y detalle sin pasarte el día apuntando: escanear tickets.</li></ul>
{cta("¿Te encaja escanear tickets? Prueba DineroVa 30 días gratis.", "como-llevar-las-cuentas")}"""
pages.append(("como-llevar-las-cuentas.html", page("como-llevar-las-cuentas.html",
    "Cómo llevar las cuentas: banco conectado, Excel o escanear tickets | DineroVa",
    "Comparamos las tres formas de controlar tus gastos: conectar el banco a una app, una hoja de cálculo o escanear tickets. Ventajas e inconvenientes de cada una.",
    "Cómo llevar las cuentas de casa: tres formas comparadas", "Banco conectado, hoja de cálculo o escanear tickets: ventajas e inconvenientes para que elijas la tuya.",
    body, [("Guías", "/guias.html")], [])))

# ---------- Índice de guías ----------
def link(href, t, s):
    return f'<li><a href="{href}">{t}<small>{s}</small></a></li>'
body = ('<h2>Nómina e impuestos</h2><ul class="links">' +
        link("/sueldos-netos-2026.html", "Tabla de sueldos netos 2026", "De bruto a neto, de 1.200 a 60.000 €") +
        link("/guia-tramos-irpf-2026.html", "Tramos del IRPF 2026", "Con un ejemplo paso a paso") +
        link("/guia-12-o-14-pagas.html", "¿12 o 14 pagas?", "Qué cambia y qué no") +
        link("/guia-deduccion-salario-minimo-2026.html", "Deducción de 590,89 €", "Para sueldos bajos en 2026") +
        '</ul><h2>Ahorro y gastos</h2><ul class="links">' +
        link("/como-llevar-las-cuentas.html", "Cómo llevar las cuentas", "Banco, Excel o tickets") +
        link("/app-control-gastos-sin-banco.html", "Control de gastos sin banco", "Sin dar tus claves") +
        link("/app-escanear-tickets.html", "Escanear tickets", "Una foto y listo") +
        '</ul><h2>Calculadoras</h2><ul class="links">' +
        link("/calculadora-sueldo-neto.html", "Sueldo neto 2026", "Con tu sueldo exacto") +
        link("/presupuesto-50-30-20.html", "Presupuesto 50/30/20", "Reparte tu sueldo") +
        link("/fondo-de-emergencia.html", "Fondo de emergencia", "Cuánto y cuándo") +
        link("/calculadora-iva.html", "Calculadora de IVA", "21, 10 y 4 %") + "</ul>" + YT)
pages.append(("guias.html", page("guias.html", "Guías de nómina, impuestos y ahorro | DineroVa",
    "Guías claras sobre tu nómina, el IRPF y el ahorro en España: sueldos netos 2026, tramos del IRPF, pagas extra y cómo llevar las cuentas.",
    "Guías de nómina, impuestos y ahorro", "Lo que nadie te explica de tu nómina, contado claro y con números de 2026.",
    body, [], [], og_type="website")))

for slug, html in pages:
    write(slug, html)
print(len(pages), "páginas")
