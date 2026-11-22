#!/usr/bin/env python3
"""Three Monkeys Ice Cream Parlour — template v2 generator (websites lane, t_47d8f0d8, 2026-11-22).
Copy discipline: only facts verified on the card / Post & Courier, Charleston Happenings,
What Now Charleston and Folly Current reporting. No prices (none announced); hours and phone
as published (P&C feature + listed number in Apple Maps/directories). Soft-serve and Ninety-Nine
appear only as Folly-Beach-era history; shake lineup hedged as returning per What Now reporting.
Output: public/*.html + sitemap.xml + robots.txt. Run before `railway up`."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://threemonkeys-demo.up.railway.app"
BUILT = "2026-11-22"

NAP_LINE = "915 Folly Road, Unit P, Charleston, SC 29412"
ADDRESS_HTML = "915 Folly Road, Unit P<br>James Island &middot; Charleston, SC 29412"
MAP_Q = "915+Folly+Rd+Unit+P,+Charleston,+SC+29412"
TEL = "+18433533785"
PHONE_TXT = "(843) 353-3785"
HRS_TXT = "Noon to 9:15 pm<br>Tuesday &ndash; Sunday"
HRS_ONELINE = "Noon to 9:15 pm, Tuesday through Sunday &mdash; closed Mondays"
FB = "https://www.facebook.com/p/Three-Monkeys-Ice-Cream-100067346898830"
IG = "https://www.instagram.com/three_monkeys_folly/"
PC_URL = "https://www.postandcourier.com/business/retail/charleston-three-monkeys-ice-cream-shop-bar-restaurant-coffee/article_76334606-1e79-443e-9160-d309f6fd59ec.html"
GEO = json.load(open(os.path.join(HERE, "geo.json")))

# ---------------------------------------------------------------- icons (hand-rolled SVG, aria-hidden)
SCOOT = ('<svg class="scoot" viewBox="0 0 32 40" aria-hidden="true" focusable="false">'
         '<path d="M9 21h14l-5 17c-.6 2-2.4 2-3 0z" fill="#dd9a35" stroke="#38220f" stroke-width="1.4"/>'
         '<circle cx="16" cy="17.5" r="6.4" fill="#3f7a5f" stroke="#38220f" stroke-width="1.4"/>'
         '<circle cx="16" cy="10" r="6" fill="#f2e0c3" stroke="#38220f" stroke-width="1.4"/>'
         '<circle cx="16" cy="3.6" r="2.4" fill="#b0392f" stroke="#38220f" stroke-width="1.2"/>'
         '<path d="M12 15c1.2-1 2.6-1 3.8 0" stroke="#38220f" stroke-width="1.1" fill="none"/></svg>')
ICONE = ('<svg class="ic" viewBox="0 0 32 32" aria-hidden="true" focusable="false">'
         '<path d="M8 16h16l-6 13c-.5 1.2-2 1.2-2.6 0z" fill="#e8c685" stroke="#38220f" stroke-width="1.6"/>'
         '<circle cx="16" cy="12" r="7" fill="#b0392f" stroke="#38220f" stroke-width="1.6"/>'
         '<circle cx="16" cy="4.4" r="1.8" fill="#38220f"/></svg>')
ICUP = ('<svg class="ic" viewBox="0 0 32 32" aria-hidden="true" focusable="false">'
        '<path d="M6 12h17v9a7 7 0 0 1-7 7h-3a7 7 0 0 1-7-7z" fill="#f2e0c3" stroke="#38220f" stroke-width="1.6"/>'
        '<path d="M23 14h3a3.2 3.2 0 0 1 0 6.4h-2" fill="none" stroke="#38220f" stroke-width="1.6"/>'
        '<path d="M11 6c-1 1.6 1 2.4 0 4M16 6c-1 1.6 1 2.4 0 4" fill="none" stroke="#b0392f" stroke-width="1.6"/>'
        '<path d="M4 30h22" stroke="#38220f" stroke-width="1.6"/></svg>')
IPINT = ('<svg class="ic" viewBox="0 0 32 32" aria-hidden="true" focusable="false">'
         '<path d="M9 5h14l-1.6 22a2.4 2.4 0 0 1-2.4 2.2h-6A2.4 2.4 0 0 1 10.6 27z" fill="#38220f" stroke="#38220f" stroke-width="1.4"/>'
         '<path d="M9.6 12.6c2.4-1.6 4-1.6 6.4 0s4 1.6 6.4 0L21.2 7H10.8z" fill="#e8c685" stroke="none"/>'
         '<circle cx="14" cy="18.6" r="1" fill="#f2e0c3"/><circle cx="17" cy="22" r="1" fill="#f2e0c3"/>'
         '<circle cx="15.6" cy="25.4" r=".9" fill="#f2e0c3"/></svg>')
ISHAKE = ('<svg class="ic" viewBox="0 0 32 32" aria-hidden="true" focusable="false">'
          '<path d="M9 12h14l-1.6 16.4a2 2 0 0 1-2 1.6h-6.8a2 2 0 0 1-2-1.6z" fill="#f2e0c3" stroke="#38220f" stroke-width="1.6"/>'
          '<circle cx="12.4" cy="9.6" r="3.4" fill="#b0392f" stroke="#38220f" stroke-width="1.3"/>'
          '<circle cx="19.6" cy="9.6" r="3.4" fill="#3f7a5f" stroke="#38220f" stroke-width="1.3"/>'
          '<path d="M21 8l3-5" stroke="#b0392f" stroke-width="1.6"/></svg>')

WM = ('<svg class="wm-ic" viewBox="0 0 32 40" aria-hidden="true" focusable="false">'
      '<path d="M9 21h14l-5 17c-.6 2-2.4 2-3 0z" fill="#e8c685" stroke="#38220f" stroke-width="1.5"/>'
      '<circle cx="16" cy="17.5" r="6.4" fill="#3f7a5f" stroke="#38220f" stroke-width="1.5"/>'
      '<circle cx="16" cy="10" r="6" fill="#f2e0c3" stroke="#38220f" stroke-width="1.5"/>'
      '<circle cx="16" cy="3.6" r="2.4" fill="#b0392f" stroke="#38220f" stroke-width="1.3"/></svg>')

HEADER = ('<a class="skip" href="#main">Skip to content</a>\n'
          '<header class="site"><div class="hdr-awning" aria-hidden="true"></div>'
          '<div class="wrap hdr">'
          f'<a class="wm" href="/">{WM}<span>Three <em>Monkeys</em><small>Ice Cream Parlour</small></span></a>'
          '<nav aria-label="Site"><ul>'
          '<li><a href="/menu">Menu</a></li>'
          '<li><a href="/crazy-shakes">Shakes</a></li>'
          '<li><a href="/our-story">Our Story</a></li>'
          '<li><a href="/visit">Visit</a></li>'
          '</ul></nav>'
          f'<a class="btn sm" href="tel:{TEL}">Call {PHONE_TXT}</a>'
          '</div></header>')

FOOTER = ('<footer class="site"><div class="wrap foottop">'
          f'<div><p class="fbrand">{WM}Three <em>Monkeys</em></p>'
          '<p class="ftag">Scoops up front &middot; Coffee at the counter &middot; Bar in back &middot; James Island, SC</p>'
          '<div class="fnaps"><p class="ftown">Find us</p>'
          f'<address class="addr">{ADDRESS_HTML}</address>'
          f'<p class="fhrs">{HRS_TXT}<br>Closed Mondays</p>'
          f'<p class="fcall"><a href="tel:{TEL}">{PHONE_TXT}</a> &middot; <a href="/contact">Send a note</a></p></div></div>'
          '<nav aria-label="Footer"><ul>'
          '<li><a href="/menu">Menu board</a></li>'
          '<li><a href="/scoops">Scoops &amp; sundaes</a></li>'
          '<li><a href="/crazy-shakes">Crazy Shakes</a></li>'
          '<li><a href="/coffee-bar">Coffee &amp; bar</a></li>'
          '<li><a href="/our-story">Our story</a></li>'
          '<li><a href="/visit">Visit</a></li>'
          '<li><a href="/contact">Contact</a></li>'
          '<li><a href="/privacy">Privacy</a></li>'
          '</ul></nav>'
          '<div class="ffollow"><p class="ftown">Follow the board</p><ul>'
          f'<li><a href="{FB}" rel="noopener">Facebook</a></li>'
          f'<li><a href="{IG}" rel="noopener">Instagram</a></li></ul>'
          '<p class="fpress">In the news:<br>'
          f'<a href="{PC_URL}" rel="noopener">Post &amp; Courier: the opening</a></p></div>'
          '</div><div class="wrap"><p class="footline">'
          f'&copy; 2026 Three Monkeys Ice Cream Parlour &middot; Ice cream up front, a bar in back &middot; {NAP_LINE}'
          '</p></div></footer>')

def head(title, desc, path, og=True):
    canonical = ORIGIN + ("" if path == "/" else path)
    ogblock = ""
    if og:
        ogblock = (f'<meta property="og:type" content="website">\n'
                   f'<meta property="og:site_name" content="Three Monkeys Ice Cream Parlour">\n'
                   f'<meta property="og:title" content="{title}">\n'
                   f'<meta property="og:description" content="{desc}">\n'
                   f'<meta property="og:url" content="{canonical}">\n'
                   f'<meta property="og:image" content="{ORIGIN}/og.png">\n'
                   f'<meta name="twitter:card" content="summary_large_image">\n'
                   f'<meta name="twitter:title" content="{title}">\n'
                   f'<meta name="twitter:description" content="{desc}">\n'
                   f'<meta name="twitter:image" content="{ORIGIN}/og.png">\n')
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<!-- BUILT-{BUILT} -->\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{title}</title>\n'
            f'<meta name="description" content="{desc}">\n'
            '<meta name="robots" content="noindex, nofollow">\n'
            f'<link rel="canonical" href="{canonical}">\n'
            + ogblock +
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            '<link rel="stylesheet" href="/style.css">\n</head>')

def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=1) + '\n</script>\n'

def page(title, desc, path, body, ldobj=None, og=True):
    return (head(title, desc, path, og) + (ldobj or "") + '<body>\n' + HEADER +
            '\n<main id="main">\n' + body + '\n</main>\n' + FOOTER + '\n</body>\n</html>\n')

def faq(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in items]}

def crumb(steps):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
        for i, (n, p) in enumerate(steps)]}

def svc(name, desc, slug):
    return {"@type": "Service", "name": name, "description": desc,
            "url": ORIGIN + slug, "provider": {"@id": ORIGIN + "/#shop"},
            "areaServed": {"@type": "Place", "name": "James Island, Charleston, South Carolina"}}

# ---------------------------------------------------------------- HOME
HOME_LDS = {"@graph": [
    {"@type": "WebSite", "@id": ORIGIN + "/#website", "name": "Three Monkeys Ice Cream Parlour", "url": ORIGIN + "/"},
    {"@type": "WebPage", "@id": ORIGIN + "/#webpage",
     "name": "Three Monkeys Ice Cream Parlour — Scoops, Coffee and a Neighborhood Bar, James Island, Charleston SC",
     "url": ORIGIN + "/", "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#shop"}},
    {"@type": "IceCreamParlor", "@id": ORIGIN + "/#shop", "name": "Three Monkeys Ice Cream Parlour",
     "description": ("Family-run hard-scoop ice cream parlor with coffee and a fully stocked bar in back, "
                     "at 915 Folly Road, Unit P on James Island, Charleston, South Carolina. Opened August 1, 2026. "
                     "Owners: John and Stephanie Teevan."),
     "url": ORIGIN + "/", "image": ORIGIN + "/og.png",
     "telephone": "+1 843 353 3785",
     "address": {"@type": "PostalAddress", "streetAddress": "915 Folly Road, Unit P",
                 "addressLocality": "Charleston", "addressRegion": "SC", "postalCode": "29412",
                 "addressCountry": "US"},
     "geo": {"@type": "GeoCoordinates", "latitude": GEO["lat"], "longitude": GEO["lon"]},
     "openingHoursSpecification": [{
         "@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
         "opens": "12:00", "closes": "21:15"}],
     "servesCuisine": ["Ice cream", "Desserts", "Coffee"],
     "foundingPerson": [{"@type": "Person", "name": "John Teevan"}, {"@type": "Person", "name": "Stephanie Teevan"}],
     "sameAs": [FB, IG]},
    faq([
        ("When are you open?",
         "Noon to 9:15 pm, Tuesday through Sunday. Closed Mondays."),
        ("Do you make the ice cream here?",
         "We scoop premium flavors made locally by Wholly Cow, a Charleston creamery. The flavors rotate — the board shows the day's lineup."),
        ("Can parents have a drink while the kids eat ice cream?",
         "That's the whole layout: ice cream counter up front, a fully stocked bar with couches in back. Beer, wine, cocktails and coffee are on the bar side."),
        ("Where are you exactly?",
         "915 Folly Road, Unit P, on James Island, Charleston, SC 29412."),
        ("What's on the menu right now?",
         "Hard-scoop cones, kid-size scoops and sundaes; specialty shakes are expected back from the original Folly Beach days — check the board. Coffee is from Foresight in Mount Pleasant; the bar pours Guinness, wine and cocktails with Cannon Distillery spirits.")])]}

HOME = page(
    "Ice Cream, Coffee &amp; a Neighborhood Bar — Three Monkeys Ice Cream Parlour, James Island, Charleston SC",
    "Family-run ice cream parlor with coffee and a fully stocked bar in back, at 915 Folly Road on James Island, Charleston, SC. Scoops from Wholly Cow, Foresight Coffee, Guinness and cocktails. Noon–9:15 Tue–Sun.",
    "/",
    f'''
<section class="band cream herol"><div class="awning" aria-hidden="true"></div><div class="wrap split">
  <div class="hero-copy">
    <p class="eyebrow">James Island &middot; Charleston, SC</p>
    <h1>Ice cream up front.<br><em>Guinness in the back.</em></h1>
    <p class="lede">A family-run scoop shop with a fully stocked bar on Folly Road.
    The kids get cones and sundaes; you get a cocktail on the couch. Nobody has to negotiate.</p>
    <div class="ctarow"><a class="btn" href="tel:{TEL}">Call {PHONE_TXT}</a>
    <a class="btn ghost" href="/menu">See the menu board</a></div>
    <p class="factsline">915 Folly Road, Unit P &middot; Noon&ndash;9:15, Tue&ndash;Sun &middot; Closed Mondays</p>
  </div>
  <div class="hero-art" aria-hidden="true">{SCOOT}<p class="artnote">three scoops,<br>one family</p></div>
</div></section>

<section class="band paper"><div class="wrap">
  <p class="eyebrow">Three counters, one room</p>
  <h2 class="sec">Scoops, coffee and a real bar</h2>
  <p class="secsub">Opened August 1, 2026 in the old gym at 915 Folly Road &mdash; the ice cream side
  came together in late July, the bar in back a few days later.</p>
  <div class="pillars">
    <div class="card">{ICONE}<h3>Scoops &amp; sundaes</h3>
      <p>Hard-scoop cones, kid-size scoops and sundaes, all from Wholly Cow, a Charleston
      creamery. The flavors rotate &mdash; ask about the board.</p>
      <p class="morelink"><a href="/scoops">Scoops &amp; sundaes &rarr;</a></p></div>
    <div class="card">{ICUP}<h3>Coffee</h3>
      <p>Foresight Coffee out of Mount Pleasant, poured at the counter and carried to
      the tables for two.</p>
      <p class="morelink"><a href="/coffee-bar">Coffee &amp; bar &rarr;</a></p></div>
    <div class="card">{IPINT}<h3>The bar in back</h3>
      <p>Guinness, wine and cocktails built on Cannon Distillery spirits, on couches in
      the back room &mdash; open the same hours as the scoops.</p>
      <p class="morelink"><a href="/coffee-bar">Coffee &amp; bar &rarr;</a></p></div>
  </div>
</div></section>

<section class="band ink"><div class="wrap split">
  <div>
    <p class="eyebrow gold">On the board</p>
    <h2 class="sec lg">Charleston Sea Turtle</h2>
    <p class="bodycopy light">Salted caramel ice cream with caramel ribbon and mini turtle candies &mdash;
    a scoop named for the waters off James Island. Butter pecan sits beside it, and the Wholly Cow
    rotation keeps changing week to week.</p>
    <div class="ctarow"><a class="btn gold" href="/scoops">See the scoops</a>
    <a class="btn ghost cream" href="/menu">The whole board</a></div>
  </div>
  <aside class="boardcard">
    <p class="boardhd">This week&rsquo;s scoops</p>
    <p class="boardrow"><b>Charleston Sea Turtle</b><span>salted caramel &middot; caramel ribbon &middot; mini turtle candies</span></p>
    <p class="boardrow"><b>Butter Pecan</b><span>a standing favorite</span></p>
    <p class="boardfine">Flavors rotate &mdash; whatever Wholly Cow's making, that's tonight's board.</p>
  </aside>
</div></section>

<section class="band quote"><div class="wrap narrow center">
  <p class="qmark" aria-hidden="true">&ldquo;</p>
  <blockquote>Our vision is a simple one: to create a neighborhood gathering place where friends,
  families and neighbors come together over ice cream, coffee and connections.
  <cite>&mdash; Stephanie Teevan, co-owner</cite></blockquote>
  <div class="ctarow center"><a class="btn" href="/our-story">The family behind the counter</a></div>
</div></section>

<section class="band pist"><div class="wrap narrow">
  <h2 class="sec">First time down Folly Road?</h2>
  <p class="bodycopy">The parlor fills up on weeknights and weekends &mdash; the press called it
  &ldquo;the thing most new places spend two years trying to buy: a room that fills on its own.&rdquo;
  Bring the kids early, grab a table, and let the bar-side order come to you.</p>
  <div class="ctarow"><a class="btn cream" href="/visit">Plan a visit</a>
  <a class="btn ghost cream" href="tel:{TEL}">{PHONE_TXT}</a></div>
</div></section>
''',
    ld(HOME_LDS))

# ---------------------------------------------------------------- MENU
MENU_LDS = {"@graph": [
    {"@type": "WebPage", "name": "The Menu Board — Three Monkeys Ice Cream Parlour, James Island Charleston SC", "url": ORIGIN + "/menu",
     "isPartOf": {"@id": ORIGIN + "/#website"}},
    svc("Ice cream and dessert counter", "Hard-scoop cones, kid-size scoops, sundaes and specialty shakes from locally made Wholly Cow ice cream.", "/scoops"),
    svc("Coffee and bar service", "Foresight Coffee from Mount Pleasant, plus beer, wine and cocktails with Cannon Distillery spirits at the bar in back.", "/coffee-bar"),
    crumb([("Home", "/"), ("Menu", "/menu")]),
    faq([
        ("What flavors are on the board?",
         "The Wholly Cow rotation changes; the board lists the day's scoops. Charleston Sea Turtle and butter pecan were the opening-week standouts."),
        ("Are there prices online?",
         "Prices are posted on the counter board — nothing prints them online yet, so nothing here is a price promise."),
        ("Is there a full bar?",
         "Yes: beer (including Guinness), wine and cocktails built on Cannon Distillery spirits, poured in the back room during the same hours as the ice cream."),
        ("Do you have coffee?",
         "Foresight Coffee, roasted in Mount Pleasant, poured at the counter.")])]}

MENU = page(
    "The Menu Board: Scoops, Shakes, Coffee &amp; Bar — Three Monkeys Ice Cream, James Island Charleston SC",
    "What's on the counter at Three Monkeys: rotating Wholly Cow scoops, cones, kid-size scoops, sundaes, monster Crazy Shakes, Foresight Coffee and a stocked bar. James Island, Charleston SC.",
    "/menu",
    f'''
<section class="band ink herol"><div class="wrap">
  <p class="eyebrow gold">The board</p>
  <h1>What's on tonight</h1>
  <p class="lede">Ice cream counter up front, coffee at the counter's end, bar in back. The scoops
  rotate with whatever Wholly Cow is churning &mdash; here's the shape of the menu.</p>
</div></section>

<section class="band ink board"><div class="wrap">
  <div class="board-grid">
  <div class="board-sec">
    <p class="board-kicker">Scoops &amp; sundaes</p>
    <div class="mitem"><b>Hard-scoop cones</b><span>scoops from Wholly Cow, a Charleston creamery — flavors rotate, ask about the board</span></div>
    <div class="mitem"><b>Kid-size scoops</b><span>made for small hands and bigger appetites</span></div>
    <div class="mitem"><b>Sundaes</b><span>built at the counter — ask what's spinning today</span></div>
    <p class="boardnote">Flavors in stock at opening included Charleston Sea Turtle (salted caramel,
    caramel ribbon, mini turtle candies) and butter pecan.</p>
  </div>
  <div class="board-sec">
    <p class="board-kicker">Crazy Shakes <span class="soon">expected back &mdash; check the board</span></p>
    <div class="mitem"><b>Birthday Shake</b><span>birthday-cake ice cream, sprinkles, lollipops, a cupcake, frosting and whipped cream</span></div>
    <div class="mitem"><b>Magically Delicious</b><span>mint chocolate chip, fudge swirl, cereal marshmallows, chocolate gold coins, buttercream and whipped cream</span></div>
    <div class="mitem"><b>Coffee &amp; Donuts</b><span>cappuccino-chip ice cream, espresso, donuts, chocolate chips and buttercream</span></div>
    <div class="mitem"><b>Chocolate on Chocolate</b><span>very-chocolate ice cream, milk-chocolate icing, chips, brownie and chocolate whipped cream</span></div>
    <p class="boardnote">These are the monster shakes that made the original Folly Beach counter
    famous; the family is bringing the lineup back to James Island. <a href="/crazy-shakes">Full shake stories &rarr;</a></p>
  </div>
  <div class="board-sec">
    <p class="board-kicker">Coffee</p>
    <div class="mitem"><b>Foresight Coffee</b><span>roasted in Mount Pleasant, poured at the counter</span></div>
  </div>
  <div class="board-sec">
    <p class="board-kicker">The bar in back</p>
    <div class="mitem"><b>Guinness</b><span>on tap, poured proper</span></div>
    <div class="mitem"><b>Beer, wine &amp; cocktails</b><span>cocktails built on Cannon Distillery spirits, Charleston's own</span></div>
    <p class="boardnote">The bar runs the same hours as the scoops &mdash; noon to 9:15, Tuesday through Sunday.</p>
  </div>
  </div>
  <p class="pricefine">Prices live on the counter board &mdash; nothing here is a price promise.</p>
</div></section>

<section class="band cream"><div class="wrap center">
  <div class="ctarow center"><a class="btn" href="/scoops">Scoops &amp; sundaes</a>
  <a class="btn ghost" href="/coffee-bar">Coffee &amp; bar</a>
  <a class="btn ghost" href="/visit">Hours and directions</a></div>
</div></section>
''',
    ld(MENU_LDS))

# ---------------------------------------------------------------- SCOOPS
SCOOPS_LDS = {"@graph": [
    {"@type": "WebPage", "name": "Scoops, Cones and Sundaes — Three Monkeys Ice Cream, James Island Charleston SC", "url": ORIGIN + "/scoops",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#shop"}},
    svc("Hard-scoop ice cream, cones and sundaes", "Rotating Wholly Cow scoops served in cones, kid-size scoops and made-to-order sundaes at 915 Folly Road.", "/scoops"),
    crumb([("Home", "/"), ("Menu", "/menu"), ("Scoops", "/scoops")]),
    faq([
        ("Where does the ice cream come from?",
         "Wholly Cow, a creamery here in Charleston. The Teevans worked with them on the original Folly Beach shop and kept the partnership for the new one."),
        ("Is it made here?",
         "It's made locally by Wholly Cow and scooped here — local product, not made in-house."),
        ("What's good for kids?",
         "Kid-size scoops were built into the menu on purpose. Sundaes and the shake lineup skew big-kid, and the cones work for everyone."),
        ("Do you still do soft serve and the Ninety-Nine?",
         "The Ninety-Nine — vanilla soft serve with a chocolate flake, the Irish cone John grew up on — was a Folly Beach signature. Check the board for what's spinning on the James Island counter.")])]}

SCOOPS = page(
    "Hard-Scoop Scoops, Cones &amp; Sundaes — Three Monkeys Ice Cream, James Island Charleston SC",
    "Hard-scoop cones, kid-size scoops and sundaes at Three Monkeys, scooped from locally made Wholly Cow flavors that rotate weekly. James Island, Charleston SC.",
    "/scoops",
    f'''
<section class="band cream herol"><div class="wrap">
  <p class="eyebrow">The scoops</p>
  <h1>Charleston-made, scooped here</h1>
  <p class="lede">The ice cream comes from Wholly Cow, a creamery right here in Charleston &mdash;
  the same partner behind the original Folly Beach counter. Flavors rotate; the board always
  shows tonight&rsquo;s lineup.</p>
  <div class="ctarow"><a class="btn" href="tel:{TEL}">Call {PHONE_TXT}</a>
  <a class="btn ghost" href="/visit">Hours and directions</a></div>
</div></section>

<section class="band paper"><div class="wrap splitgrid">
  <div class="infocard"><h3 class="infh">The current favorites</h3>
    <div class="flavrow"><b>Charleston Sea Turtle</b><span>salted caramel ice cream, caramel ribbon and mini turtle milk-chocolate candies</span></div>
    <div class="flavrow"><b>Butter Pecan</b><span>a standing favorite, always near the front of the case</span></div>
    <p class="note">New Wholly Cow flavors land every week &mdash; ask what just came in.</p></div>
  <div class="infocard"><h3 class="infh">Ways to order</h3>
    <div class="flavrow"><b>Cones</b><span>one scoop or two, the way it should be</span></div>
    <div class="flavrow"><b>Kid-size scoops</b><span>sized for small hands, priced for the whole crew — ask the counter</span></div>
    <div class="flavrow"><b>Sundaes</b><span>built to order; the press called them the after-dinner ritual of the room</span></div>
    <p class="note">Prices are on the board at the counter.</p></div>
</div></section>

<section class="band mist"><div class="wrap narrow">
  <h2 class="sec">The board changes. That&rsquo;s the point.</h2>
  <p class="bodycopy">Wholly Cow keeps its lineup moving, so the case moves with it. The Teevans
  picked the partnership deliberately — local product, rotating flavors, a reason to come back
  next week and the week after.</p>
  <div class="ctarow"><a class="btn" href="/crazy-shakes">The shakes</a>
  <a class="btn ghost" href="/menu">The whole board</a></div>
</div></section>
''',
    ld(SCOOPS_LDS))

# ---------------------------------------------------------------- CRAZY SHAKES
SHAKES_LDS = {"@graph": [
    {"@type": "WebPage", "name": "Crazy Shakes — Three Monkeys Ice Cream, James Island Charleston SC", "url": ORIGIN + "/crazy-shakes",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#shop"}},
    svc("Specialty Crazy Shakes", "Over-the-top milkshakes from the original Three Monkeys counter — Birthday Shake, Magically Delicious, Coffee & Donuts and Chocolate on Chocolate — expected back at the James Island shop.", "/crazy-shakes"),
    crumb([("Home", "/"), ("Menu", "/menu"), ("Crazy Shakes", "/crazy-shakes")]),
    faq([
        ("Are the Crazy Shakes on the menu now?",
         "They made the original Folly Beach counter famous and the family is bringing the lineup back — the board at the counter is the authority on what's shaking tonight."),
        ("What is the Birthday Shake?",
         "Birthday-cake ice cream with sprinkles, lollipops, a whole cupcake, frosting and whipped cream."),
        ("What is the Magically Delicious?",
         "Mint chocolate chip ice cream with fudge swirl, cereal marshmallows, chocolate gold coins, buttercream frosting and whipped cream."),
        ("Can the shakes be shared?",
         "They're built big — two spoons and half the battle is saving one for later.")])]}

SHAKES = page(
    "Crazy Shakes: Birthday Shake &amp; Magically Delicious — Three Monkeys Ice Cream, James Island Charleston SC",
    "The monster milkshakes that made the original Three Monkeys famous on Folly Beach — Birthday Shake, Magically Delicious, Coffee & Donuts, Chocolate on Chocolate — expected back at the James Island counter.",
    "/crazy-shakes",
    f'''
<section class="band ink herol"><div class="wrap">
  <p class="eyebrow gold">Crazy Shakes</p>
  <h1>The shakes that crossed the bridge</h1>
  <p class="lede">On Folly Beach, people drove over for these. Monster milkshakes, built like
  desserts that already knew they were famous &mdash; the lineup the family is bringing back to the
  James Island counter. Ask the board for tonight&rsquo;s monsters.</p>
</div></section>

<section class="band ink board"><div class="wrap">
  <div class="board-sec wide">
    <div class="mitem"><b>Birthday Shake</b><span>birthday-cake ice cream, sprinkles, lollipops, a cupcake, frosting and whipped cream</span></div>
    <div class="mitem"><b>Magically Delicious</b><span>mint chocolate chip, fudge swirl, cereal marshmallows, chocolate gold coins, buttercream frosting and whipped cream</span></div>
    <div class="mitem"><b>Coffee &amp; Donuts</b><span>cappuccino-chip ice cream, espresso, donuts, chocolate chips, chocolate buttercream and whipped cream</span></div>
    <div class="mitem"><b>Chocolate on Chocolate</b><span>very-chocolate ice cream, milk-chocolate icing, chocolate chips, brownie and chocolate whipped cream — the regulars&rsquo; pick on Folly Road</span></div>
    <div class="mitem"><b>Nana Pudding</b><span>banana pudding, done the Lowcountry way</span></div>
    <div class="mitem"><b>Strawberry Shortcake</b><span>summer in a cup</span></div>
    <div class="mitem"><b>Worms &amp; Dirt</b><span>the kid-king classic</span></div>
    <div class="mitem"><b>The Classic Shakes</b><span>chocolate, vanilla or strawberry, done straight</span></div>
    <p class="boardnote">Prices on the board at the counter.</p>
  </div>
</div></section>

<section class="band cream"><div class="wrap narrow">
  <h2 class="sec">Where they came from</h2>
  <p class="bodycopy">Stephanie dreamed up the first lineup when Three Monkeys was a trailer behind
  St. James Gate, the family&rsquo;s Irish pub on Folly Beach. The Birthday Shake and the Magically
  Delicious are why people crossed the bridge for it &mdash; the reporting called them
  &ldquo;extravagantly crafted delights.&rdquo;</p>
  <div class="ctarow"><a class="btn" href="/our-story">Read the whole story</a>
  <a class="btn ghost" href="/menu">Back to the board</a></div>
</div></section>
''',
    ld(SHAKES_LDS))

# ---------------------------------------------------------------- COFFEE + BAR
BAR_LDS = {"@graph": [
    {"@type": "WebPage", "name": "Coffee and a Full Bar — Three Monkeys Ice Cream, James Island Charleston SC", "url": ORIGIN + "/coffee-bar",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#shop"}},
    svc("Coffee service", "Foresight Coffee, roasted in Mount Pleasant, poured at the counter all day.", "/coffee-bar"),
    svc("Bar service", "Beer including Guinness, wine and cocktails built on Cannon Distillery spirits, served in the back room Tuesday through Sunday, noon to 9:15.", "/coffee-bar"),
    crumb([("Home", "/"), ("Menu", "/menu"), ("Coffee & Bar", "/coffee-bar")]),
    faq([
        ("Do you pour alcohol at an ice cream shop?",
         "Yes — a fully stocked bar in the back room: beer (Guinness included), wine and cocktails. That's the design: scoops up front, parents on the couches in back."),
        ("What coffee do you use?",
         "Foresight Coffee, roasted in Mount Pleasant."),
        ("What's behind the bar?",
         "Cannon Distillery spirits from Charleston, plus wine and a Guinness tap."),
        ("Are the bar hours the same as the ice cream hours?",
         "Same door, same hours: noon to 9:15 pm, Tuesday through Sunday, closed Mondays.")])]}

BARPAGE = page(
    "Coffee &amp; a Full Bar: Guinness, Wine &amp; Cocktails — Three Monkeys Ice Cream, James Island Charleston SC",
    "Foresight Coffee at the counter; Guinness, wine and cocktails on Cannon Distillery spirits in the back room. A family ice cream shop that pours, on Folly Road, James Island, Charleston SC.",
    "/coffee-bar",
    f'''
<section class="band caramel herol"><div class="wrap">
  <p class="eyebrow deep">Coffee &amp; the bar in back</p>
  <h1>The grown-ups&rsquo; side of the room</h1>
  <p class="lede">&ldquo;The vibe is family friendly. There&rsquo;s ice cream up front and parents
  can sit down in back and have a cocktail, beer or wine.&rdquo; &mdash; John Teevan, co-owner</p>
</div></section>

<section class="band paper"><div class="wrap splitgrid">
  <div class="infocard"><h3 class="infh">{ICUP}At the counter</h3>
    <div class="flavrow"><b>Foresight Coffee</b><span>roasted in Mount Pleasant, poured all day</span></div>
    <div class="flavrow"><b>Tables for two</b><span>coffee, a slow afternoon, people-watching the scoops go by</span></div>
    <p class="note">Coffee starts when the doors open at noon.</p></div>
  <div class="infocard"><h3 class="infh">{IPINT}In the back room</h3>
    <div class="flavrow"><b>Guinness</b><span>on tap, poured proper</span></div>
    <div class="flavrow"><b>Cocktails</b><span>built on Cannon Distillery spirits, Charleston&rsquo;s own distillery</span></div>
    <div class="flavrow"><b>Beer &amp; wine</b><span>a stocked list, not an afterthought</span></div>
    <p class="note">Couches in back. Same hours as the scoops &mdash; noon to 9:15, Tue&ndash;Sun.</p></div>
</div></section>

<section class="band ink"><div class="wrap narrow">
  <h2 class="sec">Deliberately local pours</h2>
  <p class="bodycopy light">Wholly Cow churns the scoops down the road, Foresight roasts the coffee
  across the bridge, Cannon distills the spirits the cocktails are built on. The Teevans picked
  every pour on purpose &mdash; the Folly Road neighbors (Thai Elephant, Jack of Cups Saloon and
  Mondo&rsquo;s Italian) promote each other the same way.</p>
  <div class="ctarow"><a class="btn gold" href="/visit">Plan a visit</a>
  <a class="btn ghost cream" href="/menu">The whole board</a></div>
</div></section>
''',
    ld(BAR_LDS))

# ---------------------------------------------------------------- OUR STORY
STORY_LDS = {"@graph": [
    {"@type": "WebPage", "name": "Our Story — Three Monkeys Ice Cream Parlour, James Island Charleston SC", "url": ORIGIN + "/our-story",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#shop"}},
    crumb([("Home", "/"), ("Our Story", "/our-story")]),
    faq([
        ("Who owns Three Monkeys?",
         "John and Stephanie Teevan — a Charleston restaurant-and-bar family. John co-founded Prohibition on Upper King Street and ran the St. James Gate Irish pub on Folly Beach."),
        ("Why &ldquo;Three Monkeys&rdquo;?",
         "It's the family joke for their three daughters — twins and a younger one, all staples behind the counter."),
        ("Is this a brand-new shop?",
         "The James Island shop is brand new — it opened August 1, 2026. The name isn't: Three Monkeys started as a trailer behind St. James Gate on Folly Beach, and the family brought it back."),
        ("When did the bar open?",
         "The ice cream side came together in late July 2026 and the bar in back a few days later; the grand opening was August 1.")])]}

STORY = page(
    "Our Story: One Family, Three Daughters &amp; an Ice Cream Shop — Three Monkeys, James Island Charleston SC",
    "John and Stephanie Teevan — the Charleston bar family behind Prohibition and St. James Gate — named Three Monkeys after their three daughters and rebuilt it as a James Island ice cream parlor with a bar. Opened August 1, 2026.",
    "/our-story",
    f'''
<section class="band cream herol"><div class="awning" aria-hidden="true"></div><div class="wrap">
  <p class="eyebrow">Our story</p>
  <h1>Named for their three monkeys</h1>
  <p class="lede">&ldquo;Three monkeys&rdquo; is the family&rsquo;s own joke for the Teevan girls
  &mdash; twin twelve-year-olds and a nine-year-old &mdash; and all three of them are staples in
  the shop with mom and dad.</p>
</div></section>

<section class="band paper"><div class="wrap narrow">
  <h2 class="sec">From an Irish pub to an ice cream counter</h2>
  <p class="bodycopy">John Teevan came from Ireland to New York, where he ran the original
  T.G.I. Friday&rsquo;s on the Upper East Side &mdash; the restaurant where Tom Cruise filmed
  &ldquo;Cocktail&rdquo; &mdash; and built five bars there with Stephanie. The family landed on
  James Island around 2012. He co-founded Prohibition, turning the old Mercury Bar into one of
  Charleston&rsquo;s cocktail rooms, then came the St. James Gate Irish pub out on Folly Beach.</p>
  <p class="bodycopy">Three Monkeys started life behind that pub &mdash; a custom-built trailer
  serving monster shakes and scoops to Folly Beach. The Ninety-Nine was on that counter too:
  vanilla soft serve with a chocolate flake, the Irish ice-cream cone John kept trying to
  recreate in America. When the family sold the pub in 2023, the scoops went quiet for a while.</p>
  <h2 class="sec">The comeback: a gym floor on Folly Road</h2>
  <p class="bodycopy">Stephanie wanted a brick-and-mortar again. The build-out took two years
  &mdash; the old gym at 915 Folly Road was &ldquo;just a cement floor and sheetrock,&rdquo; in
  John&rsquo;s telling. The ice cream side came together in late July 2026; the bar in back was
  ready in time for the grand opening on August 1, with town council members on hand. The first
  press write-up noted the room filled itself on a single Sunday night.</p>
  <div class="ctarow"><a class="btn" href="tel:{TEL}">Call {PHONE_TXT}</a>
  <a class="btn ghost" href="/visit">Hours and directions</a></div>
</div></section>

<section class="band ink"><div class="wrap split">
  <div>
    <p class="eyebrow gold">Kept in the family</p>
    <h2 class="sec">Local scoops, local pours, local neighbors</h2>
    <p class="bodycopy light">Wholly Cow churns in Charleston and scoops here. Foresight roasts in
    Mount Pleasant and pours here. Cannon Distillery spirits build the cocktails in back. And down
    their stretch of Folly Road, the Teevans trade promotion with Thai Elephant, Jack of Cups Saloon
    and Mondo&rsquo;s Italian Restaurant &mdash; the neighborhood circle is part of the plan.</p>
  </div>
  <aside class="boardcard">
    <p class="boardhd">The family&rsquo;s resumé</p>
    <p class="boardrow"><b>T.G.I. Friday&rsquo;s</b><span>the original Upper East Side location, run in New York</span></p>
    <p class="boardrow"><b>Prohibition</b><span>Upper King Street cocktail lounge, co-founded</span></p>
    <p class="boardrow"><b>St. James Gate</b><span>Folly Beach Irish pub — where Three Monkeys was born</span></p>
    <p class="boardfine">Read the Post &amp; Courier feature behind all of this — link in the footer.</p>
  </aside>
</div></section>
''',
    ld(STORY_LDS))

# ---------------------------------------------------------------- VISIT
VISIT_LDS = {"@graph": [
    {"@type": "WebPage", "name": "Visit Three Monkeys Ice Cream — 915 Folly Road, James Island, Charleston SC", "url": ORIGIN + "/visit",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#shop"}},
    crumb([("Home", "/"), ("Visit", "/visit")]),
    faq([
        ("Where are you?",
         "915 Folly Road, Unit P, on James Island — Charleston, SC 29412."),
        ("When are you open?",
         "Noon to 9:15 pm, Tuesday through Sunday. Closed Mondays."),
        ("How do I check today's flavors before driving over?",
         "The board changes weekly — the shop posts the day's lineup on Facebook and Instagram, or call (843) 353-3785."),
        ("Is it good for strollers and small kids?",
         "It's built for exactly that — kid-size scoops on the menu and a room that fills with families. The bar side has couches for the parents.")])]}

VISIT = page(
    "Visit: 915 Folly Road, Unit P — Three Monkeys Ice Cream, James Island Charleston SC",
    "Find Three Monkeys Ice Cream Parlour at 915 Folly Road, Unit P, James Island, Charleston SC 29412. Open noon to 9:15 pm Tuesday–Sunday, closed Mondays. Call (843) 353-3785.",
    "/visit",
    f'''
<section class="band cream herol"><div class="awning" aria-hidden="true"></div><div class="wrap">
  <p class="eyebrow">Visit</p>
  <h1>915 Folly Road, Unit P</h1>
  <p class="lede">On the James Island side of the bridge, in the old gym &mdash; scoops up front,
  bar in back, doors open Tuesday through Sunday.</p>
  <div class="ctarow"><a class="btn" href="tel:{TEL}">Call {PHONE_TXT}</a>
  <a class="btn ghost" href="https://www.google.com/maps/dir/?api=1&amp;destination={MAP_Q}" rel="noopener">Get directions</a></div>
</div></section>

<section class="band paper"><div class="wrap splitgrid">
  <div class="infocard"><h3 class="infh">Hours</h3>
    <p class="bigline">Noon &ndash; 9:15 pm<br>Tuesday &ndash; Sunday</p>
    <p class="note">Closed Mondays &mdash; the family&rsquo;s night off.</p></div>
  <div class="infocard"><h3 class="infh">Address</h3>
    <address class="addr">{ADDRESS_HTML}</address>
    <p class="bigm"><a href="https://www.google.com/maps/dir/?api=1&amp;destination={MAP_Q}" rel="noopener">Get directions</a></p></div>
  <div class="infocard"><h3 class="infh">Before you drive</h3>
    <p class="note">Today&rsquo;s flavors live on the board and on
    <a href="{FB}" rel="noopener">Facebook</a> and <a href="{IG}" rel="noopener">Instagram</a>.
    Or ring {PHONE_TXT} and ask.</p>
    <p class="bigm"><a href="/contact">Send a note instead</a></p></div>
</div></section>

<section class="band mist"><div class="wrap">
  <div class="mapcell"><iframe src="https://www.google.com/maps?q={MAP_Q}&amp;output=embed"
    title="Map: Three Monkeys Ice Cream Parlour, 915 Folly Road Unit P, Charleston, SC 29412" loading="lazy"></iframe></div>
  <p class="fineprint">Map: 915 Folly Road, Unit P, Charleston, SC 29412.</p>
</div></section>

<section class="band ink"><div class="wrap narrow center">
  <h2 class="sec">First visit playbook</h2>
  <p class="secsub">Scoop the kids early, grab a table for the coffee, and let the bar-side order
  find you. Weeknights and weekend evenings fill up &mdash; that&rsquo;s the room working.</p>
  <div class="ctarow"><a class="btn gold" href="/menu">See tonight&rsquo;s board</a>
  <a class="btn ghost" href="tel:{TEL}">{PHONE_TXT}</a></div>
</div></section>
''',
    ld(VISIT_LDS))

# ---------------------------------------------------------------- CONTACT
CONTACT_LDS = {"@graph": [
    {"@type": "WebPage", "name": "Contact Three Monkeys Ice Cream Parlour — James Island Charleston SC", "url": ORIGIN + "/contact",
     "isPartOf": {"@id": ORIGIN + "/#website"}, "about": {"@id": ORIGIN + "/#shop"}},
    crumb([("Home", "/"), ("Contact", "/contact")])]}

CONTACT = page(
    "Contact — Three Monkeys Ice Cream Parlour, James Island Charleston SC",
    "Questions for the Three Monkeys team: flavors on the board, shake nights, parties and the bar. Use the form or call (843) 353-3785. James Island, Charleston SC.",
    "/contact",
    f'''
<section class="band ink herol"><div class="wrap">
  <p class="eyebrow gold">Contact</p>
  <h1>Send the family a note</h1>
  <p class="lede">Flavor requests, shake nights, a birthday crew, questions about the bar &mdash;
  the team reads this form between scoops.</p>
</div></section>

<section class="band cream"><div class="wrap contactgrid">
  <div class="formside"><form class="cform" method="post" action="/contact" accept-charset="utf-8">
    <h2 class="infh">Leave a note</h2>
    <div class="fields">
      <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field full"><label for="f-email">Email <span class="opt">(optional &mdash; so we can answer)</span></label><input id="f-email" name="email" type="email" autocomplete="email"></div>
      <div class="field full"><label for="f-msg">Your message</label><textarea id="f-msg" name="message" required></textarea></div>
    </div>
    <p class="formnote">Notes get answered in the order they arrive.</p>
    <button class="btn full" type="submit">Send it</button>
  </form></div>
  <aside class="infocard"><h3 class="infh">Meanwhile</h3>
    <address class="addr">{ADDRESS_HTML}</address>
    <p class="note">{HRS_ONELINE}.</p>
    <p class="bigm"><a href="tel:{TEL}">Call {PHONE_TXT}</a></p>
    <p class="note">Today&rsquo;s flavors: <a href="{FB}" rel="noopener">Facebook</a> &middot;
    <a href="{IG}" rel="noopener">Instagram</a></p>
    <p class="note">The opening story: <a href="{PC_URL}" rel="noopener">Post &amp; Courier feature</a></p>
  </aside>
</div></section>
''',
    ld(CONTACT_LDS))

# ---------------------------------------------------------------- PRIVACY
PRIVACY = page(
    "Privacy — Three Monkeys Ice Cream Parlour, Charleston SC",
    "How Three Monkeys Ice Cream Parlour handles what you send through the contact form: no cookies, no trackers, no third-party scripts — just the note you leave.",
    "/privacy",
    f'''
<section class="band cream herol"><div class="wrap">
  <p class="eyebrow">Privacy</p>
  <h1>What this site does with your information</h1>
</div></section>

<section class="band paper"><div class="wrap narrow">
  <h2 class="sec">The contact form</h2>
  <p class="bodycopy">The form asks for a name and a message, and optionally a phone number and an
  email address. Those details go to the shop so it can answer you &mdash; nothing else. Notes are
  kept only as long as it takes to reply and settle whatever you asked about.</p>
  <h2 class="sec">No cookies, no trackers</h2>
  <p class="bodycopy">This site sets no cookies, runs no advertising pixels and loads no third-party
  scripts. There is no analytics software watching your visit and nothing to opt out of.</p>
  <h2 class="sec">The map</h2>
  <p class="bodycopy">The Visit page embeds a Google Maps view. When that map loads, Google receives
  the standard request data of your browser (including its IP address), under Google&rsquo;s own
  privacy terms. Every other page loads without contacting Google.</p>
  <h2 class="sec">Questions about your note</h2>
  <p class="bodycopy">Ask through the <a href="/contact">contact form</a> to see, correct or delete
  what a note contains. We will honor it.</p>
  <p class="note">Postal address: {NAP_LINE}.</p>
</div></section>
''', ld({"@graph": [crumb([("Home", "/"), ("Privacy", "/privacy")])]}))

# ---------------------------------------------------------------- 404 / THANKS (utility: noindex, no OG/JSON-LD gate)
NOTFOUND = page(
    "Page Not Found — Three Monkeys Ice Cream, James Island Charleston SC",
    "That page isn't here. Get to the menu board, the story, hours and directions, or send the Three Monkeys team a note.",
    "/404",
    f'''
<section class="band cream herol"><div class="wrap narrow center">
  <p class="eyebrow">404</p>
  <h1>That scoop is off the board.</h1>
  <p class="lede">The address doesn&rsquo;t lead anywhere on this site. Try one of these instead:</p>
  <div class="ctarow center"><a class="btn" href="/">Front page</a>
  <a class="btn ghost" href="/menu">Menu board</a>
  <a class="btn ghost" href="/contact">Send a note</a></div>
</div></section>
''', None, og=False)

THANKS = page(
    "Note Received — Three Monkeys Ice Cream, James Island Charleston SC",
    "Your note is in. The Three Monkeys team answers in the order notes arrive — meanwhile, the board and the story pages are a click away.",
    "/thanks",
    f'''
<section class="band pist herol"><div class="wrap narrow center">
  <p class="eyebrow">Note received</p>
  <h1>Your message is in.</h1>
  <p class="lede">The team reads every note between scoops and answers in the order they arrive.
  For today&rsquo;s flavors while you wait, check the board pages or the shop&rsquo;s Facebook.</p>
  <div class="ctarow center"><a class="btn cream" href="/">Back to the front page</a>
  <a class="btn ghost cream" href="/menu">See the menu board</a></div>
</div></section>
''', None, og=False)

# ---------------------------------------------------------------- write out
FILES = {
    "index.html": HOME, "menu.html": MENU, "scoops.html": SCOOPS, "crazy-shakes.html": SHAKES,
    "coffee-bar.html": BARPAGE, "our-story.html": STORY, "visit.html": VISIT,
    "contact.html": CONTACT, "privacy.html": PRIVACY, "404.html": NOTFOUND, "thanks.html": THANKS,
}
for name, doc in FILES.items():
    open(os.path.join(PUBLIC, name), "w", encoding="utf-8").write(doc)

CORE = ["", "/menu", "/scoops", "/crazy-shakes", "/coffee-bar", "/our-story", "/visit", "/contact", "/privacy"]
today = BUILT
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in CORE:
    sm.append(f'  <url><loc>{ORIGIN}{p or "/"}</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq></url>')
sm.append("</urlset>\n")
open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm))

robots = (f"User-agent: *\nDisallow: /open\n\nSitemap: {ORIGIN}/sitemap.xml\n")
open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8").write(robots)

print("generated", ", ".join(sorted(FILES)), "core_pages=", len(CORE))
