#!/usr/bin/env python3
"""Build the guides: an index plus long-form pages that answer the questions
buyers actually search for.

These are the only asset on the site that compounds. Every other page has to
convert the traffic it is given; these earn traffic. Each one ends in the free
assessment that matches it, so a reader who came for an answer leaves with an
offer rather than a nav bar.

Written to be useful whether or not the reader ever buys — a guide that only
makes sense as a sales pitch does neither job.

Run: python tools/build_guides.py
"""
from __future__ import annotations

import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _chrome import SOURCE, chrome  # noqa: E402
from build_seo import META  # noqa: E402
from build_legal import SIGNUP  # noqa: E402


def seo(spec: dict) -> tuple[str, str]:
    """(title, description) for a guide, from the one place build_seo will not overwrite."""
    rel = "guides/" + spec.get("slug", "index") + ".html"
    if rel not in META:
        raise SystemExit(f"build_guides: {rel} is not in build_seo.META, so it would ship untitled")
    return META[rel][0], META[rel][1]


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "guides")

GUIDES = [
    dict(
        slug="dmarc-without-breaking-mail",
        eyebrow="Guide",
        h1="Getting to DMARC enforcement without breaking your mail",
        lede="Many domains that publish DMARC never get past p=none, which monitors and blocks nothing. The reason is not "
             "ignorance — it is that enforcing without an inventory is genuinely dangerous.",
        offer=("products/mailtrust.html", "What MailTrust does",
               "See your domains' records and who is sending as you."),
        body="""
      <h2>Why so many domains stop at monitoring</h2>
      <p>Publishing <code>p=none</code> is safe and takes ten minutes. Publishing <code>p=reject</code>
        tells the world to throw away mail that fails authentication — and if you have missed a
        legitimate sender, you have just silently deleted your own invoices, your CRM notifications or
        your payroll provider's mail.</p>
      <p>So people publish <code>p=none</code>, collect reports nobody reads, and stop. The domain stays
        spoofable, which is the thing DMARC existed to fix.</p>

      <h2>The step everyone skips</h2>
      <p><strong>Inventory every sender before you touch the policy.</strong> Not the senders you think
        you have — the ones actually sending. In a typical organisation that list includes several
        systems nobody in IT remembers procuring: a marketing tool, a survey platform, an ancient
        on-premises scanner, a payroll system, and at least one thing a department bought on a card.</p>
      <p>That list only exists in DMARC aggregate reports. You publish <code>p=none</code> with a
        reporting address, wait for real traffic, and read what comes back. Two to four weeks of reports
        beats any amount of asking around.</p>

      <h2>A staged rollout that does not bite</h2>
      <ol>
        <li><strong>Publish <code>p=none</code> with aggregate reporting</strong> to a mailbox you will
          actually process. Nothing changes for anyone.</li>
        <li><strong>Collect for two to four weeks.</strong> Longer if you have monthly batch processes —
          the payroll run you miss is the one that hurts.</li>
        <li><strong>Authenticate the legitimate senders.</strong> Add them to SPF where the record has
          room, and prefer DKIM signing — SPF has a hard limit of ten DNS lookups and large environments hit
          it constantly.</li>
        <li><strong>Move to <code>p=quarantine</code> with a percentage.</strong> Start at
          <code>pct=10</code>. Failures go to junk rather than nowhere, so a mistake is recoverable and
          visible.</li>
        <li><strong>Raise the percentage as the reports stay clean</strong>, then move to
          <code>p=reject</code>.</li>
        <li><strong>Keep watching.</strong> New senders appear whenever someone buys something. A domain
          that reached enforcement and stopped being monitored drifts back into breakage. Reading the
          reports, keeping the sender list and checking the records for every domain is what
          <a href="products/mailtrust.html">MailTrust</a> does. You publish the records yourself.</li>
      </ol>

      <h2>Three mistakes worth avoiding</h2>
      <ul>
        <li><strong>Blowing the SPF lookup limit.</strong> Ten DNS lookups, including nested includes.
          Past that, SPF fails permanently and mail that should pass does not.</li>
        <li><strong>Forgetting subdomains.</strong> A policy on the organisational domain does not
          protect subdomains unless you set <code>sp=</code> — and attackers know this.</li>
        <li><strong>Treating it as a project.</strong> It is a state to hold, not a task to close.</li>
      </ul>

      <h2>Why it is worth finishing</h2>
      <p>Major mailbox providers now require DMARC for bulk senders. Brand indicators in the inbox need
        enforcement. Cyber-insurance questionnaires ask. And unauthenticated domains remain one of the
        cheapest attacks available to anyone targeting your customers or your finance team.</p>
"""),

]

INDEX = dict(
    eyebrow="Guides",
    h1="Guides",
    lede="What we have learned building this, written to be useful on its own. No gates, no forms in the "
         "middle, no e-mail address required to read the good part.",
)




def depth_fix(html: str) -> str:
    """Chrome is lifted from a root page; guides sit in /guides/."""
    for a, b in (('href="index.html"', 'href="../index.html"'),
                 ('src="assets/', 'src="../assets/'),
                 ('href="assets/', 'href="../assets/'),
                 ('href="favicon.ico"', 'href="../favicon.ico"'),
                 ('href="css/', 'href="../css/'),
                 ('src="js/', 'src="../js/')):
        html = html.replace(a, b)
    for page in ("platform", "products/index", "licensing", "pricing", "for-msps", "contact",
                 "exposure-report", "spoofing-report", "limits", "security", "privacy", "terms",
                 "about", "vs-grc-platforms", "vs-secure-score"):
        html = html.replace(f'href="{page}.html"', f'href="../{page}.html"')
    html = html.replace('href="products/', 'href="../products/')
    html = html.replace('href="../../products/', 'href="../products/')
    return html


BAND_LINE = {
    "products/mailtrust.html": "Sign up and add a domain. The first 30 days are free, and you do not need "
                               "to give payment details.",
    "products/index.html": "Sign up and try every available product free for 30 days. You do not need to give payment "
                           "details.",
}


def page(spec, body_html, offer=None) -> str:
    head_open, after_head, footer = chrome()
    # Every guide, and the index, ends on one closing band: sign up, or the free check that fits the
    # guide. It sits after the article, never inside it, so "no forms in the middle" stays true.
    # It replaced an in-body offer box that only ever offered the free report.
    if offer:
        href, label, line = offer
    else:
        href, label, line = ("products/index.html", "See the products",
                             "Try it on your own websites and domains")
    band = (
        '  <section class="cta">\n    <div class="wrap">\n'
        f'      <h2>{line}</h2>\n'
        f'      <p>{BAND_LINE[href]}</p>\n'
        '      <div class="btn-row">\n'
        f'        <a class="btn btn-primary" href="{SIGNUP}">Sign up</a>\n'
        f'        <a class="btn btn-ghost" href="../{href}">{label}</a>\n'
        '      </div>\n    </div>\n  </section>\n\n')
    html = (
        head_open
        # From build_seo.META, not from this file's own copy. build_seo.apply() overwrites both on
        # every run, so a title authored here was decorative at best and misleading at worst - two
        # of the guides' copies had already drifted out of agreement with what actually ships.
        + f"<title>{seo(spec)[0]}</title>\n"
        + f'<meta name="description" content="{seo(spec)[1]}">\n'
        + '<link rel="stylesheet" href="../css/styles.css">\n'
        + after_head
        + '<main id="main">\n\n'
        + '  <section class="hero">\n    <div class="wrap wrap-narrow">\n'
        # Not href="index.html". depth_fix() rewrites that exact string to ../index.html for the
        # brand link in the chrome, and it cannot tell the two apart - so this breadcrumb read
        # "Guides" while pointing at the site homepage, contradicting its own BreadcrumbList JSON-LD.
        # verify.py could not catch it either: ../index.html exists, so the link check was happy.
        # The sentinel survives depth_fix untouched and is resolved below, after it has run.
        + '      <p class="breadcrumb"><a href="__GUIDES_INDEX__">Guides</a></p>\n'
        + f'      <span class="eyebrow">{spec["eyebrow"]}</span>\n'
        + f'      <h1>{spec["h1"]}</h1>\n'
        + f'      <p class="lede">{spec["lede"]}</p>\n'
        + "    </div>\n  </section>\n\n"
        + '  <section>\n    <div class="wrap wrap-narrow">\n'
        + body_html
        + "    </div>\n  </section>\n\n"
        + band
        + "</main>\n\n"
        + footer
        + '<script src="../js/site.js"></script>\n</body>\n</html>\n'
    )
    # Resolve the breadcrumb after depth_fix, never before. A guide sits in /guides/, so its link
    # to the guides index is a plain sibling reference.
    return depth_fix(html).replace("__GUIDES_INDEX__", "index.html")


def build():
    os.makedirs(OUT, exist_ok=True)
    cards = []
    for g in GUIDES:
        io.open(os.path.join(OUT, g["slug"] + ".html"), "w", encoding="utf-8").write(
            page(g, g["body"], g["offer"]))
        cards.append(
            f'        <article class="card">\n'
            f'          <h2><a href="{g["slug"]}.html">{g["h1"]}</a></h2>\n'
            f'          <p>{g["lede"]}</p>\n'
            f'        </article>')
        print("wrote guides/" + g["slug"] + ".html")

    body = ('      <div class="grid grid-2">\n' + "\n".join(cards) + "\n      </div>\n")
    idx = page(INDEX, body)
    # The index does not get a breadcrumb to itself. This used to match the pre-depth_fix string and
    # so removed nothing at all, leaving guides/index.html with a "Guides" crumb pointing at the site
    # homepage. Asserting turns the next silent mismatch into a failed build instead of a live page.
    crumb = '<p class="breadcrumb"><a href="index.html">Guides</a></p>\n      '
    if crumb not in idx:
        raise SystemExit("build_guides: breadcrumb markup changed; the index strip no longer matches")
    idx = idx.replace(crumb, "")
    io.open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(idx)
    print("wrote guides/index.html")


if __name__ == "__main__":
    build()
