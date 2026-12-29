#!/usr/bin/env python3
"""Build the About and Terms of use pages (English and Arabic), and refresh the homepage's structured data.

Words: tools/info_content.py. Frame and company details: tools/site_frame.py. Also updates sitemap.xml and llms.txt.

Run: python3 tools/build_info_pages.py && python3 tools/build_agent_files.py
"""
import html, json, os, re
import build_service_pages as svc   # sets site_frame.HELD, so held pages are never linked
import service_content
import site_frame as f
from info_content import PAGES

TODAY = "2026-12-30"
PUB = os.path.join(f.ROOT, "public")
SITE = {"@type": "WebSite", "@id": f"{f.DOMAIN}/#site", "name": "dot.", "url": f"{f.DOMAIN}/"}
q = lambda s: html.escape(s, quote=True)
script = lambda x: '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **x}, ensure_ascii=False) + "</script>"


def read(p): return open(os.path.join(PUB, p), encoding="utf-8").read()
def write(p, s):
    p = os.path.join(PUB, p); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)


def page(lang, slug, p):
    u = f.url(lang, slug); about = slug == "about"
    assert len(p["title"]) <= 66 and 60 <= len(p["desc"]) <= 165, (slug, lang, len(p["title"]), len(p["desc"]))
    ld = [{"@type": p["type"], "@id": f"{u}#page", "name": p["title"], "description": p["desc"], "url": u, "inLanguage": lang, "dateModified": TODAY,
           "isPartOf": SITE, **({"mainEntity": f.ORG} if about else {"publisher": {"@id": f"{f.DOMAIN}/#org"}})},
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "dot.", "item": f.url(lang)},
              {"@type": "ListItem", "position": 2, "name": f.T[lang]["about"] if about else p["h1"], "item": u}]}]
    acts = f'<div class="acts">{f.book_btn(lang, "hero")}<a class="btn line" href="#talk">{f.T[lang]["write"]}</a></div>\n' if about else ""
    end = f.end(lang, f.form(lang, ("ar-" if lang == "ar" else "") + slug, "dot.")) + "\n" if about else ""
    out = f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{q(p["title"])}</title>
<meta name="description" content="{q(p["desc"])}">
<link rel="canonical" href="{u}">
<meta name="robots" content="index, follow">
<link rel="alternate" hreflang="en" href="{f.url("en", slug)}">
<link rel="alternate" hreflang="ar" href="{f.url("ar", slug)}">
<link rel="alternate" hreflang="x-default" href="{f.url("en", slug)}">
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-5KTNW8VJXT"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-5KTNW8VJXT');
</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="dot.">
<meta property="og:title" content="{q(p["title"])}">
<meta property="og:description" content="{q(p["desc"])}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{f.DOMAIN}/og/dot.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{f.DOMAIN}/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{f.DOMAIN}/apple-touch-icon.png">
{chr(10).join(map(script, ld))}
{f.head_assets(lang)}
</head>
<body data-studio="group" data-page="/{'ar/' if lang == 'ar' else ''}{slug}/">
{f.header(lang, f.url("ar" if lang == "en" else "en", slug))}
<main>
<section class="hero{' long' if len(p["h1"]) > 52 else ''}"><div class="in">
<p class="kicker">{p["kicker"]}</p>
<h1>{p["h1"]}</h1>
<p class="answer">{p["answer"]}</p>
{acts}</div></section>
<div class="body"><div class="in"><div class="col">
{p["body"]}
</div></div></div>
{end}</main>
{f.footer(lang)}
</body>
</html>
'''
    return curly(out)


def curly(out):
    """Real apostrophes in the visible words, never inside the form or its script."""
    i = out.index("<main>"); j = out.find('<div class="leadform">', i)
    if j < 0: j = out.index("</main>")
    return out[:i] + re.sub(r"(?<=[A-Za-z])'(?=[a-z])", "\u2019", out[i:j]) + out[j:]


def services():
    """What dot. sells, for the homepage: the three studios, the one-to-one session and each English service page."""
    dep = {n: {"@type": "Organization", "name": f"dot. {n}", "url": f"{f.DOMAIN}/{s}/", "parentOrganization": {"@id": f"{f.DOMAIN}/#org"}}
           for n, s in (("creative studio", "creative-studio"), ("tech studio", "tech-studio"), ("creative consultancy", "creative-consultancy"))}
    rows = [("Brand strategy, identity and campaigns", "Branding and advertising", "creative-studio", "creative studio"),
            ("AI, business systems and data", "Business technology", "tech-studio", "tech studio"),
            ("Business and brand consulting", "Business consulting", "creative-consultancy", "creative consultancy"),
            ("Private AI training for executives", "AI training", "ai-enablement", "tech studio")]
    for slug, langs in service_content.PAGES.items():
        if slug in f.HELD or slug.startswith("brand-identity-cost"): continue
        p = langs["en"]; rows.append((dict(f.FOOT["en"])[slug], p["type"], slug, "creative studio" if p["studio"] == "creative" else "tech studio"))
    return [{"@type": "Offer", "itemOffered": {
        "@type": "Service", "@id": f"{f.DOMAIN}/{s}/#service", "name": n, "serviceType": t, "url": f"{f.DOMAIN}/{s}/",
        "description": html.unescape(re.search(r'name="description" content="([^"]*)', read(f"{s}/index.html")).group(1)),
        "provider": dep[d], "areaServed": {"@type": "Country", "name": "Saudi Arabia"}}} for n, t, s, d in rows]


def homepage():
    s = read("index.html")
    title = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1)); desc = html.unescape(re.search(r'name="description" content="([^"]*)', s).group(1))
    ld = [{**f.ORG, "hasOfferCatalog": {"@id": f"{f.DOMAIN}/#services"}},
          {**SITE, "inLanguage": ["en", "ar"], "publisher": {"@id": f"{f.DOMAIN}/#org"}},
          {"@type": "WebPage", "@id": f"{f.DOMAIN}/#page", "url": f"{f.DOMAIN}/", "name": title, "description": desc, "inLanguage": "en", "dateModified": TODAY,
           "isPartOf": {"@id": f"{f.DOMAIN}/#site"}, "about": {"@id": f"{f.DOMAIN}/#org"}, "primaryImageOfPage": f"{f.DOMAIN}/og/dot.png"},
          {"@type": "OfferCatalog", "@id": f"{f.DOMAIN}/#services", "name": "What dot. does", "itemListElement": services()}]
    block = "<!-- schema:start -->\n" + "\n".join(map(script, ld)) + "\n<!-- schema:end -->"
    if "<!-- schema:start -->" in s:
        s = re.sub(r"<!-- schema:start -->.*?<!-- schema:end -->", lambda _: block, s, flags=re.S)
    else:
        old = re.findall(r'<script type="application/ld\+json">.*?</script>', s, re.S); assert len(old) == 2
        s = s.replace(old[0], block, 1).replace("\n" + old[1], "", 1)
    write("index.html", s)


def main():
    rows, llms = [], []
    for slug, langs in PAGES.items():
        for lang, p in langs.items():
            write(f"{'ar/' if lang == 'ar' else ''}{slug}/index.html", page(lang, slug, p))
            rows.append(f"  <url><loc>{f.url(lang, slug)}</loc><lastmod>{TODAY}</lastmod></url>")
        en, ar = f.url("en", slug), f.url("ar", slug)
        llms.append(f"- [{'About dot.' if slug == 'about' else 'Terms of use'}]({en}) / [Arabic]({ar}): {langs['en']['desc']}")
    s = read("sitemap.xml")
    s = re.sub(r"  <!-- info:start -->.*?<!-- info:end -->\n", "", s, flags=re.S)
    write("sitemap.xml", s.replace("</urlset>", "  <!-- info:start -->\n" + "\n".join(rows) + "\n  <!-- info:end -->\n</urlset>"))
    s = read("llms.txt")
    s = re.sub(r"## About and terms\n.*?(?=\n## )", "", s, flags=re.S)
    write("llms.txt", re.sub(r"\n{3,}", "\n\n", s.replace("## Pricing\n", "## About and terms\n\n" + "\n".join(llms) + "\n\n## Pricing\n", 1)))
    homepage()
    print(f"built {len(rows)} info pages, homepage data refreshed")


if __name__ == "__main__":
    main()
