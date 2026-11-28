#!/usr/bin/env python3
"""Builds the static site into site/ and unpublished articles into drafts/.

Usage:  python3 build.py [https://your-address]
        The address adds canonical, og:url, sitemap.xml and the robots sitemap line.
        The public contact address is read from the CONTACT_EMAIL environment variable.
        Without it, pages show the marker [Contact Email].
"""
import html, json, os, shutil, sys
from pathlib import Path
from articles import A

ROOT = Path(__file__).parent
OUT, DRAFTS = ROOT / "site", ROOT / "drafts"
BASE = (sys.argv[1] if len(sys.argv) > 1 else "").rstrip("/")
NAME, DATE, ISO = "Practical Kabbalah Guidance", "November 28, 2026", "2026-11-28"
EMAIL = os.environ.get("CONTACT_EMAIL", "").strip()
MAIL_LINK = f'<a href="mailto:{html.escape(EMAIL)}">{html.escape(EMAIL)}</a>' if EMAIL else "[Contact Email]"
PHONE = "+972 55 262 7612"
WA = "https://wa.me/972552627612"
WA_LINK = f'<a class="more" href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a>'
GTM, ENDPOINT, CTA = "GTM-5BJ6KJS8", "https://formspree.io/f/xppdeper", "Request Your Free Reading"
e = html.escape

# ---------- components ----------
def btn(label=CTA, loc="body"):
    return f'<a class="btn" href="/#reading" data-cta="{loc}">{label}</a>'

def section(title, body, lead="", sid="", alt=False):
    i = f' id="{sid}"' if sid else ""
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<section{i} class="{"alt" if alt else ""}"><div class="wrap"><div class="intro"><h2>{title}</h2>{l}</div>{body}</div></section>\n'

def cards(items):
    out = []
    for it in items:
        h, p = it[0], it[1]
        link = f'<a class="more" href="{it[2]}">{it[3]}</a>' if len(it) > 2 else ""
        out.append(f'<li class="card"><h3>{h}</h3><p>{p}</p>{link}</li>')
    return f'<ul class="cards">{"".join(out)}</ul>'

def rows(items):
    return '<ul class="bounds">' + "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in items) + "</ul>"

def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

STEPS = [("Initial Inquiry", "Send your name, a WhatsApp number or email, and a short note."),
         ("Individual Reading", "We ask for any further details needed, such as names, birth dates and mothers' names."),
         ("Assessment", "We consider compatibility and the circumstances of the relationship."),
         ("Recommendation", "You receive a direct view on whether a further step is appropriate."),
         ("Terms, If Relevant", "The proposed process, costs and terms are explained and agreed before any commitment.")]
def steps():
    return '<ol class="steps">' + "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in STEPS) + "</ol>"

def form():
    return f'''<section id="reading"><div class="wrap form-grid">
<div><p class="eyebrow">Free Initial Reading</p><h2>{CTA}</h2>
<p class="lead">Fill in your details. A member of our family will review your inquiry and follow up using the contact details you provide.</p><p class="after">Prefer to message us? {WA_LINK}</p></div>
<div><div class="panel">
<form id="lead-form" action="{ENDPOINT}" method="post">
<div class="field"><label for="name">Full Name</label><input id="name" name="name" type="text" autocomplete="name" maxlength="100" required aria-describedby="name-error"><p class="error" id="name-error" aria-live="polite"></p></div>
<p class="field hint" id="contact-hint">Provide a WhatsApp number or an email address. At least one is required.</p>
<div class="field"><label for="whatsapp">WhatsApp Number <span class="hint">(with country code)</span></label><input id="whatsapp" name="whatsapp" type="tel" autocomplete="tel" maxlength="25" placeholder="+972 50 000 0000" aria-describedby="contact-hint whatsapp-error"><p class="error" id="whatsapp-error" aria-live="polite"></p></div>
<div class="field"><label for="email">Email Address</label><input id="email" name="email" type="email" autocomplete="email" maxlength="150" aria-describedby="contact-hint email-error"><p class="error" id="email-error" aria-live="polite"></p></div>
<div class="field"><label for="situation">Brief Description of Your Situation <span class="hint">(optional)</span></label><textarea id="situation" name="situation" maxlength="1500"></textarea></div>
<div class="hp" aria-hidden="true"><label for="_gotcha">Leave this field empty</label><input id="_gotcha" name="_gotcha" type="text" tabindex="-1" autocomplete="off"></div>
<p class="status error" id="form-error" role="alert"></p>
<button class="btn" type="submit" id="submit">{CTA}</button>
<p class="fine">By submitting, you confirm that you are 18 or older and agree to be contacted about your request. See our <a href="/privacy/">Privacy Policy</a>.</p>
</form>
<div class="success" id="success" tabindex="-1" hidden><h3>Your request has been received</h3><p>It will be reviewed individually, and we will follow up using the contact details below.</p><dl id="summary"></dl></div>
</div><p class="fine">Confidential consultation. See <a href="/ethical-approach/">what a reading can and cannot do</a>.</p></div>
</div></section>
'''

def closing():
    return f'<section class="closing"><div class="wrap"><h2>Start With an Individual Reading</h2><p class="lead">The initial reading is free and carries no commitment to a process.</p>{btn(loc="closing")}</div></section>\n'

# ---------- layout ----------
GTM_HEAD = f"""<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{GTM}');</script>"""
GTM_BODY = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>'
NAV = [("/#services", "Services"), ("/how-it-works/", "How It Works"), ("/about/", "About"), ("/knowledge/", "Knowledge"), ("/faq/", "FAQ")]
SERVICES = [("/kabbalah-love-binding/", "Love Binding"), ("/kabbalah-love-return/", "Love Return"),
            ("/kabbalah-compatibility-reading/", "Compatibility Reading"), ("/kabbalah-marriage-and-relationship-repair/", "Marriage and Repair")]
MORE = [("/about/", "About Our Family"), ("/ethical-approach/", "Ethical Boundaries"), ("/contact/", "Contact"), ("/privacy/", "Privacy Policy")]
ORG = {"@type": "Organization", "name": NAME, "telephone": PHONE.replace(" ", "")}
if EMAIL: ORG["email"] = EMAIL
if BASE: ORG.update({"@id": BASE + "/#organization", "url": BASE + "/"})

def items(pairs, current=""):
    out = []
    for u, n in pairs:
        mark = ' aria-current="page"' if u == current else ""
        out.append(f'<li><a href="{u}"{mark}>{n}</a></li>')
    return "".join(out)

def page(path, title, desc, body, crumbs=(), schema=(), draft=False):
    meta = [f"<title>{e(title)}</title>", f'<meta name="description" content="{e(desc)}">',
            '<meta property="og:type" content="website">', f'<meta property="og:title" content="{e(title)}">',
            f'<meta property="og:description" content="{e(desc)}">']
    if draft or path == "/404.html": meta.append('<meta name="robots" content="noindex">')
    elif BASE: meta += [f'<link rel="canonical" href="{BASE}{path}">', f'<meta property="og:url" content="{BASE}{path}">']
    graph, trail = list(schema), ""
    if crumbs:
        full = [("/", "Home"), *crumbs]
        trail = ('<nav class="wrap crumbs" aria-label="Breadcrumb">' + " / ".join(f'<a href="{u}">{e(n)}</a>' for u, n in full[:-1])
                 + f' / <span aria-current="page">{e(full[-1][1])}</span></nav>')
        if BASE:
            graph.append({"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (u, n) in enumerate(full)]})
    ld = ""
    if graph and not draft:
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}).replace("<", "\\u003c") + "</script>"
    contact = f"<p>{WA_LINK}</p><p>{MAIL_LINK}</p>"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{"" if draft else GTM_HEAD}
<meta name="viewport" content="width=device-width, initial-scale=1">
{chr(10).join(meta)}
<meta name="theme-color" content="#0d0d0f">
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/cormorant-garamond-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
{ld}
</head>
<body>
{"" if draft else GTM_BODY}
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap nav"><a class="brand" href="/">{NAME}</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="links">Menu</button>
<nav id="links" aria-label="Main"><ul class="links">{items(NAV, path)}<li><a class="btn" href="/#reading" data-cta="nav">Free Reading</a></li></ul></nav></div></header>
<main id="main">
{trail}
{body}</main>
<footer><div class="wrap"><div class="cols"><div><a class="brand" href="/">{NAME}</a>
<p>Readings offer spiritual assessment and guidance only. No specific result is guaranteed, and no process overrides another person's free will.</p>
{contact}</div>
<ul aria-label="Services">{items(SERVICES)}</ul><ul aria-label="More">{items(MORE)}</ul></div><p>&copy; 2026 {NAME}</p></div></footer>
</body>
</html>
'''

def hero(h1, lead, eyebrow="", sub="", trust="", cta=True):
    return ('<section class="hero"><div class="wrap">' + (f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else "") + f"<h1>{h1}</h1>"
            + (f'<p class="sub">{sub}</p>' if sub else "") + f'<p class="lead">{lead}</p>' + (btn(loc="hero") if cta else "")
            + (f'<p class="micro">{trust}</p>' if trust else "") + "</div></section>\n")

def write(base, path, content):
    f = base / path.lstrip("/")
    if path.endswith("/"): f = f / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")

for d in (OUT, DRAFTS): shutil.rmtree(d, ignore_errors=True)
shutil.copytree(ROOT / "assets", OUT / "assets")
shutil.copytree(ROOT / "fonts", OUT / "assets" / "fonts")
PAGES = []
def add(path, title, desc, body, **kw):
    PAGES.append(path); write(OUT, path, page(path, title, desc, body, **kw))

published = [a for a in A if a["published"]]
def article_cards(chosen):
    return cards([(a["title"], a["desc"], f'/knowledge/{a["slug"]}/', "Read the article") for a in chosen])

# ---------- FAQ ----------
FAQ = [
 ("Is the initial reading really free?", "Yes. The initial reading is free of charge."),
 ("Can I receive a reading without committing to a process?", "Yes. Receiving a reading does not commit you to anything further."),
 ("What information do you need?", "To begin: your name, a WhatsApp number or email, and optionally a short description. A fuller reading may ask for the given names, birth dates and mothers' names of both people."),
 ("Do I need the other person's consent?", "A binding process is initiated by one partner. It cannot override the other person's free will, and a clear refusal of contact must be respected. Share another person's details only where you are permitted to. Raise your circumstances with us before any step."),
 ("How long does the assessment take?", "Timing depends on the case and the details needed. Ask us for the expected timing when we first reply. The ritual stage of a binding process, if one goes ahead, spans three weeks."),
 ("Are your services available internationally?", "You can send a request from outside our country. We follow up using the WhatsApp number or email you provide, so include your country code."),
 ("How much does a Kabbalistic process cost?", "Cost depends on what is proposed. It is presented together with the terms, and agreed before any commitment."),
 ("Is Practical Kabbalah a substitute for relationship counselling?", "No. It does not replace couples counselling, mental health care, medical care or legal advice."),
 ("What is the difference between love binding and love return?", "Love return is directed at reopening connection after separation. Love binding is directed at deepening and stabilising commitment."),
 ("Can every relationship be repaired?", "No. Where there is fundamental incompatibility or no remaining connection, reunion is not advised.")]

# ---------- home ----------
home = hero("Practical Kabbalah for Love, Relationships and Marriage",
  "We approach every relationship as a unique case. Through a personal Kabbalistic reading, we examine compatibility, relationship dynamics and whether a practical spiritual process is appropriate.",
  sub="Eight Generations of Family Practical Kabbalah, Individual Readings and Spiritual Guidance.",
  trust="Free Initial Reading · Individual Assessment · No Guaranteed Outcomes")
home += section("What Is Practical Kabbalah?",
  rows([("Study and Practice", "Theoretical Kabbalah seeks understanding. Practical Kabbalah applies prayers, divine names and rituals toward a concrete aim."),
        ("Traditional Context", "It belongs to Jewish mystical tradition and has long been debated within it. Many authorities restrict or reject its practice."),
        ("Source and Method", "Classical texts discuss union, names and free will. The services described here are our practice's own method, and we do not present ancient texts as proof of them.")])
  + '<p class="after"><a class="more" href="/knowledge/what-is-practical-kabbalah/">Read the introduction and its sources</a></p>', alt=True)
home += section("Our Areas of Practice", cards([
  ("Love Binding and Commitment", "A process directed at attachment, stability and movement toward lasting commitment.", SERVICES[0][0], "About love binding"),
  ("Love Return and Relationship Repair", "For separation or strain: an assessment of whether repair is realistic and appropriate.", SERVICES[1][0], "About love return"),
  ("Kabbalistic Compatibility Readings", "A study of names, birth details and circumstances to understand how two people may grow together.", SERVICES[2][0], "About compatibility")])
  + f'<p class="after">Already married? <a class="more" href="{SERVICES[3][0]}">Marriage and relationship repair</a></p>', sid="services")
home += section("Our Approach", steps(), "Every case follows the same clear order.", sid="how", alt=True)
home += section("Clear Boundaries", rows([
  ("Free Will", "No process can override another person's choice."),
  ("No Guarantees", "Results cannot be promised. Spiritual work does not replace communication and mutual effort."),
  ("Not Professional Care", 'We do not replace counselling, health care or legal advice. If you feel unsafe, contact local emergency services. <a href="/ethical-approach/">Read our ethical approach</a>.')]), sid="boundaries")
home += section("Who We Are", '<a class="more" href="/about/">About our family</a>',
  "We are a family of Kohanim, in our seventh generation in Israel, with a family tradition tracing the priestly line to Aaron. Knowledge of Practical Kabbalah has passed through eight generations of our family. We bring decades of experience, focused on relationships, compatibility and personal growth. We begin with an individual reading and provide guidance where a process goes ahead.", alt=True)
home += section("Knowledge Center", article_cards([published[0], published[2], published[4]]) + '<p class="after"><a class="more" href="/knowledge/">All articles</a></p>', "Learn the ideas and their limits before you decide anything.")
home += section("Frequently Asked Questions", faq(FAQ[:8]) + '<p class="after"><a class="more" href="/faq/">All questions</a></p>', alt=True)
home += form()
add("/", "Practical Kabbalah for Love & Relationships",
    "Explore Practical Kabbalah for love, relationships and marriage. Learn about our family tradition and request a free individual reading.",
    home, schema=[ORG, {"@type": "WebSite", "name": NAME, **({"url": BASE + "/"} if BASE else {})}])

# ---------- service pages ----------
def service(path, name, title, desc, h1, lead, blocks, qa, related):
    body = hero(h1, lead, "Our Areas of Practice", trust="Individual assessment first. No guaranteed outcomes.")
    for i, (h, l, b) in enumerate(blocks): body += section(h, b, l, alt=i % 2 == 0)
    body += section("Common Questions", faq(qa))
    arts = [a for a in published if a["slug"] in related]
    others = " ".join(f'<a class="more" href="{u}">{n}</a>' for u, n in SERVICES if u != path)
    body += section("Continue Reading", article_cards(arts) + f'<p class="after links-row">{others}</p>', alt=True) + closing()
    s = {"@type": "Service", "name": name, "description": desc, "provider": ORG}
    if BASE: s["url"] = BASE + path
    add(path, title, desc, body, crumbs=[(path, name)], schema=[s])

service(SERVICES[0][0], "Love Binding", "Kabbalah Love Binding | Practical Kabbalah",
 "Learn about Kabbalah love binding, its traditional approach, the assessment process and the principles that guide our work.",
 "Kabbalah Love Binding", "A spiritual process in our practice, intended to strengthen attachment between two partners and support long term commitment or marriage.",
 [("Purpose", "Common reasons for asking about it.", cards([("Toward Commitment", "A relationship with a real foundation that has not moved forward."), ("Strengthening Marriage", "A marriage that needs closeness and stability."), ("After Reunion", "Contact has resumed and both need a steadier footing.")])),
  ("What the Process Involves", "Nothing begins before a reading and your informed agreement.", rows([("Assessment", "Compatibility, the history of the relationship and present circumstances are examined."), ("Ritual Stage", "Where appropriate: Kabbalistic remedies and a ritual stage of three weeks, initiated by one partner."), ("Guidance", "Ongoing readings and personal support, with attention to communication, old patterns and emotional stability.")])),
  ("Limits", "", rows([("What It Cannot Do", "It cannot guarantee a result, set a date for change or override free will."), ("When We Advise Against It", "Where there is fundamental incompatibility, fear or abuse, or a clear refusal of contact.")]))],
 [FAQ[3], FAQ[6], FAQ[8]], ["kabbalah-love-binding-meaning", "what-is-practical-kabbalah"])

service(SERVICES[1][0], "Love Return", "Kabbalah Love Return | Relationship Guidance",
 "Explore the Kabbalistic approach to separation, relationship repair and love return. Every case begins with an individual assessment.",
 "Love Return in Kabbalah", "For people who have experienced a separation and want an honest assessment of whether renewing the relationship is realistic.",
 [("Understanding the Separation", "A breakup can feel like losing part of yourself. Not every separation is the same.", rows([("Repair May Be Explored", "Outside pressure, misunderstanding or emotional instability caused the break, and compatibility and connection appear to remain."), ("Reunion Is Not Advised", "There is fundamental incompatibility, no remaining connection, fear or abuse, or a clear refusal of contact.")])),
  ("What We Look At", "", cards([("The Cause", "What led to the break, and whether it can be addressed."), ("The Connection", "Whether the reading indicates that a bond remains."), ("Readiness", "What would need to change for a reunion to be healthier than before.")])),
  ("If a Step Is Taken", "A return process is directed at reawakening attraction and reopening communication. It cannot promise that your former partner will return. Personal growth matters, so that old patterns are not repeated.", "")],
 [FAQ[9], FAQ[3], FAQ[7]], ["love-return-in-kabbalah"])

service(SERVICES[2][0], "Compatibility Reading", "Kabbalah Compatibility Reading",
 "How a Kabbalistic compatibility reading examines names, birth dates, mothers' names and relationship circumstances.",
 "Relationship Compatibility Reading", "An individual study of how two people may communicate, handle difficulty and grow together.",
 [("What Is Examined", "Share another person's details only where you are permitted to.", rows([("Given Names", "The names of both people, which Jewish tradition treats as meaningful."), ("Dates of Birth", "Considered as part of each person's individual makeup in our method."), ("Mothers' Names", "A traditional form of personal identification used in our readings."), ("Your Account", "The history, strengths and recurring difficulties of the relationship.")])),
  ("What the Result Means", "", cards([("High", "Natural understanding and shared direction. Effort still matters."), ("Medium", "A meaningful bond that needs conscious work."), ("Low", "Serious recurring difficulty that should be weighed carefully."), ("None", "Little shared ground. The advice is to reconsider, not to force it.")])),
  ("Limits", "A reading is a spiritual interpretation, not a psychological or scientific test. Do not make a major decision on it alone.", "")],
 [FAQ[0], FAQ[2], FAQ[1]], ["how-a-compatibility-reading-works"])

service(SERVICES[3][0], "Marriage and Repair", "Kabbalah and Marriage | Relationship Guidance",
 "Spiritual guidance rooted in Practical Kabbalah for married couples and partners who want to strengthen an existing relationship.",
 "Kabbalah Marriage and Relationship Repair", "For married people and committed partners who want to strengthen what they already have.",
 [("Marriage as a Path of Growth", "In our understanding of the tradition, marriage invites two people to move beyond individual ego toward a shared life.", ""),
  ("Where Guidance May Help", "", cards([("Recurring Conflict", "The same argument returns and understanding breaks down."), ("Distance", "Warmth and closeness have faded."), ("Direction", "You are weighing how to move forward together.")])),
  ("How We Respond", "", rows([("Reading", "We examine compatibility and the dynamics between you."), ("Recommendation", "This may be guidance, personal growth work, a spiritual process, or professional counselling."), ("Safety", "Where there is violence, threats or fear, seek emergency or specialist help first.")]))],
 [FAQ[7], FAQ[1], FAQ[6]], ["kabbalah-love-binding-meaning", "how-a-compatibility-reading-works"])

# ---------- trust pages ----------
def simple(path, name, title, desc, h1, lead, body, cta=True):
    add(path, title, desc, hero(h1, lead, cta=False) + body + (closing() if cta else ""), crumbs=[(path, name)])

simple("/about/", "About", "About Our Family | Practical Kabbalah", "A family of Kohanim in its seventh generation in Israel: our priestly heritage and eight generations of Practical Kabbalah.",
 "About Our Family", "A family of Kohanim, in its seventh generation in Israel, with eight generations of Practical Kabbalah tradition.",
 section("Our Priestly and Kabbalistic Heritage", '<div class="story">'
 '<p>We are Kohanim, members of the Jewish priestly line, and our family is in its seventh generation in Israel.</p>'
 '<p>Our family tradition traces this line back to Aaron, who in the account of the Exodus was appointed with his sons to serve as priests (Exodus 28:1). The priesthood has been carried from parent to child ever since, and we hold it as both an inheritance and a responsibility.</p>'
 '<p>The Torah entrusts Aaron and his sons with blessing the people, in the words known as the Priestly Blessing (Numbers 6:23 to 27). The Mishnah remembers Aaron as one who loved peace and pursued peace (Avot 1:12). That ideal speaks directly to our concern for relationships and the home.</p>'
 '<p>Alongside the priesthood, knowledge of Practical Kabbalah has passed through eight generations of our family. The practitioner who carries it today learned from his father and grandfather, who in turn learned from their own fathers and grandfathers.</p>'
 '<p>We continue this tradition through individual readings, compatibility and relationship guidance.</p>'
 '<p>Our heritage shapes the seriousness we bring to each case. It is not a promise of any result.</p></div>')
 + section("Areas of Focus", cards([("Compatibility", "Readings on how two people may communicate and grow."), ("Relationship Processes", "Binding and return processes, where judged appropriate."), ("Guidance", "Personal support and attention to personal growth.")]), alt=True)
 + section("How We Conduct Readings", steps()) + section("Principles", rows([("Honesty", "We state what cannot be promised."), ("Consent and Terms", "Steps, costs and terms are explained before any commitment."), ("Privacy", 'Your details are handled by the family members working on your case. <a href="/privacy/">Privacy Policy</a>.')]), alt=True))
simple("/how-it-works/", "How It Works", "How Our Reading Works | Practical Kabbalah", "The steps from first inquiry to individual reading, recommendation and agreed terms.",
 "How Our Reading Works", "From your first message to a clear recommendation.", section("The Steps", steps(), alt=True)
 + section("What You Receive", cards([("An Individual Review", "Your circumstances and, where needed, names, birth dates and mothers' names."), ("A Direct Answer", "Sent to the WhatsApp number or email you provide."), ("No Obligation", "You decide whether to take any further step.")])))
simple("/ethical-approach/", "Ethical Approach", "Ethical Boundaries | Practical Kabbalah", "Our boundaries on free will, guarantees, consent, safety and professional care.",
 "Our Ethical Approach", "What a reading and a spiritual process can and cannot do.", section("Boundaries", rows([
 ("Free Will", "We do not claim to override any person's choice."), ("No Guarantees", "No result or timing is promised."), ("Belief and Evidence", "Practical Kabbalah is a spiritual tradition. Its effects are not scientifically established."),
 ("Consent and Respect", "A clear refusal of contact must be respected. We do not support pressure, surveillance or harassment."), ("Safety", "Where there is abuse, threats or danger, contact emergency services or specialist support."),
 ("Professional Care", "We do not replace counselling, mental health care, medical care or legal advice."), ("Adults Only", "The service is for people aged 18 and over."), ("Money", "Costs and terms are presented before any commitment. Do not spend money you cannot afford.")]), alt=True))
add("/faq/", "Frequently Asked Questions | Practical Kabbalah", "Answers about the free reading, consent, information needed, timing, cost and counselling.",
    hero("Frequently Asked Questions", "Direct answers before you get in touch.", cta=False) + section("Questions and Answers", faq(FAQ), alt=True) + closing(), crumbs=[("/faq/", "FAQ")])
email_card = ("Email", "For questions without filling in a form.", f"mailto:{e(EMAIL)}", e(EMAIL)) if EMAIL else ("Email", "[Contact Email]")
simple("/contact/", "Contact", "Contact | Practical Kabbalah Guidance", "Contact Practical Kabbalah Guidance by WhatsApp or email, or request a free individual reading.",
 "Contact Us", "Write to us directly, or send the reading request form.", section("Ways to Reach Us", cards([("WhatsApp", "Send us a message directly.", WA, PHONE), email_card, ("Free Reading Request", "The best way to have your situation assessed.", "/#reading", CTA)]), alt=True), cta=False)

PRIV = [("Who We Are", [f"This policy explains how {NAME} handles personal information. Contact: {MAIL_LINK}, or WhatsApp {PHONE}."]),
 ("Information We Collect", ["The details you submit: your name, your WhatsApp number or email, and any description of your situation. If you email or message us on WhatsApp, we receive your message and your address or number. WhatsApp handles messages under its own terms.", "A fuller reading may ask for given names, dates of birth and mothers' names. Your information may be intimate or sensitive. Share only what is needed."]),
 ("Details About Another Person", ["Where a reading involves another person, we use their details only to assess your request. Share them only where you are permitted to. That person may contact us to ask about or delete their information."]),
 ("How We Use Information", ["To review your request, contact you, provide readings and guidance, protect the service against misuse and meet legal obligations. We rely on your consent, which you may withdraw at any time. You are not legally required to give us information, but without a name and one contact method we cannot respond."]),
 ("Who Can See It", ["The family members handling your case, and providers that help us operate: website hosting (Vercel), form processing (Formspree), our email provider and WhatsApp. We may disclose information where the law requires. We do not sell it. Providers may process data in other countries under their own terms."]),
 ("Analytics and Cookies", ["We use Google Tag Manager to load measurement tools, which may use cookies or similar technologies to record pages viewed, button clicks, form progress and device details. We do not intentionally send your form answers to them. You can block or delete cookies in your browser settings."]),
 ("Retention", ["We keep inquiry details for 12 months after our last contact, then delete them, unless the law requires a longer period."]),
 ("Access, Correction and Deletion", [f"To ask for access, correction or deletion, or to object to a use of your information, email {MAIL_LINK}. We may need to confirm your identity. Depending on where you live, you may also complain to your privacy authority."]),
 ("Security", ["We take reasonable measures to protect information, but no transmission or storage method is completely secure."]),
 ("Age and Changes", [f"This service is for adults aged 18 and over. We may update this policy. Last updated: {DATE}."])]
add("/privacy/", "Privacy Policy | Practical Kabbalah Guidance", "How Practical Kabbalah Guidance collects, uses, keeps and deletes personal information.",
    '<article class="wrap prose"><h1>Privacy Policy</h1>' + "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in PRIV) + "</article>", crumbs=[("/privacy/", "Privacy Policy")])

# ---------- knowledge center ----------
LABELS = {**dict(SERVICES), "/how-it-works/": "How our reading works", "/ethical-approach/": "Our ethical approach"}
def article_body(a, draft):
    status = "Draft, not published." if draft else f'Published <time datetime="{ISO}">{DATE}</time>.'
    b = f'<article class="wrap prose"><p class="eyebrow">{a["cat"]}</p><h1>{e(a["title"])}</h1><p class="byline">By {NAME}. {status}</p>'
    if draft: b += f'<div class="todo"><strong>Before publishing, add:</strong> {a["needs"]}</div>'
    b += f'<p class="answer">{a["answer"]}</p>' + "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in a["sections"])
    if a["ours"]: b += f'<h2>Our Practice\'s View</h2><p>{a["ours"]}</p>'
    b += "<h2>Sources</h2><ul>" + "".join(f"<li>{s}</li>" for s in a["sources"]) + "</ul>"
    related = [x for x in published if x is not a and (x["cat"] == a["cat"] or x["service"] == a["service"])][:3]
    related = related or [x for x in published if x is not a][:2]
    b += f'<h2>Related</h2><ul><li><a href="{a["service"]}">{LABELS[a["service"]]}</a></li>'
    return b + "".join(f'<li><a href="/knowledge/{r["slug"]}/">{r["title"]}</a></li>' for r in related) + "</ul></article>"

for a in A:
    path = f'/knowledge/{a["slug"]}/'
    if a["published"]:
        s = {"@type": "Article", "headline": a["title"], "description": a["desc"], "datePublished": ISO, "dateModified": ISO, "author": ORG, "publisher": ORG}
        if BASE: s["mainEntityOfPage"] = BASE + path
        title = a["title"] if len(a["title"]) > 40 else a["title"] + " | Knowledge Center"
        add(path, title, a["desc"], article_body(a, False) + closing(),
            crumbs=[("/knowledge/", "Knowledge Center"), (path, a["title"])], schema=[s])
    else:
        write(DRAFTS, path, page(path, "DRAFT: " + a["title"], a["desc"], article_body(a, True), draft=True))

kb = hero("Practical Kabbalah Knowledge Center", "Clear explanations that separate classical sources from our own practice.", cta=False)
for i, cat in enumerate(dict.fromkeys(a["cat"] for a in published)):
    kb += section(cat, article_cards([a for a in published if a["cat"] == cat]), alt=i % 2 == 0)
add("/knowledge/", "Practical Kabbalah Knowledge Center", "Articles on Practical Kabbalah, relationships and reading methods, with sources.", kb + closing(), crumbs=[("/knowledge/", "Knowledge Center")])

write(OUT, "/404.html", page("/404.html", "Page Not Found | " + NAME, "This page could not be found.", hero("Page Not Found", 'The address may have changed. <a href="/">Return to the home page</a>.', cta=False)))
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n" + (f"Sitemap: {BASE}/sitemap.xml\n" if BASE else ""))
if BASE:
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{ISO}</lastmod></url>\n" for p in PAGES) + "</urlset>\n")
(OUT / "vercel.json").write_text(json.dumps({"trailingSlash": True, "redirects": [
    {"source": "/privacy.html", "destination": "/privacy/", "statusCode": 301},
    {"source": "/index.html", "destination": "/", "statusCode": 301}]}, indent=2) + "\n")
print(len(PAGES), "pages built;", sum(not a["published"] for a in A), "drafts; contact address set:", bool(EMAIL))
