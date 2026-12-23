# Pitch report data (JSON)

`scripts/render_report.py` turns one JSON file into a self-contained HTML report (and, with `--md`, a Markdown copy). `/pinwright:gbp-audit` writes most of these fields; `/pinwright:pitch-report` adds the agency, plan and wording for the business owner.

Required: `business.name`, `date`, `checks` (at least one). Everything else is optional and its section is left out when empty.

```json
{
  "lang": "en",
  "title": "Google Business Profile check",
  "date": "2026-12-22",
  "agency": {
    "name": "E3 AI Technologies",
    "contact": "hello@example.com · +92 300 0000000",
    "website": "https://example.com",
    "brand_color": "#1a73e8",
    "logo_url": "https://example.com/logo.png",
    "cta_text": "Book a free 15-minute call",
    "cta_url": "https://example.com/book"
  },
  "business": {
    "name": "Bright Smile Dental",
    "city": "Houston, TX",
    "category": "Dentist",
    "gbp_url": "https://maps.google.com/?cid=123"
  },
  "score": 54,
  "grade": "D",
  "summary": "Customers find you, but three things stop many of them from calling.",
  "health_card": [
    { "label": "Rating", "value": "4.9 ★ (41 reviews)", "status": "fix" },
    { "label": "Open now", "value": "Closed on Saturdays", "status": "fix" },
    { "label": "CALL NOW", "value": "Phone shows", "status": "pass" },
    { "label": "Services listed", "value": "3 of 8", "status": "missing" },
    { "label": "Reviews replied", "value": "2 of last 10", "status": "fix" },
    {
      "label": "Photos fresh",
      "value": "Newest photo: March 2026",
      "status": "fix"
    }
  ],
  "checks": [
    {
      "title": "Missing services",
      "score": 10,
      "max": 20,
      "status": "fix",
      "found": "Your website lists 8 services. Google shows 3.",
      "impact": "People searching for implants or whitening don't see that you offer them.",
      "fix": "Add the 5 missing services with a short description each.",
      "evidence": [
        {
          "text": "Website services page",
          "source": "https://example.com/services",
          "date": "2026-12-22"
        }
      ]
    }
  ],
  "competitors": {
    "keyword": "dentist houston",
    "note": "Checked from outside Houston, so positions are indicative.",
    "rows": [
      {
        "name": "Bright Smile Dental",
        "rating": 4.9,
        "reviews": 41,
        "primary_category": "Dentist",
        "is_client": true
      },
      {
        "name": "Main Street Dental",
        "rating": 4.8,
        "reviews": 312,
        "primary_category": "Cosmetic dentist"
      }
    ]
  },
  "opportunity": "Main Street Dental has 271 more reviews and lists every service you offer.",
  "plan": [
    {
      "service": "Google Business Profile optimization",
      "why": "Fixes services, category and call blockers",
      "type": "core",
      "price": "$300 one-time"
    },
    {
      "service": "Review campaign",
      "why": "Closes the review gap at a steady pace",
      "type": "upsell"
    }
  ],
  "next_30_days": [
    "Week 1: fix hours and the website button",
    "Week 2: add the missing services"
  ],
  "needs_from_client": [
    "Manager access to the Google Business Profile",
    "10 recent photos of your work"
  ],
  "disclaimer": "Score from the agency's checklist, not a Google metric. Nobody can guarantee a Google ranking.",
  "labels": { "summary": "In short" }
}
```

## Fields

- `status` is one of `pass`, `fix`, `missing`, `blocker`, `not_verified`.
- `score` is 0-100. If `grade` is missing it is worked out: A 85+, B 70+, C 55+, D 40+, F below.
- `plan[].type` is `core` (the service being pitched) or `upsell`. `price` is shown only if given.
- `brand_color` must be a 6-digit hex colour; anything else falls back to the default.
- Links (`logo_url`, `cta_url`, `website`, `gbp_url`, evidence `source`) must start with `https://`; `cta_url` may also be `mailto:` or `tel:`. Other links are dropped.
- `lang` sets the page language. `ur`, `ar`, `fa`, `he`, `ps`, `sd` and `ug` are written right to left.
- `labels` overrides the section headings, so a report in Urdu or German has headings in that language. Keys: `summary`, `card`, `scores`, `findings`, `found`, `impact`, `fix`, `evidence`, `competitors`, `opportunity`, `plan`, `core`, `upsell`, `next_30_days`, `needs`, `score_label`, `prepared_by`, `status_pass`, `status_fix`, `status_missing`, `status_blocker`, `status_not_verified`, `business`, `rating`, `reviews`, `category`, `you`.

The `gbp-audit` JSON also holds `fixes` and `sources`; the renderer ignores fields it does not know.

`sample-data.json` next to this file is a complete example with made-up data; render it to see the layout.
