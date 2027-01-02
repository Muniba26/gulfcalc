# GulfCalc publish package — www.getgulfcalc.com (LIVE since 1 Jan 2027)
Static Vercel deploy root = this folder. index.html = exported GulfCalc artifact (2.2MB, assets inlined).
SEO: /<calc>/ and /ar/<calc>/ landing pages (8 calculators x EN/AR) with canonical, hreflang, OG, JSON-LD, CTA to /#<calc>. Plus /ar/, /privacy/, /terms/, /contact/, sitemap.xml (21 URLs), robots.txt.
PWA: /manifest.webmanifest, /icon-192.png, /icon-512.png, /sw.js (root scope, network-first, offline fallback /). Android Chrome install prompt + iOS Add to Home Screen.
vercel.json: cleanUrls, trailingSlash, SW no-cache header, security headers.

## Publish steps (after user DNS approval)
1. Create Vercel project from this folder (or GitHub repo Muniba26/gulfcalc) — framework: Other/static, no build command, output = root.
2. Vercel > Project > Settings > Domains: add getgulfcalc.com and www.getgulfcalc.com (www = Production, apex 308-redirects to www; canonicals/sitemap/robots must use https://www.getgulfcalc.com). Vercel shows exact records; use those if they differ.
3. Namecheap > Domain List > getgulfcalc.com > Manage > Advanced DNS (keep Namecheap BasicDNS; do NOT change nameservers if using email forwarding):
   - A Record | Host: @ | Value: 76.76.21.21 | TTL: Automatic
   - CNAME Record | Host: www | Value: cname.vercel-dns.com. | TTL: Automatic
   - Delete Namecheap parking/URL-redirect records for @ and www if present.
4. Email forwarding (free, Namecheap): Domain > Redirect Email / Email Forwarding: contact@getgulfcalc.com -> user's inbox (ask user which inbox; do not guess). This adds MX records automatically — do not delete them. Note: forwarding receives only; sending as contact@ needs a mailbox/SMTP service later.
5. Wait DNS (minutes-hours), Vercel auto-issues HTTPS. Verify: https://www.getgulfcalc.com, /ar/, /gratuity/, /sitemap.xml, /robots.txt, manifest + SW in DevTools, install prompt Android, Add to Home Screen iOS.
6. Google Search Console: add Domain property getgulfcalc.com, verify via Namecheap TXT record Google gives, submit sitemap.xml. Google Analytics Google tag GTM-W6NBD473 installed in <head> of every HTML page on 1 Jan 2027 with privacy policy updated (aggregate visits, Google cookies, calculator numbers not sent to GA).

WARNING (2027-01-01): Never insert a <script> before the first </body> in index.html — the invoice-download JS string contains </body></html> earlier than the real page end, and a literal </script> inside that string terminates the main script, dumping raw JS on screen. Service-worker registration must stay in its own script tag after the main script, before the final </body>.
NOTE (2027-01-01): User asked to remove the “Rules checked 1 Jan 2027” line/pill — do not re-add that stamp to the home page, footer, source lines, SEO pages or terms.
NOTE (2027-01-01): Download/Share card is Home-only — never show it on calculator/tools/result/settings screens. Copy-result bar must stay in the app layout (not floating) so it never covers calculator fields. Deep-link aliases loan-emi/rent-vs-buy/profit-margin map to emi/rentbuy/profit.
- 2027-01-02: "How employment ends" tabs (Contract ended / I resigned) are visible and fully clickable in BOTH UAE and Saudi (user correction 2027-01-02, never greyed/disabled/hidden); UAE result is the same either way per official rules, Saudi resignation share applies only in Saudi. PNG icons 192/512 + favicon.ico are served by api/icon.js via vercel.json rewrites (binary PNGs cannot go through the text-only GitHub push; do not remove the rewrites or icons 404). SW cache gulfcalc-v6.


## Brand 2027-01-02 fresh-family
OG image: /og-image.jpg 1200x630 served by api/og.js rewrite (do not remove). Icon: orange+green overlapping circles, white keypad squares; api/icon.js serves 180/192/512 + favicon; /apple-touch-icon.png rewrite. SW gulfcalc-v7.
