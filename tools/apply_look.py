#!/usr/bin/env python3
"""Put the dot. look and the lead path on the text pages (studio pages, results, case pages, contact, /ar/).

First run on a page: replaces its plain styling with public/assets/site.css, builds the first screen from its own
title and answer, moves its form into the closing section and drops the "text version" banner.
Later runs: refresh only the header and footer. Replaces add_interactive_handoff.py, which is retired.

Run: python3 tools/apply_look.py
"""
import glob, html, os, re
import build_service_pages as svc   # sets site_frame.HELD, so held pages are never linked
import site_frame as f

SHORT = {  # English case titles, drafted 2026-11-22 (amer-os projects/dot/output/content/case-pages)
    "automate-motor-claims": "Automating motor claims with Najm and Yaqeen",
    "claim-status-phone-line": "A self-service claim status line that cuts call load",
    "find-factory-bottleneck": "Finding the real bottleneck across six factories",
    "fix-insurance-oracle-integration": "Fixing an insurance core to Oracle EBS integration",
    "independent-hospital-financial-audit": "A hospital audit that recovers unbilled amounts",
    "merge-three-insurance-databases": "Merging three insurance databases into one",
    "migrate-legacy-insurance-system": "Migrating a legacy insurance system without vendor access",
    "motor-fraud-rules": "Detecting motor fraud with a rules-based process",
    "payments-licensing-architecture": "Preparing a payments architecture for a SAMA licence",
    "payroll-report-18-hours-to-16-seconds": "Payroll for 10,000 staff: 18 hours to 16 seconds",
    "rating-engine-rank-one": "A rating engine sped up to rank first on SAMA's aggregator",
    "reconcile-300-million-sar": "Reconciling a SAR 300 million mismatch in seconds",
    "rescue-failing-budgeting-go-live": "Rescuing a failing Hyperion budgeting go-live",
    "speed-up-mass-policy-uploads": "Why mass policy uploads are slow, and the fix",
    "ten-years-of-claims-in-a-weekend": "Ten years of claims sent to the regulator in a weekend",
    "upload-750000-policies-in-a-day": "Uploading 750,000 motor policies in one day",
    "vendor-cannot-deliver-integrations": "When a vendor cannot deliver enterprise integrations",
}
SOURCE = {  # the same statement the tech studio page already carries, now on every case page
    "en": "This result comes from our technology lead's work inside Saudi companies before dot. tech studio. No client is named without written agreement.",
    "ar": "هذه النتيجة من عمل قائدنا التقني داخل شركات سعودية قبل تأسيس dot. tech studio. لا نذكر اسم أي عميل دون موافقة مكتوبة.",
}
CASE_ASK = {
    "en": ("Facing something similar?", "Tell us what the system is, what has already been tried and when you need it. We will say plainly whether it can be done and what we would check first."),
    "ar": ("لديك مشكلة مشابهة؟", "أخبرنا ما النظام، وما الذي جُرّب من قبل، ومتى تحتاجه. سنقول لك بوضوح هل يمكن حلها وما أول ما سنتحقق منه."),
}


def pages():
    for p in sorted(glob.glob(os.path.join(f.ROOT, "public", "**", "index.html"), recursive=True)):
        s = open(p, encoding="utf-8", errors="ignore").read()
        if 'id="handoff-btn"' in s or "<!-- frame:header -->" in s or p.endswith("case-studies/index.html"):
            yield p, s


def studio_of(rel):
    if "creative-studio" in rel: return "creative"
    if "creative-consultancy" in rel: return "consultancy"
    if rel in ("", "ar", "contact", "ar/contact"): return "group"
    return "tech"


INDEX_TITLE = {"en": "17 client results: insurance, payments, factories | dot.", "ar": "17 نتيجة لعملاء في التأمين والمدفوعات والمصانع | dot."}


def dedupe(m):
    """Drop h3+p blocks that repeat word for word, and paragraphs that only make sense inside the interactive site."""
    seen = set()
    def once(x):
        if x.group(0).strip() in seen: return ""
        seen.add(x.group(0).strip()); return x.group(0)
    m = re.sub(r"<h3>[^<]*</h3>\s*<p>[^\n]*</p>\n?", once, m)
    return m


def first_run(rel, s):
    lang = "ar" if rel.split("/")[0] == "ar" else "en"
    case = re.search(r"case-studies/([a-z0-9-]+)$", rel)
    m = re.search(r"<main>(.*?)</main>", s, re.S).group(1)
    lead = re.search(r'<div class="leadform">.*?</script>\s*</div>', m, re.S)
    form = lead.group(0) if lead else f.form(lang, rel.replace("/", "-") or "home", "dot.")
    if lead: m = m.replace(lead.group(0), "")
    m = re.sub(r'<a class="cta".*?</a>\s*', "", m, flags=re.S)
    h1 = re.search(r"<h1>(.*?)</h1>\s*", m, re.S); m = m.replace(h1.group(0), "", 1); title = h1.group(1)
    m = re.sub(r"^\s*<ul>.*?</ul>\s*", "", m, count=1, flags=re.S) if not case and "studio" in rel else m   # leftover menu
    hero = []
    for pat in (r'\s*<p class="kicker">(.*?)</p>\s*', r'\s*<p class="lead">(.*?)</p>\s*'):
        k = re.match(pat, m, re.S)
        if k:
            m = m[k.end():]
            if html.unescape(k.group(1)).strip() != html.unescape(title).strip():
                hero.append(("kicker" if "kicker" in pat else "answer", k.group(1)))
    if case:
        k = re.match(r"\s*<h2>[^<]*</h2>\s*<p>(.*?)</p>\s*", m, re.S)     # "The short answer"
        hero.append(("answer", k.group(1))); m = m[k.end():]
        q, a = CASE_ASK[lang]
        i = m.rindex("<h2>")
        m = m[:i] + f'<p class="note">{SOURCE[lang]}</p>\n' + f.ask(lang, q, a) + "\n" + m[i:]
    elif not any(c == "answer" for c, _ in hero):
        k = re.match(r"\s*<p>(.*?)</p>\s*", m, re.S)
        if k: hero.append(("answer", k.group(1))); m = m[k.end():]
    m = dedupe(m)
    kick = "".join(f'<p class="kicker">{x}</p>\n' for c, x in hero if c == "kicker")
    ans = "".join(f'<p class="answer">{x}</p>\n' for c, x in hero if c == "answer")
    long = " long" if len(html.unescape(title)) > 52 else ""
    top = (f'<section class="hero{long}"><div class="in">\n{kick}<h1>{title}</h1>\n{ans}<div class="acts">{f.book_btn(lang, "hero")}'
           f'<a class="btn line" href="#talk">{f.T[lang]["write"]}</a></div>\n</div></section>')
    o = re.search(rf'hreflang="{"ar" if lang == "en" else "en"}" href="([^"]+)"', s)
    head = s[:s.index("<style>")] + f.head_assets(lang) + "\n</head>\n"
    if case:
        t = SHORT[case.group(1)] if lang == "en" else html.unescape(title)
        t = html.escape(f"{t} | dot.", quote=True)
        head = re.sub(r"<title>.*?</title>", lambda _: f"<title>{t}</title>", head, flags=re.S)
        head = re.sub(r'(<meta (?:property="og|name="twitter):title" content=")[^"]*', lambda x: x.group(1) + t, head)
        head = head.replace("A real dot. tech studio engagement,", "From our technology lead's work in the").replace(" sector, Saudi Arabia.", " sector in Saudi Arabia.")
    if rel.endswith("case-studies"):
        head = re.sub(r"<title>.*?</title>", f"<title>{INDEX_TITLE[lang]}</title>", head, flags=re.S)
    return (f'{head}<body data-studio="{studio_of(rel)}" data-page="/{rel + "/" if rel else ""}">\n{f.header(lang, o and o.group(1))}\n<main>\n{top}\n'
            f'<div class="body"><div class="in"><div class="col">\n{m.strip()}\n</div></div></div>\n{f.end(lang, form)}\n</main>\n{f.footer(lang)}\n</body>\n</html>\n')


def refresh(rel, s):
    lang = "ar" if rel.split("/")[0] == "ar" else "en"
    o = re.search(rf'hreflang="{"ar" if lang == "en" else "en"}" href="([^"]+)"', s)
    s = re.sub(r"<!-- frame:header -->.*?<!-- /frame:header -->", lambda _: f.header(lang, o and o.group(1)), s, flags=re.S)
    return re.sub(r"<!-- frame:footer -->.*?<!-- /frame:footer -->", lambda _: f.footer(lang), s, flags=re.S)


if __name__ == "__main__":
    n = [0, 0]
    for p, s in pages():
        rel = os.path.relpath(os.path.dirname(p), os.path.join(f.ROOT, "public")).replace(".", "") if os.path.dirname(p) != os.path.join(f.ROOT, "public") else ""
        done = "<!-- frame:header -->" in s
        open(p, "w", encoding="utf-8").write(refresh(rel, s) if done else first_run(rel, s))
        n[done] += 1
    print(f"new look on {n[0]} pages, header and footer refreshed on {n[1]}")
