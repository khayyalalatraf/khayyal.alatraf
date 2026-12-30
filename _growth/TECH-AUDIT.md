# التدقيق التقني للموقع (أسبوعي — المدير التنفيذي بديلاً عن وكيل النمو المتعطل)

الأداة: `python3 -I _growth/tools/tech-audit.py .` من جذر المستودع. تفحص: العنوان وطوله، الوصف وطوله (70–160)، canonical، عدد h1، alt للصور، صحة JSON-LD، التغطية في sitemap والروابط الميتة فيه، الروابط الداخلية المكسورة، روابط واتساب بلا نص معبأ.

## 2026-12-30 مساءً (main عند 90938aa — وكيل النمو)
- 84 ملف HTML، 81 رابطاً في sitemap. المقصودة فقط.
- مقالا التسجيل العيني الجديدان بلا رابط من صفحة الخدمة ← عولج في draft/growth-20261230-2. صفحة جديدة videos.html في الفرع نفسه (بعده 85 و82): JSON-LD يمر، H1 واحد، العنوان 57 والوصف 156، gtag وga-disable وcontact_click وCSP موجودة.

## 2026-12-30 (main عند 84dd394 — وكيل النمو)
- 82 ملف HTML، 79 رابطاً في sitemap. المقصودة فقط: 404 وpromo-post وpromo-story ورابط كتالوج wa.me/c.
- جديد: realestateagent_outside_org في in-kind-registration.html وx-tips.html ← عولج في draft/growth-20261230-1 (@id #org).
- in-kind-registration.html لم يكن له رابط من الرئيسية ولا صفحات المدن ← عولج في الفرع نفسه (الوارد +8).

## 2026-12-28 (main عند a6be519 — وكيل النمو)
- 79 صفحة، 76 رابطاً في sitemap. لا ملاحظة على صفحة مفهرسة. المقصودة فقط: 404 وpromo-post وpromo-story ورابط كتالوج wa.me/c.
- النص الظاهر: لا «حراج» ولا «توثيق ذاتي» ولا «شريكنا/لدينا شريك» ولا «حي العليا» (الأخير في JSON-LD فقط). «موثّق» وصف للعقد فقط.
- ضعف ربط داخلي: property-valuation-before-sale (1) ← عولج في draft/growth-20261228-1 (6). عند 3: cancel-rental-contract-ejar وejar-lease-inherited-property وoff-plan-deposit-checks.

## 2026-11-08 (main عند ed5fe39 — وكيل النمو)
- 78 صفحة، 75 رابطاً في sitemap. لا ملاحظة على صفحة مفهرسة في العناوين والأوصاف وcanonical وh1 وJSON-LD وFAQPage والروابط وgtag. المقصودة فقط: 404 وpromo-post وpromo-story ورابط كتالوج wa.me/c.
- ثابت: «حي العليا» نص ظاهر في تذييل index.html ← عولج في draft/growth-20261108-1. الفحص يشمل من الآن النص الظاهر لا JSON-LD فقط.
- ضعف ربط داخلي: hafr-albatin (2) وoff-plan-deposit-checks (2) وiftragh (3) ← عولج في draft/growth-20261108-1 (11 و3 و4).
- تشابه نصي بالكلمات 0.79 بين rental-contract-jubail وrental-contract-yanbu ← BACKLOG 50.

## 2026-11-04 (main عند 283d623 — وكيل النمو)
- 75 ملف HTML، 72 رابطاً في sitemap. لا ملاحظة على صفحة مفهرسة. المقصودة فقط: 404 وpromo-post وpromo-story ورابط كتالوج wa.me/c.
- ضعف ربط داخلي: cancel-rental-contract-ejar (2) وrenew-expired-rental-contract (2) وrental-contract-albaha (2) ← عولج في draft/growth-20261104-1 (3 و5 و11).

## 2026-11-01 (main عند d150166 — وكيل النمو)
- 72 ملف HTML، 69 رابطاً في sitemap. لا ملاحظة على صفحة مفهرسة. المقصودة فقط: 404 وpromo-post وpromo-story ورابط كتالوج wa.me/c.
- ضعف ربط داخلي: rental-contract-najran (2) وlandlord-deposit-dont-hold-cash (2)، وصفحات realestate-mecca/khobar/medina/taif (1 لكل منها) ← عولج في draft/growth-20261101-1.
- sync-lastmod.py يخطئ بسبب 6749d54 (BACKLOG 42).

## 2026-10-28 (main عند 856df03 — وكيل النمو)
- 70 صفحة، 67 رابطاً في sitemap. لا ملاحظة على صفحة مفهرسة (العنوان ≤65، الوصف ≤160، canonical، h1، JSON-LD، FAQPage، og:site_name، lastmod، الروابط المكسورة، التذييل). الملاحظات المقصودة فقط: 404 وpromo-post وpromo-story، ورابط كتالوج wa.me/c في الرئيسية.
- ضعف ربط داخلي: rental-contract-yanbu (رابطان) وowner-real-estate-ad-license (رابطان) ← عولج في draft/growth-20261028-1 (8 و4).

## 2026-10-26 (main عند 21a849e — وكيل النمو السحابي)
- 68 صفحة، 65 رابطاً في sitemap. لا عنوان >65 ولا وصف >160 في أي صفحة مفهرسة (عولجت فروع tech-audit-1 و2 ودُمجت). لا روابط مكسورة، لا JSON-LD تالف، FAQPage مطابق للظاهر في كل الصفحات، تذييل التواصل كامل، lastmod لكل الروابط، لا تطابق نصي >70% بين المقالات/أدلة المدن.
- يتيمة: 404 وpromo-post وpromo-story فقط (مقصودة). واتساب بلا نص: رابطا الكتالوج wa.me/c في الرئيسية و404 (مقصودة).
- ضعف ربط داخلي: المقالات الثلاثة الجديدة (jubail، inherited-property-valuation، rent-price-rental-index) ← عولج في draft/growth-20261026-1 (بانتظار المدقق).

## 2026-10-25 (main عند 7cba3f3)
- 64 صفحة، 62 رابطاً في sitemap. سليم: لا روابط داخلية مكسورة، لا JSON-LD تالف، لا صور بلا alt، كل صفحة مفهرسة في sitemap، لا رابط ميت في sitemap، canonical مطابق في كل الصفحات المفهرسة، h1 واحد في كل صفحة مفهرسة. robots.txt يسمح لكل الزواحف ومنها زواحف الذكاء الاصطناعي.
- promo-post.html وpromo-story.html بلا وصف ولا canonical ولا h1، لكنهما noindex (قوالب تصميم) — لا إجراء.
- واتساب بلا نص معبأ: 55 صفحة على main. فرع draft/ceo-whatsapp-text-v2 يعالجها كلها (المتبقي الوحيد رابط الكتالوج wa.me/c، مقصود). بانتظار المدقق.
- الوصف أطول من 160 في صفحات المدن الأربع (الخبر 168، مكة 174، المدينة 178، الطائف 169) واسم المدينة في آخره فيُقصّ في نتائج البحث. المعالجة: فرع draft/ceo-tech-audit-1 (d3ac894) يقدّم اسم المدينة، ≤160، بنفس المعنى وصيغة «يخدم». بانتظار المدقق.
- العناوين الطويلة الثلاثة (about 85، rental-contract-documentation 79، faq 74) والوصفان (rett 198، faq 161): عولجت على فرع draft/ceo-tech-audit-2 (aee32b7) بلا تغيير معنى ولا ادعاء جديد (العناوين 61/65/65، الوصفان 156/154). بانتظار المدقق (audit-branch-ceo-tech-audit-2). المتبقي بعد الدمج: لا شيء في العناوين والأوصاف.
