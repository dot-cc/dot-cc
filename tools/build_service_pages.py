#!/usr/bin/env python3
"""Build the service pages: one page per thing buyers search for, in English and (where buyers search in it) Arabic.

Content: tools/service_content.py. Frame: tools/site_frame.py. Also updates sitemap.xml and llms.txt between markers.

Prices show only when tools/service_prices.py exists. It is private (amer-os) until Amer publishes the prices, because this
repository is public. Without it the price page and price tables are left out and nothing links to them.

Run: python3 tools/build_service_pages.py && python3 tools/apply_look.py
"""
import html, json, os, re, shutil
import site_frame as f

TODAY = "2026-12-21"

import service_content as c
SHOW_PRICES = c.service_prices is not None
if not SHOW_PRICES:
    f.HELD.add("ai-training-cost-saudi-arabia")


def block(lang, b):
    k, v = b[0], b[1:]
    if k == "price": return "\n".join(block(lang, x) for x in v[0]) if SHOW_PRICES else ""
    if k == "noprice": return "" if SHOW_PRICES else "\n".join(block(lang, x) for x in v[0])
    if k in ("h2", "h3", "p"): return f"<{k}>{v[0]}</{k}>"
    if k == "note": return f'<p class="note">{v[0]}</p>'
    if k == "ul": return "<ul>\n" + "\n".join(f"<li>{x}</li>" for x in v[0]) + "\n</ul>"
    if k == "ol": return "<ol>\n" + "\n".join(f"<li><b>{a}</b> {t}</li>" for a, t in v[0]) + "\n</ol>"
    if k == "facts": return '<div class="facts">' + "".join(f"<div><b>{a}</b><span>{t}</span></div>" for a, t in v[0]) + "</div>"
    if k == "tbl":
        return ('<div class="tbl"><table><thead><tr>' + "".join(f'<th scope="col">{x}</th>' for x in v[0]) + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(f'<td data-h="{html.escape(h, quote=True)}">{x}</td>' for h, x in zip(v[0], r)) + "</tr>" for r in v[1]) + "</tbody></table></div>")
    if k == "ask": return f.ask(lang, v[0], v[1])
    if k == "work":
        return '</div><div class="work">' + "".join(
            f'<a href="{u}" target="_blank" rel="noopener"><img src="/assets/work/{i}.jpg" width="700" height="394" loading="lazy" alt="{a}"><b>{n}</b><span>{t}</span></a>'
            for i, n, t, a, u in v[0]) + '</div><div class="col">'
    if k == "faq": return "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q, a in faq_rows(v[0]))
    raise ValueError(k)


def faq_rows(rows):
    return [r[:2] for r in rows if len(r) == 2 or r[2] == SHOW_PRICES]


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def page(lang, slug, p, has_other):
    t, u = f.T[lang], f.url(lang, slug)
    other = "ar" if lang == "en" else "en"
    title, desc = p["title"], p["desc"]
    assert len(title) <= 66, (slug, lang, len(title)); assert 70 <= len(desc) <= 165, (slug, lang, len(desc))
    alt = "" if not has_other else (f'<link rel="alternate" hreflang="en" href="{f.url("en", slug)}">\n<link rel="alternate" hreflang="ar" href="{f.url("ar", slug)}">\n'
                                    f'<link rel="alternate" hreflang="x-default" href="{f.url("en", slug)}">\n')
    studio = p["studio"]; name = {"tech": "dot. tech studio", "creative": "dot. creative studio"}[studio]
    img = f'{f.DOMAIN}/og/{"creative" if studio == "creative" else "tech"}-studio.png'
    faq = [r for b in p["body"] if b[0] == "faq" for r in faq_rows(b[1])]
    org = {"@type": "Organization", "@id": f"{f.DOMAIN}/#org", "name": "dot.", "url": f.DOMAIN + "/"}
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": plain(p["h1"]), "serviceType": p["type"], "description": desc, "url": u,
           "inLanguage": lang, "provider": {"@type": "Organization", "name": name, "url": f.url(lang, "creative-studio" if studio == "creative" else "tech-studio"), "parentOrganization": org},
           "areaServed": [{"@type": "City", "name": "Riyadh"}, {"@type": "Country", "name": "Saudi Arabia"}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
           "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "dot.", "item": f.url(lang)},
              {"@type": "ListItem", "position": 2, "name": plain(p["h1"]), "item": u}]}]
    q = lambda s: html.escape(s, quote=True)
    long = " long" if len(p["h1"]) > 52 else ""
    return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{q(title)}</title>
<meta name="description" content="{q(desc)}">
<link rel="canonical" href="{u}">
<meta name="robots" content="index, follow">
{alt}<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-5KTNW8VJXT"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-5KTNW8VJXT');
</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="dot.">
<meta property="og:title" content="{q(title)}">
<meta property="og:description" content="{q(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{f.DOMAIN}/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{f.DOMAIN}/apple-touch-icon.png">
{chr(10).join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)}
{f.head_assets(lang)}
</head>
<body data-studio="{studio}" data-page="/{'ar/' if lang == 'ar' else ''}{slug}/">
{f.header(lang, f.url(other, slug) if has_other else None)}
<main>
<section class="hero{long}"><div class="in">
<p class="kicker">{p["kicker"]}</p>
<h1>{p["h1"]}</h1>
<p class="answer">{p["answer"]}</p>
<div class="acts">{f.book_btn(lang, "hero")}<a class="btn line" href="#talk">{t["write"]}</a></div>
</div></section>
<div class="body"><div class="in"><div class="col">
{chr(10).join(filter(None, (block(lang, b) for b in p["body"])))}
</div></div></div>
{f.end(lang, f.form(lang, ("ar-" if lang == "ar" else "") + slug, name))}
</main>
{f.footer(lang)}
</body>
</html>
'''


def main():
    rows, llms = [], []
    for slug, langs in c.PAGES.items():
        for lang, p in langs.items():
            d = os.path.join(f.ROOT, "public", "ar" if lang == "ar" else "", slug)
            if slug in f.HELD:
                if os.path.isdir(d): shutil.rmtree(d)
                continue
            os.makedirs(d, exist_ok=True)
            out = page(lang, slug, p, len(langs) > 1)
            i = out.index("<main>"); j = out.index('<div class="leadform">')
            out = out[:i] + re.sub(r"(?<=[A-Za-z])'(?=[a-z])", "\u2019", out[i:j]) + out[j:]
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
            rows.append(f"  <url><loc>{f.url(lang, slug)}</loc><lastmod>{TODAY}</lastmod></url>")
            llms.append(f"- [{plain(p['h1'])}]({f.url(lang, slug)}): {plain(p['desc'])}")
    p = os.path.join(f.ROOT, "public", "sitemap.xml"); s = open(p, encoding="utf-8").read()
    s = re.sub(r"  <!-- services:start -->.*?<!-- services:end -->\n", "", s, flags=re.S)
    s = s.replace("</urlset>", "  <!-- services:start -->\n" + "\n".join(rows) + "\n  <!-- services:end -->\n</urlset>")
    open(p, "w", encoding="utf-8").write(s)
    p = os.path.join(f.ROOT, "public", "llms.txt"); s = open(p, encoding="utf-8").read()
    s = re.sub(r"## Services\n.*?(?=\n## )", "", s, flags=re.S)
    s = s.replace("## Client work, one question per page", "## Services\n\n" + "\n".join(llms) + "\n\n## Client work, one question per page", 1)
    open(p, "w", encoding="utf-8").write(re.sub(r"\n{3,}", "\n\n", s))
    print(f"built {len(rows)} service pages; prices {'shown' if SHOW_PRICES else 'held back'}")


if __name__ == "__main__":
    main()
