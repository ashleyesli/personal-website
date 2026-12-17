#!/usr/bin/env python3
"""Builds Ashley Esli's website into ./out as plain HTML files.

Edit the CONFIG block, the page text below, then run:  python3 build.py
Every page shares one header, footer and stylesheet, so a change here
updates the whole site.
"""
import os, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")

# ---------------------------------------------------------------- CONFIG
# Fill these in when you have them. Anything left as None is handled
# gracefully (buttons go to the Book page, email lines are hidden).
CONFIG = {
    "domain": "ashleyesli.com",  # e.g. "ashleyesli.com"  (used for sitemap and share links)
    "email": None,             # e.g. "hello@ashleyesli.com"
    "booking_url": None,       # your Practice Better booking page link
    "instagram": None,         # e.g. "theholisticglow"  (without the @)
    "newsletter_url": None,    # MailerLite (or similar) form link for the free guide
    "prices": {"initial": "£165", "programme": "£495", "followup": "£85"},
}
YEAR = datetime.date.today().year
# Change this date by hand whenever you edit the privacy notice or terms.
POLICY_UPDATED = "8 December 2026"

NAV = [("about.html", "About"), ("skin.html", "Skin"), ("gut.html", "Gut"),
       ("fertility.html", "Fertility"), ("work-with-me.html", "Work with me"),
       ("journal.html", "Journal"), ("shelf.html", "Ashley's shelf"), ("faq.html", "FAQ")]

def esc(s): return html.escape(s, quote=True)

def book_href(pre):
    return CONFIG["booking_url"] or f"{pre}book.html"

def clean_url(path):
    """The address Cloudflare Pages serves a page at: no .html, and / for the home page."""
    p = "" if path == "index.html" else path[:-5] if path.endswith(".html") else path
    return f"https://{CONFIG['domain']}/{p}"

def layout(path, title, desc, body, pre=""):
    cur = os.path.basename(path)
    if path.startswith("journal/"): cur = "journal.html"
    links = "".join(
        f'<a href="{pre}{h}"{" aria-current=\"page\"" if h == cur else ""}>{t}</a>' for h, t in NAV)
    canon = f'<link rel="canonical" href="{clean_url(path)}">' if CONFIG["domain"] and path != "404.html" else ""
    site = f"https://{CONFIG['domain']}" if CONFIG["domain"] else ""
    url = clean_url(path) if site else ""
    social = (f'<meta property="og:url" content="{url}"><meta property="og:image" content="{site}/img/share.jpg">'
              '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
              '<meta property="og:image:alt" content="Ashley Esli, nutrition and holistic skin care for women">'
              '<meta name="twitter:card" content="summary_large_image">') if site else ""
    full = "Ashley Esli · Nutrition for skin, gut and fertility" if path == "index.html" else f"{title} · Ashley Esli"
    ig = f'<a href="https://instagram.com/{CONFIG["instagram"]}">Instagram</a>' if CONFIG["instagram"] else ""
    mail = f'<a href="mailto:{CONFIG["email"]}">{CONFIG["email"]}</a>' if CONFIG["email"] else ""
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="{'article' if path.startswith('journal/') else 'website'}">
<meta property="og:site_name" content="Ashley Esli · The Holistic Glow"><meta property="og:locale" content="en_GB">
{social}
{canon}
<link rel="icon" href="{pre}img/favicon.png"><link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="preload" href="{pre}fonts/dm-sans-latin-b9df62.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{pre}fonts/gilda-display-latin-1d175d.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}css/site.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{pre}index.html" aria-label="Ashley Esli, home"><img src="{pre}img/sage-mark-sm.webp" alt="" width="44" height="44"><b>Ashley Esli</b></a>
<nav class="links" aria-label="Main">{links}</nav>
<a class="btn" href="{book_href(pre)}">Book a free call</a>
</div></header>
<main id="main">
{body}
</main>
<footer class="band"><div class="wrap">
<div><h4>ASHLEY ESLI</h4><p style="margin:0 0 10px">Nutrition and holistic skin care for women's skin, gut and fertility. Online across the UK.</p>{mail}{ig}</div>
<div><h4>Explore</h4><a href="{pre}about.html">About</a><a href="{pre}skin.html">Skin</a><a href="{pre}gut.html">Gut</a><a href="{pre}fertility.html">Fertility and hormones</a><a href="{pre}journal.html">Journal</a></div>
<div><h4>Clients</h4><a href="{book_href(pre)}">Book a free call</a><a href="{pre}work-with-me.html">Work with me</a><a href="{pre}faq.html">FAQ</a><a href="{pre}shelf.html">Ashley's shelf</a></div>
<div><h4>Policies</h4><a href="{pre}privacy.html">Privacy notice</a><a href="{pre}terms.html">Terms and cancellations</a></div>
<p class="legal">The information on this website is for general education and is not medical advice. Nutritional support does not replace diagnosis or treatment by your GP or specialist. © {YEAR} Ashley Esli, The Holistic Glow.</p>
</div></footer>
<script src="{pre}js/site.js" defer></script>
</body></html>
"""

def write(path, title, desc, body):
    pre = "../" * path.count("/")
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(layout(path, title, desc, body.replace("{P}", pre).replace("{BOOK}", book_href(pre)), pre))
    PAGES.append(path)

PAGES = []
P = CONFIG["prices"]

# ---------------------------------------------------------------- shared blocks
def close_cta(h="Let's find out what your body is asking for"):
    return f"""<section class="band close"><div class="wrap">
<img src="{{P}}img/sage-mark.webp" alt="">
<h2>{h}</h2>
<p>Book a free 15-minute discovery call. No preparation needed, just bring your questions.</p>
<a class="btn light" href="{{BOOK}}">Choose a time</a>
</div></section>"""

GUIDE = """<section class="band guide"><div class="wrap">
<div><span class="acc" style="color:var(--cream);font-size:24px">Free guide</span><h2 style="margin-top:4px">The Glow Plate</h2><p style="margin-top:12px">A simple, printable guide to building meals that support your skin, gut and hormones, with a week of easy ideas. Join my newsletter and it's yours.</p></div>
<form class="signup" novalidate>
<label for="em">Your email address</label>
<input id="em" name="email" type="email" autocomplete="email" placeholder="name@example.com" required>
<button class="btn light" type="submit">Send me the guide</button>
<div class="ok" role="status"></div>
</form>
</div></section>"""

AREAS = [
 dict(slug="skin", name="Skin", sub="Nutrition for calm, healthy skin", mark="aloe-vera", col="var(--wine)",
      notice=["Breakouts that come back, often along the jaw", "Redness, flushing or sensitivity", "Dry, dull or reactive skin", "Skin that shifts with your cycle or stress"],
      tags=["Gut health", "Blood sugar", "Hormones", "Key nutrients", "Skincare routine"],
      gp="Your skincare matters too, and I review it with an esthetician's eye. <b>See your GP</b> for sudden, severe or painful skin changes, or a mole or patch that changes, bleeds or spreads."),
 dict(slug="gut", name="Gut", sub="Comfortable, predictable digestion", mark="fennel", col="var(--dsage)",
      notice=["Bloating that builds through the day", "Irregular or uncomfortable bowel habits", "Reactions to foods you used to enjoy", "Low energy after meals"],
      tags=["Meal rhythm", "Fibre and variety", "Food reactions", "Stress and sleep", "Stool testing"],
      gp="<b>See your GP first</b> if you notice blood in your poo, lose weight without trying, or have tummy pain, bloating or a change in bowel habit that lasts three weeks or more."),
 dict(slug="fertility", name="Fertility and hormones", sub="Preconception and cycle nutrition", mark="raspberry-leaf", col="var(--chest)",
      notice=["Irregular, painful or heavy periods", "PMS that takes over part of your month", "A wish to prepare your body for pregnancy", "A diagnosis such as PCOS you want to eat well for"],
      tags=["Cycle tracking", "Blood sugar", "Preconception nutrients", "Hormone testing", "Lifestyle"],
      gp="I work alongside your GP or fertility clinic, never in place of them. <b>Speak to your GP</b> if you haven't conceived after a year of trying, or sooner if you're 36 or over or know of a possible fertility issue."),
]

def area_card(a, link=True):
    lis = "".join(f"<li>{x}</li>" for x in a["notice"])
    tags = "".join(f"<span>{x}</span>" for x in a["tags"])
    more = f'<a class="btn ghost" href="{{P}}{a["slug"]}.html">Read more about {a["name"].split()[0].lower()}</a>' if link else ""
    return f"""<article class="area"><div class="cap" style="background:{a['col']}"><span><img src="{{P}}img/{a['mark']}-mark.webp" alt=""></span><div><h3>{a['name']}</h3><small>{a['sub']}</small></div></div>
<div class="body">
<div><h4>You might be noticing</h4><ul>{lis}</ul></div>
<div><h4>What we look at</h4><div class="tags">{tags}</div></div>
<p class="gp">{a['gp']}</p>{more}
</div></article>"""

def plans(dark=True):
    return f"""<div class="plans">
<div class="plan"><h3>Discovery call</h3><div class="price">Free <small>15 minutes</small></div><p style="margin:0;font-size:15px">A relaxed video chat about what's going on and how I can help. No pressure to book.</p><a class="btn light" href="{{BOOK}}">Book a call</a></div>
<div class="plan"><h3>Initial consultation</h3><div class="price">{P['initial']} <small>90 minutes</small></div><ul><li>Full health and skin questionnaire</li><li>Food and symptom review</li><li>Personal written plan in your portal</li><li>Testing advice if it's useful</li></ul><a class="btn light" href="{{BOOK}}">Book</a></div>
<div class="plan feat"><span class="flag">Most chosen</span><h3>The Glow Programme</h3><div class="price">{P['programme']} <small>3 months</small></div><ul><li>Initial consultation and plan</li><li>Three follow-ups, every 4 weeks</li><li>Secure messaging between sessions</li><li>Recipes, meal guides and a skin routine</li><li>Results reviewed if you test</li></ul><a class="btn" href="{{BOOK}}">Start with a free call</a></div>
<div class="plan"><h3>Follow-up</h3><div class="price">{P['followup']} <small>45 minutes</small></div><p style="margin:0;font-size:15px">For current clients. We review progress, adjust your plan and go through any new results.</p><a class="btn light" href="{{BOOK}}">Book</a></div>
</div>
<p class="note">Testing is charged separately, at the lab's own price.</p>"""

STEPS = """<div class="steps">
<div><h3>Free call</h3><p>We talk for 15 minutes about what you'd like to change and whether I'm the right fit.</p></div>
<div><h3>Your story</h3><p>You complete a private health questionnaire and a 3-day food diary in your portal before we meet.</p></div>
<div><h3>Your plan</h3><p>A 90-minute video consultation, then a clear written plan with meals, habits and a skin routine.</p></div>
<div><h3>Gentle check-ins</h3><p>We review and adjust every few weeks. You can message me between sessions.</p></div>
</div>"""

POSTS = [
 dict(slug="gut-and-skin", tag="Skin", title="What your gut and your skin have in common", img="juice.jpg",
      blurb="A plain-language look at the gut-skin connection, and three everyday habits that support both.", date="8 December 2026", read="5 min read"),
 dict(slug="bloated-by-4pm", tag="Gut", title="Bloated by 4pm? Start with your meal rhythm", img="stock-tea.jpg",
      blurb="Why when and how you eat can matter as much as what you eat for comfortable digestion.", date="8 December 2026", read="4 min read"),
 dict(slug="preconception-checklist", tag="Fertility", title="Preparing for pregnancy: a nutrition checklist", img=None, mark="raspberry-leaf",
      blurb="The nutrients, foods and habits worth focusing on in the months before you try to conceive.", date="8 December 2026", read="6 min read"),
]

def post_cards():
    out = []
    for p in POSTS:
        ph = f'<div class="ph"><img src="{{P}}img/{p["img"]}" alt="" loading="lazy"></div>' if p["img"] else f'<div class="ph mk"><img src="{{P}}img/{p["mark"]}-mark.webp" alt="" loading="lazy"></div>'
        out.append(f'<a class="post" href="{{P}}journal/{p["slug"]}.html">{ph}<small>{p["tag"]}</small><h3>{p["title"]}</h3><p>{p["blurb"]}</p></a>')
    return '<div class="posts">' + "".join(out) + "</div>"

def pagehead(crumb, h1, lead, side):
    return f"""<section class="band pagehead"><div class="wrap">
<div><p class="crumb"><a href="{{P}}index.html">Home</a> / {crumb}</p><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="cta" style="margin-bottom:0"><a class="btn" href="{{BOOK}}">Book a free 15-minute call</a></div></div>
{side}
</div></section>"""

# ---------------------------------------------------------------- HOME
write("index.html", "Home", "Ashley Esli is a nutritionist and holistic esthetician offering online nutrition support for women's skin, gut and fertility across the UK.", f"""
<section class="band hero"><div class="wrap">
<div>
<span class="acc">Nutrition and holistic skin care for women</span>
<h1>A safe space for your skin, gut and hormone health</h1>
<p class="lead">I'm Ashley, a nutritionist and holistic esthetician. I help women understand what their skin, digestion and cycle are telling them, and build a calm, realistic plan that works from the inside out.</p>
<div class="cta"><a class="btn" href="{{BOOK}}">Book a free 15-minute call</a><a class="btn ghost" href="{{P}}work-with-me.html">Ways to work together</a></div>
<div class="facts">
<div><b>CNP</b>Certified Nutritional Practitioner, trained in Canada</div>
<div><b>Holistic esthetician</b>Hands-on facial and lymphatic training</div>
<div><b>Online</b>Video consultations across the UK</div>
</div>
</div>
<div class="archwrap"><div class="arch"><img src="{{P}}img/portrait.jpg" alt="Ashley Esli in her studio" fetchpriority="high"></div><div class="seal"><img src="{{P}}img/sage-logo.webp" alt="The Holistic Glow"></div></div>
</div></section>

<section class="band promise"><div class="wrap">
<div>
<h2>You'll be heard here, <span class="acc">not hurried</span></h2>
<p class="sub" style="margin-top:14px">Many women arrive after years of trying everything: another cream, another elimination diet, another appointment that ran out of time. This practice is built to be the opposite.</p>
</div>
<div class="pillars">
<div><h3>Time to tell your story</h3><p>Your first session is a full 90 minutes. We look at your skin, digestion, cycle, sleep, stress and what you eat on a normal day.</p></div>
<div><h3>Inside and out</h3><p>Skin is my starting point as an esthetician. I connect what I see on your skin with what's happening with your food, gut and hormones.</p></div>
<div><h3>Food first, no fads</h3><p>Plans built around real meals you enjoy. No detoxes, no cutting out whole food groups without a clear reason, no shame.</p></div>
<div><h3>Alongside your GP</h3><p>Nutrition support works best with medical care, not instead of it. I'll always tell you when something needs your doctor first.</p></div>
</div>
</div></section>

<section class="band focus"><div class="wrap">
<div class="head"><h2>Three areas, one connected body</h2><p class="sub">Skin, gut and hormones talk to each other constantly. Most women I work with have a concern in more than one.</p></div>
<div class="areas">{''.join(area_card(a) for a in AREAS)}</div>
</div></section>

<section class="band about"><div class="wrap">
<div class="archwrap"><div class="arch"><img src="{{P}}img/desk.jpg" alt="Ashley at her desk" loading="lazy"></div></div>
<div>
<span class="acc" style="font-size:26px">Hello, I'm Ashley</span>
<h2 style="margin:6px 0 18px">I came to nutrition through skin</h2>
<p>I trained first as a holistic esthetician and spent years doing hands-on facial and lymphatic work. Again and again I saw that even the best treatment couldn't outrun what was happening inside a client's body.</p>
<p>So I trained as a Certified Nutritional Practitioner. Now I bring both sides together, with kind, clear, evidence-led support you can actually live with.</p>
<a class="btn ghost" href="{{P}}about.html">Read my story</a>
</div>
</div></section>

<section class="band svc"><div class="wrap">
<div class="head"><h2>Ways to work together</h2><p class="sub">Every journey starts with a free call, so we can see if we're a good fit.</p></div>
{plans()}
</div></section>

<section class="band"><div class="wrap">
<div class="head"><h2>From the journal</h2><a class="btn ghost" href="{{P}}journal.html">All articles</a></div>
{post_cards()}
</div></section>
{GUIDE}
{close_cta()}
""")

# ---------------------------------------------------------------- ABOUT
write("about.html", "About Ashley", "Ashley Esli is a Certified Nutritional Practitioner and holistic esthetician trained in Canada, supporting women's skin, gut and hormone health online.", f"""
{pagehead("About", "Hello, I'm Ashley", "Nutritionist, holistic esthetician, and a firm believer that you deserve to be listened to.",
 '<div class="archwrap"><div class="arch"><img src="{P}img/juice.jpg" alt="Ashley holding a green juice in her studio"></div></div>')}
<section class="band"><div class="wrap split">
<div>
<h2 style="margin-bottom:18px">I came to nutrition through skin</h2>
<p>I trained first as a holistic esthetician, and spent years in a busy luxury facial studio in Toronto doing hands-on work: manual lymphatic drainage, sculpting facial and buccal massage, gua sha and microcurrent. I loved it. But every day I saw that the most beautiful treatment couldn't outrun what was happening inside a client's body.</p>
<p>I went on to work as the esthetician in a virtual clear-skin practice for women with persistent breakouts. There I guided clients' skincare routines while they worked on gut health, blood sugar, hormones and mineral testing, and I watched what happened when skin care and nutrition were planned together.</p>
<p>That's what led me to train as a Certified Nutritional Practitioner.</p>
</div>
<div>
<h2 style="margin-bottom:18px">Why I started this practice</h2>
<p>So many women I've met have been told their symptoms are "just hormones", "just stress" or "just your skin type". They've tried the elimination diets and the expensive serums, and they're tired.</p>
<p>I wanted to build a space where you have time to tell your whole story, where your skin, gut and cycle are looked at together, and where the plan fits your real life: your work, your family, the food you love.</p>
<p>I work online with women across the UK, always alongside their GP or clinic.</p>
</div>
</div></section>
<section class="band alt"><div class="wrap">
<h2 style="margin-bottom:28px">Training and experience</h2>
<div class="list2">
<div><h3>Certified Nutritional Practitioner (CNP)</h3><p>Trained in Canada in holistic nutrition, with a focus on whole foods, digestion, hormones and lifestyle.</p></div>
<div><h3>Holistic esthetician</h3><p>Trained in Canada in skin analysis, facial treatments and holistic skin care.</p></div>
<div><h3>Lymphatic and sculpting facial work</h3><p>Years of hands-on treatments in a luxury Toronto facial studio, including manual lymphatic drainage, buccal massage, gua sha and microcurrent.</p></div>
<div><h3>Clear-skin support</h3><p>Esthetician in a virtual practice for women with persistent breakouts, building routines alongside a nutrition team.</p></div>
</div>
</div></section>
<section class="band"><div class="wrap split">
<div class="archwrap" style="max-width:360px;margin:0 auto"><div class="arch"><img src="{{P}}img/book.jpg" alt="Ashley reading at her desk" loading="lazy" style="object-position:70% center"></div></div>
<div>
<h2 style="margin-bottom:18px">What you can expect from me</h2>
<ul class="dots">
<li>Time and attention. Your first appointment is 90 minutes.</li>
<li>Plain language. I'll explain the why behind every suggestion.</li>
<li>Food first. Supplements only when there's a clear reason.</li>
<li>Honesty. If something needs a doctor, I'll tell you.</li>
<li>Privacy. Your health information stays in a secure portal.</li>
<li>No judgement, ever, about what's on your plate.</li>
</ul>
<a class="btn" href="{{P}}work-with-me.html">See how we can work together</a>
</div>
</div></section>
{close_cta("Ready when you are")}
""")

# ---------------------------------------------------------------- FOCUS PAGES
DETAIL = {
 "skin": dict(
   h1="Nutrition support for your skin", lead="Your skin often reflects what's happening with your digestion, blood sugar, hormones and stress. We look at all of it, together with your skincare.",
   look=[("Your gut","Digestion, regularity and the variety of plant foods you eat."),("Blood sugar","Meal balance and how steady your energy is through the day."),("Your cycle","Whether your skin changes at certain points in your month."),("Nutrients for skin","Protein, healthy fats, zinc, vitamin A, vitamin C and omega-3s from food."),("Stress and sleep","How rest, recovery and pressure show up on your skin."),("Your routine","The products you use, how often, and whether they suit your skin barrier.")],
   how=["A 90-minute consultation covering your skin history, food diary and routine","A personal plan with meals, habits and a simplified skincare routine","Photos tracked privately over time, so you can see changes","Testing, such as a stool test or nutrient bloods, only if it would change the plan"],
   flags=["A mole or patch that changes shape, size or colour, bleeds or itches","Sudden, widespread or painful rashes","Skin changes with fever or feeling unwell","Severe acne that scars, or acne that's affecting your mood"]),
 "gut": dict(
   h1="Nutrition support for your gut", lead="Bloating, discomfort and unpredictable digestion can shape your whole day. We look for patterns in what, when and how you eat, and build a plan that brings back comfort.",
   look=[("Meal rhythm","How often you eat, how fast, and the gaps in between."),("Fibre and variety","Building up plant diversity gently, at a pace your gut can manage."),("Food reactions","Spotting patterns without cutting out more foods than you need to."),("Hydration and movement","Simple foundations that are easy to overlook."),("Stress and the gut-brain link","How your nervous system affects digestion."),("Testing","Comprehensive stool testing when it would add useful information.")],
   how=["A detailed digestive history and 3-day food and symptom diary","A step-by-step plan, introduced in stages so you know what's helping","Support with any elimination done short-term and carefully, with foods brought back","Results explained in plain language if you choose to test"],
   flags=["Blood in your poo or black, tarry stools","Losing weight without trying","Tummy pain, bloating or a change in bowel habit lasting three weeks or more","Difficulty swallowing, persistent vomiting, or a family history of bowel cancer or coeliac disease"]),
 "fertility": dict(
   h1="Nutrition for fertility and hormones", lead="Whether you're preparing for pregnancy or want to feel more at home in your cycle, food and daily habits are a meaningful place to start.",
   look=[("Your cycle","Length, symptoms and patterns, tracked over a few months."),("Blood sugar","Balanced meals that support steady energy and hormones."),("Preconception nutrients","Folic acid, vitamin D, iodine, iron, omega-3s and more."),("Your partner","Sperm health matters too, and simple changes can help both of you."),("Lifestyle","Sleep, stress, alcohol, caffeine and movement."),("Testing","Hormone panels or bloods, shared with your GP where useful.")],
   how=["A full health, cycle and fertility history","A preconception or cycle-support nutrition plan you can follow at home","Guidance that fits around any treatment from your GP or fertility clinic","Gentle, regular check-ins, because this can be an emotional time"],
   flags=["You haven't conceived after a year of regular unprotected sex","You're 36 or over, or know of a possible fertility issue (see your GP sooner)","Very heavy, very painful or absent periods","Bleeding between periods or after sex"]),
}
for a in AREAS:
    d = DETAIL[a["slug"]]
    look = "".join(f"<div><h3>{t}</h3><p>{x}</p></div>" for t, x in d["look"])
    how = "".join(f"<li>{x}</li>" for x in d["how"])
    flags = "".join(f"<li>{x}</li>" for x in d["flags"])
    rel = [p for p in POSTS if p["tag"].lower() in (a["slug"],)] or POSTS[:1]
    write(f"{a['slug']}.html", a["name"], d["lead"], f"""
{pagehead(a['name'], d['h1'], d['lead'], f'<div class="mark"><img src="{{P}}img/{a["mark"]}-mark.webp" alt=""></div>')}
<section class="band"><div class="wrap split">
<div><h2 style="margin-bottom:18px">Is this you?</h2><ul class="dots">{''.join(f'<li>{x}</li>' for x in a['notice'])}</ul>
<p class="muted">If any of these sound familiar, you're not alone. These are some of the most common reasons women get in touch.</p></div>
<div class="flags"><h3>Please see your GP first if you have</h3><ul>{flags}</ul><p style="margin:12px 0 0;font-size:15px" class="muted">Nutrition support works best once anything serious has been ruled out. I'm always happy to work alongside your doctor.</p></div>
</div></section>
<section class="band alt"><div class="wrap">
<h2 style="margin-bottom:28px">What we look at together</h2>
<div class="list2">{look}</div>
</div></section>
<section class="band"><div class="wrap split">
<div><h2 style="margin-bottom:18px">How we'll work</h2><ul class="dots">{how}</ul><a class="btn ghost" href="{{P}}work-with-me.html">Packages and prices</a></div>
<div><h2 style="margin-bottom:18px">Further reading</h2>{''.join(f'<a class="post" href="{{P}}journal/{p["slug"]}.html" style="margin-bottom:18px"><small>{p["tag"]}</small><h3>{p["title"]}</h3><p>{p["blurb"]}</p></a>' for p in rel)}</div>
</div></section>
{close_cta()}
""")

# ---------------------------------------------------------------- WORK WITH ME
write("work-with-me.html", "Work with me", "Online nutrition consultations and a three-month programme for women's skin, gut and hormone health, with optional functional testing.", f"""
{pagehead("Work with me", "Ways to work together", "One-to-one support by video, from anywhere in the UK. Every journey starts with a free 15-minute call.",
 '<div class="archwrap"><div class="arch"><img src="{P}img/dropper.jpg" alt="Ashley in her studio" style="object-position:52% center"></div></div>')}
<section class="band svc"><div class="wrap">{plans()}</div></section>
<section class="band"><div class="wrap">
<div class="head"><h2>How it works</h2><p class="sub">Everything happens online, in one private client portal.</p></div>
{STEPS}
<div class="tests">
<img src="{{P}}img/book.jpg" alt="Ashley reading at her desk" loading="lazy">
<div class="tx">
<h3 style="margin-bottom:12px">Testing, only when it helps</h3>
<p class="sub">Testing can make the picture clearer, but it isn't always needed. When it is, the kit is posted to your home and I explain your results in plain language.</p>
<ul><li>Comprehensive stool testing for gut health</li><li>Hormone panels across your cycle</li><li>Mineral analysis</li><li>Private blood tests, such as iron, vitamin D and thyroid</li></ul>
<p class="sub" style="margin:0">Results are shared securely through your portal, never by email.</p>
</div>
</div>
</div></section>
{close_cta()}
""")

# ---------------------------------------------------------------- SHELF
write("shelf.html", "Ashley's shelf", "The kitchen staples, skin rituals, teas and supplements Ashley Esli recommends most often.", f"""
{pagehead("Ashley's shelf", "Ashley's shelf", "The things I recommend most often, chosen with care. Nothing here is a cure: these are simple tools that make good habits easier.",
 '<div class="mark"><img src="{P}img/calendula-mark.webp" alt=""></div>')}
<section class="band shelf"><div class="wrap">
<div class="picks">
<div class="pick"><img src="{{P}}img/basil-mark.webp" alt=""><h3>Kitchen staples</h3><ul><li>Ground flaxseed</li><li>Extra virgin olive oil</li><li>Tinned oily fish</li><li>Frozen berries</li><li>Mixed beans and lentils</li></ul></div>
<div class="pick"><img src="{{P}}img/calendula-mark.webp" alt=""><h3>Skin rituals</h3><ul><li>A gentle cream cleanser</li><li>Gua sha stone</li><li>Mineral SPF for daily use</li><li>Barrier-repair moisturiser</li><li>Soft cotton face cloths</li></ul></div>
<div class="pick"><img src="{{P}}img/mint-mark.webp" alt=""><h3>Calming teas</h3><ul><li>Peppermint after meals</li><li>Fennel and ginger</li><li>Chamomile before bed</li><li>Spearmint</li><li>Rooibos</li></ul></div>
<div class="pick"><img src="{{P}}img/vitex-mark.webp" alt=""><h3>Supplements</h3><ul><li>Practitioner-grade brands only</li><li>Recommended after a consultation</li><li>Checked against your medication</li><li>Ordered through a trusted dispensary</li></ul><a href="{{P}}work-with-me.html">Book a consultation</a></div>
</div>
<p class="disc">Some links may earn me a small commission at no extra cost to you. I only recommend what I use or trust. Supplements are never a substitute for a varied diet, and I only suggest them after reviewing your health and medication.</p>
</div></section>
{GUIDE}
""")

# ---------------------------------------------------------------- FAQ
FAQ = [
 ("Do you work online?", "Yes. All consultations are by secure video, so you can join from anywhere in the UK. You'll need a phone or laptop and a quiet space."),
 ("Are you a dietitian or a doctor?", "No. I'm a Certified Nutritional Practitioner and a holistic esthetician. I don't diagnose or treat medical conditions, and I'll always refer you to your GP when that's the right next step."),
 ("Do I need testing?", "Not always. Many women make good progress with food and lifestyle changes alone. If testing would change your plan, I'll explain the options and costs first."),
 ("I'm taking medication. Can I still work with you?", "Yes. Tell me about all medication and supplements in your questionnaire, so every recommendation is checked against them."),
 ("I'm pregnant or breastfeeding. Can you help?", "Yes, with gentle, food-first support that takes your stage into account. I'll always work alongside your midwife or GP."),
 ("How long until I notice a difference?", "It varies. Skin renews over several weeks, so I suggest giving any plan at least three months. That's why the Glow Programme runs for three months."),
 ("How is my information kept private?", "Your health information is stored in a secure, encrypted client portal and handled under UK GDPR. I never discuss your health over social media messages or email. Read the privacy notice for details."),
 ("What if I need to cancel?", "Please give 48 hours' notice to move or cancel an appointment. Later cancellations may be charged in full. See the terms for details."),
]
write("faq.html", "FAQ", "Answers to common questions about working with Ashley Esli: online sessions, testing, medication, privacy and cancellations.", f"""
{pagehead("FAQ", "Questions", "If yours isn't here, ask on your free call.", '<div class="mark"><img src="{P}img/red-clover-mark.webp" alt=""></div>')}
<section class="band faq"><div class="wrap" style="display:block;max-width:820px">
{''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ))}
</div></section>
{close_cta()}
""")

# ---------------------------------------------------------------- BOOK
if CONFIG["booking_url"]:
    bookbtn = f'<a class="btn" href="{CONFIG["booking_url"]}">See available times</a>'
else:
    bookbtn = '<p class="muted" style="margin:0">Online booking opens soon. In the meantime, please get in touch below.</p>'
contact = (f'<p>Email <a href="mailto:{CONFIG["email"]}">{CONFIG["email"]}</a>. I reply within two working days.</p>' if CONFIG["email"] else "") + \
          (f'<p>Instagram <a href="https://instagram.com/{CONFIG["instagram"]}">@{CONFIG["instagram"]}</a>. For anything about your health, please use email or the client portal rather than messages.</p>' if CONFIG["instagram"] else "")
write("book.html", "Book a free call", "Book a free 15-minute discovery call with Ashley Esli, nutritionist and holistic esthetician.", f"""
{pagehead("Book", "Book a free discovery call", "Fifteen minutes by video to talk about what's going on and how I can help. No preparation, no pressure.",
 '<div class="archwrap"><div class="arch"><img src="{P}img/portrait.jpg" alt="Ashley Esli"></div></div>')}
<section class="band"><div class="wrap split">
<div class="bookbox"><h2 style="margin-bottom:12px">Choose a time</h2><p class="muted">Pick a slot that suits you. You'll get a confirmation email with a secure video link.</p>{bookbtn}</div>
<div><h2 style="margin-bottom:12px">What happens on the call</h2><ul class="dots"><li>You tell me what's going on and what you'd like to change.</li><li>I explain how I work and whether I think I can help.</li><li>If we're a good fit, I'll suggest the best option for you.</li><li>If not, I'll do my best to point you to the right person.</li></ul>
<h3 style="margin:24px 0 8px">Get in touch</h3>{contact or '<p class="muted">Contact details coming soon.</p>'}</div>
</div></section>
""")

# ---------------------------------------------------------------- JOURNAL
write("journal.html", "Journal", "Articles on nutrition for women's skin, gut and hormone health from Ashley Esli.", f"""
{pagehead("Journal", "The journal", "Plain-language articles on food, skin, digestion and hormones. For education, not a replacement for personal advice.", '<div class="mark"><img src="{P}img/mint-mark.webp" alt=""></div>')}
<section class="band"><div class="wrap">{post_cards()}</div></section>
{GUIDE}
""")

ARTICLES = {
"gut-and-skin": """
<p>If you've ever noticed your skin flare during a stressful, poorly fed week, you've already seen the link between what's happening inside and what shows up on your face. Researchers call it the gut-skin axis. It's a young area of science, and there's a lot we don't know yet, but the everyday habits that support it are simple and worth knowing.</p>
<h2>What is the gut-skin connection?</h2>
<p>Your gut and your skin are both barriers between your body and the outside world. Both are home to communities of microbes, and both are closely connected to your immune system. Studies suggest that when the gut is under strain, for example from a low-fibre diet, ongoing stress or poor sleep, this can be reflected in the skin. The research is still developing, so be wary of anyone who promises that one food or supplement will "fix" your skin.</p>
<h2>Three habits that support both</h2>
<h3>1. Eat a wider variety of plants</h3>
<p>Different fibres feed different gut microbes. Rather than counting calories, try counting plants: vegetables, fruit, whole grains, beans, lentils, nuts, seeds, herbs and spices all count. Many people find aiming for around 30 different plants a week is a helpful, achievable goal. Increase fibre gradually and drink enough water as you do.</p>
<h3>2. Keep your blood sugar steady</h3>
<p>Some studies link diets high in refined carbohydrates and sugary foods with more breakouts. A practical approach is to build each meal around protein, fibre and a healthy fat, and to eat sweet foods after a meal rather than on their own.</p>
<h3>3. Include fermented foods you enjoy</h3>
<p>Natural yoghurt, kefir, sauerkraut and kimchi are traditional foods that bring variety to your diet. Start with a small portion and see how you feel.</p>
<div class="box"><p><b>From the treatment room:</b> as an esthetician I often see clients with stripped, over-treated skin. Whatever you change on your plate, keep your skincare simple: a gentle cleanser, a moisturiser that suits your skin, and daily SPF.</p></div>
<h2>When to get help</h2>
<p>If your skin is painful, scarring, or affecting how you feel about yourself, please see your GP. If you'd like personal nutrition support alongside medical care, I'd love to help.</p>
""",
"bloated-by-4pm": """
<p>You start the day with a flat stomach and by mid-afternoon your waistband feels tight. Bloating that builds through the day is one of the most common things women tell me about. Before cutting out foods, it's worth looking at something simpler: your meal rhythm.</p>
<h2>Why rhythm matters</h2>
<p>Your digestive system likes routine. Long gaps followed by a large, rushed meal, constant grazing, or eating at your desk while stressed can all make digestion feel less comfortable.</p>
<h2>Five things to try for two weeks</h2>
<ol>
<li><b>Eat breakfast.</b> A balanced breakfast with protein can stop you arriving at lunch ravenous and eating too fast.</li>
<li><b>Slow down.</b> Put your fork down between bites and aim for meals of at least 15 to 20 minutes. Swallowing air while eating quickly is a common cause of bloating.</li>
<li><b>Leave gaps between meals.</b> Around three to four hours between meals and snacks suits many people better than grazing.</li>
<li><b>Watch the fizz and the gum.</b> Fizzy drinks and chewing gum both add air to your digestive system.</li>
<li><b>Increase fibre slowly.</b> Fibre is great for your gut, but a sudden jump can cause wind and bloating. Add a little at a time and drink water with it.</li>
</ol>
<div class="box"><p><b>Try this:</b> keep a simple diary for a week with what you ate, when, how quickly, how stressed you felt, and your bloating score out of 10. Patterns often appear that you'd never have spotted otherwise.</p></div>
<h2>When to see your GP</h2>
<p>Bloating is common and usually harmless, but please see your GP if it lasts three weeks or more, or if you also notice blood in your poo, weight loss without trying, ongoing tummy pain, or a change in your bowel habits. Your GP may also want to check for conditions such as coeliac disease before you change your diet.</p>
""",
"preconception-checklist": """
<p>If you're thinking about pregnancy in the next few months, now is a good time to look at your nutrition. The months before conception are when your body builds the stores it will draw on later. Here's a practical checklist based on NHS guidance, with a few food-first ideas from my practice.</p>
<h2>Start these now</h2>
<ul>
<li><b>Folic acid.</b> The NHS recommends 400 micrograms a day while you're trying to conceive and until you're 12 weeks pregnant. Some women are advised to take a higher dose, so check with your GP.</li>
<li><b>Vitamin D.</b> The NHS recommends 10 micrograms a day during pregnancy and breastfeeding, and everyone in the UK is advised to consider it in autumn and winter.</li>
<li><b>Cut back on alcohol.</b> The safest approach if you're trying to conceive is not to drink at all.</li>
<li><b>Stop smoking,</b> and ask your GP or a local stop smoking service for support if you need it.</li>
</ul>
<h2>Build your plate</h2>
<ul>
<li><b>Iron:</b> red meat in moderation, beans, lentils, dark leafy greens and fortified cereals. Pair plant sources with vitamin C, such as peppers or citrus.</li>
<li><b>Iodine:</b> milk, yoghurt, eggs and white fish. Speak to me or your GP before taking seaweed or kelp supplements, as the amount of iodine they contain varies a lot.</li>
<li><b>Omega-3:</b> oily fish such as salmon, sardines and mackerel, up to two portions a week during pregnancy.</li>
<li><b>Protein and fibre</b> at each meal to keep your blood sugar steady.</li>
</ul>
<h2>Things to avoid or limit</h2>
<ul>
<li>Supplements containing vitamin A (retinol), and liver or liver products.</li>
<li>Caffeine above 200 mg a day once you're pregnant. That's about two mugs of instant coffee.</li>
<li>Supplements that aren't designed for pregnancy. Choose a pregnancy-specific multivitamin if you'd like one.</li>
</ul>
<div class="box"><p><b>Don't forget your partner.</b> Sperm takes around three months to develop, so a varied diet, less alcohol and not smoking matter for them too.</p></div>
<h2>When to talk to your GP</h2>
<p>See your GP if you haven't conceived after a year of trying, or sooner if you're 36 or over, have irregular or very painful periods, or know of a possible fertility issue. Nutrition support works best alongside medical care, never instead of it.</p>
""",
}
REFS = {
"preconception-checklist": "Sources: NHS, Vitamins, supplements and nutrition in pregnancy; NHS, Trying to get pregnant; NHS, Foods to avoid in pregnancy.",
"bloated-by-4pm": "Sources: NHS, Bloating; NHS, Bowel cancer symptoms.",
"gut-and-skin": "This article is general education. The research on the gut-skin axis is still developing.",
}
for p in POSTS:
    hero = f'<div class="art-hero"><img src="{{P}}img/{p["img"]}" alt=""></div>' if p["img"] else f'<div class="art-hero mk"><img src="{{P}}img/{p["mark"]}-mark.webp" alt=""></div>'
    write(f"journal/{p['slug']}.html", p["title"], p["blurb"], f"""
<section class="band"><div class="wrap">
<div class="prose"><p class="crumb muted" style="font-size:14px"><a href="{{P}}journal.html">Journal</a> / {p['tag']}</p>
<h1 style="margin:10px 0 12px">{p['title']}</h1><p class="meta">By Ashley Esli, CNP · {p['date']} · {p['read']}</p></div>
{hero}
<div class="prose">{ARTICLES[p['slug']]}<div class="refs"><p>{REFS[p['slug']]} This article is for general information and isn't a substitute for personal medical advice.</p></div></div>
</div></section>
{close_cta()}
""")

# ---------------------------------------------------------------- LEGAL
who = "Ashley Esli, trading as The Holistic Glow"
reach = f'by email at <a href="mailto:{CONFIG["email"]}">{CONFIG["email"]}</a>' if CONFIG["email"] else "using the contact details on the Book page"
write("privacy.html", "Privacy notice", "How Ashley Esli collects, uses and protects your personal and health information under UK GDPR.", f"""
<section class="band legalpage"><div class="wrap"><div class="prose">
<h1 style="margin-bottom:18px">Privacy notice</h1>
<p class="draft">Draft for review before launch. Please check it against your own setup and the ICO's guidance.</p>
<p>This notice explains how {who} ("I") collects and uses your personal information. I am the data controller. You can contact me {reach}.</p>
<h2>What I collect</h2>
<ul><li>Contact details: name, email, phone number and address.</li><li>Health information you choose to share: medical history, symptoms, medication, diet, lifestyle, photos of your skin and test results.</li><li>Payment and booking records.</li><li>Your email address if you sign up for my newsletter.</li><li>Basic website usage information.</li></ul>
<h2>Why I use it, and the legal basis</h2>
<p>I use your information to provide nutrition consultations, keep records of your care, take payment and send appointment reminders. The legal basis is the contract between us. Because health information is special category data, I only process it with your explicit consent, which you give before your first consultation. You can withdraw consent at any time, although I may then be unable to continue working with you.</p>
<p>I send my newsletter only if you've signed up, and every email has an unsubscribe link.</p>
<h2>Who I share it with</h2>
<ul><li>My secure practice management platform, which stores client records, forms, messages and video sessions. Its servers may be outside the UK, for example in Canada or the United States, and transfers are protected by appropriate safeguards under UK GDPR.</li><li>Payment providers to process payments.</li><li>Testing laboratories, only if you choose to take a test.</li><li>Your GP or another health professional, only with your permission, unless I believe you're at serious risk.</li></ul>
<p>I never sell your information.</p>
<h2>How long I keep it</h2>
<p>I keep client records for at least seven years after your last appointment, as my insurer and professional guidance require, then delete them securely.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct, delete or receive a copy of your information, or object to or restrict how I use it. To do this, contact me {reach}. If you're unhappy with how I've handled your information, you can complain to the Information Commissioner's Office at ico.org.uk.</p>
<h2>Website</h2>
<p>This website uses only essential technical cookies. If that changes, I'll update this notice and ask for your consent where needed.</p>
<p class="muted">Last updated: {POLICY_UPDATED}</p>
</div></div></section>
""")
write("terms.html", "Terms and cancellations", "Terms of service, cancellation policy and health disclaimer for consultations with Ashley Esli.", f"""
<section class="band legalpage"><div class="wrap"><div class="prose">
<h1 style="margin-bottom:18px">Terms and cancellations</h1>
<p class="draft">Draft for review before launch.</p>
<h2>About my services</h2>
<p>I provide nutrition and lifestyle support as a Certified Nutritional Practitioner and holistic esthetician. I don't diagnose, treat or cure medical conditions, and my advice doesn't replace care from your GP or specialist. Please don't stop or change any prescribed medication without speaking to your doctor.</p>
<h2>Your health information</h2>
<p>Please complete your questionnaire fully and honestly, and tell me about any changes to your health, medication or pregnancy status. My recommendations depend on this information.</p>
<h2>Booking and payment</h2>
<p>Appointments are paid for when you book. Programmes can be paid in full or in instalments, as agreed at booking. Testing is paid for separately, at the laboratory's price.</p>
<h2>Cancellations and changes</h2>
<ul><li>You can move or cancel an appointment free of charge with at least 48 hours' notice.</li><li>With less than 48 hours' notice, or if you don't attend, the full fee may be charged.</li><li>If I need to cancel, I'll offer a new time or a full refund.</li><li>Programme sessions must be used within the programme period unless we agree otherwise.</li></ul>
<h2>Your right to cancel</h2>
<p>If you book online, you have 14 days to cancel for a full refund. If you ask for your appointment to take place within those 14 days, you agree that you may lose this right once the service has been fully provided, and you may be charged for any part already provided.</p>
<h2>Results</h2>
<p>Everyone's body is different, so I can't guarantee specific results.</p>
<h2>Supplements and products</h2>
<p>Any supplement or product I suggest is optional. Some links may earn me a commission at no extra cost to you.</p>
<p class="muted">Last updated: {POLICY_UPDATED}</p>
</div></div></section>
""")

# ---------------------------------------------------------------- 404, sitemap, assets
write("404.html", "Page not found", "This page could not be found.", """
<section class="band center"><div class="wrap"><img src="{P}img/sage-mark.webp" alt="" style="width:110px;margin:0 auto 18px"><h1 style="margin-bottom:14px">This page has wandered off</h1><p class="lead" style="margin:0 auto 24px">Let's get you back on the path.</p><a class="btn" href="{P}index.html">Go to the home page</a></div></section>
""")
if CONFIG["domain"]:
    urls = "".join(f"<url><loc>{clean_url(p)}</loc></url>" for p in PAGES if p != "404.html")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: https://{CONFIG['domain']}/sitemap.xml\n")
else:
    open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n")

open(os.path.join(OUT, "_headers"), "w").write(open(os.path.join(ROOT, "src/_headers")).read())
css = open(os.path.join(ROOT, "src/fonts.css")).read() + open(os.path.join(ROOT, "src/base.css")).read() + open(os.path.join(ROOT, "src/extra.css")).read()
open(os.path.join(OUT, "css/site.css"), "w").write(css)
newsletter = CONFIG["newsletter_url"] or ""
open(os.path.join(OUT, "js/site.js"), "w").write("""{
const NEWSLETTER=%r;
for(const f of document.querySelectorAll('form.signup')){
  const ok=f.querySelector('.ok'),em=f.querySelector('input[type=email]');
  f.addEventListener('submit',e=>{e.preventDefault();const v=em.value.trim();
    if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v)){ok.textContent='Please enter a valid email address.';em.focus();return}
    if(NEWSLETTER){location.href=NEWSLETTER+(NEWSLETTER.includes('?')?'&':'?')+'email='+encodeURIComponent(v);return}
    ok.textContent='Thank you. Newsletter sign-up opens soon.';f.reset()});
}
const cur=document.querySelector('.links [aria-current]');if(cur)cur.scrollIntoView({block:'nearest',inline:'center'});
}""" % newsletter)
print("Built", len(PAGES), "pages:", ", ".join(PAGES))
