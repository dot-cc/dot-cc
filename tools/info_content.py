"""Words of the About and Terms of use pages, English and Arabic. Every fact here is already on another page of the site."""
import site_frame as f

UPDATED = {"en": "30 December 2026", "ar": "30 ديسمبر 2026"}
mail = f'<a href="mailto:{f.MAIL}">{f.MAIL}</a>'
tel = f'<a href="tel:{f.PHONE}" dir="ltr">{f.PHONE_TEXT}</a>'
a = lambda lang, slug, t: f'<a href="{f.url(lang, slug)}">{t}</a>'

PAGES = {
    "about": {
        "en": dict(
            type="AboutPage", title="About dot. | creative, tech and consultancy in Riyadh",
            desc="dot. is one team with three studios: creative, tech and creative consultancy. Who we are, how we work, what it costs and how to reach us.",
            kicker="About dot.", h1="One team for the brand, the systems and the business.",
            answer="dot. is a Riyadh-based group of three businesses: a creative studio, a tech studio and a creative consultancy. We work with companies in Saudi Arabia, in Arabic and English.",
            body=f'''<h2>Three studios, one team</h2>
<h3>{a("en", "creative-studio", "dot. creative studio")}</h3>
<p>Brand strategy, identity and campaigns for companies that are done playing it safe. More than 20 brands built, from a national airline to a cloud kitchen.</p>
<h3>{a("en", "tech-studio", "dot. tech studio")}</h3>
<p>Puts AI to work, builds business systems, moves and fixes data, and rescues stalled projects, for regulated industries such as insurance and payments.</p>
<h3>{a("en", "creative-consultancy", "dot. creative consultancy")}</h3>
<p>Finds what is holding a company back, fixes it in the right order, then builds the story to tell about it.</p>
<h2>Who does the work</h2>
<p>Our technology lead brings more than 19 years inside Saudi insurers, payment companies, factories and food technology. The {a("en", "tech-studio-results", "measured results")} on this site come from that work, before dot. tech studio. No client is named without written agreement.</p>
<p>We also run dot. on the thing we teach: our own AI agents work for us every day.</p>
<h2>How we work</h2>
<ul>
<li>We start with a signed scope: clear deliverables, dates, owners and ownership, agreed before any work begins.</li>
<li>We say the hard thing early, and kindly, with a way forward attached.</li>
<li>Every number has a source, and every deliverable has a written check that settles whether it is done.</li>
<li>We build to leave. Success means your team runs it without us.</li>
</ul>
<h2>What it costs</h2>
<p>Engagements start at 3,750 SAR per month. The exact scope and price are set after an initial conversation about what you need.</p>
<h2>How to reach us</h2>
<p><b>Email:</b> {mail}</p>
<p><b>Phone:</b> {tel}</p>
<p><b>Location:</b> Riyadh, Saudi Arabia</p>
<p><b>Follow:</b> <a href="https://www.linkedin.com/company/101929648">LinkedIn</a>, <a href="https://www.instagram.com/dot_creativestudio_/">Instagram</a>, <a href="https://www.behance.net/dot-cs">Behance</a></p>'''),
        "ar": dict(
            type="AboutPage", title="عن dot. | ستوديو إبداعي وتقني واستشارات في الرياض",
            desc="dot. فريق واحد في ثلاثة استوديوهات: إبداعي وتقني واستشارات إبداعية. من نحن، وكيف نعمل، وكم تبلغ التكلفة، وكيف تتواصل معنا.",
            kicker="عن dot.", h1="فريق واحد للعلامة والأنظمة والأعمال.",
            answer="dot. مجموعة مقرّها الرياض تضم ثلاثة أعمال: ستوديو إبداعي، وستوديو تقني، واستشارات إبداعية. نعمل مع الشركات في السعودية بالعربية والإنجليزية.",
            body=f'''<h2>ثلاثة استوديوهات، فريق واحد</h2>
<h3>{a("ar", "creative-studio", "dot. creative studio")}</h3>
<p>استراتيجية العلامة وهويتها وحملاتها لشركات سئمت من اللعب بأمان. أكثر من 20 علامة، من ناقل جوي وطني إلى مطبخ سحابي.</p>
<h3>{a("ar", "tech-studio", "dot. tech studio")}</h3>
<p>يوظّف الذكاء الاصطناعي في العمل، ويبني أنظمة الأعمال، وينقل البيانات ويصلحها، وينقذ المشاريع المتعثرة، لقطاعات خاضعة للتنظيم مثل التأمين والمدفوعات.</p>
<h3>{a("ar", "creative-consultancy", "dot. creative consultancy")}</h3>
<p>نكتشف ما يعيق الشركة، ونُصلحه بالترتيب الصحيح، ثم نبني القصة التي تستحق أن تُروى.</p>
<h2>من يقوم بالعمل</h2>
<p>يحمل قائدنا التقني أكثر من 19 عامًا من الخبرة داخل شركات التأمين والمدفوعات والمصانع وتقنيات الأغذية في السعودية. و{a("ar", "tech-studio-results", "النتائج المقاسة")} في هذا الموقع من ذلك العمل، قبل تأسيس dot. tech studio. لا نذكر اسم أي عميل دون موافقة مكتوبة.</p>
<p>ونحن ندير dot. بما نعلّمه: وكلاء الذكاء الاصطناعي الخاصون بنا يعملون لدينا كل يوم.</p>
<h2>كيف نعمل</h2>
<ul>
<li>نبدأ بنطاق عمل موقّع: مخرجات وتواريخ ومسؤولون وملكية واضحة، متفق عليها قبل بدء أي عمل.</li>
<li>نقول الحقيقة الصعبة مبكرًا وبلطف، ومعها طريق للحل.</li>
<li>لكل رقم مصدر، ولكل مُخرَج فحص مكتوب يحسم اكتماله.</li>
<li>نبني لنغادر. النجاح أن يدير فريقك كل شيء دوننا.</li>
</ul>
<h2>كم تبلغ التكلفة</h2>
<p>تبدأ المشاريع من 3,750 ريال سعودي شهريًا. يُحدَّد النطاق والسعر الدقيقان بعد محادثة أولى حول ما تحتاجه.</p>
<h2>كيف تتواصل معنا</h2>
<p><b>البريد الإلكتروني:</b> {mail}</p>
<p><b>الهاتف:</b> {tel}</p>
<p><b>الموقع:</b> الرياض، المملكة العربية السعودية</p>
<p><b>تابعنا:</b> <a href="https://www.linkedin.com/company/101929648">LinkedIn</a>، <a href="https://www.instagram.com/dot_creativestudio_/">Instagram</a>، <a href="https://www.behance.net/dot-cs">Behance</a></p>'''),
    },
    "terms": {
        "en": dict(
            type="WebPage", title="Terms of use | dot.",
            desc="The terms for using dot-cc.com, in plain words: what the information is for, how our content may be used, and how to reach us.",
            kicker=f"Last updated: {UPDATED['en']}", h1="Terms of use",
            answer="These terms cover this website, dot-cc.com. Work we do for a client is covered by the agreement signed for that work, not by this page.",
            body=f'''<h2>1. The information here</h2>
<p>We keep this website correct and up to date as best we can. It is general information, not advice on your own case. Please talk to us before you rely on it for a decision.</p>
<h2>2. Prices and proposals</h2>
<p>Prices on this website are starting points, not an offer. Scope, price and dates are fixed only in a written agreement signed by both sides. If that agreement and this page differ, the agreement applies.</p>
<h2>3. Results we show</h2>
<p>The measured results come from our technology lead's work inside Saudi companies before dot. tech studio. They show what was done there. They are not a promise of the same result for you.</p>
<h2>4. Our content, and AI</h2>
<p>The words, designs and logos here belong to dot. or to the brands shown. You may link to our pages and quote them with a link back. Search engines may list them, and AI assistants may read and quote them to answer questions. Please do not copy our work as your own, and do not use it to train AI models.</p>
<h2>5. Automated tools</h2>
<p>AI agents and other tools may read this website and its public tools at a reasonable rate. Do not try to get past security, overload the website or open pages that were not shared with you.</p>
<h2>6. When you write to us</h2>
<p>Give us correct details, and only details you are allowed to share. Please do not send confidential files or other people's personal data through the forms. We use your details only to reply to you.</p>
<h2>7. Other websites</h2>
<p>Some links lead to services we do not run, such as Google's booking page. Their own terms apply there.</p>
<h2>8. Responsibility</h2>
<p>We do not promise that the website will always be available or free of errors. As far as the law allows, dot. is not responsible for losses that come from relying only on what is written here.</p>
<h2>9. Changes and questions</h2>
<p>If we change these terms, we change the date at the top. Questions: {mail}</p>'''),
        "ar": dict(
            type="WebPage", title="شروط الاستخدام | dot.",
            desc="شروط استخدام موقع dot-cc.com بكلمات واضحة: الغرض من المعلومات، وكيف يمكن استخدام محتوانا، وكيف تتواصل معنا.",
            kicker=f"آخر تحديث: {UPDATED['ar']}", h1="شروط الاستخدام",
            answer='تخص هذه الشروط هذا الموقع، <span dir="ltr" style="white-space:nowrap">dot-cc.com</span>. أما العمل الذي ننفذه لأي عميل فتحكمه الاتفاقية الموقّعة لذلك العمل، وليس هذه الصفحة.',
            body=f'''<h2>1. المعلومات في هذا الموقع</h2>
<p>نبذل جهدنا لتبقى معلومات الموقع صحيحة ومحدّثة. وهي معلومات عامة وليست مشورة تخص حالتك. تحدّث معنا قبل أن تعتمد عليها في اتخاذ قرار.</p>
<h2>2. الأسعار والعروض</h2>
<p>الأسعار في هذا الموقع نقطة بداية وليست عرضًا ملزمًا. لا يُحدَّد النطاق والسعر والمواعيد إلا في اتفاقية مكتوبة يوقّعها الطرفان. وإذا اختلفت الاتفاقية عن هذه الصفحة، فالاتفاقية هي المعتمدة.</p>
<h2>3. النتائج التي نعرضها</h2>
<p>النتائج المقاسة من عمل قائدنا التقني داخل شركات سعودية قبل تأسيس dot. tech studio. وهي توضّح ما أُنجز هناك، وليست وعدًا بالنتيجة نفسها لك.</p>
<h2>4. محتوانا والذكاء الاصطناعي</h2>
<p>النصوص والتصاميم والشعارات هنا ملك لـ dot. أو للعلامات المعروضة. يمكنك وضع رابط لصفحاتنا والاقتباس منها مع ذكر الرابط. ويمكن لمحركات البحث إدراجها، ولمساعدي الذكاء الاصطناعي قراءتها والاقتباس منها للإجابة عن الأسئلة. نرجو ألا تنسخ أعمالنا وتنسبها إليك، وألا تستخدمها لتدريب نماذج الذكاء الاصطناعي.</p>
<h2>5. الأدوات الآلية</h2>
<p>يمكن لوكلاء الذكاء الاصطناعي والأدوات الأخرى قراءة هذا الموقع وأدواته العامة بمعدل معقول. لا تحاول تجاوز الحماية أو إثقال الموقع أو فتح صفحات لم تُشارَك معك.</p>
<h2>6. عندما تراسلنا</h2>
<p>أرسل بيانات صحيحة يحق لك مشاركتها. ونرجو ألا ترسل ملفات سرية أو بيانات شخصية تخص الآخرين عبر النماذج. نستخدم بياناتك للرد عليك فقط.</p>
<h2>7. المواقع الأخرى</h2>
<p>تقود بعض الروابط إلى خدمات لا نديرها، مثل صفحة الحجز من Google. وتنطبق هناك شروط تلك الخدمات.</p>
<h2>8. المسؤولية</h2>
<p>لا نَعِد بأن يكون الموقع متاحًا دائمًا أو خاليًا من الأخطاء. وفي حدود ما يسمح به النظام، لا تتحمل dot. مسؤولية خسائر ناتجة عن الاعتماد على ما كُتب هنا وحده.</p>
<h2>9. التغييرات والأسئلة</h2>
<p>إذا غيّرنا هذه الشروط، غيّرنا التاريخ في أعلى الصفحة. للأسئلة: {mail}</p>'''),
    },
}
