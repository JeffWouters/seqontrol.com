#!/usr/bin/env python3
"""The published list prices, as data, for the pages that quote them OUTSIDE pricing.html.

WHY THIS EXISTS. Until 2026-10-10 every figure lived on pricing.html and nowhere else, and verify.py
refused a price on any other page. The redesign puts a price next to each product - in the table on
products/index.html and in a tier block on the product's own page - because that is where a buyer
reading about a product asks what it costs.

A second page quoting a price is a second place for it to go stale, which is exactly what the old
rule prevented. So the product pages do not carry figures someone typed: build_prices.py renders
them from this module, and verify.py's check_prices fails the build if any figure here is not also
on pricing.html. Change a price in build_legal.py (pricing.html) and here in the same commit, or CI
stops you.

pricing.html itself is NOT generated from this module yet - its tables, worked bills and provider
rates are prose-heavy HTML inside build_legal.py. Moving them onto this data is the natural next
step; until then the check above is what keeps the two honest.

Figures are strings exactly as pricing.html prints them ("€20", "€50"), in euros excluding VAT, so the cross-check is a
plain substring test with no number formatting to disagree about.
"""
from __future__ import annotations

# key -> product page file (products/<file>), used to find the marker blocks.
PRODUCT_PAGES = {
    "webscan":   "webscan.html",
    "mailtrust": "mailtrust.html",
    "apistate":  "apistate.html",
    "securityportal": "securityportal.html",
    "sharecare": "sharecare.html",
}

# The one-cell summary used in the products/index.html table and in the aside of each product page.
# Since 2026-12-02 these are the list prices in the service agreement (clause 9.1): one price per unit,
# no tiers, no volume bands and no discounts (clause 9.3).
#   unit   - what is counted
#   rows   - (label, figure) pairs, figures exactly as on pricing.html
#   note   - one short line under the figures, or ""
SUMMARY = {
    "webscan": {
        "unit": "per monitored website / month",
        "rows": [("List price", "€20")],
        "note": "Excluding VAT. 30-day trial, without payment details.",
    },
    "mailtrust": {
        "unit": "per monitored domain / month",
        "rows": [("List price", "€30")],
        "note": "Excluding VAT. 30-day trial, without payment details.",
    },
    "apistate": {
        "unit": "per API connection / month &middot; on release",
        "rows": [("Watched", "€25"), ("Restored", "€50")],
        "note": "Excluding VAT. A connection counts as watched or restored, never both.",
    },
    "securityportal": {
        "unit": "per user / month",
        "rows": [("With ShareCare", "€1.50"), ("Standalone", "€3.50")],
        "note": "Excluding VAT. 30-day trial, without payment details.",
    },
    # ShareCare has no price of its own in the service agreement (clause 9.1). The only figure tied to it is
    # the SecurityPortal user price with a ShareCare plan, so that is the one thing shown, and it says so.
    "sharecare": {
        "unit": "no price of its own in the service agreement",
        "rows": [("SecurityPortal user, with a ShareCare plan", "€1.50")],
        "note": "Per month, excluding VAT.",
    },
}

# The tier cards on a product's own page. No product has tiers since 2026-12-02, so nothing uses a
# <!--PRICE-TIERS:key--> block; the mechanism stays in build_prices.py for when one does.
TIERS: dict = {}


# The pricing calculator on pricing.html. build_legal.py serialises this into a JSON block on that page
# and js/site.js reads it from there, so the calculator never carries a figure of its own. verify.py's
# check_calculator fails the build if any money value here is not also printed on pricing.html, which
# is what keeps the calculator and the tables beneath it from disagreeing.
#
# Money is euros per month, excluding VAT. Keys named in CALCULATOR_COUNTS are counts and thresholds,
# not money; everything else that is a number is money.
CALCULATOR = {
    "webscan": {"website": 20},
    "mailtrust": {"domain": 30},
    "apistate": {"watch": 25, "restore": 50},
}

CALCULATOR_COUNTS: set = set()
