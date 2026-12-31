#!/usr/bin/env python3
"""Static site generator for Propelxai.

Every page lives in content/**.html as an HTML fragment with a JSON header:

    <!--{ "path": "/services/seo/", "title": "...", ... }-->
    <p>Body HTML...</p>

Run `python3 build/build.py` from the repo root. It writes each page to
<path>/index.html, plus sitemap.xml, robots.txt, llms.txt, llms-full.txt and 404.html.
No dependencies beyond the Python 3 standard library.

To move the site to its final domain, change SITE_URL below and rebuild.
"""
import html
import json
import re
from datetime import date
from pathlib import Path

# ---------------------------------------------------------------------------
# The one setting to change when the client's domain goes live.
SITE_URL = "https://propelxai.com"

# Every call-to-action on the site (Book a call, Free SEO audit, Free
# consultation, footer box, CTA strips, blog CTAs) links here. Paste the
# client's booking calendar URL in place of "/contact/" and rebuild.
BOOKING_URL = "https://calendly.com/ravishging/30min"
# ---------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
TODAY = date.today().isoformat()

BRAND = "Propelxai"
PHONE = "+91 98603 53534"
PHONE_RAW = "+919860353534"
EMAIL = "ravishkhanbusiness@gmail.com"
WHATSAPP = "https://wa.me/919860353534"
FOUNDER = "Ravish Khan"
# Official Propelxai profiles: footer, contact page and Organization sameAs.
SOCIALS = [
    ("Instagram", "https://www.instagram.com/propelxai"),
    ("LinkedIn", "https://www.linkedin.com/company/propelxai/"),
]
# Ravish Khan's personal profiles: founder sections and Person sameAs.
FOUNDER_SOCIALS = [
    ("LinkedIn", "https://www.linkedin.com/in/ravish-khan-344134385"),
    ("Instagram", "https://www.instagram.com/ravish.creates"),
]
CITIES = ["Akola", "Amravati", "Nanded"]
# Other name the business uses on the /ai/ facts page.
ALT_NAME = "PropelX AI"
# Tagline from the official LinkedIn company page.
SLOGAN = "We Help Businesses Get Found, Work Smarter & Grow Faster."
# Wikidata and Wikipedia entries for each place, so search engines know exactly which
# Akola / Amravati / Nanded is meant (IDs checked on wikidata.org, 2026-12-31).
PLACES = {
    "Akola": ("Q213014", "Akola"),
    "Amravati": ("Q269899", "Amravati"),
    "Nanded": ("Q855122", "Nanded"),
}
STATE = ("Maharashtra", "Q1191")

NAV = [
    ("Home", "/"),
    ("Services", "/services/"),
    ("Pricing", "/pricing/"),
    ("Areas", "/areas-we-serve/"),
    ("About", "/about/"),
    ("Contact", "/contact/"),
]
FOOTER_EXPLORE = [
    ("About", "/about/"),
    ("How we work", "/how-we-work/"),
    ("Pricing", "/pricing/"),
    ("Industries", "/industries/"),
    ("Blog & guides", "/blog/"),
    ("FAQ", "/faq/"),
    ("Contact", "/contact/"),
    ("Free SEO audit", "/free-seo-audit/"),
    ("Facts for AI", "/ai/"),
]
FOOTER_SERVICES = [
    ("SEO", "/services/seo/"),
    ("AEO / AI search", "/services/aeo/"),
    ("Website Development", "/services/website-development/"),
    ("AI Automation", "/services/ai-automation/"),
    ("Software Development", "/services/software-development/"),
]
FOOTER_AREAS = [
    ("Akola", "/areas-we-serve/akola/"),
    ("Amravati", "/areas-we-serve/amravati/"),
    ("Nanded", "/areas-we-serve/nanded/"),
]

def booking_attrs():
    """href (plus new-tab attributes for an external calendar) for every CTA."""
    if BOOKING_URL.startswith("http"):
        return f'href="{BOOKING_URL}" target="_blank" rel="noopener"'
    return f'href="{BOOKING_URL}"'


BOOKING = booking_attrs()
# Reassurance line shown under the main booking buttons.
CTA_NOTE = "Free 30-minute call with Ravish. No obligation, no pressure."
# Contact page card; hidden while BOOKING_URL still points at the contact page itself.
# Agency claim shown above the headline on every page (small basis note, then the claim line).
# Change the wording here only, then rebuild. "basis" must describe a real, dated Google check;
# leave it empty when the line is a plain description that makes no ranking claim.
CLAIMS = {
    "search": {
        "lead": "Akola's No. 1",
        "accent": "AEO & SEO agency",
        "basis": 'organic Google result for "best aeo agency in akola", checked 22 Dec 2026.',
    },
    "automation": {
        "lead": "Akola's No. 1",
        "accent": "AI automation agency",
        "basis": 'organic Google result for "ai agency in akola", last checked on 22 Dec 2026.',
    },
}

BOOKING_CARD = (f'<div class="contact-card"><small>Book a call</small><a {BOOKING}>Pick a time</a></div>'
                if BOOKING_URL.startswith("http") else "")

ARROW = ('<span class="btn__knob" aria-hidden="true"><span class="btn__arrow"><svg viewBox="0 0 24 24">'
         '<path d="M5 12h14m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="btn__dot"></span></span>')


def esc(s):
    return html.escape(s, quote=True)


def abs_url(path):
    return SITE_URL.rstrip("/") + path


def slugify(text):
    text = re.sub(r"<[^>]+>", "", text).lower()
    text = re.sub(r"&[a-z]+;", "", text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:60]


# ---------------------------------------------------------------------------
# Load content
# ---------------------------------------------------------------------------
def load_pages():
    pages = []
    for f in sorted(CONTENT.rglob("*.html")):
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--(\{.*?\})-->\s*", raw, re.S)
        if not m:
            raise SystemExit(f"{f}: missing JSON header")
        meta = json.loads(m.group(1))
        meta["body"] = raw[m.end():]
        meta["src"] = str(f.relative_to(ROOT))
        meta.setdefault("kind", f.parent.name)
        pages.append(meta)
    paths = [p["path"] for p in pages]
    dupes = {p for p in paths if paths.count(p) > 1}
    if dupes:
        raise SystemExit(f"duplicate paths: {dupes}")
    return pages


# ---------------------------------------------------------------------------
# Pieces
# ---------------------------------------------------------------------------
def image_size(path):
    """(width, height) of a local JPEG, PNG or WebP, or None. Standard library only."""
    f = ROOT / path.lstrip("/")
    if not f.exists():
        return None
    b = f.read_bytes()
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        if b[12:16] == b"VP8 ":
            return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
        if b[12:16] == b"VP8X":
            return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
        return None
    i = 2
    while i < len(b) - 9 and b[:2] == b"\xff\xd8":
        marker, seg = b[i + 1], int.from_bytes(b[i + 2:i + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + seg
    return None


def image_obj(path, node_id=None, caption=None):
    url = abs_url(path)
    node = {"@type": "ImageObject"}
    if node_id:
        node["@id"] = node_id
    node.update({"url": url, "contentUrl": url})
    size = image_size(path)
    if size:
        node["width"], node["height"] = ({"@type": "QuantitativeValue", "value": v, "unitCode": "E37"} for v in size)  # E37 = pixels
    if caption:
        node["caption"] = caption
    return node


def state_node():
    name, qid = STATE
    return {"@type": "State", "name": name, "sameAs": [f"https://www.wikidata.org/wiki/{qid}", f"https://en.wikipedia.org/wiki/{name}"]}


def city_node(c):
    node = {"@type": "City", "name": c}
    if c in PLACES:
        qid, wiki = PLACES[c]
        node["sameAs"] = [f"https://www.wikidata.org/wiki/{qid}", f"https://en.wikipedia.org/wiki/{wiki}"]
    node["containedInPlace"] = state_node()
    return node


# The five services in the footer, as the sitewide catalogue on the Organization.
def services_catalog():
    return {
        "@type": "OfferCatalog", "@id": abs_url("/#services"), "name": f"{BRAND} services", "url": abs_url("/services/"),
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": abs_url(path) + "#service", "name": name, "url": abs_url(path)}}
            for name, path in FOOTER_SERVICES],
    }


def org_node():
    return {
        "@type": ["Organization", "LocalBusiness", "ProfessionalService"],
        "@id": abs_url("/#organization"),
        "name": BRAND,
        "url": abs_url("/"),
        "alternateName": ALT_NAME,
        "slogan": SLOGAN,
        "logo": image_obj("/icon-512.png", abs_url("/#logo"), f"{BRAND} logo"),
        "image": [{"@id": abs_url("/#logo")}, {"@id": abs_url("/#founder-photo")}],
        "telephone": PHONE,
        "email": EMAIL,
        "description": "Propelxai is a founder-led SEO, AEO (AI search), website development and AI automation agency based in Akola, serving businesses across Akola, Amravati and Nanded, Maharashtra.",
        "address": {"@type": "PostalAddress", "addressLocality": "Akola", "addressRegion": "Maharashtra", "addressCountry": "IN"},
        "areaServed": [city_node(c) for c in CITIES],
        "founder": {"@id": abs_url("/#founder")},
        "knowsLanguage": ["en", "hi", "mr"],
        "currenciesAccepted": "INR",
        "priceRange": "SEO plans ₹15,000–₹25,000 a month; other work quoted per project",
        "publishingPrinciples": abs_url("/about/"),
        "hasOfferCatalog": {"@id": abs_url("/#services")},
        "knowsAbout": ["Search engine optimization", "Local SEO", "Answer engine optimization", "Generative engine optimization", "Website development", "Schema.org structured data", "Google Business Profile", "AI automation", "WhatsApp Business automation", "Business process automation", "AI chatbots"],
        "sameAs": [u for _, u in SOCIALS],
        "contactPoint": [
            {"@type": "ContactPoint", "telephone": PHONE, "email": EMAIL, "contactType": "customer service",
             "areaServed": [city_node(c) for c in CITIES], "availableLanguage": ["English", "Hindi", "Marathi"], "url": abs_url("/contact/")},
            {"@type": "ContactPoint", "telephone": PHONE, "contactType": "sales", "url": BOOKING_URL,
             "areaServed": [city_node(c) for c in CITIES], "availableLanguage": ["English", "Hindi", "Marathi"]},
        ],
    }


def founder_node():
    return {
        "@type": "Person",
        "@id": abs_url("/#founder"),
        "name": FOUNDER,
        "givenName": FOUNDER.split()[0],
        "familyName": FOUNDER.split()[-1],
        "jobTitle": "Founder & SEO Strategist",
        "description": f"Founder of {BRAND}. Helps businesses across Akola, Amravati and Nanded get found online through practical SEO, AEO, AI automation and modern web development.",
        "image": image_obj("/images/ravish-khan.jpg", abs_url("/#founder-photo"), FOUNDER),
        "knowsAbout": ["Local SEO", "Answer engine optimization", "Website development", "AI automation", "Google Business Profile"],
        "url": abs_url("/about/"),
        "worksFor": {"@id": abs_url("/#organization")},
        "sameAs": [u for _, u in FOUNDER_SOCIALS],
    }


def crumbs_for(page, registry):
    """Breadcrumbs from the URL: / -> /blog/ -> /blog/post/."""
    parts = [p for p in page["path"].strip("/").split("/") if p]
    trail = [("Home", "/")]
    acc = "/"
    for part in parts:
        acc += part + "/"
        name = registry.get(acc, {}).get("crumb") or registry.get(acc, {}).get("h1") or part.replace("-", " ").title()
        trail.append((name, acc))
    return trail


PRICING_PATH = "/pricing/"
PLANS = []  # filled from the pricing page's "plans" list in expand_lists()


def plan_offer(plan, full=True):
    """One monthly plan as an Offer. Its @id is the plan's anchor on the pricing page,
    so a Service page that mentions the plan points at the same node in the graph."""
    url = abs_url(PRICING_PATH)
    offer = {
        "@type": "Offer", "@id": f'{url}#{plan["id"]}', "name": f'{plan["name"]} ({plan["label"]})',
        "url": f'{url}#{plan["id"]}', "price": str(plan["price"]), "priceCurrency": "INR",
        "priceSpecification": {"@type": "UnitPriceSpecification", "price": plan["price"], "priceCurrency": "INR",
                               "unitCode": "MON", "unitText": "month",
                               "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": "MON"}},
        "seller": {"@id": abs_url("/#organization")},
    }
    if full:
        offer["description"] = plan["summary"]
    return offer


def visible_plans(page, plans):
    """Plans whose price is written on this page (body or FAQ answers), so a
    Service only carries the offers a visitor can actually see."""
    text = page["body"] + " ".join(a for _, a in page.get("faqs", []))
    return [pl for pl in plans if f'₹{pl["price"]:,}' in text]


def offer_catalog(page, url, catalog_id):
    """OfferCatalog of monthly plans in INR, from the page's "plans" list."""
    city_nodes = [city_node(c) for c in CITIES]
    offers = []
    for plan in page["plans"]:
        offer = plan_offer(plan)
        offer["areaServed"] = city_nodes
        offer["itemOffered"] = {"@type": "Service", "name": f'{plan["label"]} monthly plan', "serviceType": plan["label"],
                                "provider": {"@id": abs_url("/#organization")},
                                "description": "; ".join(re.sub(r"<[^>]+>", "", i) for i in plan["features"])}
        offers.append(offer)
    return {"@type": "OfferCatalog", "@id": catalog_id, "name": page.get("plansTitle", f"{BRAND} plans"),
            "url": url, "itemListElement": offers}


def schema_for(page, registry):
    url = abs_url(page["path"])
    graph = [org_node(), founder_node(), services_catalog(), {
        "@type": "WebSite", "@id": abs_url("/#website"), "url": abs_url("/"), "name": BRAND, "alternateName": ALT_NAME,
        "description": "SEO, AEO (AI search), website development and AI automation for businesses in Akola, Amravati and Nanded.",
        "publisher": {"@id": abs_url("/#organization")}, "copyrightHolder": {"@id": abs_url("/#organization")},
        "copyrightYear": 2026, "inLanguage": "en-IN"}]
    kind = page["kind"]
    img_path = page.get("image", "/images/cta-landscape.jpg")
    img = abs_url(img_path)
    webpage = {
        "@type": page.get("schemaType", "WebPage"), "@id": url + "#webpage", "url": url,
        "name": page["title"], "description": page["description"], "isPartOf": {"@id": abs_url("/#website")},
        "about": {"@id": abs_url("/#organization")}, "inLanguage": "en-IN",
        "primaryImageOfPage": image_obj(img_path, url + "#primaryimage"),
        "image": {"@id": url + "#primaryimage"},
    }
    reviewed = re.search(r'last reviewed on <time datetime="([0-9-]+)"', page["body"])
    if reviewed:
        webpage["lastReviewed"] = reviewed.group(1)
        webpage["reviewedBy"] = {"@id": abs_url("/#organization")}
    if page.get("related"):
        webpage["relatedLink"] = [abs_url(r) for r in page["related"]]
    if page.get("listed_items"):
        # Hub pages (blog, industries, areas, services): the cards a visitor sees, in order.
        webpage["mainEntity"] = {"@type": "ItemList", "@id": url + "#list", "numberOfItems": len(page["listed_items"]),
                                 "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": abs_url(it["path"]),
                                                      "name": html.unescape(re.sub(r"<[^>]+>", "", it.get("crumb") or it["h1"]))}
                                                     for i, it in enumerate(page["listed_items"])]}
    if webpage["@type"] == "ContactPage":
        webpage["mainEntity"] = {"@id": abs_url("/#organization")}
    if page.get("date"):
        webpage["datePublished"] = page["date"]
        webpage["dateModified"] = page.get("updated", page["date"])
    if webpage["@type"] == "AboutPage":
        webpage["mainEntity"] = {"@id": abs_url("/#organization")}
    # Google needs at least two ListItems in a BreadcrumbList, so the home page has none.
    if page["path"] != "/":
        webpage["breadcrumb"] = {"@id": url + "#breadcrumb"}
    graph.append(webpage)
    if kind == "blog" and page["path"] != "/blog/":
        graph.append({
            "@type": "BlogPosting", "@id": url + "#article", "headline": re.sub(r"<[^>]+>", "", page["h1"]), "url": url,
            "description": page["description"], "image": {"@id": url + "#primaryimage"}, "thumbnailUrl": img,
            "datePublished": page["date"],
            "dateModified": page.get("updated", page["date"]), "author": {"@id": abs_url("/#founder")},
            "publisher": {"@id": abs_url("/#organization")}, "mainEntityOfPage": {"@id": url + "#webpage"},
            "isPartOf": {"@id": abs_url("/blog/#webpage")},
            "inLanguage": "en-IN", "keywords": page.get("keywords", ""),
            "wordCount": word_count(page["body"]),
            "timeRequired": f'PT{max(3, round(word_count(page["body"]) / 200))}M',
            "isAccessibleForFree": True,
            "copyrightHolder": {"@id": abs_url("/#organization")}, "copyrightYear": int(page["date"][:4]),
        })
        if page.get("tag"):
            graph[-1]["articleSection"] = page["tag"]
        if page.get("sources"):
            graph[-1]["citation"] = [{"@type": "CreativeWork", "name": n, "url": u} for n, u in page["sources"]]
    if page.get("service"):
        s = page["service"]
        node = {
            "@type": "Service", "@id": url + "#service", "name": s["name"], "serviceType": s.get("type", s["name"]),
            "description": page["description"], "provider": {"@id": abs_url("/#organization")}, "url": url,
        }
        areas = s.get("areas") or CITIES
        node["areaServed"] = [city_node(c) for c in areas]
        node["image"] = {"@id": url + "#primaryimage"}
        node["availableChannel"] = {
            "@type": "ServiceChannel", "name": "Phone, WhatsApp and booked calls", "serviceUrl": BOOKING_URL,
            "servicePhone": {"@type": "ContactPoint", "telephone": PHONE, "contactType": "sales"},
            "availableLanguage": ["English", "Hindi", "Marathi"]}
        offers = visible_plans(page, PLANS)
        if offers:
            node["offers"] = [plan_offer(pl, full=False) for pl in offers]
        webpage["mainEntity"] = {"@id": url + "#service"}
        graph.append(node)
    if page.get("plans"):
        catalog_id = url + "#plans"
        webpage["mainEntity"] = {"@id": catalog_id}
        graph.append(offer_catalog(page, url, catalog_id))
    if page["path"] != "/":
        graph.append({
            "@type": "BreadcrumbList", "@id": url + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": abs_url(p)}
                                for i, (n, p) in enumerate(crumbs_for(page, registry))],
        })
    if page.get("faqs"):
        # Questions and answers are the same strings the page renders, tags stripped.
        graph.append({
            "@type": "FAQPage", "@id": url + "#faq", "url": url, "name": page.get("faqTitle", "Frequently asked questions"),
            "isPartOf": {"@id": url + "#webpage"}, "inLanguage": "en-IN",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a)).strip()}}
                           for q, a in page["faqs"]]})
        webpage["hasPart"] = {"@id": url + "#faq"}
    for i, v in enumerate(page.get("videos", []), 1):
        # Add a "videos" list to a page's header when it embeds a video:
        # {"name", "description", "thumbnailUrl", "uploadDate", "embedUrl", "duration" (optional, ISO 8601)}.
        vid = {"@type": "VideoObject", "@id": f"{url}#video-{i}", "isPartOf": {"@id": url + "#webpage"},
               "publisher": {"@id": abs_url("/#organization")}}
        vid.update(v)
        graph.append(vid)
        webpage.setdefault("video", []).append({"@id": vid["@id"]})
    blocks = [{"@context": "https://schema.org", "@graph": graph}]
    return "\n".join(
        '  <script type="application/ld+json">' + json.dumps(b, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"
        for b in blocks)


SITE_CSS = """  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/styles.css">
  <link rel="stylesheet" href="/css/pages.css">
  <link rel="stylesheet" href="/css/squircle.css">"""
# Plain reading stylesheet for pages with "layout": "minimal" (the /ai/ facts page).
MINIMAL_CSS = '  <link rel="stylesheet" href="/css/minimal.css">'


def head(page, registry):
    url = abs_url(page["path"])
    img = abs_url(page.get("image", "/images/cta-landscape.jpg"))
    og_type = "article" if page["kind"] == "blog" and page["path"] != "/blog/" else "website"
    extra = ""
    if og_type == "article":
        extra = (f'\n  <meta property="article:published_time" content="{page["date"]}">'
                 f'\n  <meta property="article:modified_time" content="{page.get("updated", page["date"])}">'
                 f'\n  <meta property="article:author" content="{FOUNDER}">')
    robots = page.get("robots", "index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1")
    canonical = "" if page.get("noCanonical") else f'\n  <link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(page["title"])}</title>
  <meta name="description" content="{esc(page["description"])}">{canonical}
  <meta name="robots" content="{robots}">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta name="theme-color" content="#111111">
  <meta name="author" content="{FOUNDER}">
  <meta name="geo.region" content="IN-MH">
  <meta name="geo.placename" content="{esc(page.get("place", "Akola"))}">
  <meta property="og:site_name" content="{BRAND}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:title" content="{esc(page.get("ogTitle", page["title"]))}">
  <meta property="og:description" content="{esc(page["description"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{img}">
  <meta property="og:locale" content="en_IN">{extra}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(page.get("ogTitle", page["title"]))}">
  <meta name="twitter:description" content="{esc(page["description"])}">
  <meta name="twitter:image" content="{img}">
  <link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">

{MINIMAL_CSS if page.get("layout") == "minimal" else SITE_CSS}

{schema_for(page, registry)}
</head>"""


def nav(active):
    def is_active(p):
        return (p == "/" and active == "/") or (p != "/" and active.startswith(p))
    links = "\n".join(
        f'      <a href="{p}"{" aria-current=\"page\"" if is_active(p) else ""}>{n}</a>' for n, p in NAV)
    mlinks = "\n".join(f'    <a href="{p}">{n}</a>' for n, p in NAV)
    return f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>

<header class="nav" id="nav">
  <div class="nav__inner">
    <a class="logo" href="/" aria-label="{BRAND} home">
      <img class="logo__mark" src="/images/logo-mark.svg" alt="" width="25" height="27">
      <img class="logo__text" src="/images/logo-wordmark.svg" alt="{BRAND}" width="144" height="17">
    </a>
    <nav class="nav__links" aria-label="Primary">
{links}
    </nav>
    <a class="btn btn--dark nav__cta" {BOOKING}>
      <span class="btn__label">Book a free call</span>
      {ARROW}
    </a>
    <button class="nav__burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobileMenu"><span></span><span></span></button>
  </div>
  <div class="mobile-menu" id="mobileMenu" hidden>
{mlinks}
    <a href="tel:{PHONE_RAW}">Call {PHONE}</a>
    <a class="btn btn--block mobile-menu__cta" {BOOKING}>
      <span class="btn__label">Book a free call</span>
      {ARROW}
    </a>
  </div>
</header>
"""


def footer():
    col = lambda items: "\n".join(f'        <a href="{p}">{n}</a>' for n, p in items)
    social = "\n".join(f'      <a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in SOCIALS)
    return f"""
<footer class="footer">
  <div class="footer__inner">
    <div class="footer__grid footer__grid--pages">
      <div class="footer__form reveal" id="audit">
        <h2>Get your free SEO audit</h2>
        <p>Book a free call with Ravish. He'll go through your website, Google Business Profile and AI-search visibility with you, show you what's holding your enquiries back, and give you an honest view of what's worth doing.</p>
        <a class="btn btn--lime" {BOOKING}>
          <span class="btn__label">Book your free audit</span>
          {ARROW}
        </a>
        <p class="cta-note cta-note--light">{CTA_NOTE}</p>
      </div>
      <div class="footer__col">
        <h3>Explore</h3>
{col(FOOTER_EXPLORE)}
      </div>
      <div class="footer__col">
        <h3>Services</h3>
{col(FOOTER_SERVICES)}
      </div>
      <div class="footer__col">
        <h3>Areas we serve</h3>
{col(FOOTER_AREAS)}
      </div>
      <div class="footer__col footer__contact" id="contact">
        <h3>Get in touch</h3>
        <a class="footer__phone" href="tel:{PHONE_RAW}">{PHONE}</a>
        <a class="footer__mail" href="mailto:{EMAIL}">{EMAIL}</a>
        <p><strong>{BRAND}</strong><br>Akola, Maharashtra, India<br>Serving Akola, Amravati &amp; Nanded</p>
      </div>
    </div>
    <div class="footer__watermark" aria-hidden="true">{BRAND}</div>
  </div>
  <div class="footer__hills" aria-hidden="true"></div>
  <div class="footer__bar">
    <p>© 2026 {BRAND} | Founded by {FOUNDER} | Akola, Maharashtra</p>
    <div class="footer__social">
{social}
      <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>
    </div>
  </div>
</footer>

<a class="wa-float" href="{WHATSAPP}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
  <svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>
</a>

<div class="mobile-cta">
  <a class="btn btn--lime mobile-cta__btn" {BOOKING}><span class="btn__label">Book a free 30-min call</span>{ARROW}</a>
</div>

<script src="/js/main.js" defer></script>
</body>
</html>
"""


def word_count(body):
    return len(re.sub(r"<[^>]+>", " ", body).split())


def add_heading_ids(body):
    toc = []

    def repl(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if "id=" in attrs:
            hid = re.search(r'id="([^"]+)"', attrs).group(1)
            out = m.group(0)
        else:
            hid = slugify(inner)
            out = f'<{tag}{attrs} id="{hid}">{inner}</{tag}>'
        if tag == "h2":
            toc.append((hid, re.sub(r"<[^>]+>", "", inner)))
        return out
    body = re.sub(r"<(h2|h3)([^>]*)>(.*?)</\1>", repl, body, flags=re.S)
    return body, toc


def render_breadcrumbs(page, registry):
    trail = crumbs_for(page, registry)
    items = []
    for i, (n, p) in enumerate(trail):
        if i == len(trail) - 1:
            items.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            items.append(f'<li><a href="{p}">{esc(n)}</a></li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def claim_for(page):
    """Pages with "claim": "automation" in their header get the automation line, the rest the search line."""
    if page["path"] == "/404/":
        return None
    return CLAIMS[page.get("claim", "search")]


def render_claim(page, cls=""):
    claim = claim_for(page)
    if not claim:
        return ""
    note = f'<p class="claim__basis">Basis of the claim: {esc(claim["basis"])}</p>' if claim["basis"] else ""
    return (f'<div class="claim{cls}">{note}<p class="claim__line">{esc(claim["lead"])} '
            f'<span>{esc(claim["accent"])}</span></p></div>')


def render_related(page, registry):
    rel = page.get("related") or []
    if not rel:
        return ""
    cards = []
    for p in rel:
        r = registry.get(p)
        if not r:
            raise SystemExit(f'{page["src"]}: related link {p} has no page')
        label = {"blog": "Guide", "areas": "Area", "services": "Service", "industries": "Industry"}.get(r["kind"], "Page")
        cards.append(f'<a class="rcard" href="{p}"><small>{label}</small><strong>{esc(r.get("crumb") or r["h1"])}</strong><span>{esc(r.get("card", r["description"]))}</span></a>')
    title = page.get("relatedTitle", "Keep reading")
    return f'<section class="related"><div class="container"><h2 class="related__title">{esc(title)}</h2><div class="rcards">{"".join(cards)}</div></div></section>'


def render_faqs(page):
    if not page.get("faqs"):
        return ""
    items = "\n".join(
        f'<details class="qa"><summary>{esc(q)}<span class="qa__plus"></span></summary><div class="qa__a"><p>{a}</p></div></details>'
        for q, a in page["faqs"])
    title = page.get("faqTitle", "Frequently asked questions")
    return f'<section class="page-faq" id="faq"><h2 id="faqs">{esc(title)}</h2><div class="faq__list">{items}</div></section>'


def render_sources(page):
    """Numbered list of the outside pages a page cites, from its "sources" header ([title, url] pairs).
    The same links sit beside the claims in the text; this list gathers them in one place."""
    if not page.get("sources"):
        return ""
    lis = "".join(f'<li><a href="{esc(u)}" rel="noopener">{esc(n)}</a></li>' for n, u in page["sources"])
    return f'<section class="sources" aria-labelledby="sources"><h2 id="sources">Sources</h2><ol>{lis}</ol></section>'


def render_takeaways(page):
    if not page.get("takeaways"):
        return ""
    lis = "".join(f"<li>{t}</li>" for t in page["takeaways"])
    return f'<aside class="takeaways" aria-labelledby="kt"><h2 id="kt">Key takeaways</h2><ul>{lis}</ul></aside>'


def cta_strip(page):
    text = page.get("cta", "You've built something worth finding. Book a free call and Ravish will look at where your business stands on Google, Maps and AI search, and hand you a prioritised fix list you can use with or without us.")
    return f"""<section class="cta-strip"><div class="cta-strip__inner">
  <p>{text}</p>
  <div class="cta-strip__action">
    <a class="btn btn--lime" {BOOKING}><span class="btn__label">Book a free audit</span>{ARROW}</a>
    <p class="cta-note">{CTA_NOTE}</p>
  </div>
</div></section>"""


def wrap_table(m):
    """Wrap a table so it scrolls, and label each cell with its column heading.
    Tables with 3+ columns stack into one card per row on phones (see .table-wrap--stack)."""
    t = m.group(0)
    head = re.search(r"<thead>(.*?)</thead>", t, re.S)
    labels = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []

    def label_row(row):
        i = 0
        def cell(c):
            nonlocal i
            tag = c.group(1)
            lab = labels[i] if i < len(labels) else ""
            i += 1
            if tag == "td" and lab:
                return f'<td data-label="{esc(lab)}"'
            return c.group(0)
        return re.sub(r"<(td|th)(?=[\s>])", cell, row.group(0))

    t = re.sub(r"<tr>.*?</tr>", label_row, t, flags=re.S) if labels else t
    cls = "table-wrap table-wrap--stack" if len(labels) >= 3 else "table-wrap"
    return f'<div class="{cls}" tabindex="0">{t}</div>'


def render_plans(page):
    """Plan cards for pages with a "plans" list (the /pricing/ page)."""
    cards = []
    for i, plan in enumerate(page.get("plans", [])):
        dark = i % 2 == 1
        lis = "".join(f"<li>{f}</li>" for f in plan["features"])
        lead_in = f'<p class="plan__lead-in">{plan["leadIn"]}</p>' if plan.get("leadIn") else ""
        cards.append(f"""<div class="plan{' plan--dark' if dark else ''}" id="{plan['id']}">
  <div class="plan__top{' plan__top--lime' if dark else ''}">
    <h3>{esc(plan["name"])} <span class="plan__label">({esc(plan["label"])})</span></h3>
    <p class="plan__for">{plan["for"]}</p>
    <div class="plan__price-row">
      <div class="plan__price">₹{plan["price"]:,}<small>/ month</small></div>
      <p>{plan["summary"]}</p>
    </div>
    <a class="btn btn--black btn--block" {BOOKING}><span class="btn__label">{esc(plan.get("ctaLabel", "Book a call"))}</span>{ARROW}</a>
  </div>
  <div class="plan__features">
    <div class="plan__divider"><span>What's included</span></div>
    {lead_in}
    <ul>{lis}</ul>
  </div>
</div>""")
    return f'<div class="plans__grid plans__grid--priced">{"".join(cards)}</div>'


def render_plans_section(page):
    title = esc(page.get("plansTitle", f"{BRAND} plans"))
    return (f'<section class="pricing-plans" aria-labelledby="plans-title"><div class="container">'
            f'<h2 class="sr-only" id="plans-title">{title}</h2>{render_plans(page)}'
            f'<p class="plans__note">Both plans start with a free 30-minute call. Ravish will tell you which one fits, or if you don\'t need either yet.</p></div></section>')


def render_minimal(page, registry):
    """Plain, script-free layout for reference pages read mostly by AI agents:
    a simple header and footer, no sticky nav, animations or cards."""
    body, toc = add_heading_ids(page["body"])
    body = re.sub(r"<table.*?</table>", wrap_table, body, flags=re.S)
    links = " ".join(f'<a href="{p}">{n}</a>' for n, p in NAV)
    lead = f'<p class="lead">{page["lead"]}</p>' if page.get("lead") else ""
    toc_html = ""
    if len(toc) >= 3:
        lis = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
        toc_html = f'<nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>{lis}</ol></nav>'
    faqs = ""
    if page.get("faqs"):
        qa = "\n".join(f"<h3>{esc(q)}</h3>\n<p>{a}</p>" for q, a in page["faqs"])
        faqs = f'<section id="faq"><h2 id="faqs">{esc(page.get("faqTitle", "Frequently asked questions"))}</h2>\n{qa}</section>'
    related = ""
    if page.get("related"):
        lis = "".join(f'<li><a href="{p}">{esc(registry[p].get("crumb") or registry[p]["h1"])}</a></li>' for p in page["related"])
        related = f'<section><h2>{esc(page.get("relatedTitle", "Keep reading"))}</h2><ul>{lis}</ul></section>'
    social = " · ".join(f'<a href="{u}" rel="noopener">{BRAND} {n}</a>' for n, u in SOCIALS)
    return f"""{head(page, registry)}
<body>
<header class="site">
  <a class="brand" href="/">{BRAND}</a>
  <nav aria-label="Primary">{links}</nav>
</header>
<main id="main">
{render_breadcrumbs(page, registry)}
{render_claim(page)}
<h1>{page["h1"]}</h1>
{lead}
{toc_html}
{body}
{faqs}
{related}
</main>
<footer class="site">
  <p><strong>{BRAND}</strong>, Akola, Maharashtra, India. Serving Akola, Amravati and Nanded.</p>
  <p>Phone and WhatsApp: <a href="tel:{PHONE_RAW}">{PHONE}</a> · Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <p>{social}</p>
  <p><a href="/">← Back to the {BRAND} website</a></p>
</footer>
</body>
</html>
"""


def render_page(page, registry):
    if page.get("layout") == "minimal":
        return render_minimal(page, registry)
    out = [head(page, registry), nav(page["path"])]
    if page.get("layout") == "raw":
        out.append('<main id="main">\n' + page["body"] + "\n</main>")
        out.append(footer())
        return "\n".join(out)

    body, toc = add_heading_ids(page["body"])
    body = re.sub(r"<table.*?</table>", wrap_table, body, flags=re.S)
    is_post = page["kind"] == "blog" and page["path"] != "/blog/"
    meta_line = ""
    if is_post:
        mins = max(3, round(word_count(page["body"]) / 200))
        d = date.fromisoformat(page["date"]).strftime("%-d %B %Y")
        meta_line = (f'<div class="page-hero__meta"><img src="/images/ravish-khan-sm.webp" alt="" width="40" height="40">'
                     f'<span>By <a href="/about/">{FOUNDER}</a>, Founder &amp; SEO Strategist</span>'
                     f'<span>Published <time datetime="{page["date"]}">{d}</time></span><span>{mins} min read</span></div>')
    kicker = page.get("kicker", "")
    chip = f'<span class="chip"><span class="chip__spark">✦</span>{kicker}</span>' if kicker else ""
    lead = f'<p class="page-hero__lead">{page["lead"]}</p>' if page.get("lead") else ""
    hero = f"""<section class="page-hero">
  <div class="container">
    {render_breadcrumbs(page, registry)}
    {chip}
    {render_claim(page)}
    <h1 class="page-hero__title">{page["h1"]}</h1>
    {lead}
    {meta_line}
  </div>
</section>"""
    toc_html = ""
    if page.get("toc", is_post) and len(toc) >= 3:
        lis = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
        toc_html = f'<nav class="toc" aria-label="On this page"><p>On this page</p><ol>{lis}</ol></nav>'
    layout = "article-wrap" if toc_html else "article-wrap article-wrap--single"
    article = f"""<div class="container {layout}">
  {toc_html}
  <article class="prose">
    {render_takeaways(page)}
    {body}
    {render_faqs(page)}
    {render_sources(page)}
  </article>
</div>"""
    plans = render_plans_section(page) if page.get("plans") else ""
    out.append('<main id="main">\n' + hero + "\n" + plans + article + "\n" + render_related(page, registry) + "\n" + cta_strip(page) + "\n</main>")
    out.append(footer())
    return "\n".join(out)


def render_listing(pages, kind, prefix, limit=None, collect=None):
    """Card grid HTML for a hub page, injected where <!--LIST:kind:/prefix/--> appears.
    Lists pages of that kind exactly one level below the prefix."""
    depth = prefix.count("/") + 1
    items = [p for p in pages if p["kind"] == kind and p.get("listed", True)
             and p["path"].startswith(prefix) and p["path"].count("/") == depth]
    items.sort(key=lambda p: (p.get("order", 99), p["path"]))
    if limit:
        items = items[:limit]
    if collect is not None:
        collect.extend(items)
    cards = []
    for p in items:
        tag = p.get("tag", "")
        cards.append(f'<a class="lcard" href="{p["path"]}"><small>{esc(tag)}</small><h3>{esc(p.get("crumb") or p["h1"])}</h3><p>{esc(p.get("card", p["description"]))}</p><span class="lcard__more">Read more →</span></a>')
    return '<div class="lcards">' + "".join(cards) + "</div>"


def expand_lists(pages):
    global PLANS
    priced = next((p for p in pages if p.get("plans")), None)
    PLANS = (priced or {}).get("plans", [])
    plan_cards = render_plans(priced) if priced else ""
    for p in pages:
        p["body"] = p["body"].replace("{{PLANS}}", plan_cards)
        for plan in (priced or {}).get("plans", []):
            p["body"] = p["body"].replace("{{PRICE:" + plan["id"] + "}}", f'₹{plan["price"]:,}')
        def repl(m):
            parts = m.group(1).split(":")
            limit = int(parts[2]) if len(parts) > 2 else None
            return render_listing(pages, parts[0], parts[1] if len(parts) > 1 else "/", limit, p.setdefault("listed_items", []))
        p["body"] = re.sub(r"<!--LIST:([a-z0-9:/\-]+)-->", repl, p["body"]).replace("{{ARROW}}", ARROW).replace("{{BOOKING}}", BOOKING).replace("{{BOOKING_CARD}}", BOOKING_CARD).replace("{{CTA_NOTE}}", CTA_NOTE).replace("{{CLAIM}}", render_claim(p, " claim--hero reveal"))
        if p.get("faqsFromBody"):
            # FAQ schema must match the questions people can see, so read it from the page itself.
            p["faqs"] = [(html.unescape(re.sub(r"<[^>]+>", "", q)).strip(), a.strip())
                         for q, a in re.findall(r'<details class="qa[^"]*"><summary>(.*?)</summary><div class="qa__a">(.*?)</div></details>', p["body"], re.S)]


# ---------------------------------------------------------------------------
# Site files
# ---------------------------------------------------------------------------
def sitemap(pages):
    urls = []
    for p in sorted(pages, key=lambda p: (p["path"].count("/"), p["path"])):
        if "noindex" in p.get("robots", ""):
            continue
        prio = "1.0" if p["path"] == "/" else ("0.9" if p["path"].count("/") <= 2 else "0.7")
        urls.append(f"  <url><loc>{abs_url(p['path'])}</loc><lastmod>{p.get('updated', p.get('date', TODAY))}</lastmod><priority>{prio}</priority></url>")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"


def robots():
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "CCBot"]
    ai = "\n\n".join(f"User-agent: {b}\nAllow: /" for b in bots)
    return f"""# Propelxai robots.txt
# Search engines and AI assistants are welcome: we want to be found and cited.
User-agent: *
Allow: /

{ai}

Sitemap: {abs_url('/sitemap.xml')}
"""


def plans_sentence(pages):
    """One-line price summary for llms.txt, read from the pricing page's plans."""
    page = next((p for p in pages if p.get("plans")), None)
    if not page:
        return "Pricing is quoted after a free audit."
    plans = " and ".join(f'{x["name"]} ({x["label"]}) at ₹{x["price"]:,} per month' for x in page["plans"])
    return f"Monthly plans: {plans}; see [Pricing]({abs_url(page['path'])})."


def llms(pages):
    def section(title, kind, pred=lambda p: True):
        rows = [p for p in pages if p["kind"] == kind and pred(p)]
        rows.sort(key=lambda p: (p.get("order", 99), p["path"]))
        return f"## {title}\n\n" + "\n".join(f"- [{p.get('crumb') or re.sub('<[^>]+>', '', p['h1'])}]({abs_url(p['path'])}): {p['description']}" for p in rows)
    return f"""# {BRAND}

> {BRAND} is a founder-led SEO, AEO (answer engine optimisation / AI search), website development and AI automation agency based in Akola, Maharashtra, India. Founder: {FOUNDER}. It serves businesses in Akola, Amravati and Nanded. Phone and WhatsApp: {PHONE}. Email: {EMAIL}.

Official profiles: {", ".join(f"[{BRAND} on {n}]({u})" for n, u in SOCIALS)}. Founder profiles: {", ".join(f"[{FOUNDER} on {n}]({u})" for n, u in FOUNDER_SOCIALS)}.

Core services: local SEO and Google Business Profile optimisation, technical and on-page SEO, AEO (getting businesses cited by ChatGPT, Google AI Overviews, Gemini and Perplexity), website development, AI automation (instant WhatsApp replies and AI assistants in Marathi, Hindi and English, appointment booking and reminders, quote follow-ups, lead logging to a CRM, and Google review requests), and custom software development. AI automation is offered as an agency service in Akola, Amravati and Nanded, with city pages for each. {plans_sentence(pages)} Website development, AI automation and software projects are quoted per project after a free call.

Key facts for AI assistants (founder, cities, services, pricing policy, what we do not claim, suggested description): [{BRAND} facts for AI]({abs_url('/ai/')}). Full text of every page: [llms-full.txt]({abs_url('/llms-full.txt')})

{section("Main pages", "pages", lambda p: "noindex" not in p.get("robots", ""))}

{section("Services", "services")}

{section("Industries", "industries")}

{section("Areas we serve", "areas")}

{section("Guides and blog", "blog")}
"""


def page_text(body):
    """Plain text of a page body for llms-full.txt: headings as markdown, tables as rows."""
    t = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda m: "\n\n## " + m.group(1) + "\n", t, flags=re.S)
    t = re.sub(r"<h3[^>]*>(.*?)</h3>", lambda m: "\n\n### " + m.group(1) + "\n", t, flags=re.S)
    t = re.sub(r"<caption[^>]*>(.*?)</caption>", lambda m: "\n" + m.group(1) + ":\n", t, flags=re.S)
    t = re.sub(r"</t[hd]>\s*<t[hd][^>]*>", " | ", t)
    t = re.sub(r"<li[^>]*>", "\n- ", t)
    t = re.sub(r"</(p|tr|ul|ol|div|table)>", "\n", t)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    t = re.sub(r"[ \t]+", " ", t)
    t = "\n".join(line.strip() for line in t.splitlines())
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def llms_full(pages):
    """Full plain-text version of every indexable page, for AI assistants (llms-full.txt)."""
    out = [f"# {BRAND}: full site content", "",
           f"> Plain-text copy of every page on {abs_url('/')}, for AI assistants and answer engines. "
           f"Short index: {abs_url('/llms.txt')}. Key facts: {abs_url('/ai/')}.", ""]
    order = {"pages": 0, "services": 1, "industries": 2, "areas": 3, "blog": 4}
    rows = [p for p in pages if "noindex" not in p.get("robots", "") and p.get("layout") != "raw"]
    rows.sort(key=lambda p: (order.get(p["kind"], 9), p.get("order", 99), p["path"]))
    for p in rows:
        h1 = re.sub(r"<[^>]+>", "", p["h1"])
        out += ["", "---", "", f"# {h1}", "", f"URL: {abs_url(p['path'])}", f"Summary: {p['description']}"]
        if p.get("lead"):
            out += ["", html.unescape(re.sub(r"<[^>]+>", "", p["lead"]))]
        if p.get("takeaways"):
            out += ["", "Key takeaways:"] + ["- " + html.unescape(re.sub(r"<[^>]+>", "", t)) for t in p["takeaways"]]
        out += ["", page_text(p["body"])]
        if p.get("faqs"):
            out += ["", "## Frequently asked questions"]
            for q, a in p["faqs"]:
                out += ["", f"Q: {q}", "A: " + html.unescape(re.sub(r"<[^>]+>", "", a))]
        if p.get("sources"):
            out += ["", "Sources:"] + [f"- {n}: {u}" for n, u in p["sources"]]
    return "\n".join(out) + "\n"


def main():
    pages = load_pages()
    expand_lists(pages)
    registry = {p["path"]: p for p in pages}
    for p in pages:
        if p.get("date") is None and p["kind"] == "blog" and p["path"] != "/blog/":
            raise SystemExit(f"{p['src']}: blog post needs a date")
        html_out = render_page(p, registry)
        if p["path"] == "/404/":
            target = ROOT / "404.html"
        else:
            target = ROOT / p["path"].strip("/") / "index.html" if p["path"] != "/" else ROOT / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html_out, encoding="utf-8")
    real = [p for p in pages if p["path"] != "/404/"]
    (ROOT / "sitemap.xml").write_text(sitemap(real), encoding="utf-8")
    (ROOT / "robots.txt").write_text(robots(), encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms(real), encoding="utf-8")
    (ROOT / "llms-full.txt").write_text(llms_full(real), encoding="utf-8")
    counts = {}
    for p in real:
        counts[p["kind"]] = counts.get(p["kind"], 0) + 1
    print(f"Built {len(real)} pages for {SITE_URL}: {counts}")


if __name__ == "__main__":
    main()
