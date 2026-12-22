#!/usr/bin/env python3
"""Apply per-page SEO metadata: titles, descriptions, canonicals, Open Graph,
Twitter cards and JSON-LD. Also regenerates sitemap.xml.

Titles and descriptions are hand-written per page and live here rather than
being derived from the copy — generated ones read like generated ones. Titles
lead with what someone would search for and end with the brand, if it fits at all; they are kept
under 60 characters and descriptions between 110 and 160 so neither is
truncated in a result listing.

Run: python tools/build_seo.py
"""
from __future__ import annotations

import datetime
import glob
import hashlib
import io
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://seqontrol.com"

# page -> (title, description, breadcrumb label or None)
META = {
    "index.html": (
        "SeQontrol: website, e-mail and API configuration checks",
        "SeQontrol checks your public websites, the e-mail security of your domains and, soon, the configuration of your systems. For businesses.",
        None),
    "platform.html": (
        "How SeQontrol works: one platform, six products | SeQontrol",
        "What every SeQontrol product shares: your organisation, sign-in with Microsoft Entra ID, roles, an audit log, export and deletion.",
        "Platform"),
    "for-msps.html": (
        "SeQontrol for partners: manage your customers' organisations",
        "How partners manage SeQontrol for their customers: the customer approves and sets limits, and the partner resells at list price or the customer pays us.",
        "Partners"),
    "contact.html": (
        "Contact SeQontrol: ask a question, get a person",
        "Ask about a SeQontrol product, about becoming a partner, or about the agreement. A person replies by e-mail, in English or Dutch.",
        "Contact"),
    "guides/index.html": (
        "Guides on e-mail security and DMARC | SeQontrol",
        "Practical guides on e-mail security and DMARC enforcement, written to be useful whether or not you ever buy anything from SeQontrol.",
        "Guides"),
    "guides/dmarc-without-breaking-mail.html": (
        "DMARC from p=none to p=reject without breaking email",
        "How to get a domain from p=none to p=reject without dropping legitimate mail: sender "
        "inventory, staged policy, and the mistakes that stall most DMARC projects.",
        "DMARC without breaking mail"),
    "pricing.html": (
        "SeQontrol pricing: per website, per domain, per connection",
        "Every SeQontrol price: EUR 20 per website, EUR 30 per domain, EUR 25 or EUR 50 per API connection, per month, excluding VAT. No discounts, no minimums.",
        "Pricing"),
    "limits.html": (
        "What SeQontrol does not do: every limit, stated up front",
        "What the SeQontrol products do not do yet, what is not on sale yet, and why a SeQontrol report is not an audit opinion or a certificate.",
        "Limits"),
    "about.html": (
        "About SeQontrol: who builds it and why",
        "Who builds SeQontrol, why it checks websites, e-mail domains and system configuration, and what we will and will not claim about it.",
        "About"),
    # privacy.html is a redirect stub to legal/privacy.html since 2026-12-02 (see the stub), so it
    # is not in META: no sitemap entry, CSP only.
    "legal/index.html": (
        "Legal documents: agreement, DPA, privacy | SeQontrol",
        "The SeQontrol service agreement, data processing agreement, sub-processor list and privacy "
        "statement, in English and in Dutch.",
        "Legal"),
    "legal/service-agreement.html": (
        "SeQontrol Service Agreement",
        "The agreement for using the SeQontrol service: scope, partners, APIState restores, trial, fees, "
        "data, export and deletion, liability and termination.",
        "Service Agreement"),
    "legal/dpa.html": (
        "SeQontrol Data Processing Agreement (DPA)",
        "The GDPR article 28 data processing agreement for SeQontrol, with its annexes on personal data, "
        "retention and technical and organisational measures.",
        "Data Processing Agreement"),
    "legal/subprocessors.html": (
        "SeQontrol sub-processors",
        "The sub-processors JeffOps uses to provide SeQontrol, what each one processes, where the data is "
        "kept, and how changes to the list are announced.",
        "Sub-processors"),
    "legal/privacy.html": (
        "SeQontrol privacy statement",
        "Which personal data JeffOps handles for its own purposes around SeQontrol: the website, contact, "
        "sign-in, billing, logs and partner applications.",
        "Privacy statement"),
    "legal/nl/index.html": (
        "Juridische documenten | SeQontrol",
        "De dienstverleningsovereenkomst, verwerkersovereenkomst, lijst van subverwerkers en "
        "privacyverklaring van SeQontrol, in het Nederlands en het Engels.",
        "Juridisch"),
    "legal/nl/service-agreement.html": (
        "SeQontrol Dienstverleningsovereenkomst",
        "De overeenkomst voor het gebruik van de dienst SeQontrol: reikwijdte, partners, APIState-herstel, "
        "proefperiode, prijzen, gegevens en aansprakelijkheid.",
        "Dienstverleningsovereenkomst"),
    "legal/nl/dpa.html": (
        "SeQontrol Verwerkersovereenkomst",
        "De verwerkersovereenkomst (artikel 28 AVG) voor SeQontrol, met bijlagen over persoonsgegevens, "
        "bewaartermijnen en technische en organisatorische maatregelen.",
        "Verwerkersovereenkomst"),
    "legal/nl/subprocessors.html": (
        "SeQontrol subverwerkers",
        "De subverwerkers die JeffOps inschakelt voor SeQontrol, wat elk van hen verwerkt, waar de "
        "gegevens staan en hoe wijzigingen worden aangekondigd.",
        "Subverwerkers"),
    "legal/nl/privacy.html": (
        "SeQontrol privacyverklaring",
        "Welke persoonsgegevens JeffOps voor eigen doeleinden rond SeQontrol verwerkt: de website, contact, "
        "inloggen, facturering, logboeken en partneraanmeldingen.",
        "Privacyverklaring"),
    "terms.html": (
        "SeQontrol website terms",
        "The terms for using the SeQontrol website. Use of the SeQontrol service itself is covered by the published SeQontrol Service Agreement.",
        "Terms"),
    "security.html": (
        "SeQontrol security: how your data and access are protected",
        "Where SeQontrol keeps your data, how it is encrypted and separated, how APIState protects credentials, backups, and how to report a vulnerability.",
        "Security"),
    "products/index.html": (
        "SeQontrol products: what each does and costs",
        "Six products: WebScan, MailTrust, SecurityPortal and ShareCare are available today. APIState and Incarta are coming soon. Every price in one place.",
        "Products"),
    "products/webscan.html": (
        "WebScan: security checks of your public websites",
        "WebScan checks your public websites from outside: TLS and certificates, security headers, cookies, DNS and more, with history, schedules and waivers.",
        "WebScan"),
    "products/mailtrust.html": (
        "MailTrust: SPF, DKIM, DMARC and DMARC reports for your domains",
        "MailTrust checks the e-mail security records of your domains and reads the DMARC and TLS reports mail providers send, so you see who sends as you.",
        "MailTrust"),
    "products/securityportal.html": (
        "SecurityPortal: Microsoft 365 and Entra security checks",
        "SecurityPortal checks your Microsoft 365 and Entra tenant against 34 checks, read-only. It shows where you stand and what blocks the next level.",
        "SecurityPortal"),
    "products/sharecare.html": (
        "ShareCare: where Microsoft 365 is shared, and how risky it is",
        "ShareCare shows where your Microsoft 365 is shared with people outside your organisation, with everyone in it or with apps, and scores the risk. Read-only.",
        "ShareCare"),
    "products/incarta.html": (
        "Incarta: Conditional Access sign-in scenarios (coming soon)",
        "Incarta reads your Conditional Access configuration, read-only, keeps it as a snapshot and evaluates sign-in scenarios against it. Coming soon.",
        "Incarta"),
    "products/apistate.html": (
        "APIState: configuration drift alerts and restore (coming soon)",
        "APIState reads the configuration of your systems, compares it with a baseline you confirmed, alerts on changes and can restore it. Coming soon.",
        "APIState"),
}

# ---------------------------------------------------------------- analytics
# Paste a single analytics snippet here and re-run to inject it into every
# page. Left empty, the site makes no third-party requests at all — which is
# the current state and a deliberate one.
#
# The site cannot be optimised while it is unmeasured, so this is meant to be
# filled in. Use something cookieless (Plausible, Fathom, GoatCounter) so the
# privacy notice stays short and no consent banner is needed. Example:
#
#   ANALYTICS = ('<script defer data-domain="seqontrol.com" '
#                'src="https://cdn.example/analytics@1.2.3/script.js" '
#                'integrity="sha384-<digest of that exact file>" '
#                'crossorigin="anonymous"></script>')
#
# A script from another host must carry integrity= and crossorigin=, and
# tools/verify.py fails the build when it does not (README, "Third-party
# code"). That rules out a URL whose content changes in place: self-host such a
# script under js/ instead. The CSP below also has to allow the host, or the
# browser refuses the script whatever its hash.
#
# If you add a script here, the privacy statement (legal/privacy.html, built from
# tools/legal_src/) has to change first: it states what the website processes, and that is
# lawyer-approved wording, so it is a new version of that document, not an edit here.
ANALYTICS = ""

PRODUCT_CATEGORY = "SecurityApplication"

ORG = """{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://seqontrol.com/#organization",
  "name": "SeQontrol",
  "url": "https://seqontrol.com/",
  "logo": "https://seqontrol.com/assets/seqontrol-symbol.png",
  "description": "Security checks for public websites, e-mail domains and system configuration."
}"""

WEBSITE = """{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://seqontrol.com/#website",
  "url": "https://seqontrol.com/",
  "name": "SeQontrol",
  "inLanguage": "en",
  "publisher": { "@id": "https://seqontrol.com/#organization" }
}"""


def canonical_for(rel: str) -> str:
    if rel == "index.html":
        return SITE + "/"
    if rel.endswith("/index.html"):
        return f"{SITE}/{rel[:-len('index.html')]}"
    return f"{SITE}/{rel}"


def software_ld(name: str, desc: str, url: str) -> str:
    return f"""{{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "{name}",
  "url": "{url}",
  "applicationCategory": "{PRODUCT_CATEGORY}",
  "applicationSubCategory": "Security monitoring",
  "operatingSystem": "Web-based",
  "description": "{desc}",
  "isPartOf": {{ "@type": "SoftwareApplication", "name": "SeQontrol", "url": "https://seqontrol.com/" }},
  "publisher": {{ "@id": "https://seqontrol.com/#organization" }}
}}"""


def legal_parent(rel: str) -> tuple[str, str] | None:
    """The /legal/ pages sit under their language's legal index, as their visible breadcrumb does."""
    if not rel.startswith("legal/") or rel.endswith("/index.html"):
        return None
    if rel.startswith("legal/nl/"):
        return (META["legal/nl/index.html"][2], f"{SITE}/legal/nl/")
    return (META["legal/index.html"][2], f"{SITE}/legal/")


def breadcrumb_ld(label: str, url: str, in_products: bool, in_guides: bool = False,
                  parent: tuple[str, str] | None = None) -> str:
    items = [('Home', SITE + '/')]
    if parent:
        items.append(parent)
    if in_products and label != "Products":
        items.append(("Products", f"{SITE}/products/"))
    # A guide's visible breadcrumb reads Guides, so its structured one has to pass through Guides too;
    # it used to jump from Home straight to the guide.
    if in_guides and label != "Guides":
        items.append(("Guides", f"{SITE}/guides/"))
    items.append((label, url))
    listing = ",\n    ".join(
        f'{{ "@type": "ListItem", "position": {i}, "name": "{n}", "item": "{u}" }}'
        for i, (n, u) in enumerate(items, 1))
    return f"""{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {listing}
  ]
}}"""


def strip_existing(src: str) -> str:
    """Remove the metadata this script owns, so it can be re-run idempotently."""
    # The CSP is owned by this script too and has to be stripped like everything else. It was not,
    # so every run appended another copy to the ten hand-written pages in META. Generated pages hid
    # the bug: their whole head is rebuilt upstream, so they always looked correct. The re.sub has
    # no count, which makes the first run after this fix clean up the copies already on disk.
    src = re.sub(r'\n?<meta http-equiv="Content-Security-Policy"[^>]*>', "", src)
    src = re.sub(r'\n?<link rel="canonical"[^>]*>', "", src)
    src = re.sub(r'\n?<meta property="og:[^"]*"[^>]*>', "", src)
    src = re.sub(r'\n?<meta name="twitter:[^"]*"[^>]*>', "", src)
    src = re.sub(r'\n?<script type="application/ld\+json">[\s\S]*?</script>', "", src)
    return src


# A Content Security Policy, delivered by meta because GitHub Pages serves no custom headers.
#
# script-src can be 'self' with nothing else because this site loads exactly one script, from its own
# origin, and carries no inline blocks: the contact-form handler moved into js/site.js on 2026-08-21
# precisely so this line would not need 'unsafe-inline'. If an inline <script> ever comes back, this
# policy stops it running — which is the point, and is worth more than the convenience it costs.
#
# style-src DOES need 'unsafe-inline', and that is an honest weakness rather than an oversight: the
# pages carry ~380 inline style attributes. It is worth stating plainly that this half of the policy
# buys very little until those move into the stylesheet.
#
# frame-ancestors is deliberately absent: it is ignored in a meta policy and only works as a header,
# so writing it here would look like clickjacking protection the site does not have. The same is true
# of X-Frame-Options. Both need a real host to set them.
CSP = ('<meta http-equiv="Content-Security-Policy" content="'
       "default-src 'self'; "
       "script-src 'self'; "
       "style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data:; "
       "font-src 'self'; "
       "connect-src 'self'; "
       "base-uri 'self'; "
       "object-src 'none'"
       '">')



# ------------------------------------------------------------------ asset versions
# GitHub Pages serves every file with Cache-Control: max-age=600 and no way to change it. A deploy that
# changes the HTML and js/site.js together can therefore reach a browser as the NEW page with the OLD
# script for up to ten minutes - which on 14 October 2026 showed the pricing calculator's no-script note
# to the person who had just shipped it. Every reference to the stylesheet and the script carries a
# short hash of the file's content, so a changed file is a new URL and a cached copy is never paired
# with a page it was not built for. Content-derived, not time-derived, so CI's reproducibility diff
# still holds.
ASSET_RE = re.compile(r'((?:href|src)="(?:(?:\.\./)+|/)?)(css/styles\.css|js/site\.js)(?:\?v=[0-9a-f]+)?"')


def _asset_hash(name: str) -> str:
    with open(os.path.join(ROOT, name), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:10]


def unversion_assets(src: str) -> str:
    return ASSET_RE.sub(lambda m: f'{m.group(1)}{m.group(2)}"', src)


def version_assets(src: str) -> str:
    hashes = {}
    def sub(m):
        name = m.group(2)
        if name not in hashes:
            hashes[name] = _asset_hash(name)
        return f'{m.group(1)}{name}?v={hashes[name]}"'
    return ASSET_RE.sub(sub, src)


def apply(rel: str) -> None:
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    src = io.open(path, encoding="utf-8").read()
    title, desc, crumb = META[rel]
    url = canonical_for(rel)
    in_products = rel.startswith("products/")
    prefix = "../" * rel.count("/")

    src = unversion_assets(strip_existing(src))
    src = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", src, count=1, flags=re.S)
    src = re.sub(r'<meta name="description" content="[^"]*">',
                 f'<meta name="description" content="{desc}">', src, count=1)

    blocks = [
        CSP,
        f'<link rel="canonical" href="{url}">',
        f'<meta property="og:type" content="{"website" if rel == "index.html" else "article"}">',
        f'<meta property="og:site_name" content="SeQontrol">',
        f'<meta property="og:locale" content="{"nl" if rel.startswith("legal/nl/") else "en"}">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SITE}/assets/og-card.png">',
        f'<meta property="og:image:width" content="1200">',
        f'<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="SeQontrol — secure, compliant, confident">',
        f'<meta name="twitter:card" content="summary_large_image">',
    ]

    if ANALYTICS:
        blocks.append(ANALYTICS)

    ld = []
    if rel == "index.html":
        ld += [ORG, WEBSITE]
    if in_products and rel != "products/index.html":
        ld.append(software_ld(crumb, desc, url))
    if crumb:
        ld.append(breadcrumb_ld(crumb, url, in_products, rel.startswith("guides/"), legal_parent(rel)))
    for block in ld:
        blocks.append('<script type="application/ld+json">\n' + block + "\n</script>")

    marker = f'<link rel="stylesheet" href="{prefix}css/styles.css">'
    assert marker in src, rel
    src = src.replace(marker, "\n".join(blocks) + "\n" + marker, 1)
    io.open(path, "w", encoding="utf-8").write(version_assets(src))


def last_modified(rel: str) -> str:
    """The date this page last actually changed, from git.

    It used to be datetime.date.today() for every URL, which had two costs. The honest one: the
    sitemap told crawlers that all 27 pages changed today, every single time the pipeline ran, which
    is precisely the signal <lastmod> exists to give and precisely the way to make it worthless. The
    practical one: it made the generator output differ on every run, so CI could not check that the
    committed HTML is what the generators actually produce - the check this unblocks.

    Falls back to today when git cannot answer: a shallow clone, an untracked new page, or no git at
    all. A slightly wrong date on one URL is better than a build that cannot run.
    """
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel],
                             cwd=ROOT, capture_output=True, text=True, timeout=10)
        stamp = out.stdout.strip()
        if out.returncode == 0 and len(stamp) == 10:
            return stamp
    except (OSError, subprocess.SubprocessError):
        pass
    return datetime.date.today().isoformat()


def sitemap() -> None:
    rows = []
    for rel, (_, _, _) in META.items():
        url = canonical_for(rel)
        priority = "1.0" if rel == "index.html" else (
            "0.9" if rel == "products/index.html" else "0.8")
        rows.append(f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{last_modified(rel)}</lastmod>\n"
                    f"    <changefreq>monthly</changefreq>\n    <priority>{priority}</priority>\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    io.open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)


def csp_only_pages() -> list[str]:
    """Pages on disk that META does not cover. Derived, not listed, so a new page cannot be added
    without a policy by simply not appearing in a hand-kept set."""
    out = []
    for pattern in ("*.html", "*/*.html"):
        for path in glob.glob(os.path.join(ROOT, pattern)):
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            if rel not in META:
                out.append(rel)
    return sorted(out)


def apply_csp_only(rel: str) -> None:
    """A page outside META still gets the policy.

    404.html carries no canonical, no Open Graph and no sitemap entry on purpose — a soft 404 in an
    index helps nobody. None of that is a reason to serve it without a CSP: it is the page an
    attacker probes first, precisely because it renders whatever path was requested.
    """
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    src = io.open(path, encoding="utf-8").read()
    src = re.sub(r'\s*<meta http-equiv="Content-Security-Policy"[^>]*>', "", src)
    src = src.replace("<head>", "<head>\n" + CSP, 1)
    io.open(path, "w", encoding="utf-8", newline="\n").write(version_assets(unversion_assets(src)))


if __name__ == "__main__":
    for rel in META:
        apply(rel)
    extra = csp_only_pages()
    for rel in extra:
        apply_csp_only(rel)
    sitemap()
    print(f"metadata applied to {len(META)} pages, CSP to {len(META) + len(extra)}; sitemap regenerated")
