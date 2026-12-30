"""يبني صفحة videos.html من _growth/videos.json (مقاطع منشورة في يوتيوب ومدققة) ونصوص الشاشة في _tiktok/specs (D-059).
الاستخدام: python3 _growth/tools/build-videos.py
لإضافة مقطع منشور: أضف عنصراً في أول _growth/videos.json (slug كاسم ملف المواصفة، yt معرّف يوتيوب، date تاريخ النشر، title، desc، link، link_label)، وتأكد أن media/videos/<slug>.mp4 موجود، ثم شغّل الأداة وحدّث lastmod في sitemap.xml وأرسل الصفحة إلى IndexNow."""
import json, html, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
items = json.load(open(os.path.join(R, '_growth/videos.json'), encoding='utf-8'))
faq = open(os.path.join(R, 'faq.html'), encoding='utf-8').read()
style = faq[faq.index('<style>'):faq.index('</style>') + 8]
header = faq[faq.index('<header>'):faq.index('</header>') + 9]
footer = faq[faq.index('<footer>'):faq.index('</html>') + 7]
head_top = faq[:faq.index('<title>')]
fonts = faq[faq.index('<link rel="preconnect"'):faq.index('<script type="application/ld+json">')]
B = 'https://khayyal-alatraf.sa/'
URL = B + 'videos.html'
TITLE = 'مقاطع عقارية قصيرة بنصها المكتوب | خيّال الأطراف العقارية'
DESC = 'مقاطع خيّال الأطراف العقارية في يوتيوب وتيك توك بنصها المكتوب ومرجعها: البيع، وتملك غير السعوديين، ومبلغ الضمان وعقود الإيجار في إيجار. رخصة فال 1200034111.'
e = html.escape
clean = lambda t: re.sub(r'\s+', ' ', t.replace('*', '').replace('\n', ' ')).strip()
def transcript(slug):
    d = json.load(open(os.path.join(R, '_tiktok/specs', slug + '.json'), encoding='utf-8'))
    lines, ref = [], ''
    for s in d['scenes']:
        t = s['type']
        if t == 'hook': lines.append(clean((s.get('kicker', '') + ' ' + s.get('text', ''))))
        elif t == 'point': lines.append(f"{s.get('n', '')}. {clean(s.get('title', ''))}: {clean(s.get('body', ''))}")
        elif t == 'ref': ref = clean(s['text']).replace('المرجع: ', '', 1)
        elif t == 'big':
            x = clean(s.get('text', ''))
            if 'خيّال الأطراف' in x: continue
            chips = [c for c in s.get('chips', []) if not c.startswith('المرجع')]
            for c in s.get('chips', []):
                if c.startswith('المرجع'): ref = c.replace('المرجع: ', '', 1)
            lines.append(x + (' (' + '، '.join(chips) + ')' if chips else ''))
    return lines, ref
videos, cards = [], []
for o in items:
    lines, ref = transcript(o['slug'])
    o['ref'] = ref
    mp4 = B + 'media/videos/' + o['slug'] + '.mp4'
    assert os.path.exists(os.path.join(R, 'media/videos', o['slug'] + '.mp4')), o['slug']
    videos.append({"@type": "VideoObject", "name": o['title'], "description": o['desc'],
        "uploadDate": o['date'] + "T13:00:00+03:00", "thumbnailUrl": f"https://i.ytimg.com/vi/{o['yt']}/hqdefault.jpg",
        "contentUrl": mp4, "embedUrl": f"https://www.youtube.com/embed/{o['yt']}", "inLanguage": "ar",
        "transcript": ' '.join(lines) + (' المرجع: ' + ref if ref else ''),
        "publisher": {"@id": B + "#org"}})
    cards.append('  <div class="faq-item" style="padding:14px 0;border-bottom:1px solid var(--paper-line,#e3ddd3)">\n'
        f'    <h2 style="margin:0 0 6px;font-size:19px">{e(o["title"])}</h2>\n'
        f'    <p style="margin:0 0 6px">{e(o["desc"])}</p>\n'
        '    <p style="margin:0 0 4px;font-size:14px;opacity:.8">نص المقطع:</p>\n    <ul style="margin:0 0 6px">\n'
        + ''.join(f'      <li>{e(l)}</li>\n' for l in lines) + '    </ul>\n'
        + (f'    <p style="margin:0;font-size:14px;opacity:.8">المرجع: {e(ref)}</p>\n' if ref else '')
        + f'    <p style="margin:4px 0 0;font-size:13px;opacity:.7">شاهده في <a href="https://www.youtube.com/shorts/{o["yt"]}" rel="noopener">يوتيوب</a> · <a href="media/videos/{o["slug"]}.mp4">ملف المقطع</a> · نُشر <time datetime="{o["date"]}">{o["date"]}</time> · <a href="{o["link"]}">{e(o["link_label"])}</a></p>\n  </div>')
ld_page = {"@context": "https://schema.org", "@type": "CollectionPage", "name": TITLE, "url": URL,
    "about": {"@type": "RealEstateAgent", "@id": B + "#org", "name": "خيّال الأطراف العقارية", "url": B, "telephone": "+966530592272",
              "sameAs": ["https://www.youtube.com/@khayyalalatraf", "https://www.tiktok.com/@khayyal_alatraf", "https://x.com/khayyalalatraf"]},
    "hasPart": videos}
ld_bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": B},
    {"@type": "ListItem", "position": 2, "name": "المقاطع", "item": URL}]}
j = lambda x: '<script type="application/ld+json">\n' + json.dumps(x, ensure_ascii=False, indent=1) + '\n</script>\n'
page = (head_top + f'<title>{e(TITLE)}</title>\n<meta name="description" content="{e(DESC)}">\n<link rel="canonical" href="{URL}">\n'
    '<meta property="og:type" content="website">\n<meta property="og:site_name" content="خيّال الأطراف العقارية">\n<meta property="og:locale" content="ar_SA">\n'
    f'<meta property="og:title" content="{e(TITLE)}">\n<meta property="og:description" content="{e(DESC)}">\n<meta property="og:url" content="{URL}">\n'
    '<meta property="og:image" content="https://khayyal-alatraf.sa/assets/logo.png">\n<meta name="twitter:card" content="summary">\n<meta name="twitter:site" content="@khayyalalatraf">\n'
    + fonts + j(ld_page) + j(ld_bc) + style + '\n</head>\n<body>\n\n' + header + '\n\n'
    '<div class="crumb"><a href="index.html">الرئيسية</a> ← المقاطع</div>\n\n<article>\n  <span class="eyebrow">من يوتيوب وتيك توك</span>\n'
    '  <h1>مقاطع عقارية قصيرة بنصها المكتوب</h1>\n  <p class="meta">خيّال الأطراف العقارية — رخصة فال رقم 1200034111 من الهيئة العامة للعقار</p>\n'
    '  <p class="lead">هنا ننشر نص كل مقطع قصير ننشره في قناتنا في <a href="https://www.youtube.com/@khayyalalatraf" rel="noopener">يوتيوب</a> وحسابنا في <a href="https://www.tiktok.com/@khayyal_alatraf" rel="noopener">تيك توك</a>، مع مرجعه الرسمي. الأحدث في الأعلى. لحالتك الخاصة راسلنا على واتساب 0530592272.</p>\n</article>\n\n'
    '<section class="faq">\n' + '\n'.join(cards) + '\n  <p style="margin-top:16px">للمزيد: <a href="x-tips.html">نصائح من إكس</a> · <a href="faq.html">الأسئلة الشائعة</a> · <a href="blog/index.html">المدونة</a></p>\n</section>\n\n'
    '<div class="cta">\n  <h2>عندك سؤال عن عقارك؟</h2>\n  <p>خيّال الأطراف العقارية — مؤسسة مرخّصة بموجب رخصة فال رقم 1200034111</p>\n'
    '  <a href="https://wa.me/966530592272?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%D8%8C%20%D8%B4%D9%81%D8%AA%20%D9%85%D9%82%D8%B7%D8%B9%D9%83%D9%85">اسألنا على واتساب</a>\n</div>\n\n'
    + footer + '\n')
open(os.path.join(R, 'videos.html'), 'w', encoding='utf-8').write(page)
print('ok', len(items))
