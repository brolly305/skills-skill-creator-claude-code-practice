# Proposed changes

Lessons learned and proposed edits to workflows/. Nothing here is in effect until the operator reviews and merges it.

Format per entry:

## [YYYY-MM-DD] Short title
- **What happened:**
- **Proposed change:** (diff or exact wording, and which workflow file)
- **Reason:**
- **Status:** proposed | merged | rejected

---

## [2026-12-13] Ohana website prices are hard-coded, not read from ohana_rates.json
- **What happened:** `ohana-property-services/index.html` (in this repo) shows the $199 / $299 travel zones and the $89 to $875+ load-based range as text written into the page.
- **Proposed change:** once ohana_rates.json holds the official rates, compare the site against it. Either generate the page's price section from the file, or add a test that fails when the page and the file disagree.
- **Reason:** "Prices: ohana_rates.json only." Two copies of the price list will drift.
- **Status:** proposed
