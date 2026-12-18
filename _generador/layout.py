"""Plantilla común de las páginas nuevas de dinerova.vblapps.com (misma cabecera, pie y scripts que la web)."""
import json, re, html as H

import os
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://dinerova.vblapps.com/"

_src = open(f"{REPO}/calculadora-sueldo-neto.html", encoding="utf-8").read()
HEADER = re.search(r'<a class="skip".*?</header>', _src, re.S).group(0).replace(' aria-current="page"', "")
FOOTER = re.search(r'<footer class="foot">.*?</footer>', _src, re.S).group(0)
FOOTER = FOOTER.replace(
    '<li><a href="/calculadora-iva.html">Calculadora de IVA</a></li>',
    '<li><a href="/calculadora-iva.html">Calculadora de IVA</a></li>\n        <li><a href="/sueldos-netos-2026.html">Tabla de sueldos netos 2026</a></li>\n        <li><a href="/guias.html">Guías de nómina y ahorro</a></li>')
SCRIPTS = re.search(r'<script src="/assets/js/site.js.*?</body>', _src, re.S).group(0)

PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M4.6 2.3c-.4.3-.6.8-.6 1.4v16.6c0 .6.2 1.1.6 1.4l9.3-9.7-9.3-9.7z"/><path d="M17.3 8.6 6.5 2.4l8.6 8.9 2.2-2.7zM15.1 12.7l-8.6 8.9 10.8-6.2-2.2-2.7zM20.6 10.6l-2.4-1.4-2.5 2.8 2.5 2.8 2.4-1.4c.9-.6.9-2.2 0-2.8z"/></svg>'


def play_url(campaign):
    return ("https://play.google.com/store/apps/details?id=com.dinerova.app.dinerova&amp;referrer="
            f"utm_source%3Dweb%26utm_medium%3Dlanding%26utm_campaign%3D{campaign}")


def cta(text, campaign):
    return (f'<div class="cta-band"><p>{text}</p><a class="btn btn-play " href="{play_url(campaign)}" data-play rel="noopener">'
            f'{PLAY_SVG}<span><small>Disponible en</small>Google Play</span></a></div>')


def faq_html(faqs):
    items = "\n".join(f"<details><summary>{H.escape(q)}</summary><p>{a}</p></details>" for q, a in faqs)
    return f'<section class="section" id="preguntas"><div class="wrap"><div class="section-head"><h2>Preguntas frecuentes</h2></div><div class="faq">{items}</div></div></section>'


def strip_tags(s):
    return H.unescape(re.sub(r"<[^>]+>", "", s))


def page(slug, title, desc, h1, lead, body, crumbs, faqs=(), extra_ld=(), og_type="article"):
    url = BASE + slug
    campaign = slug.replace(".html", "")
    footer = FOOTER.replace("utm_campaign%3Dcalculadora-sueldo-neto", f"utm_campaign%3D{campaign}")
    crumb_items = [{"@type": "ListItem", "position": 1, "name": "Inicio", "item": BASE}]
    crumb_html = ['<a href="/">Inicio</a>']
    for i, (name, href) in enumerate(crumbs, start=2):
        crumb_items.append({"@type": "ListItem", "position": i, "name": name, "item": BASE + href.lstrip("/")})
        crumb_html.append(f'<a href="{href}">{H.escape(name)}</a>')
    crumb_items.append({"@type": "ListItem", "position": len(crumb_items) + 1, "name": strip_tags(h1), "item": url})
    lds = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumb_items}]
    if faqs:
        lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]})
    lds += list(extra_ld)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    t, d = H.escape(title), H.escape(desc)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#F7F0E4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1C1712" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="DineroVa">
<meta property="og:locale" content="es_ES">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:image" content="{BASE}assets/og/dinerova-og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{BASE}assets/og/dinerova-og.png">
<meta name="google-play-app" content="app-id=com.dinerova.app.dinerova">
<link rel="stylesheet" href="/assets/fonts/fonts.css?v=20261218">
<link rel="stylesheet" href="/assets/css/site.css?v=20261112">
<link rel="stylesheet" href="/assets/css/extra.css?v=20261218">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{ld}
</head>
<body>
{HEADER}

<main id="main">
<section class="tool-hero"><div class="wrap">
  <p class="crumbs">{" / ".join(crumb_html)} / {strip_tags(h1)}</p>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
</div></section>
<section><div class="wrap prose">
{body}
</div></section>
{faq_html(faqs) if faqs else ""}
</main>
{footer}
{SCRIPTS}
</html>
"""


def write(slug, content):
    head, body = content.split("<body>", 1)
    body = re.sub(r"(\d) €", "\\1\u00a0€", body)
    open(f"{REPO}/{slug}", "w", encoding="utf-8").write(head + "<body>" + body)
