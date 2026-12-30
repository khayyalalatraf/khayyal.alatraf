"""يبني صفحة x-tips.html من _x/published.json (تغريدات منشورة ومدققة).
الاستخدام: python3 _growth/tools/build-x-tips.py
لإضافة تغريدة: أضف عنصراً في أول _x/published.json بالحقول date (YYYY-MM-DD) وq (السطر الأول) وa (الجواب بلا روابط) وref (نص المرجع بعد «المرجع:»)، ثم شغّل الأداة وحدّث lastmod لـ x-tips.html في sitemap.xml وأرسله إلى IndexNow."""
import json, html, re, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
items = json.load(open(os.path.join(R, '_x/published.json'), encoding='utf-8'))
faq = open(os.path.join(R, 'faq.html'), encoding='utf-8').read()
style = faq[faq.index('<style>'):faq.index('</style>') + 8]
header = faq[faq.index('<header>'):faq.index('</header>') + 9]
footer = faq[faq.index('<footer>'):faq.index('</html>') + 7]
head_top = faq[:faq.index('<title>')]
fonts = faq[faq.index('<link rel="preconnect"'):faq.index('<script type="application/ld+json">')]
URL = 'https://khayyal-alatraf.sa/x-tips.html'
TITLE = 'نصائح عقارية من حسابنا في إكس | خيّال الأطراف العقارية'
DESC = 'أسئلة عقارية قصيرة وأجوبتها بمرجعها الرسمي، كما نشرناها في حساب خيّال الأطراف العقارية في إكس @khayyalalatraf. وسيط مرخّص برخصة فال 1200034111.'
e = html.escape
def ans(o): return o['a'] + (' المرجع: ' + o['ref'] if o['ref'] else '')
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": o['q'], "acceptedAnswer": {"@type": "Answer", "text": ans(o)}} for o in items]}
ld_bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": "https://khayyal-alatraf.sa/"},
    {"@type": "ListItem", "position": 2, "name": "نصائح من إكس", "item": URL}]}
ld_page = {"@context": "https://schema.org", "@type": "CollectionPage", "name": TITLE, "url": URL,
    "about": {"@type": "RealEstateAgent", "@id": "https://khayyal-alatraf.sa/#org", "name": "خيّال الأطراف العقارية", "url": "https://khayyal-alatraf.sa/",
              "telephone": "+966530592272", "sameAs": ["https://x.com/khayyalalatraf"]}}
cards = []
for o in items:
    cards.append('  <div class="faq-item" style="padding:14px 0;border-bottom:1px solid var(--paper-line,#e3ddd3)">\n'
        f'    <h3 style="margin:0 0 6px;font-size:18px">{e(o["q"])}</h3>\n'
        f'    <p style="margin:0 0 6px">{e(o["a"])}</p>\n'
        + (f'    <p style="margin:0;font-size:14px;opacity:.8">المرجع: {e(o["ref"])}</p>\n' if o['ref'] else '')
        + f'    <p style="margin:4px 0 0;font-size:13px;opacity:.7">نُشرت في <a href="https://x.com/khayyalalatraf" rel="noopener">@khayyalalatraf</a> بتاريخ <time datetime="{o["date"]}">{o["date"]}</time></p>\n  </div>')
j = lambda x: '<script type="application/ld+json">\n' + json.dumps(x, ensure_ascii=False, indent=1) + '\n</script>\n'
page = (head_top + f'<title>{e(TITLE)}</title>\n<meta name="description" content="{e(DESC)}">\n<link rel="canonical" href="{URL}">\n'
    '<meta property="og:type" content="website">\n<meta property="og:site_name" content="خيّال الأطراف العقارية">\n<meta property="og:locale" content="ar_SA">\n'
    f'<meta property="og:title" content="{e(TITLE)}">\n<meta property="og:description" content="{e(DESC)}">\n<meta property="og:url" content="{URL}">\n'
    '<meta property="og:image" content="https://khayyal-alatraf.sa/assets/logo.png">\n<meta name="twitter:card" content="summary">\n<meta name="twitter:site" content="@khayyalalatraf">\n'
    + fonts + j(ld_page) + j(ld_faq) + j(ld_bc) + style + '\n</head>\n<body>\n\n' + header + '\n\n'
    '<div class="crumb"><a href="index.html">الرئيسية</a> ← نصائح من إكس</div>\n\n<article>\n  <span class="eyebrow">من حسابنا في إكس</span>\n'
    '  <h1>نصائح عقارية قصيرة بمرجعها الرسمي</h1>\n  <p class="meta">خيّال الأطراف العقارية — رخصة فال رقم 1200034111 من الهيئة العامة للعقار</p>\n'
    '  <p class="lead">هنا نجمع ما ننشره في حسابنا في إكس <a href="https://x.com/khayyalalatraf" rel="noopener">@khayyalalatraf</a>: سؤال يتكرر عند المُلّاك والمستأجرين والمشترين، وجواب مختصر بمرجعه الرسمي. الأحدث في الأعلى. لحالتك الخاصة راسلنا على واتساب 0530592272.</p>\n</article>\n\n'
    '<section class="faq">\n' + '\n'.join(cards) + '\n  <p style="margin-top:16px">للمزيد: <a href="videos.html">مقاطعنا بنصها المكتوب</a> · <a href="faq.html">الأسئلة الشائعة</a> · <a href="blog/index.html">المدونة</a> · <a href="property-management.html">إدارة الأملاك</a> · <a href="sale-contract-documentation.html">البيع والشراء</a></p>\n</section>\n\n'
    '<div class="cta">\n  <h2>عندك سؤال عن عقارك؟</h2>\n  <p>خيّال الأطراف العقارية — مؤسسة مرخّصة بموجب رخصة فال رقم 1200034111</p>\n'
    '  <a href="https://wa.me/966530592272?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%D8%8C%20%D9%88%D8%B5%D9%84%D8%AA%20%D9%84%D9%83%D9%85%20%D9%85%D9%86%20%D8%A5%D9%83%D8%B3">اسألنا على واتساب</a>\n</div>\n\n'
    + footer + '\n')
open(os.path.join(R, 'x-tips.html'), 'w', encoding='utf-8').write(page)
print('ok', len(items))
