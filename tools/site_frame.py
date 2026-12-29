"""The shared frame of every dot. landing page: head, header, first screen, lead section, footer.

Used by apply_look.py (existing pages) and build_service_pages.py (service pages).
Look: public/assets/site.css. Lead tracking: public/assets/site.js.
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://www.dot-cc.com"
BOOK = "https://calendar.app.google/obspbWoDW8FZsa4VA"
MAIL = "info@dot-cs.com"
PHONE = "+966590044554"
PHONE_TEXT = "+966 59 004 4554"
# The one description of the company for search engines and AI tools (homepage, contact and about pages).
ORG = {
    "@type": "Organization", "@id": f"{DOMAIN}/#org", "name": "dot.", "alternateName": "dot. group", "url": f"{DOMAIN}/",
    "logo": f"{DOMAIN}/logo.png", "image": f"{DOMAIN}/og/dot.png",
    "description": "dot. is a Riyadh-based group of three businesses: a creative studio, a tech studio and a creative consultancy. Engagements start at 3,750 SAR per month.",
    "email": MAIL, "telephone": PHONE,
    "address": {"@type": "PostalAddress", "addressLocality": "Riyadh", "addressCountry": "SA"},
    "areaServed": "Saudi Arabia", "knowsLanguage": ["en", "ar"],
    "contactPoint": {"@type": "ContactPoint", "email": MAIL, "telephone": PHONE, "contactType": "sales", "areaServed": "SA", "availableLanguage": ["English", "Arabic"]},
    "sameAs": ["https://www.linkedin.com/company/101929648", "https://www.instagram.com/dot_creativestudio_/", "https://www.behance.net/dot-cs"],
    "department": [{"@type": "Organization", "name": f"dot. {n}", "url": f"{DOMAIN}/{s}/"} for n, s in
                   (("creative studio", "creative-studio"), ("tech studio", "tech-studio"), ("creative consultancy", "creative-consultancy"))],
}
LOGO = open(os.path.join(ROOT, "tools", "dot-wordmark-white.svg"), encoding="utf-8").read().strip().replace('fill="#00F4CB"', 'class="d"')

T = {
    "en": dict(
        nav=[("ai-training-riyadh", "AI training"), ("ai-agents-saudi-arabia", "AI agents"),
             ("project-rescue-saudi-arabia", "Project rescue"), ("brand-identity-riyadh", "Brand identity"),
             ("tech-studio-results", "Results"), ("contact", "Contact")],
        book="Book a 20-minute call", short="Book a call", other="العربية", write="Write to us",
        end_h="Tell us what is slowing you down.",
        end_p="Pick a 20-minute slot, Sunday to Thursday, Riyadh time, on Google Meet. Bring one real problem. You leave with a plain answer on what we would do first, even if the answer is that you do not need us.",
        end_or="Prefer to write? We reply within one working day.",
        about="About dot.",
        about_p="dot. is a Riyadh-based group: a creative studio, a tech studio and a creative consultancy. We work in Arabic and English.",
        services="Services", more="More", home="Home"),
    "ar": dict(
        nav=[("ai-training-riyadh", "تدريب الذكاء الاصطناعي"), ("ai-agents-saudi-arabia", "وكلاء الذكاء الاصطناعي"),
             ("brand-identity-riyadh", "الهوية البصرية"), ("tech-studio-results", "النتائج"), ("contact", "تواصل معنا")],
        book="احجز مكالمة 20 دقيقة", short="احجز مكالمة", other="English", write="راسلنا",
        end_h="أخبرنا ما الذي يعطّل عملك.",
        end_p="اختر موعدًا مدته 20 دقيقة، من الأحد إلى الخميس بتوقيت الرياض، عبر Google Meet. أحضر مشكلة حقيقية واحدة، وستخرج بإجابة واضحة عمّا سنبدأ به، حتى لو كانت الإجابة أنك لا تحتاج إلينا.",
        end_or="تفضّل الكتابة؟ نرد خلال يوم عمل واحد.",
        about="عن dot.",
        about_p="dot. مجموعة مقرّها الرياض: ستوديو إبداعي، وستوديو تقني، واستشارات إبداعية. نعمل بالعربية والإنجليزية.",
        services="الخدمات", more="المزيد", home="الرئيسية"),
}
FOOT = {
    "en": [("ai-enablement", "Private AI training for executives"), ("ai-training-riyadh", "AI training for companies"),
           ("ai-agents-saudi-arabia", "AI agents and automation"), ("project-rescue-saudi-arabia", "IT project rescue"),
           ("insurance-systems-saudi-arabia", "Insurance systems"), ("brand-identity-riyadh", "Brand identity"),
           ("brand-identity-cost-saudi-arabia", "What a brand identity costs"), ("ai-training-cost-saudi-arabia", "What AI training costs")],
    "ar": [("ai-training-riyadh", "تدريب الذكاء الاصطناعي للشركات"), ("ai-agents-saudi-arabia", "وكلاء الذكاء الاصطناعي والأتمتة"),
           ("brand-identity-riyadh", "تصميم الهوية البصرية"), ("brand-identity-cost-saudi-arabia", "سعر تصميم الهوية البصرية"),
           ("ai-training-cost-saudi-arabia", "سعر تدريب الذكاء الاصطناعي")],
}
MORE = {
    "en": [("tech-studio", "dot. tech studio"), ("creative-studio", "dot. creative studio"), ("creative-consultancy", "dot. creative consultancy"),
           ("tech-studio-profile", "Tech studio profile"), ("tech-studio-results", "Client results"), ("case-studies", "All case answers"), ("about", "About dot."), ("contact", "Contact"), ("terms", "Terms of use")],
    "ar": [("tech-studio", "dot. tech studio"), ("creative-studio", "dot. creative studio"), ("creative-consultancy", "dot. creative consultancy"),
           ("tech-studio-profile", "ملف الستوديو التقني"), ("tech-studio-results", "نتائج العملاء"), ("case-studies", "كل دراسات الحالة"), ("about", "عن dot."), ("contact", "تواصل معنا"), ("terms", "شروط الاستخدام")],
}
# Pages the service builder is currently holding back (see build_service_pages.py): never link to them.
HELD = set()


def e(s):
    return html.escape(s, quote=False)


def url(lang, slug=""):
    return f"{DOMAIN}/{'ar/' if lang == 'ar' else ''}{slug + '/' if slug else ''}"


def head_assets(lang):
    fonts = ["alexandria-0"] if lang == "ar" else ["ag-heavy", "ag-text"]
    pre = "\n".join(f'<link rel="preload" href="/assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in fonts)
    return f'{pre}\n<link rel="stylesheet" href="/assets/site.css">\n<meta name="theme-color" content="#1a1a1a">'


def book_btn(lang, place, cls="btn", label=""):
    return f'<a class="{cls}" href="{BOOK}" data-place="{place}" target="_blank" rel="noopener">{label or T[lang]["book"]}</a>'


def header(lang, other_url):
    t = T[lang]
    nav = "".join(f'<a href="{url(lang, s)}">{n}</a>' for s, n in t["nav"] if s not in HELD)
    other = "ar" if lang == "en" else "en"
    sw = f'<a class="lang" href="{other_url}" lang="{other}" hreflang="{other}">{t["other"]}</a>' if other_url else ""
    both = f'<span class="l">{t["book"]}</span><span class="s">{t["short"]}</span>'
    return (f'<!-- frame:header -->\n<header class="bar"><div class="in"><a class="logo" href="{url(lang)}" aria-label="dot. {t["home"]}">{LOGO}</a>'
            f'<nav aria-label="{t["services"]}">{nav}</nav>{sw}{book_btn(lang, "header", label=both)}</div></header>\n<!-- /frame:header -->')


def ask(lang, title, text, place="middle"):
    return f'<div class="ask"><p>{title}</p><p>{text}</p>{book_btn(lang, place)}</div>'


def end(lang, form):
    t = T[lang]
    return (f'<section class="end" id="talk"><div class="in"><div><h2>{t["end_h"]}</h2><p>{t["end_p"]}</p>'
            f'<p>{book_btn(lang, "end")}</p><p>{t["end_or"]}</p></div>\n{form}\n</div></section>')


def footer(lang):
    t = T[lang]
    li = lambda rows: "".join(f'<a href="{DOMAIN}/ai-enablement/">{n}</a><br>' if s == "ai-enablement" else f'<a href="{url(lang, s)}">{n}</a><br>'
                              for s, n in rows if s not in HELD)
    return (f'<!-- frame:footer -->\n<footer class="foot"><div class="in"><div><b>{t["about"]}</b><p>{t["about_p"]}</p>'
            f'<p><a href="mailto:{MAIL}">{MAIL}</a></p></div><div><b>{t["services"]}</b>{li(FOOT[lang])}</div>'
            f'<div><b>{t["more"]}</b><a href="{url(lang)}">{t["home"]}</a><br>{li(MORE[lang])}</div></div></footer>\n'
            f'<div class="stick">{book_btn(lang, "phone")}</div>\n<script src="/assets/site.js" defer></script>\n<!-- /frame:footer -->')


def form(lang, page, studio):
    """The lead form: goes to FormSubmit, then /thanks/. Same fields as the forms already on the site."""
    L = {"en": ("Send us a message", "It takes about a minute.", "Your name", "Company (optional)", "Email", "Mobile (optional)", "What do you need help with?", "Send message", "We use your details only to reply to you.", "English"),
         "ar": ("أرسل لنا رسالة", "تستغرق دقيقة تقريبًا.", "الاسم", "الشركة (اختياري)", "البريد الإلكتروني", "الجوال (اختياري)", "بماذا يمكننا أن نساعدك؟", "إرسال", "نستخدم بياناتك للرد عليك فقط.", "Arabic")}[lang]
    i = re.sub(r"[^a-z0-9-]", "-", page)
    return f'''<div class="leadform">
<h2>{L[0]}</h2>
<p class="lead">{L[1]}</p>
<form id="lf-form-{i}" action="https://formsubmit.co/an@dot-cs.com" method="POST">
<input type="hidden" name="_cc" value="{MAIL}">
<input type="hidden" name="_subject" value="New enquiry from the dot. website ({studio})">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_next" value="{DOMAIN}/thanks/">
<input type="hidden" name="page" value="{page}">
<input type="hidden" name="language" value="{L[9]}">
<input class="lf-hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="lf-row">
<div class="lf-field"><label for="n-{i}">{L[2]}</label><input id="n-{i}" name="name" type="text" autocomplete="name" required></div>
<div class="lf-field"><label for="c-{i}">{L[3]}</label><input id="c-{i}" name="company" type="text" autocomplete="organization"></div>
</div>
<div class="lf-row">
<div class="lf-field"><label for="m-{i}">{L[4]}</label><input id="m-{i}" name="email" type="email" dir="ltr" autocomplete="email" required></div>
<div class="lf-field"><label for="p-{i}">{L[5]}</label><input id="p-{i}" name="mobile" type="tel" dir="ltr" autocomplete="tel"></div>
</div>
<div class="lf-row"><div class="lf-field"><label for="t-{i}">{L[6]}</label><textarea id="t-{i}" name="message" required></textarea></div></div>
<button class="lf-submit" type="submit">{L[7]}</button>
<p class="lf-note">{L[8]}</p>
</form>
<script>document.getElementById("lf-form-{i}").addEventListener("submit",function(){{if(typeof gtag==="function")gtag("event","generate_lead",{{lead_source:"{page}",transport_type:"beacon"}})}});</script>
</div>'''
