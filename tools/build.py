import os, json
ROOT = "/home/user/cashforphonesinla"
SITE = "https://www.cashforphonesinla.com"
PHONE = "(818) 381-6996"
TEL = "tel:8183816996"
EMAIL = "sales@cashforphonesinla.com"
GOOGLE_URL = "https://share.google/S7azJ2mzqyx8BslBH"
# Google reviews shown on the home page. RATING / REVIEW_COUNT come from the Google profile.
RATING = "5.0"          # e.g. "5.0"
REVIEW_COUNT = "54"    # e.g. "12"
REVIEWS = [          # (name, text, when) copied from Google
  ("Nick Foltz", "Great dude, very responsive and respectful hooked me up every time, extremely fair with price when I did business with him would recommend to anyone.", ""),
  ("Lisa Del Haro", "Amazing service. Quick and easy. Super polite and has a smile that will make your day!! Thank you guys so much for helping me sell my phone 😁", ""),
  ("Julien Usami", "Very professional and they bought my phone so quick and they give you cash or they Zelle you! I would sell my stuff again to them", ""),
  ("Brandon Nowakowski", "10/10 experience. Fast response and met me with a good offer. Very communicative as well. Will go again when I have more stuff", ""),
  ("Roman Romaldo", "If ur looking to sell hit them up they respond quick and get it done easily great service and price 100% recommend", ""),
  ("Litzy", "I had a really good experience here. They were very helpful, honest, and made the whole process simple and stress-free. I would definitely come back again and recommend them to others!", ""),
  ("Kamillia Atkins", "So generous and very professional, I had to sell my new phone because my screen cracked and I just decided to get cheaper phone and sell my new one", ""),
  ("Jessy Arandas", "Always a pleasure working with Arsen. Selling and buying phones are always smooth and simple. I never experienced a bad sale with my guy Arsen. Good business", ""),
]
FORM = "https://api.web3forms.com/submit"
ACCESS_KEY = "68bb60e7-7fbe-4b50-b588-2bf3da87cb55"

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
FAVICON = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2317171c'/%3E%3Ctext x='32' y='45' font-family='Arial' font-weight='700' font-size='38' text-anchor='middle' fill='%2329a35a'%3E$%3C/text%3E%3C/svg%3E"

LD = {
  "@context": "https://schema.org", "@type": "LocalBusiness",
  "logo": SITE + "/favicon-512.png", "image": SITE + "/favicon-512.png",
  "name": "Cash for Phones in LA", "url": SITE + "/",
  "telephone": "+1-818-381-6996", "email": EMAIL,
  "description": "We buy used iPhone 14 and newer and Samsung Galaxy S25, Z Fold6, Z Flip6 and newer, Google Pixel 10 and newer, iPads and M5 MacBooks for cash in Los Angeles. Offers within 24 hours. Meet at a safe public spot in LA or mail your phone in.",
  "areaServed": {"@type": "AdministrativeArea", "name": "Los Angeles County, CA"},
  "address": {"@type": "PostalAddress", "addressLocality": "Los Angeles", "addressRegion": "CA", "addressCountry": "US"},
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],
    "opens": "08:00", "closes": "20:00"}],
}

CUR = ' aria-current="page"'
NAV = [("/", "Home"), ("/submit/", "Submit Device"), ("/#how", "How It Works"), ("/#mail", "Mail-In"),
       ("/#faq", "FAQ"), ("/contact/", "Contact")]

import hashlib as _h
CSSV=_h.md5(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","assets","style.css"),"rb").read()).hexdigest()[:8]

def head(title, desc, path, extra=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Cash for Phones in LA">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/favicon-512.png">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#17171c">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700;9..40,800&display=swap">
<link rel="stylesheet" href="/assets/style.css?v={CSSV}">
{extra}</head>
<body>
'''

def header(active):
    links = "\n      ".join(
        f'<a href="{h}"{CUR if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<div class="topbar">
  <div class="wrap">
    <span><span class="dot"></span><b>Open today 8am – 8pm</b> · Offers within 24 hours</span>
    <span class="right">Meetups in Los Angeles · Free mail-in · <a href="mailto:{EMAIL}">{EMAIL}</a></span>
  </div>
</div>
<header>
  <div class="wrap">
    <a class="logo" href="/"><img class="logoimg" src="/assets/logo.webp" alt="Cash for Phones in LA logo" width="111" height="112"><span><strong>Cash for Phones LA</strong><small>Phone buyback · Los Angeles</small></span></a>
    <nav class="main" aria-label="Main">
      {links}
    </nav>
    <div class="hcall">
      <div class="num"><small>CALL OR TEXT</small><a href="{TEL}">{PHONE}</a></div>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now</a>
    </div>
  </div>
</header>
'''

FINAL = f'''<section class="final">
  <div class="wrap">
    <div><h2>Got a Phone to Sell? We're Buying Today.</h2><p>Open 8am – 8pm daily. Offers within 24 hours.</p></div>
    <a class="btn" href="{TEL}">Call {PHONE}</a>
  </div>
</section>
'''

FOOTER = f'''<footer>
  <div class="wrap">
    <div><h4>Cash for Phones in LA</h4><p>Fast, fair cash for used phones in Los Angeles. Safe public meetups in LA, or mail your phone in.</p></div>
    <div><h4>Quick links</h4><ul><li><a href="/">Home</a></li><li><a href="/submit/">Submit Device</a></li><li><a href="/imei-instructions/">IMEI Instructions</a></li><li><a href="/contact/">Contact</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>8am – 8pm daily</li><li>Meetups in LA · Free mail-in</li></ul></div>
    <div class="copy"><span>© <span id="yr">2026</span> Cash for Phones in LA. All rights reserved.</span><span><a href="/privacy/">Privacy Policy</a> · <a href="/terms/">Terms of Service</a></span></div>
  </div>
</footer>
<div class="mobilecall"><a class="btn btn-red" href="{TEL}">Call Now</a><a class="btn btn-navy" href="/submit/">Get Offer</a></div>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script>
</body>
</html>
'''

def hidden(subject):
    return f'''<input type="hidden" name="access_key" value="{ACCESS_KEY}">
        <input type="hidden" name="subject" value="{subject}">
        <input type="hidden" name="from_name" value="cashforphonesinla.com">
        <input type="hidden" name="redirect" value="{SITE}/thanks/">
        <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'''

def offer_form(title_tag="h3", title="Get Your Free Cash Offer"):
    return f'''<form class="formcard" action="{FORM}" method="POST">
      <{title_tag} style="font-size:1.25rem;color:var(--navy)">{title}</{title_tag}>
      <p class="sub">Tell us about your phone and we'll call or text you back with an offer within 24 hours. Prefer to talk? Call <a href="{TEL}" style="color:var(--red);font-weight:700">{PHONE}</a>.</p>
      {hidden("New phone submission - cashforphonesinla.com")}
      <div class="grid2">
        <div class="field"><label for="f-name">Name <span class="req">*</span></label><input id="f-name" name="Name" autocomplete="name" placeholder="Maya Chen" required></div>
        <div class="field"><label for="f-phone">Phone number <span class="req">*</span></label><input id="f-phone" name="Phone" type="tel" autocomplete="tel" placeholder="(323) 555-0147" required></div>
        <div class="field"><label for="f-model">Device model <span class="req">*</span></label><select id="f-model" name="Model" required><option value="" disabled selected>Select your device</option><optgroup label="iPhone"><option>iPhone Duo</option><option>iPhone 18 Pro Max</option><option>iPhone 18 Pro</option><option>iPhone 17 Pro Max</option><option>iPhone 17 Pro</option><option>iPhone Air</option><option>iPhone 17</option><option>iPhone 16 Pro Max</option><option>iPhone 16 Pro</option><option>iPhone 16 Plus</option><option>iPhone 16</option><option>iPhone 16e</option><option>iPhone 15 Pro Max</option><option>iPhone 15 Pro</option><option>iPhone 15 Plus</option><option>iPhone 15</option><option>iPhone 14 Pro Max</option><option>iPhone 14 Pro</option><option>iPhone 14 Plus</option><option>iPhone 14</option></optgroup><optgroup label="Samsung Galaxy"><option>Galaxy S26 Ultra</option><option>Galaxy S26+</option><option>Galaxy S26</option><option>Galaxy S25 Ultra</option><option>Galaxy S25 Edge</option><option>Galaxy S25+</option><option>Galaxy S25</option><option>Galaxy S25 FE</option><option>Galaxy Z Fold8 Ultra</option><option>Galaxy Z Fold8</option><option>Galaxy Z Fold7</option><option>Galaxy Z Fold6</option><option>Galaxy Z Flip8</option><option>Galaxy Z Flip7</option><option>Galaxy Z Flip7 FE</option><option>Galaxy Z Flip6</option></optgroup><optgroup label="Google Pixel"><option>Pixel 11 Pro Fold</option><option>Pixel 11 Pro XL</option><option>Pixel 11 Pro</option><option>Pixel 11</option><option>Pixel 10 Pro Fold</option><option>Pixel 10 Pro XL</option><option>Pixel 10 Pro</option><option>Pixel 10</option></optgroup><optgroup label="iPad"><option>iPad Pro 13-inch (M5)</option><option>iPad Pro 11-inch (M5)</option><option>iPad Pro 13-inch (M4)</option><option>iPad Pro 11-inch (M4)</option><option>iPad Air 13-inch (M4)</option><option>iPad Air 11-inch (M4)</option><option>iPad (A16)</option><option>iPad (10th generation)</option></optgroup><optgroup label="MacBook"><option>MacBook Pro 16-inch (M5 Max)</option><option>MacBook Pro 16-inch (M5 Pro)</option><option>MacBook Pro 14-inch (M5 Max)</option><option>MacBook Pro 14-inch (M5 Pro)</option><option>MacBook Pro 14-inch (M5)</option><option>MacBook Air 15-inch (M5)</option><option>MacBook Air 13-inch (M5)</option></optgroup><option>Newer model / not listed</option></select></div>
        <div class="field"><label for="f-storage">Storage</label><select id="f-storage" name="Storage"><option>Not sure</option><option>128GB</option><option>256GB</option><option>512GB</option><option>1TB</option><option>2TB</option></select></div>
        <div class="field"><label for="f-cond">Condition</label><select id="f-cond" name="Condition"><option>Like new</option><option selected>Good, light wear</option><option>Cracked screen or back</option><option>Broken / won't turn on</option></select></div>
        <div class="field"><label for="f-city">City or ZIP</label><input id="f-city" name="City or ZIP" placeholder="e.g. Van Nuys or 91405"></div>
      </div>
      <div class="field"><label for="f-imei">IMEI or serial number <span class="hint">(dial *#06# · <a href="/imei-instructions/">help</a>)</span></label><input id="f-imei" name="IMEI" inputmode="numeric" placeholder="IMEI (15 digits) or serial number"></div>
      <div class="field"><label for="f-desc">Phone description</label><textarea id="f-desc" name="Description" rows="3" placeholder="e.g. Unlocked, battery health 89%, small scratch on back, comes with box"></textarea></div>
      <button class="btn btn-red" type="submit">Get My Offer</button>
      <p class="fine" style="text-align:center">We'll call or text you back. Your info is only used for your offer.</p>
    </form>'''

def write(path, html):
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html") if not path.endswith(".html") else os.path.join(ROOT, path.strip("/")), "w").write(html)

# ---------------- HOME ----------------
def google_badge(extra_style=""):
    if not RATING:
        return ""
    cnt = f"{REVIEW_COUNT} Google Reviews" if REVIEW_COUNT else "Google Reviews"
    return f'''<a class="badge" href="{GOOGLE_URL}" target="_blank" rel="noopener" style="text-decoration:none;{extra_style}">{G_SVG}<div><b>{RATING}</b> <span class="st">★★★★★</span><span class="sm">{cnt}</span></div></a>'''

def reviews_html():
    badge = ""
    if RATING:
        cnt = f"Based on {REVIEW_COUNT} Google reviews" if REVIEW_COUNT else "Google reviews"
        badge = f'''<div class="rbadges"><a class="badge" href="{GOOGLE_URL}" target="_blank" rel="noopener" style="text-decoration:none">{G_SVG}<div><b>{RATING}</b> <span class="st">★★★★★</span><span class="sm">{cnt}</span></div></a></div>'''
    cards = ""
    if REVIEWS:
        cards = '<div class="rmarquee"><div class="rtrack">' + "".join(
            f'''<div class="review"><span class="st">★★★★★</span><q>{t}</q><div><b>{n}</b><small>Google review{(" · " + w) if w else ""}</small></div></div>'''
            for n, t, w in REVIEWS + REVIEWS) + "</div></div>"
    cta = f'''<div class="reviewcta"{' style="margin-top:1.4rem"' if REVIEWS else ""}>
      <div><div class="st" aria-hidden="true">★★★★★</div><h3 style="margin-top:.3rem">Sold your phone with us?</h3><p>We'd love to hear how it went. Your review helps other people in LA sell their phones safely.</p></div>
      <div style="display:flex;gap:.6rem;flex-wrap:wrap"><a class="btn btn-red" href="{GOOGLE_URL}" target="_blank" rel="noopener">Leave a Google Review</a><a class="btn btn-navy" href="{GOOGLE_URL}" target="_blank" rel="noopener">See All Reviews</a></div>
    </div>'''
    return f'''<section class="sec soft" id="reviews">
  <div class="wrap">
    <div class="sechead">
      <p class="kicker">Customer reviews</p>
      <h2>What Los Angeles Sellers Say About Us</h2>
    </div>
    {badge}
    {cards}
    {cta}
  </div>
</section>'''


G_SVG = '<svg class="logo-g" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3A12 12 0 1 1 24 12c3 0 5.8 1.1 7.9 3l5.7-5.7A20 20 0 1 0 44 24c0-1.2-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="m6.3 14.7 6.6 4.8A12 12 0 0 1 24 12c3 0 5.8 1.1 7.9 3l5.7-5.7A20 20 0 0 0 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2A12 12 0 0 1 12.7 28l-6.5 5A20 20 0 0 0 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3a12 12 0 0 1-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.2-.1-2.4-.4-3.5z"/></svg>'

def phone_art(bg, screen, extra):
    return f'<div class="art" style="background:{bg}"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="28" y="6" width="44" height="88" rx="10" fill="#17171c"/><rect x="32" y="12" width="36" height="76" rx="6" fill="{screen}"/>{extra}<circle cx="50" cy="52" r="11" fill="#29a35a"/><text x="50" y="57" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" font-family="Arial">$</text></svg></div>'

FAQ = [
  ("How fast will I get an offer?", "Within 24 hours of sending us your phone's details. Call or text us for a faster answer."),
  ("Where do we meet?", "At our safe, public meetup spot in Los Angeles. We'll share the exact location when we schedule your meetup."),
  ("Can I mail my phone in?", "Yes. Accept your offer and we send you a free prepaid shipping label. Once your phone arrives and checks out, we pay you."),
  ("How do I get paid?", "At a meetup, you get paid on the spot. For mail-in, we pay by Zelle, PayPal, Cash App or check."),
  ("Which phones do you buy?", "iPhone 14 and newer, including iPhone 18 Pro, 18 Pro Max and iPhone Duo. Samsung Galaxy S25 and newer (S25, S25+, S25 Ultra, S25 Edge, S25 FE, S26, S26+, S26 Ultra), Galaxy Z Fold6 and newer, Galaxy Z Flip6 and newer, and Google Pixel 10 and newer (Pixel 10, 10 Pro, 10 Pro XL, 10 Pro Fold and the Pixel 11 series). We don't buy Pixel 10a, older models or other brands."),
  ("Which iPads do you buy?", "iPad 10th generation and newer, including iPad (A16), plus iPad Air and iPad Pro with M4 and newer (including M5 iPad Pro). We don't buy iPad mini or older iPad Air and Pro models."),
  ("Which MacBooks do you buy?", "MacBook Air (13- and 15-inch) with M5, and MacBook Pro (14- and 16-inch) with M5, M5 Pro or M5 Max. We don't buy MacBooks with older chips."),
  ("My device has no IMEI. What do I put?", "Wi-Fi iPads and MacBooks don't have an IMEI. Send the serial number instead. On iPad: Settings › General › About. On Mac: Apple menu › About This Mac."),
  ("How do I find my IMEI number?", "Dial *#06# on the phone. On iPhone you can also go to Settings › General › About. On Samsung or Pixel, go to Settings › About phone."),
  ("Do you buy carrier-locked or financed phones?", "Yes. We buy iPhone, Samsung and Pixel phones that are carrier-locked or still being paid off. Just tell us when you submit your phone."),
  ("Do I have to accept the offer?", "No. Offers are free and there's no obligation."),
  ("What are your hours?", "8am to 8pm, every day of the week."),
]
faq_html = "\n      ".join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ))
FAQ_LD = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}

home = head("Sell Your Phone, iPad or MacBook for Cash in Los Angeles | Cash for Phones in LA",
            "Sell your iPhone 14 or newer, Samsung Galaxy S25 or newer, Galaxy Z Fold/Flip, Google Pixel 10 or newer, iPad or M5 MacBook for cash in Los Angeles. Free offer within 24 hours. Safe public meetup in LA or mail-in. Call (818) 381-6996.",
            "/", f'<script type="application/ld+json">{json.dumps(LD)}</script>\n<script type="application/ld+json">{json.dumps(FAQ_LD)}</script>\n') + header("/") + f'''
<main id="top">
<section class="hero">
  <div class="wrap">
    <div>
      <span class="pill">💵 Cash for phones, iPads &amp; MacBooks · Los Angeles, CA · Meet in person or mail it in</span>
      <h1>Sell Your Phone, iPad or MacBook for Cash in <em>Los Angeles, CA</em></h1>
      <p class="lede">We buy recent iPhones, Samsung Galaxy and Google Pixel phones, iPads and M5 MacBooks across LA. Send us your device's details, get a fair cash offer within 24 hours, and get paid at a safe public meetup in LA, or mail it in for free.</p>
      <div class="ctas">
        <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now: {PHONE}</a>
        <a class="btn btn-ghost" href="/submit/">Get a Free Offer</a>
      </div>
      <div class="badges">
        {google_badge()}
        <div class="badge"><div style="width:28px;height:28px;border-radius:50%;background:var(--navy);color:var(--gold);display:grid;place-items:center;font-weight:800">✓</div><div><b>24h</b><span class="sm">Offer guarantee</span></div></div>
        <div class="badge"><div style="width:28px;height:28px;border-radius:50%;background:var(--navy);color:var(--gold);display:grid;place-items:center;font-weight:800">✓</div><div><b>Free</b><span class="sm">Mail-in shipping</span></div></div>
      </div>
    </div>
    <div class="card-est">
      <h2 style="font-size:1.25rem;color:var(--navy)">Want to sell your device today?</h2>
      <p class="sub">Talk to a real person. Call or text us any day, 8am to 8pm.</p>
      <p style="font-size:1.9rem;font-weight:800;color:var(--navy);margin-top:1rem;font-variant-numeric:tabular-nums">{PHONE}</p>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now</a>
      <a class="btn btn-navy" href="/submit/" style="margin-top:.6rem">Get a Free Offer Online</a>
      <ul class="checks">
        <li>Offer within 24 hours</li>
        <li>Safe public meetup in LA</li>
        <li>Free mail-in shipping label</li>
        <li>Paid on the spot at meetups</li>
        <li>iPhone 14+, Samsung S25+, Fold/Flip 6+, Pixel 10+</li>
        <li>iPad 10th gen+, iPad Air &amp; Pro (M4+)</li>
        <li>MacBook Air &amp; Pro with M5</li>
        <li>Locked or financed phones OK</li>
      </ul>
    </div>
  </div>
</section>

<section class="reels" id="videos">
  <div class="wrap">
    <div class="reelhead"><p class="kicker">Real deals in LA</p><h2>Watch Us Buy Phones</h2><p class="swipe">Swipe for more →</p></div>
    <div class="reelrow"><div class="reel"><iframe src="https://www.instagram.com/p/Dgx-6VbqjB8/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/Dg0l1ydq9kP/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/DhCI9gYqneZ/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/Dgv6rhjK4bd/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/Dgti-ZhKYY0/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/Dg-1kxHvArC/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/Dg8Q0I5ve4c/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/Dg3HNSFvIcM/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div><div class="reel"><iframe src="https://www.instagram.com/p/DgymkNAqIcQ/embed/" title="Cash for Phones in LA video" loading="lazy" scrolling="no" allowtransparency="true" allow="autoplay; encrypted-media"></iframe></div></div>
  </div>
</section>

<div class="stats">
  <div class="wrap">
    <div class="stat"><b>24h</b><span>Offer turnaround</span></div>
    <div class="stat"><b>Free</b><span>Mail-in shipping</span></div>
    <div class="stat"><b>8–8</b><span>Open every day</span></div>
    <div class="stat"><b>7 days</b><span>A week</span></div>
  </div>
</div>

<section class="sec soft" id="buy">
  <div class="wrap">
    <div class="sechead center" style="text-align:center">
      <p class="kicker">What we buy</p>
      <h2>Devices We Buy in Los Angeles, CA</h2>
      <p>We buy iPhone 14 and newer, Samsung Galaxy S25 and newer, Galaxy Z Fold and Flip 6 and newer, Google Pixel 10 and newer, iPad 10th generation and newer, iPad Air and iPad Pro with M4 and newer, and MacBook Air and MacBook Pro with M5. Locked and financed phones are OK.</p>
    </div>
    <div class="cards">
      <article class="svc">{phone_art("#e8f3ec","#cfe6d7",'<rect x="40" y="9" width="20" height="4" rx="2" fill="#17171c"/>')}
        <div class="body"><h3>iPhone 17 &amp; 18 Series</h3><p>iPhone 18 Pro, 18 Pro Max, the foldable iPhone Duo, iPhone 17, 17 Pro, 17 Pro Max and iPhone Air.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc">{phone_art("#e8f3ec","#cfe6d7",'<circle cx="50" cy="15" r="2" fill="#17171c"/>')}
        <div class="body"><h3>iPhone 14, 15 &amp; 16 Series</h3><p>Every model from iPhone 14 to iPhone 16 Pro Max, including Plus models and iPhone 16e.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc"><div class="art" style="background:#eef1f6"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="14" y="14" width="34" height="72" rx="6" fill="#17171c"/><rect x="52" y="14" width="34" height="72" rx="6" fill="#17171c"/><rect x="18" y="19" width="26" height="62" rx="3" fill="#dde3ee"/><rect x="56" y="19" width="26" height="62" rx="3" fill="#dde3ee"/><circle cx="50" cy="50" r="11" fill="#29a35a"/><text x="50" y="55" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" font-family="Arial">$</text></svg></div>
        <div class="body"><h3>Samsung Galaxy S, Z Fold &amp; Z Flip</h3><p>Galaxy S26 and the full S25 lineup (Edge and FE included), Z Fold6 to Z Fold8 Ultra, and Z Flip6 to Z Flip8.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc"><div class="art" style="background:#eef1f6"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="28" y="6" width="44" height="88" rx="11" fill="#17171c"/><rect x="32" y="12" width="36" height="76" rx="7" fill="#dde3ee"/><rect x="32" y="22" width="36" height="9" rx="4.5" fill="#17171c"/><circle cx="50" cy="56" r="11" fill="#29a35a"/><text x="50" y="61" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" font-family="Arial">$</text></svg></div>
        <div class="body"><h3>Google Pixel 10 &amp; 11</h3><p>Pixel 11, 11 Pro, 11 Pro XL, 11 Pro Fold, plus Pixel 10, 10 Pro, 10 Pro XL and 10 Pro Fold.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc"><div class="art" style="background:#eef3f0"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="16" y="14" width="68" height="72" rx="8" fill="#17171c"/><rect x="21" y="19" width="58" height="62" rx="4" fill="#dcebe1"/><circle cx="50" cy="50" r="11" fill="#29a35a"/><text x="50" y="55" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" font-family="Arial">$</text></svg></div>
        <div class="body"><h3>iPad, iPad Air &amp; iPad Pro</h3><p>iPad 10th generation and newer, plus iPad Air and iPad Pro with M4 and newer.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
      <article class="svc"><div class="art" style="background:#f1f2f4"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="20" y="22" width="60" height="42" rx="4" fill="#17171c"/><rect x="24" y="26" width="52" height="34" rx="2" fill="#dfe1e6"/><path d="M10 68h80l-6 8H16z" fill="#17171c"/><circle cx="50" cy="43" r="10" fill="#29a35a"/><text x="50" y="48" text-anchor="middle" font-size="12" font-weight="800" fill="#fff" font-family="Arial">$</text></svg></div>
        <div class="body"><h3>MacBook Air &amp; MacBook Pro (M5)</h3><p>MacBook Air 13- and 15-inch with M5, and MacBook Pro 14- and 16-inch with M5, M5 Pro or M5 Max.</p><a class="more" href="/submit/">Get my offer →</a></div></article>
    </div>
    <div class="chipsrow">
      <span class="chip">iPhone Duo</span><span class="chip">iPhone 18 Pro Max</span><span class="chip">iPhone 18 Pro</span><span class="chip">iPhone 17 Pro Max</span><span class="chip">iPhone 17 Pro</span><span class="chip">iPhone Air</span><span class="chip">iPhone 17</span><span class="chip">iPhone 16 Pro Max</span><span class="chip">iPhone 16</span><span class="chip">iPhone 16e</span><span class="chip">iPhone 15 Pro Max</span><span class="chip">iPhone 15</span><span class="chip">iPhone 14 Pro Max</span><span class="chip">iPhone 14</span><span class="chip">Galaxy S26 Ultra</span><span class="chip">Galaxy S26</span><span class="chip">Galaxy S25 Ultra</span><span class="chip">Galaxy S25</span><span class="chip">Galaxy Z Fold8</span><span class="chip">Galaxy Z Fold7</span><span class="chip">Galaxy Z Flip8</span><span class="chip">Galaxy Z Flip7</span><span class="chip">Pixel 11 Pro XL</span><span class="chip">Pixel 11 Pro Fold</span><span class="chip">Pixel 11</span><span class="chip">Pixel 10 Pro</span><span class="chip">Pixel 10</span><span class="chip">iPad Pro (M5)</span><span class="chip">iPad Pro (M4)</span><span class="chip">iPad Air (M4)</span><span class="chip">iPad (A16)</span><span class="chip">iPad 10th gen</span><span class="chip">MacBook Pro (M5 Max)</span><span class="chip">MacBook Pro (M5 Pro)</span><span class="chip">MacBook Pro (M5)</span><span class="chip">MacBook Air (M5)</span>
    </div>
  </div>
</section>

<section class="dark" id="sell">
  <div class="wrap">
    <div>
      <p class="kicker">Don't wait</p>
      <h2>Ready to Sell Your Phone in Los Angeles?</h2>
      <p class="lede">Phones lose value every month they sit in a drawer. Send us your details today and get a cash offer within 24 hours.</p>
      <p style="font-weight:700;margin-top:1.6rem">Good times to sell:</p>
      <div class="signs">
        <div class="sign"><i>!</i><div><b>You just upgraded</b><span>Your old phone is worth the most right after a new model launches.</span></div></div>
        <div class="sign"><i>!</i><div><b>It's sitting in a drawer</b><span>Most phones lose value every month they go unused.</span></div></div>
        <div class="sign"><i>!</i><div><b>Cracked screen</b><span>Get cash for it instead of paying for a repair.</span></div></div>
        <div class="sign"><i>!</i><div><b>Switching carriers</b><span>Sell the old phone before you start the new plan.</span></div></div>
        <div class="sign"><i>!</i><div><b>Need cash fast</b><span>Offer in 24 hours and payment at the meetup.</span></div></div>
      </div>
      <a class="btn btn-red" href="{TEL}" style="margin-top:2rem">Call {PHONE}</a>
    </div>
    {offer_form()}
  </div>
</section>

<section class="sec why">
  <div class="wrap">
    <div class="whyart">
      <svg viewBox="0 0 120 140" aria-hidden="true"><rect x="30" y="8" width="60" height="124" rx="14" fill="#17171c"/><rect x="36" y="16" width="48" height="108" rx="9" fill="#ffffff"/><rect x="48" y="12" width="24" height="5" rx="2.5" fill="#17171c"/><rect x="44" y="40" width="32" height="20" rx="4" fill="#157e3c"/><text x="60" y="54" text-anchor="middle" font-size="12" font-weight="800" fill="#fff" font-family="Arial">$$$</text><rect x="44" y="68" width="32" height="5" rx="2.5" fill="#e4e4e9"/><rect x="44" y="78" width="24" height="5" rx="2.5" fill="#e4e4e9"/><rect x="44" y="98" width="32" height="12" rx="6" fill="#157e3c"/></svg>
      <div class="float"><b>24h</b><span>Offer on every<br>phone submitted</span></div>
    </div>
    <div>
      <p class="kicker">Why choose us</p>
      <h2 style="margin-top:.5rem">LA's Trusted Phone Buyer</h2>
      <p class="body">Selling a used phone online can mean lowball offers, shipping risk and weeks of waiting. We keep it local and simple: a fair offer fast, a safe in-person handoff, and payment on the spot.</p>
      <div class="points">
        <div class="point"><span class="n">01</span><div><h3>Fair market prices</h3><p>Offers based on current resale value and your phone's real condition.</p></div></div>
        <div class="point"><span class="n">02</span><div><h3>Fast offers</h3><p>Every submission gets an offer within 24 hours.</p></div></div>
        <div class="point"><span class="n">03</span><div><h3>Safe transactions</h3><p>All meetups happen at a secure public location in LA, or you can mail your phone in.</p></div></div>
        <div class="point"><span class="n">04</span><div><h3>Open every day</h3><p>8am to 8pm, seven days a week.</p></div></div>
      </div>
      <a class="btn btn-navy" href="{TEL}" style="margin-top:1.8rem">Call {PHONE}</a>
    </div>
  </div>
</section>

{reviews_html()}

<section class="sec" id="how">
  <div class="wrap">
    <div class="sechead center" style="text-align:center">
      <p class="kicker">How it works</p>
      <h2>How Selling Your Phone Works</h2>
      <p>From first message to cash in hand, usually within a day or two.</p>
    </div>
    <div class="process">
      <div class="proc"><h3>Send your details</h3><p>Call, text or fill out the form with your model, condition and IMEI. Photos help us make an accurate offer.</p></div>
      <div class="proc"><h3>Get your offer</h3><p>We review your phone and send a firm cash offer within 24 hours.</p></div>
      <div class="proc"><h3>Meet up or mail it in</h3><p>Meet us at our safe public meetup spot in Los Angeles, or ship your phone free with our prepaid label.</p></div>
      <div class="proc"><h3>Get paid</h3><p>We check the phone in person and pay you on the spot.</p></div>
    </div>
  </div>
</section>

<section class="sec soft" id="mail">
  <div class="wrap">
    <div class="sechead">
      <p class="kicker">Two ways to sell</p>
      <h2>Meet in Los Angeles or Mail It In for Free</h2>
      <p>Pick whatever is easier for you. Questions? Call or text {PHONE}.</p>
    </div>
    <div class="ways">
      <div class="way">
        <span class="waytag">In person</span>
        <h3>Meet us in Los Angeles</h3>
        <p>Meet at our safe, public meetup spot in LA. We check your phone in front of you and pay you on the spot.</p>
        <ul class="checks"><li>Safe public location</li><li>Paid on the spot</li><li>Open 8am – 8pm daily</li></ul>
        <a class="btn btn-navy" href="{TEL}">Schedule a Meetup</a>
      </div>
      <div class="way">
        <span class="waytag green">By mail</span>
        <h3>Mail your phone in for free</h3>
        <p>Can't meet in person? We send you a free prepaid shipping label. You don't pay anything to ship.</p>
        <ol class="mailsteps">
          <li><b>Get your offer.</b> Submit your phone online or call/text us.</li>
          <li><b>Ship it free.</b> Accept the offer and we send you a prepaid shipping label. Pack your phone securely and drop it off.</li>
          <li><b>Get paid.</b> Once your phone arrives and checks out, we pay you by Zelle, PayPal, Cash App or check.</li>
        </ol>
        <a class="btn btn-red" href="/submit/">Get My Mail-In Offer</a>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="sechead">
      <p class="kicker">FAQ</p>
      <h2>Questions About Selling Your Phone</h2>
    </div>
    <div class="faq">
      {faq_html}
    </div>
  </div>
</section>
''' + FINAL + "</main>\n" + FOOTER
write("/", home)

# ---------------- SUBMIT ----------------
submit = head("Submit Your Phone for a Free Cash Offer | Cash for Phones in LA",
              "Tell us about your phone and get a free cash offer within 24 hours. iPhone 14 and newer, Samsung Galaxy S25 and newer, Z Fold, Z Flip, Google Pixel 10 and newer, iPads and M5 MacBooks. Meet in Los Angeles or mail it in.",
              "/submit/") + header("/submit/") + f'''
<main>
<section class="pagehero"><div class="wrap">
  <p class="kicker" style="color:var(--gold)">Free offer</p>
  <h1>Submit Your Device</h1>
  <p>Fill out the form below to get a free offer for your phone. We'll review it and get back to you within 24 hours.</p>
</div></section>
<section class="sec soft">
  <div class="wrap twocol">
    {offer_form("h2", "Device information")}
    <aside class="panel dark">
      <h2>Prefer to call?</h2>
      <p style="margin-top:.4rem">Skip the form and get an offer over the phone. Our team is available to help you right now.</p>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call {PHONE}</a>
      <div class="info">
        <div><small>Email</small><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div>
        <div><small>Hours</small><b>8am – 8pm daily</b></div>
        <div><small>Need your IMEI?</small><span>Dial *#06# or see our <a href="/imei-instructions/" style="color:var(--white)">IMEI instructions</a>.</span></div>
      </div>
    </aside>
  </div>
</section>
</main>
''' + FOOTER
write("/submit/", submit)

# ---------------- IMEI ----------------
def howto(title, steps, tips):
    s = "".join(f"<li>{x}</li>" for x in steps); t = "".join(f"<li>{x}</li>" for x in tips)
    return f'<div class="howto"><h2 style="font-size:1.25rem">{title}</h2><ol>{s}</ol><div class="tips"><b>Tips</b><ul>{t}</ul></div></div>'
imei = head("How to Find Your IMEI Number | Cash for Phones in LA",
            "Find your iPhone, Samsung Galaxy or Google Pixel's 15-digit IMEI number in seconds. Dial *#06# or follow these steps.",
            "/imei-instructions/") + header("/imei-instructions/") + f'''
<main>
<section class="pagehero"><div class="wrap">
  <p class="kicker" style="color:var(--gold)">IMEI help</p>
  <h1>How to Find Your IMEI Number</h1>
  <p>Your IMEI (International Mobile Equipment Identity) is a unique 15-digit number that identifies your device. The fastest way: open the Phone app and dial <b>*#06#</b>.</p>
</div></section>
<section class="sec soft">
  <div class="wrap">
    <div class="steps3" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))">
      {howto("iPhone", ["Open the Phone app and dial <code>*#06#</code>", "Your IMEI number appears on screen right away", "Or go to Settings › General › About", "Scroll down to find your IMEI"], ["The IMEI is a 15-digit number", "Take a screenshot for easy reference", "Dual SIM iPhones have two IMEI numbers"])}
      {howto("Samsung Galaxy &amp; Google Pixel", ["Open the Phone app and dial <code>*#06#</code>", "Your IMEI number appears on screen right away", "Or go to Settings › About phone", "Samsung: tap Status information if needed. Pixel: scroll to IMEI"], ["The IMEI is a 15-digit number", "Galaxy Z Fold, Z Flip and Pixel Fold work the same way", "Dual SIM phones have two IMEI numbers"])}
      {howto("If your phone won't turn on", ["Look at the label on the original box", "iPhone: sign in at account.apple.com and open Devices", "Samsung or Pixel: check the SIM tray or the label on the box", "iPhone: connect it to a Mac (Finder) or PC (Apple Devices app) and click the serial number until IMEI appears"], ["US iPhone 14 and newer use eSIM, so there is no SIM tray to check", "Keep your original box for warranty purposes", "Never share your IMEI publicly online"])}
    </div>
    <div class="panel" style="margin-top:2rem">
      <h2>Important information</h2>
      <ul style="margin:.8rem 0 0;padding-left:1.2rem;display:grid;gap:.4rem;color:var(--muted)">
        <li>Your IMEI is unique to your device and cannot be changed.</li>
        <li>Keep your IMEI private. Only share it with trusted buyers or service providers.</li>
        <li>The IMEI is used to verify a device is genuine and not blacklisted.</li>
        <li>Dual SIM phones have two IMEI numbers. You can submit either one.</li>
      </ul>
      <a class="btn btn-red" href="/submit/">Submit My Phone</a>
    </div>
  </div>
</section>
</main>
''' + FINAL + FOOTER
write("/imei-instructions/", imei)

# ---------------- CONTACT ----------------
contact = head("Contact Us | Cash for Phones in LA",
               "Questions about selling your phone in Los Angeles? Call or text (818) 381-6996, email us, or send a message. Open 8am to 8pm daily.",
               "/contact/") + header("/contact/") + f'''
<main>
<section class="pagehero"><div class="wrap">
  <p class="kicker" style="color:var(--gold)">Contact</p>
  <h1>Get in Touch</h1>
  <p>Have questions about selling your phone? Send us a message and we'll respond as soon as possible. For the fastest answer, call or text.</p>
</div></section>
<section class="sec soft">
  <div class="wrap twocol">
    <form class="formcard" action="{FORM}" method="POST">
      <h2 style="font-size:1.25rem;color:var(--navy)">Send us a message</h2>
      <p class="sub">We'll get back to you within 24 hours.</p>
      {hidden("New message - cashforphonesinla.com")}
      <div class="grid2">
        <div class="field"><label for="c-name">Name <span class="req">*</span></label><input id="c-name" name="Name" autocomplete="name" placeholder="Raj Patel" required></div>
        <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="Phone" type="tel" autocomplete="tel" placeholder="(323) 555-0147"></div>
      </div>
      <div class="field"><label for="c-email">Email <span class="req">*</span></label><input id="c-email" name="email" type="email" autocomplete="email" placeholder="raj@example.com" required></div>
      <div class="field"><label for="c-msg">Message <span class="req">*</span></label><textarea id="c-msg" name="Message" rows="5" placeholder="How can we help you?" required></textarea></div>
      <button class="btn btn-red" type="submit">Send Message</button>
    </form>
    <aside class="panel dark">
      <h2>Contact information</h2>
      <div class="info">
        <div><small>Phone</small><b><a href="{TEL}">{PHONE}</a></b><span>Call or text for immediate help</span></div>
        <div><small>Email</small><b><a href="mailto:{EMAIL}">{EMAIL}</a></b><span>We respond within 24 hours</span></div>
        <div><small>Location</small><b>Los Angeles, CA</b><span>Serving all of LA County</span></div>
        <div><small>Business hours</small><b>Every day</b><span>8:00 AM – 8:00 PM</span></div>
      </div>
      <a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call Now</a>
    </aside>
  </div>
</section>
</main>
''' + FOOTER
write("/contact/", contact)

# ---------------- THANKS ----------------
thanks = head("Thank You | Cash for Phones in LA", "We received your message and will get back to you within 24 hours.", "/thanks/",
              '<meta name="robots" content="noindex">\n') + header("") + f'''
<main class="thanks"><div class="wrap">
  <div class="ok">✓</div>
  <h1 style="font-size:2.2rem;color:var(--navy)">Thanks! We got your request.</h1>
  <p style="color:var(--muted);max-width:32rem">We'll call or text you back within 24 hours. Need an answer sooner? Call or text us now.</p>
  <div style="display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center"><a class="btn btn-red" href="{TEL}">{PHONE_SVG}Call {PHONE}</a><a class="btn btn-navy" href="/">Back to Home</a></div>
</div></main>
''' + FOOTER
write("/thanks/", thanks)

# ---------------- PRIVACY / TERMS ----------------
def prose_page(path, title, h1, desc, body):
    return head(f"{title} | Cash for Phones in LA", desc, path) + header("") + f'''
<main>
<section class="pagehero"><div class="wrap"><h1>{h1}</h1><p>Last updated: December 2, 2026</p></div></section>
<section class="sec"><div class="wrap"><div class="prose">{body}</div></div></section>
</main>
''' + FOOTER

privacy_body = f'''
<p>Cash for Phones in LA ("we", "us") buys used phones in the Los Angeles area. This policy explains what information we collect through cashforphonesinla.com and how we use it.</p>
<h2>Information we collect</h2>
<ul><li>Details you send us in our forms: your name, phone number, email address, city or ZIP code, and details about your device such as model, condition and IMEI number.</li><li>Messages you send us by phone, text or email.</li></ul>
<h2>How we use it</h2>
<ul><li>To review your device and send you an offer.</li><li>To contact you about your offer and arrange a meetup or mail-in.</li><li>To check that a device is genuine and not reported lost or stolen.</li></ul>
<h2>Sharing</h2>
<p>We do not sell your personal information. Form submissions are delivered to us by email through a form service (Web3Forms). We may share information when required by law, such as with law enforcement for a device reported stolen.</p>
<h2>Keeping your information</h2>
<p>We keep your information only as long as we need it to handle your request and meet legal requirements.</p>
<h2>Your choices</h2>
<p>You can ask us to see, correct or delete the personal information we hold about you. California residents have these rights under the California Consumer Privacy Act (CCPA).</p>
<h2>Contact</h2>
<p>Questions about this policy? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}.</p>'''
write("/privacy/", prose_page("/privacy/", "Privacy Policy", "Privacy Policy", "How Cash for Phones in LA collects and uses your information.", privacy_body))

terms_body = f'''
<p>These terms apply to your use of cashforphonesinla.com and to selling a device to Cash for Phones in LA ("we", "us").</p>
<h2>Offers</h2>
<ul><li>Offers are free and you are never obligated to accept one.</li><li>Offers are based on the information you provide. The final price is confirmed when we inspect the device in person, and it may change if the device's condition differs from what was described.</li><li>Offers may expire, since used phone values change over time.</li></ul>
<h2>Your device</h2>
<ul><li>You must be the legal owner of the device, or be authorized to sell it.</li><li>We do not buy devices that are reported lost or stolen, or that are blacklisted. We may check the IMEI before buying.</li><li>Back up and remove your personal data before the sale. We are not responsible for data left on a device.</li></ul>
<h2>Meetups and mail-in</h2>
<p>Meetups take place at a secure public location in Los Angeles, and payment is made in person when the sale is completed. For phones sent by mail, we provide a prepaid shipping label, confirm the final price after we receive and inspect the device, and pay by Zelle, PayPal, Cash App or check.</p>
<h2>Website</h2>
<p>We try to keep the information on this website accurate, but it may change without notice. This website is provided as is.</p>
<h2>Contact</h2>
<p>Questions about these terms? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}.</p>'''
write("/terms/", prose_page("/terms/", "Terms of Service", "Terms of Service", "Terms for using cashforphonesinla.com and selling a device to Cash for Phones in LA.", terms_body))

# ---------------- 404 ----------------
nf = head("Page Not Found | Cash for Phones in LA", "This page doesn't exist.", "/404.html", '<meta name="robots" content="noindex">\n') + header("") + f'''
<main class="thanks"><div class="wrap">
  <div class="ok">?</div>
  <h1 style="font-size:2.2rem;color:var(--navy)">Page not found</h1>
  <p style="color:var(--muted)">This page doesn't exist. Head back home, or call us if you want to sell a phone.</p>
  <div style="display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center"><a class="btn btn-navy" href="/">Back to Home</a><a class="btn btn-red" href="{TEL}">Call {PHONE}</a></div>
</div></main>
''' + FOOTER
open(os.path.join(ROOT, "404.html"), "w").write(nf)

# ---------------- misc ----------------
open(os.path.join(ROOT, "CNAME"), "w").write("www.cashforphonesinla.com\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/", "/submit/", "/imei-instructions/", "/contact/", "/privacy/", "/terms/"]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-02</lastmod></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, ".nojekyll"), "w").write("")
open(os.path.join(ROOT, "README.md"), "w").write("# cashforphonesinla.com\n\nStatic website for Cash for Phones in LA. Plain HTML + CSS, no build step.\n\n- Pages: `index.html`, `submit/`, `imei-instructions/`, `contact/`, `privacy/`, `terms/`, `thanks/`\n- Styles: `assets/style.css`\n- Forms post to Web3Forms (submissions also saved in the Web3Forms dashboard)\n- Edit `tools/build.py`, then run `python3 tools/build.py` to regenerate every page\n- Hosted on GitHub Pages (`CNAME` sets the custom domain)\n")
print("built")
