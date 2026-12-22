#!/usr/bin/env python3
"""Generate the trust pages: terms and security (and the pricing and company pages below).

Chrome (head, header, footer) is lifted from an existing page so these never
drift from the rest of the site. Only the <main> differs.

FACTS THIS SCRIPT DOES NOT KNOW — fill them in before relying on these pages:
  · the VAT number, if one is issued (the KvK number is recorded below)
  · the hosting region is stated as "in the EU" by choice (2026-10-11); the sub-processors are
    listed in the approved sub-processor list, legal/subprocessors.html (build_legal_docs.py)
  · retention follows Dutch and European law by choice (2026-10-11); the one record that outlives
    a subscription is the billing record, kept seven years for Dutch tax law (AWR art. 52)
Everything else here is either verifiable from the platform code or is a
commitment the site already makes elsewhere.

REVIEWED BY A LAWYER, 2026-08-19. That is a fact about the text as it stood on
that date, so a later edit to the wording below is unreviewed again until
somebody says otherwise — which is worth knowing before treating a change here
as cosmetic.

The privacy statement, service agreement, DPA and sub-processor list are NOT here: they are the
lawyer-approved documents under legal/, built by build_legal_docs.py from tools/legal_src/.
privacy.html is a hand-written redirect stub to legal/privacy.html.

AND THE WORDING LIVES HERE, NOT IN THE HTML. terms.html and
security.html are OUTPUT: this script rewrites them whole on every run, so an
edit made directly to a generated page survives until the next build and then
vanishes without a trace. Any correction — a lawyer's, anyone's — has to land in
this file to exist at all.

Run: python tools/build_legal.py
"""
from __future__ import annotations

import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _chrome import SOURCE, chrome  # noqa: E402
from build_seo import META  # noqa: E402
from build_frameworks import FRAMEWORK_COUNT  # noqa: E402
from prices import CALCULATOR  # noqa: E402


# "twenty-three regimes" is FRAMEWORK_COUNT minus the one the buyer actually wants. Spelled out
# because it reads as prose, derived because a literal here drifts the moment a framework is added.
_WORDS = {21: "twenty-one", 22: "twenty-two", 23: "twenty-three", 24: "twenty-four",
          25: "twenty-five", 26: "twenty-six", 27: "twenty-seven"}
OTHER_FRAMEWORKS = _WORDS.get(FRAMEWORK_COUNT - 1, str(FRAMEWORK_COUNT - 1))


def seo_title(rel: str) -> str:
    """The page title build_seo will apply. Emitted here so the intermediate file is never wrong."""
    if rel not in META:
        raise SystemExit(f"build_legal: {rel} is not in build_seo.META, so it would ship untitled")
    return META[rel][0]


def seo_desc(rel: str) -> str:
    return META[rel][1]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OPERATOR = 'JeffOps'
CONTACT = 'support@seqontrol.com'

# The product support address, kept beside CONTACT for the same reason CONTACT exists: an address
# typed into body copy is an address nobody can grep for when it changes. This one arrived hard-coded
# inside the limits page's call-to-action and bypassed every mechanism on the site that keeps the
# other one true.
SUPPORT = 'support@seqontrol.com'

# Where someone signs up. Written down once for the same reason as CONTACT: build_nav.py puts it in
# every page's header, build_guides.py and this file put it in closing bands, and verify.py fails any
# hand-written link to the app that does not match it exactly.
SIGNUP = 'https://app.seqontrol.com/'

def mailto(to: str, cc: str = '', subject: str = '', body: str = '') -> str:
    """An href for a pre-filled mail, encoded so it survives both the URL and the HTML.

    Three encodings that each fail silently if you skip them:
      * '+' in a query value is the legacy encoding for a space, so an address containing one has to
        carry %2B or the recipient is quietly wrong.
      * A raw newline inside an href is collapsed to a space by the HTML parser, so line breaks in a
        body have to be %0D%0A.
      * '&' separates the hfields, so in HTML source it has to be &amp;.
    """
    from urllib.parse import quote
    parts = []
    if cc:
        parts.append('cc=' + quote(cc, safe=''))
    if subject:
        parts.append('subject=' + quote(subject, safe=''))
    if body:
        parts.append('body=' + quote(body, safe=''))
    return f'mailto:{to}' + ('?' + '&amp;'.join(parts) if parts else '')


AWKWARD_QUESTION = mailto(
    SUPPORT,
    subject='Dealbreaker question',
    body="Hello,\r\n\r\nOne of the limits on your site may be a dealbreaker for us. The product and "
         "the limit:\r\n\r\nWhat we need instead:\r\n")


# The registered entity. Named in full on privacy and terms because both are
# agreements with somebody — a policy that will not say who is bound by it is
# not one — and because the GDPR requires a controller's identity and address.
ENTITY = 'JeffOps'
ADDRESS_LINES = ['Hermesburg 29', '3437 HG Nieuwegein', 'The Netherlands']
KVK = '99353946'
ADDRESS_INLINE = ', '.join(ADDRESS_LINES)

# A page with form=<button label> gets the request form inlined. It lives here
# rather than being pasted into the HTML, because this script regenerates those
# files — anything added to the output by hand is wiped on the next run.
FORM = '''
      <!-- The form composes an email: site.js builds it from the fields, and without
           JavaScript the mailto action that build_nav.py stamps does the same. -->
      <form id="contact-form" method="post" action="" data-endpoint="" novalidate>
        <input type="hidden" id="cf-topic" name="topic" value="{topic}">
        <div class="field">
          <label for="cf-name">Name</label>
          <input id="cf-name" name="name" type="text" autocomplete="name" required>
        </div>
        <div class="field">
          <label for="cf-email">Work email</label>
          <input id="cf-email" name="email" type="email" autocomplete="email" required>
          <p class="hint">So we can reply. Nothing else is done with it.</p>
        </div>
        <div class="field">
          <label for="cf-org">Organisation</label>
          <input id="cf-org" name="org" type="text" autocomplete="organization">
        </div>
        <div class="field">
          <label for="cf-estate">{estate_label}</label>
          <input id="cf-estate" name="estate" type="text" placeholder="{estate_hint}">
        </div>
        <div class="field">
          <label for="cf-message">Anything we should know?</label>
          <textarea id="cf-message" name="message" rows="4"></textarea>
        </div>
        <button class="btn btn-primary" type="submit" id="cf-submit">{button}</button>
        <p class="hint" id="cf-status" role="status" aria-live="polite"></p>
        <p class="hint">Or email <a href="mailto:{contact}">{contact}</a> directly.</p>
      </form>

      <div class="note plain" id="cf-fallback" hidden>
        <h2>If your mail client did not open</h2>
        <p>Some browsers and webmail setups cannot hand off to a mail app. Nothing is lost — copy
          the message below and send it to <a href="mailto:{contact}">{contact}</a>.</p>
        <label class="sr-only" for="cf-copy">Your message, ready to copy</label>
        <textarea id="cf-copy" rows="9" readonly
                  style="width:100%;font-family:var(--mono);font-size:.85rem"></textarea>
        <p class="mb0"><button class="btn btn-ghost" type="button" id="cf-copy-btn">Copy message</button></p>
      </div>

      <div class="note plain" id="cf-thanks" hidden>
        <h2>Request sent</h2>
        <p class="mb0">Message sent. You will get a reply from a person, usually the same working day.</p>
      </div>
'''

FORM_SCRIPT = '''
'''

PAGES = {
    # Since 2026-12-02 every figure here is a list price from the service agreement (clause 9.1), and the
    # rules around them (trial, billing, discounts, partners, price changes, late payment) follow the
    # agreement's clauses 6 and 8 to 11. A change here that the agreement does not support is a change to
    # what we sell, not to the copy.
    "pricing.html": dict(
        eyebrow="Pricing",
        h1="Four prices, and nothing that moves them",
        lede="Every SeQontrol product has one price per unit, per month, excluding VAT. There are no tiers, "
             "no discounts and no minimums. These are the prices in the service agreement.",
        body="""
<!--CALCULATOR-->
      <h2 id="figures">The prices</h2>
      <div class="table-wrap table-scroll" tabindex="0">
        <table>
          <thead><tr><th scope="col">Product</th><th scope="col">What is counted</th><th scope="col">Price per month, excl. VAT</th></tr></thead>
          <tbody>
            <tr><th scope="row"><a href="products/webscan.html">WebScan</a></th><td>A monitored website</td><td>€20</td></tr>
            <tr><th scope="row"><a href="products/mailtrust.html">MailTrust</a></th><td>A monitored domain</td><td>€30</td></tr>
            <tr><th scope="row"><a href="products/apistate.html">APIState</a> <span class="status early">Coming soon</span></th><td>A watched API connection</td><td>€25</td></tr>
            <tr><th scope="row"><a href="products/apistate.html">APIState</a> <span class="status early">Coming soon</span></th><td>A restored API connection</td><td>€50</td></tr>
            <tr><th scope="row"><a href="products/securityportal.html">SecurityPortal</a></th><td>A user in a tenant with a ShareCare plan</td><td>€1.50</td></tr>
            <tr><th scope="row"><a href="products/securityportal.html">SecurityPortal</a></th><td>A user, standalone</td><td>€3.50</td></tr>
          </tbody>
        </table>
      </div>
      <p>These are the list prices in clause 9.1 of the <a href="legal/service-agreement.html">service
        agreement</a>. VAT is added where it is due. For a business in another EU country with a valid VAT
        number, the reverse-charge rule applies.</p>
      <p id="business-only"><strong>SeQontrol is sold to businesses and organisations only</strong>, not to
        consumers.</p>

      <h2>How units are counted</h2>
      <ul>
        <li><strong>A monitored website</strong> is a website you add to WebScan.</li>
        <li><strong>A monitored domain</strong> is a domain you add to MailTrust.</li>
        <li><strong>An APIState connection</strong> is one Microsoft 365 tenant, or one REST API at one base
          URL. It counts from the moment you confirm its first baseline until you remove it.</li>
        <li><strong>A connection is watched or restored, never both.</strong> A restored connection is watched
          too, so you pay the restored price only.</li>
        <li><strong>Units are counted live.</strong> Adding one charges the rest of the billing period pro rata.
          Removing one credits it pro rata, and it stops counting when you remove it.</li>
      </ul>

      <h2 id="trial">The trial</h2>
      <p>A new organisation gets 30 days of every product and feature, without payment details. When APIState
        is available, its trial includes restore. For an organisation a partner set up, the trial starts when
        your admin approves the partner.</p>
      <p>We remind your admins before the trial ends. If you have not subscribed by then, the paid features
        stop. Nothing is deleted at that moment. If you subscribe during the trial, your first charge falls on
        the day the trial ends.</p>

      <h2 id="never">What you will not find here</h2>
      <ul>
        <li><strong>No discounts.</strong> Not for volume, not for paying a year up front, not for partners.</li>
        <li><strong>No minimums.</strong> No minimum number of units and no minimum term.</li>
        <li><strong>No suite price.</strong> Each product costs what it costs, whether you take one or all of
          them.</li>
        <li><strong>No charge per scan or per finding.</strong> You pay for what you monitor, never for how
          often you look.</li>
      </ul>

      <h2 id="billing">Billing</h2>
      <ul>
        <li>Billing is monthly, through Stripe, our payment provider, from your first payment date.</li>
        <li>You pay by a method offered at checkout, such as card or SEPA direct debit. Invoices are sent by
          e-mail and are payable on receipt.</li>
        <li>You can cancel at any time. The subscription ends at the end of the current billing period; the paid
          features then stop, and nothing is deleted.</li>
        <li>Fees already paid are not refunded, except where the service agreement says so.</li>
      </ul>

      <h2>If we change a price</h2>
      <p>Your admins hear about it by e-mail at least 30 days before a new price applies to your subscription. If
        you do not accept it, you can cancel before it applies, and you are not charged the new price.</p>

      <h2>If a payment fails</h2>
      <p>The payment is retried and your admins see a notice. The service keeps working for 7 days. After that
        your organisation becomes read-only: you can still see and export your data, but checks stop. Paying
        restores it at once. If it stays read-only for unpaid fees for 90 days, it moves to pending deletion and
        is deleted 30 days later; your admins are warned by e-mail before that.</p>

      <h2 id="partners">Partners</h2>
      <p>Partners pay the same list prices. A partner that resells pays us for its customers&rsquo; units at list
        price, on one invoice, and agrees its own price with its customers. When a customer pays us directly, the
        partner manages the organisation and receives no payment or commission from us.
        <a href="for-msps.html">How partners work</a>.</p>
"""),

    "limits.html": dict(
        eyebrow="Limits",
        h1="What SeQontrol does not do",
        lede="Every current limit in one place, so you find it here rather than after you have signed up.",
        body="""
<div class="note honest">
        <h2>APIState is not on sale yet</h2>
        <p class="mb0"><a href="products/apistate.html">APIState</a> is built but not released. You cannot buy
          it or try it yet, and this site gives no launch date. Its price is already in the service
          agreement.</p>
      </div>

<div class="note honest">
        <h2>Incarta is not on sale yet</h2>
        <p class="mb0"><a href="products/incarta.html">Incarta</a> is built but not released. You cannot buy
          it or try it yet, it has no price yet, and this site gives no launch date.</p>
      </div>

<div class="note honest">
        <h2>ShareCare changes nothing, and does not prove who has no access</h2>
        <p>ShareCare is read-only: you change sharing in Microsoft 365 yourself. It lists the sharing it can
          read. A search for a person that finds nothing does not prove that person has no access, because
          access through a group is not looked up and sharing between colleagues is not listed.</p>
        <p class="mb0">A scan that could not read everything says so, and a score from it is not a clean
          result.</p>
      </div>

<div class="note honest">
        <h2>WebScan is not a penetration test</h2>
        <p>WebScan checks how your websites are configured, from outside, against published standards. It does
          not try to break in, does not fuzz, and cannot see anything behind a login. A good result says the
          outside is configured well. It does not say the application is safe.</p>
        <p class="mb0">WebScan does not check e-mail records. That is MailTrust.</p>
      </div>

<div class="note honest">
        <h2>WebScan and MailTrust do not alert on failing checks yet</h2>
        <p class="mb0">You see new results in the product. Today WebScan and MailTrust notify your admins only
          of admin actions, such as a website or domain being removed. There is no alert or digest when a check
          starts failing.</p>
      </div>

<div class="note honest">
        <h2>MailTrust does not change your DNS</h2>
        <p>MailTrust tells you which records to publish and checks them. You publish them yourself at your DNS
          provider; MailTrust has no access to your DNS.</p>
        <p class="mb0">It does not look for lookalike domains, check blocklists or convert BIMI logos.</p>
      </div>

<div class="note honest">
        <h2>APIState covers a limited set of settings</h2>
        <p>For Microsoft 365, APIState covers identity policies in Microsoft Entra ID. Conditional access
          policies, named locations and authentication methods can be restored. Security defaults, directory
          role assignments and user consent settings are watched only. It does not cover Intune, Exchange,
          SharePoint or Teams settings.</p>
        <p class="mb0">TOPdesk and other REST APIs are watched only, not restored. When a system&rsquo;s API
          changes, a check or a restore may fail until SeQontrol has adapted.</p>
      </div>

<div class="note honest">
        <h2>It checks only what it is set up to check</h2>
        <p class="mb0">SeQontrol checks what you add, at the intervals it shows. It can miss a change or a
          weakness, for example when a system does not report a setting, an API cannot be reached, or a check
          has not run yet.</p>
      </div>

<div class="note honest">
        <h2>Readiness is not an audit opinion</h2>
        <p class="mb0">SeQontrol gives readiness and evidence, not an audit opinion. Its findings, scores and
          reports are not a certification, a legal opinion or proof that your systems are secure or compliant.
          You decide what to do with them.</p>
      </div>

<div class="note honest">
        <h2>No service level</h2>
        <p class="mb0">We make reasonable efforts to keep SeQontrol available, but we promise no uninterrupted
          availability and give no service level or service credits. Support is by e-mail, in English or Dutch,
          on Dutch business days, with no fixed response time.</p>
      </div>

<div class="note honest">
        <h2>What our own assurance rests on today</h2>
        <p class="mb0">Your data is stored in <a href="legal/subprocessors.html">Microsoft Azure, in the EU</a>.
          SeQontrol holds no certification such as ISO 27001 or SOC 2; <a href="security.html">the security
          page</a> says how your data is protected instead. If your procurement needs a certificate before you
          can buy, ask early.</p>
      </div>

<div class="note honest">
        <h2>Businesses only</h2>
        <p class="mb0">SeQontrol is for businesses and organisations. It is not offered to consumers.</p>
      </div>

      <h2>Why this page exists</h2>
      <p>You should know these before you sign up, because every one of these limits is something you would
        eventually hit, and finding out late costs you more than it costs us.</p>
      <p>If one of them is a dealbreaker, tell us and we will say so. <a href="{awkward_question}">Ask the awkward question</a>.</p>

      <h2>If none of them stopped you</h2>
      <p>The quickest way to find out whether the rest holds up is to point it at something real. Try it for
        30 days, without payment details.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{signup}">Sign up</a>
        <a class="btn btn-ghost" href="products/index.html">See the products</a>
        <a class="btn btn-ghost" href="for-msps.html">Managing customers?</a>
      </div>
"""),

    "about.html": dict(
        eyebrow="About",
        h1="Why this exists",
        lede="SeQontrol is built in the Netherlands. It checks websites, e-mail domains and system "
             "configuration for businesses.",
        body="""
      <h2>The problem that started it</h2>
      <p>Most security settings are right on the day someone sets them. Then a certificate expires, a header
        disappears in a deploy, a new mail service starts sending without being in SPF, or somebody changes a
        policy and nobody notices. Settings drift, and the first person to find out is often the wrong one.</p>
      <p>SeQontrol checks those settings on a schedule and keeps the history, so you see the change when it
        happens rather than at the next audit.</p>

      <h2>What we built</h2>
      <p>Six products on one platform. <a href="products/webscan.html">WebScan</a> checks your public
        websites. <a href="products/mailtrust.html">MailTrust</a> checks the e-mail security of your domains.
        <a href="products/securityportal.html">SecurityPortal</a> checks the identity and configuration of your
        Microsoft 365 and Entra tenant, read-only. <a href="products/sharecare.html">ShareCare</a> shows where your
        Microsoft 365 is shared with people outside your organisation, with everyone in it or with apps, read-only.
        Coming soon: <a href="products/apistate.html">APIState</a> watches the configuration of your systems and
        can put it back, and <a href="products/incarta.html">Incarta</a> reads your Conditional Access
        configuration and evaluates sign-in scenarios against it. They share your organisation, your
        sign-in and one audit log, and you pay per website, per domain, per user or per connection.</p>

      <h2>Who</h2>
      <p>SeQontrol is built by Jeff Wouters, who also writes, speaks and consults on the Microsoft
        platform. If you email us, the reply comes from a person who worked on the thing you are asking
        about.</p>

      <h2>What we will not do</h2>
      <ul>
        <li><strong>Invent proof.</strong> Try it on your own websites and domains for 30 days, without payment
          details, and judge it on what it finds.</li>
        <li><strong>Fabricate a pass.</strong> A check that could not run is reported as not assessed, never as
          passed.</li>
        <li><strong>Oversell the roadmap.</strong> What is available is labelled available, and what is not is
          labelled coming soon, on the page where you would otherwise assume otherwise.</li>
      </ul>

      <!-- TO ADD: a photo, and a line of background if you want one. A named,
           visible founder is the strongest trust signal available before there
           are customers to reference. -->

      <h2>Talk to us</h2>
      <p>Ask a hard question — <a href="contact.html">the contact page</a> or
        <a href="mailto:{contact}">{contact}</a>. If SeQontrol is not a fit for you, we will say so.</p>
"""),

    # "privacy.html" was generated here until 2026-12-02. It is now a hand-written redirect stub to
    # legal/privacy.html, the lawyer-approved privacy statement built by build_legal_docs.py: the old
    # page's claims (two subprocessors only, nothing collected by visiting, a DPA on request, deletion
    # when a subscription ends) contradicted the approved documents.

    "terms.html": dict(
        eyebrow="Terms",
        h1="Terms",
        lede="These terms cover this website. Use of the SeQontrol service is covered by the SeQontrol "
             "Service Agreement, which is published in full.",
        body="""
      <p>The <a href="legal/service-agreement.html">service agreement</a>, the
        <a href="legal/dpa.html">Data Processing Agreement</a> and the
        <a href="legal/subprocessors.html">sub-processor list</a> are published in full.</p>

      <h2>The website</h2>
      <p>You may read, quote and link to anything here. The words, the brand and the artwork belong
        to {operator}. The site's source is public and its licence sits in the repository.</p>
      <p>Everything on this site describing the product is written to be accurate at the time of
        writing, including the parts that say what the product does <em>not</em> do. Where something
        is not yet available it is labelled "coming soon", and where a capability is limited the
        limit is stated. If you find something on this site that is wrong, tell us and we will fix
        it — that is a commitment we would rather be held to than a disclaimer.</p>
      <p>Where this website and the service agreement differ, the service agreement applies.</p>

      <h2>The service</h2>
      <p>The service agreement covers the trial, prices and billing, partners, your data, support, liability
        and termination. You accept it when you create an organisation at <a href="{signup}">app.seqontrol.com</a>,
        start a trial, approve a partner&rsquo;s access or first pay, whichever comes first. You can read it in
        full before you do any of that.</p>
      <p id="business-only"><strong>SeQontrol is for businesses and organisations only.</strong> It is not
        offered to consumers, which is also why every price is shown excluding VAT.</p>
      <p>Two things worth stating plainly here, because they shape everything else:</p>
      <ul>
        <li><strong>SeQontrol provides readiness and evidence, not an audit opinion.</strong> Its findings and
          reports are not a certification, and not proof that your systems are secure or compliant.</li>
        <li><strong>SeQontrol writes into your systems only through APIState, and only to restore a baseline
          you confirmed.</strong> It does so automatically only on connections where you switched automatic
          restore on, and otherwise only when you or your partner, with your consent, start a restore.</li>
      </ul>

      <h2>No warranty of a secure estate</h2>
      <p>SeQontrol reports what it can observe through the access you give it. It does not
        claim to find everything, and a clean report is not a guarantee that you are not exposed.
        A check that could not run is reported as not assessed rather than as a pass, so that the gap
        stays visible to you.</p>

      <h2>Who these terms are with</h2>
      <p>The other party to these terms is <strong>{entity}</strong>, registered with the Dutch
        Chamber of Commerce (KvK) under number <strong>{kvk}</strong>:</p>
      <p class="mb0">{address_html}</p>

      <h2>Governing law</h2>
      <p>Dutch law applies, and the courts of the Netherlands have jurisdiction. Stated because a
        contract that is silent on it leaves both sides guessing at the moment they can least afford
        to — not because anybody expects to use it.</p>

      <h2>Contact</h2>
      <p>Questions about these terms: <a href="mailto:{contact}">{contact}</a>.</p>
"""),

    "security.html": dict(
        eyebrow="Security",
        h1="What we do with the access you give us",
        lede="A vendor that reads your mail reports or holds credentials to your systems should expect hard "
             "questions. These are the answers, before you ask.",
        body="""
      <h2>What each product needs from you</h2>
      <ul>
        <li><strong>WebScan needs nothing.</strong> It checks your public websites from outside, as any visitor
          can, and writes nothing anywhere.</li>
        <li><strong>MailTrust needs no access to your systems.</strong> You publish the records it suggests
          yourself, and send your DMARC and TLS reports to a SeQontrol report address. It reads those reports,
          not your mail.</li>
        <li><strong>APIState (coming soon) reads the systems you connect.</strong> For Microsoft 365, an admin
          of your Microsoft Entra ID consents to SeQontrol&rsquo;s read application. Restore needs a separate
          consent to SeQontrol&rsquo;s restore application, which asks only for the permissions to change the
          policies it restores. Your admin can withdraw either consent at any time in Microsoft Entra ID.</li>
        <li><strong>For other systems, you give APIState a credential</strong>, such as an API key or an OAuth
          client secret. Give it no more rights than it needs.</li>
      </ul>

      <h2>How APIState protects credentials</h2>
      <ul>
        <li><strong>A key per credential.</strong> Each credential is encrypted with its own key. That key is
          protected by a key held in a hardware security module, in a key vault that only APIState&rsquo;s
          isolated worker may use to unlock credentials.</li>
        <li><strong>Stored, never read back.</strong> The part of APIState that faces the internet can store a
          credential but cannot read one. Nobody at SeQontrol, support included, can read a credential
          back.</li>
        <li><strong>Never exported.</strong> Credentials are never shown, exported or included in your exit
          package. When you remove a connection, its credential is destroyed at once.</li>
        <li><strong>A fixed address.</strong> APIState calls your systems from a single fixed outbound IP
          address, and refuses private and internal addresses.</li>
        <li><strong>No AI on your content.</strong> APIState does not send the content of your systems to an
          AI model.</li>
      </ul>

      <h2>When APIState writes</h2>
      <ul>
        <li>Only on a connection with the Restore licence, and only to return items to a baseline you
          confirmed.</li>
        <li>Automatic restore is off by default. Before a restore you start, you see what will be changed,
          re-created and deleted, and nothing is written until you confirm.</li>
        <li>Items added since the baseline are deleted only when a person confirms it, never
          automatically.</li>
        <li>Automatic restore pauses for an item that is restored three times within 24 hours, and you are
          alerted. You can pause automatic restore per connection, and we can stop all writes for all
          customers at once in an emergency; reading and alerting continue.</li>
      </ul>

      <h2>How the platform is built</h2>
      <ul>
        <li><strong>Data in the EU.</strong> Your data is stored in Microsoft Azure, in the Sweden Central
          region. Backups stay in the same region.</li>
        <li><strong>Encrypted in transit and at rest.</strong> All connections use TLS. Databases and storage
          are encrypted at rest.</li>
        <li><strong>Organisations kept apart.</strong> Each organisation&rsquo;s data is separated by row-level
          security in the database, on every table that holds it, on top of checks in the application.</li>
        <li><strong>Sign-in with your own accounts.</strong> People sign in through Microsoft Entra ID with
          accounts in your own directory. Privileged and destructive actions need multi-factor authentication
          or a fresh step-up.</li>
        <li><strong>Least privilege.</strong> Each service has its own identity and its own database, and can
          reach only what it needs.</li>
        <li><strong>A private network.</strong> Databases, key vaults, storage and cache are reachable only
          through private endpoints.</li>
        <li><strong>A tamper-evident audit log.</strong> Actions in your organisation are recorded in an
          append-only audit log, whose integrity is checked against anchors kept in storage that does not allow
          them to be changed or deleted.</li>
        <li><strong>Backups with a 7-day restore window.</strong> Databases can be restored to any point in
          time within the last 7 days. Deleted data is in no backup after at most 14 days. Backups are used only
          to recover the service after a failure.</li>
        <li><strong>Support looks in only when you let it.</strong> Our support staff can look into your
          organisation only when one of your admins grants it, read-only unless the grant allows more, and
          every action is recorded in your audit log.</li>
      </ul>

      <h2>Partners</h2>
      <ul>
        <li>A partner can act in your organisation only after one of your admins approves it, and only within
          the roles you set. Writing into your systems is a separate decision.</li>
        <li>You can withdraw a partner&rsquo;s access at any time. It takes effect within one minute.</li>
        <li>Every change a partner makes in your systems needs multi-factor authentication, is recorded in your
          audit log and is reported to your admins.</li>
      </ul>

      <h2>The details</h2>
      <p>The technical and organisational measures are listed in full in annex 2 of the
        <a href="legal/dpa.html">Data Processing Agreement</a>, and the retention periods in annex 1. Where
        this page and the agreement differ, the agreement applies.</p>

      <h2>This website</h2>
      <p>Static files, served over HTTPS with HSTS via the host. No cookies, no third-party scripts,
        no external requests of any kind. The source is public, so any claim on this page can be
        checked against the code that makes it.</p>

      <h2>Reporting a vulnerability</h2>
      <p>Email <a href="mailto:{contact}">{contact}</a>. Include enough detail to reproduce the
        issue. We will acknowledge within two working days and keep you informed until it is
        resolved. We will not take legal action against anyone acting in good faith to find and
        report a problem, and we are happy to credit you unless you would rather we did not.</p>
      <p>Machine-readable contact details are published at
        <a href=".well-known/security.txt">/.well-known/security.txt</a>.</p>

      <h2>Certifications</h2>
      <p>None yet. SeQontrol does not hold ISO 27001, SOC 2 or any other certification today, and
        nothing on this site should be read as implying one. What it can show instead is how it handles your
        data, set out above and in the <a href="legal/dpa.html">Data Processing Agreement</a>, and
        <a href="limits.html">the limits</a>, written down before you have to ask.</p>

      <h2>Check it for yourself</h2>
      <p>What each product needs is in <a href="platform.html#connections">the table on the platform page</a>.
        When you want to see it for yourself, <a href="{signup}">sign up</a> and add a website or a domain;
        neither needs any access to your systems.</p>
"""),
}




def hero_buttons(spec: dict) -> str:
    """A free-assessment page's hero: the form's own button, led by sign-up where the page offers both."""
    req = spec["form"]["button"]
    if spec.get("hero_signup"):
        return ('      <div class="btn-row">'
                f'<a class="btn btn-primary" href="{SIGNUP}">{spec["hero_signup"]}</a>'
                f'<a class="btn btn-ghost" href="#request">Or send us a URL</a></div>\n')
    return f'      <div class="btn-row"><a class="btn btn-primary" href="#request">{req}</a></div>\n'


def closing_band(closing) -> str:
    if not closing:
        return ""
    btns = "\n".join(
        f'        <a class="btn {"btn-primary" if i == 0 else "btn-ghost"}" href="{href}">{label}</a>'
        for i, (label, href) in enumerate(closing["buttons"]))
    return ('  <section class="cta">\n    <div class="wrap">\n'
            f'      <h2>{closing["h2"]}</h2>\n'
            f'      <p>{closing["p"]}</p>\n'
            f'      <div class="btn-row">\n{btns}\n      </div>\n'
            '    </div>\n  </section>\n\n')



# --------------------------------------------------------------------------- pricing calculator
# The calculator at the top of pricing.html. The markup is here; the behaviour is in js/site.js
# ([data-calculator]); the figures are tools/prices.py CALCULATOR, serialised into the JSON block below
# so the script never carries a price of its own. Without JavaScript the form stays hidden and the
# note under the heading points at the table, which holds every figure the calculator uses.
#
# Since 2026-12-02 it is four counts and a sum: the service agreement has one price per unit and no
# tiers, bands or discounts (clauses 9.1 and 9.3), so there is nothing else for it to model.
#
# THE DISCLAIMER IS UNREVIEWED. It was added on 14 October 2026 at Jeff's request, after the lawyer
# review of 19 August, and has not been seen by the lawyer. Its last sentence was changed on 2026-12-02
# to name the service agreement instead of a quote or order.
CALC_DISCLAIMER = (
    "<strong>Indicative only.</strong> This calculator, and every price on this website, is given for "
    "information and without obligation: no rights can be derived from it. Prices and calculations can "
    "contain errors and can change. What you pay is set by the service agreement and the prices on the "
    "Subscription page in SeQontrol when you order, and where a price shown on this website is evidently "
    "wrong, we are not bound by it."
)


def calculator_html() -> str:
    data = json.dumps(CALCULATOR, separators=(",", ":")).replace("</", "<\\/")
    field = lambda id_, label, hint, value: f"""
            <div class="field calc-field">
              <label for="{id_}">{label}</label>
              <input id="{id_}" type="number" inputmode="numeric" min="0" step="1" value="{value}">
              <p class="hint">{hint}</p>
            </div>"""
    return f"""
      <section class="calc" id="calculator" data-calculator aria-labelledby="calc-title">
        <h2 id="calc-title">Estimate your monthly cost</h2>
        <p>Enter how many of each you want. The prices are the ones in the table below: euros per month,
          excluding VAT.</p>
        <p class="calc-nojs small dim">The calculator needs JavaScript. Every price it uses is in the table below.</p>

        <div class="calc-app" hidden>
          <div class="calc-fields">{field("calc-websites", "Websites", "WebScan, per monitored website.", 2)}{field("calc-domains", "Domains", "MailTrust, per monitored domain.", 2)}{field("calc-watch", "Watched API connections", "APIState, coming soon.", 0)}{field("calc-restore", "Restored API connections", "APIState, coming soon.", 0)}
          </div>
          <div class="table-wrap table-scroll" tabindex="0">
            <table class="calc-table">
              <thead><tr><th scope="col">Product</th><th scope="col">Units</th><th scope="col">Price per unit</th><th scope="col" class="num">Per month</th></tr></thead>
              <tbody data-out="lines"></tbody>
              <tfoot>
                <tr><th scope="row" colspan="3">Available today, per month, excluding VAT</th><td class="num" data-out="monthly"></td></tr>
                <tr class="calc-year"><th scope="row" colspan="3">APIState, when it launches, per month</th><td class="num" data-out="later"></td></tr>
              </tfoot>
            </table>
          </div>
        </div>

        <p class="calc-disclaimer" id="calc-disclaimer">{CALC_DISCLAIMER}</p>
        <script type="application/json" id="calc-data">{data}</script>
      </section>
"""


def _label_wrapped(src: str) -> str:
    """Give each input wrapped in a <label> an id and the label a matching for=, so the association is
    explicit (verify.py's label check, and older assistive tech, want the explicit form)."""
    def fix(m):
        label_attrs, gap, input_attrs = m.group(1), m.group(2), m.group(3)
        name = re.search(r'name="([^"]+)"', input_attrs).group(1)
        value = re.search(r'value="([^"]+)"', input_attrs)
        fid = name + ("-" + value.group(1) if value else "")
        return f'<label for="{fid}"{label_attrs}>{gap}<input id="{fid}" {input_attrs}>'
    return re.sub(r'<label((?: [a-z-]+(?:="[^"]*")?)*)>(\s*)<input (?![^>]*\bid=)([^>]*)>', fix, src)

def build(name: str, spec: dict) -> None:
    head_open, after_head, footer = chrome()

    # One dict, applied to every prose field rather than to `body` alone. It used to be inlined on
    # the body call only, while `lede` was interpolated raw further down - so about.html shipped the
    # literal text "SeQontrol is built by {operator}" to every visitor who opened it. A placeholder
    # is only substituted on the fields somebody remembered to substitute, which is not a property
    # worth relying on; both prose fields now go through the same substitution.
    fields = dict(contact=CONTACT, support=SUPPORT, awkward_question=AWKWARD_QUESTION, signup=SIGNUP,
                  operator=OPERATOR, entity=ENTITY,
                  kvk=KVK, address=ADDRESS_INLINE,
                  address_html='<br>'.join(ADDRESS_LINES),
                  others=OTHER_FRAMEWORKS)
    body = spec["body"].format(**fields)
    # The calculator goes in after .format(): its JSON block is all braces.
    body = body.replace("<!--CALCULATOR-->", calculator_html() if "<!--CALCULATOR-->" in body else "")
    spec = {**spec, "lede": spec["lede"].format(**fields)} if "lede" in spec else spec

    # An offer page carries its own form, so the ask sits where the intent is
    # rather than one click away on the contact page.
    if spec.get("form"):
        body += FORM.format(
            contact=CONTACT,
            topic=spec["form"]["topic"],
            button=spec["form"]["button"],
            estate_label=spec["form"]["estate_label"],
            estate_hint=spec["form"]["estate_hint"],
        )

    html = (
        head_open
        # Title and description come from build_seo.META, which is the only copy that survives:
        # build_seo.apply() rewrites both on every run regardless of what is emitted here. This file
        # used to carry its own title=/desc= for each page, and seven of them had silently drifted
        # out of agreement - editing one was a no-op, and one discarded description ran to 165
        # characters, over verify.py's own limit, escaping the gate only because it never shipped.
        + f"<title>{seo_title(name)}</title>\n"
        + f'<meta name="description" content="{seo_desc(name)}">\n'
        + '<link rel="stylesheet" href="css/styles.css">\n'
        + after_head
        + "<main id=\"main\">\n\n"
        + '  <section class="hero">\n    <div class="wrap wrap-narrow">\n'
        + f'      <span class="eyebrow">{spec["eyebrow"]}</span>\n'
        + f'      <h1>{spec["h1"]}</h1>\n'
        + f'      <p class="lede">{spec["lede"]}</p>\n'
        # A free-assessment page puts its form at the bottom, under the explanation. The button
        # takes someone who already knows they want it straight there instead of past four sections.
        + (hero_buttons(spec) if spec.get("hero_cta") else "")
        + "    </div>\n  </section>\n\n"
        + '  <section>\n    <div class="wrap wrap-narrow">\n'
        + body
        + "    </div>\n  </section>\n\n"
        + closing_band(spec.get("closing"))
        + "</main>\n\n"
        + footer
        + '<script src="js/site.js"></script>\n'
        + (FORM_SCRIPT.replace("{contact}", CONTACT) if spec.get("form") else "")
        + '</body>\n</html>\n'
    )
    path = os.path.join(ROOT, name)
    io.open(path, "w", encoding="utf-8").write(html)
    print("wrote", name)


SECURITY_TXT = f"""Contact: mailto:{CONTACT}
Expires: 2027-08-14T00:00:00.000Z
Preferred-Languages: en, nl
Canonical: https://seqontrol.com/.well-known/security.txt
Policy: https://seqontrol.com/security.html
"""

if __name__ == "__main__":
    for name, spec in PAGES.items():
        build(name, spec)
    d = os.path.join(ROOT, ".well-known")
    os.makedirs(d, exist_ok=True)
    io.open(os.path.join(d, "security.txt"), "w", encoding="utf-8").write(SECURITY_TXT)
    print("wrote .well-known/security.txt")
