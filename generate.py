import os, json, html
BASE="https://www.getgulfcalc.com"; ROOT=os.path.dirname(os.path.abspath(__file__))
GA="""<!-- Google tag (gtag.js) -->\n<script async src="https://www.googletagmanager.com/gtag/js?id=GTM-W6NBD473"></script>\n<script>\n  window.dataLayer = window.dataLayer || [];\n  function gtag(){dataLayer.push(arguments);}\n  gtag('js', new Date());\n</script>\n"""
calcs=[
("gratuity","UAE Gratuity & Saudi End of Service Calculator","حاسبة مكافأة نهاية الخدمة في الإمارات والسعودية","Calculate UAE gratuity (21/30 days basic) and Saudi end-of-service including resignation share.","احسب مكافأة نهاية الخدمة في الإمارات والسعودية بما في ذلك نسبة الاستقالة."),
("salary","UAE & Saudi Salary Calculator","حاسبة الراتب في الإمارات والسعودية","Monthly, daily and hourly salary in AED/SAR, gross before GOSI/ILOE deductions.","الراتب الشهري واليومي وبالساعة بالدرهم والريال."),
("mortgage","UAE Mortgage Calculator","حاسبة التمويل العقاري في الإمارات","Monthly mortgage payment, total interest, LTV and 50% debt-burden warnings.","القسط الشهري للتمويل العقاري وإجمالي الفائدة."),
("vat","UAE & Saudi VAT Calculator","حاسبة ضريبة القيمة المضافة","Add or remove VAT: UAE 5%, Saudi Arabia 15%.","إضافة أو إزالة ضريبة القيمة المضافة: الإمارات 5٪ والسعودية 15٪."),
("loan-emi","Loan EMI Calculator UAE & Saudi","حاسبة قسط القرض","Monthly instalment for personal and car loans with total interest.","القسط الشهري للقروض الشخصية وقروض السيارات."),
("rent-vs-buy","Rent vs Buy Calculator Dubai & UAE","حاسبة الإيجار مقابل الشراء","Compare years of renting against buying the same home.","قارن سنوات الإيجار مقابل شراء نفس المنزل."),
("invoice","Free Invoice Generator with VAT","منشئ فواتير مجاني مع الضريبة","Make a clean invoice with UAE/Saudi VAT and download in one tap.","أنشئ فاتورة نظيفة مع ضريبة القيمة المضافة وحمّلها."),
("profit-margin","Profit Margin Calculator","حاسبة هامش الربح","Profit per unit, margin and markup for anything you sell.","الربح لكل وحدة وهامش الربح ونسبة الزيادة."),
]
def page(lang,slug,title,desc):
    ar=lang=="ar"; url=f"{BASE}/{'ar/' if ar else ''}{slug+'/' if slug else ''}"
    alt_en=f"{BASE}/{slug+'/' if slug else '' }"; alt_ar=f"{BASE}/ar/{slug+'/' if slug else ''}"
    cta="افتح الحاسبة" if ar else "Open calculator"
    home="الرئيسية" if ar else "Home"
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><head>{GA}<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><link rel="icon" type="image/svg+xml" href="/icon.svg"><link rel="manifest" href="/manifest.webmanifest">
<title>{html.escape(title)} | GulfCalc</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta property="og:title" content="{html.escape(title)} | GulfCalc"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="https://www.getgulfcalc.com/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="GulfCalc — Free UAE and Saudi Calculators"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://www.getgulfcalc.com/og-image.jpg"><meta property="og:image" content="https://www.getgulfcalc.com/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="GulfCalc — Free UAE and Saudi Calculators"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://www.getgulfcalc.com/og-image.jpg">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebApplication","name":"{html.escape(title)}","url":"{url}","applicationCategory":"FinanceApplication","operatingSystem":"Any","offers":{{"@type":"Offer","price":"0"}},"inLanguage":"{lang}"}}</script>
<style>body{{font-family:system-ui,sans-serif;margin:0;background:#f4faf8;color:#123}}main{{max-width:720px;margin:auto;padding:32px 20px}}a.btn{{display:inline-block;background:#0b7a68;color:#fff;padding:14px 22px;border-radius:14px;text-decoration:none;font-weight:700}}</style></head>
<body><main><p><a href="/{'ar/' if ar else ''}">GulfCalc</a> · {home}</p><h1>{html.escape(title)}</h1><p>{html.escape(desc)}</p>
<p><a class="btn" href="/#{slug}">{cta}</a></p>
<p>{'تقديرات للتخطيط فقط، وليست نصيحة مالية أو قانونية أو ضريبية.' if ar else 'Estimates for planning only, not financial, legal or tax advice.'}</p>
<p><a href="{alt_ar if not ar else alt_en}">{'العربية' if not ar else 'English'}</a> · <a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a> · <a href="/contact/">Contact</a></p>
</main><script>if('serviceWorker' in navigator)navigator.serviceWorker.register('/sw.js');</script></body></html>"""
urls=[BASE+"/",BASE+"/ar/"]
for slug,en,ar,den,dar in calcs:
    for lang,title,desc in [("en",en,den),("ar",ar,dar)]:
        d=os.path.join(ROOT,"ar",slug) if lang=="ar" else os.path.join(ROOT,slug)
        os.makedirs(d,exist_ok=True); open(os.path.join(d,"index.html"),"w").write(page(lang,slug,title,desc))
        urls.append(f"{BASE}/{'ar/' if lang=='ar' else ''}{slug}/")
# ar home redirect to app hash (app handles Arabic toggle; keep SEO landing)
os.makedirs(os.path.join(ROOT,"ar"),exist_ok=True)
open(os.path.join(ROOT,"ar","index.html"),"w").write(page("ar","","GulfCalc — حاسبات الإمارات والسعودية","حاسبات مجانية بالعربية والإنجليزية للإمارات والسعودية.").replace("/#","/#"))
legal={
"privacy":("Privacy Policy","GulfCalc calculators run in your browser; numbers you enter stay on your device and are not sent to us. We use Google Analytics (Google tag) to understand aggregate visits — for example pages viewed, country, device and browser — so we can improve GulfCalc. Google may set cookies or similar identifiers for this measurement. The numbers you enter in calculators are not sent to Google Analytics by us. You can block or delete cookies in your browser settings. Contact: <a href=\"mailto:contact@getgulfcalc.com\">contact@getgulfcalc.com</a>"),
"terms":("Terms of Use","GulfCalc provides estimates for planning only, not financial, legal or tax advice. Confirm important decisions with the official source (MOHRE, FTA, HRSD, ZATCA, your employer or bank)."),
"contact":("Contact GulfCalc","Email: <a href=\"mailto:contact@getgulfcalc.com\">contact@getgulfcalc.com</a></p><p>Found a wrong rate, a broken tool, or a calculator you want added? Please include the calculator name, country (UAE / Saudi), the numbers you entered, and what you expected."),
}
for slug,(t,b) in legal.items():
    d=os.path.join(ROOT,slug); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(f"<!doctype html><html lang=en><head>{GA}<meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><link rel=icon type=image/png sizes=192x192 href=/icon-192.png><link rel=apple-touch-icon sizes=180x180 href=/apple-touch-icon.png><link rel=icon type=image/svg+xml href=/icon.svg><link rel=manifest href=/manifest.webmanifest><title>{t} | GulfCalc</title><link rel=canonical href='{BASE}/{slug}/'><meta property='og:title' content='{t} | GulfCalc'><meta property='og:url' content='{BASE}/{slug}/'><meta property='og:type' content='website'><meta property='og:image' content='https://www.getgulfcalc.com/og-image.jpg'><meta property='og:image:width' content='1200'><meta property='og:image:height' content='630'><meta name='twitter:card' content='summary_large_image'><meta name='twitter:image' content='https://www.getgulfcalc.com/og-image.jpg'></head><body style='font-family:system-ui;max-width:720px;margin:auto;padding:32px 20px'><p><a href='/'>GulfCalc Home</a></p><h1>{t}</h1><p>{b}</p></body></html>")
    urls.append(f"{BASE}/{slug}/")
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f"<url><loc>{u}</loc><changefreq>monthly</changefreq></url>" for u in urls)+"\n</urlset>\n")
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
open(os.path.join(ROOT,"sw.js"),"w").write("""const C='gulfcalc-v7';const A=['/','/manifest.webmanifest','/privacy/','/terms/','/contact/','/icon-192.png','/icon-512.png','/icon.svg','/og-image.jpg','/apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(A)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(C).then(x=>x.put(e.request,c));return r}).catch(()=>caches.match(e.request).then(r=>r||caches.match('/'))))});
""")
manifest={"name":"GulfCalc — UAE & Saudi Calculators","short_name":"GulfCalc","start_url":"/","scope":"/","display":"standalone","orientation":"portrait","background_color":"#f4faf8","theme_color":"#0b7a68","lang":"en","categories":["finance","productivity","utilities"],"description":"Free English and Arabic calculators for UAE and Saudi Arabia.","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"},{"src":"/icon.svg","sizes":"any","type":"image/svg+xml","purpose":"any"}],"shortcuts":[{"name":"Gratuity","url":"/#gratuity"},{"name":"VAT","url":"/#vat"}]}
open(os.path.join(ROOT,"manifest.webmanifest"),"w").write(json.dumps(manifest,indent=2))
vercel={"cleanUrls":True,"trailingSlash":True,"rewrites":[{"source":"/icon-192.png","destination":"/api/icon?size=192"},{"source":"/icon-512.png","destination":"/api/icon?size=512"},{"source":"/favicon.ico","destination":"/api/icon?size=192&format=ico"},{"source":"/apple-touch-icon.png","destination":"/api/icon?size=180"},{"source":"/og-image.jpg","destination":"/api/og"},{"source":"/apple-touch-icon.png","destination":"/api/icon?size=180"},{"source":"/og-image.jpg","destination":"/api/og"}],"headers":[{"source":"/sw.js","headers":[{"key":"Cache-Control","value":"public, max-age=0, must-revalidate"},{"key":"Service-Worker-Allowed","value":"/"}]},{"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"}]}]}
open(os.path.join(ROOT,"vercel.json"),"w").write(json.dumps(vercel,indent=2))
print(len(urls),"urls")
