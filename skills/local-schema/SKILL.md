---
name: local-schema
description: Generates valid LocalBusiness JSON-LD structured data (the most specific schema.org subtype, NAP, geo, opening hours, areaServed, services, sameAs profiles) for a client's homepage, contact and service-area pages, and checks existing markup for errors. Use when the user asks for local schema, LocalBusiness schema, structured data, JSON-LD, rich results markup, or a schema check for a local business site.
argument-hint: "[client] [page URL or page type]"
---

# Local schema markup

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, then load the client profile.

**Needs from profile**: business name, primary category, business type (storefront / SAB), canonical NAP, website, hours, holiday hours, services, service areas, price level, logo URL, social / directory profile URLs (for `sameAs`), CMS and existing SEO plugin. Ask only for what is missing. Ask for latitude / longitude or look them up from the address; never guess them.

## Workflow

1. **Check existing markup**: WebFetch the target page and extract any `application/ld+json` blocks. List errors (missing required fields, wrong types, NAP that differs from the profile, duplicate conflicting blocks from an SEO plugin).
2. **Pick the type**: the most specific schema.org `LocalBusiness` subtype that matches the primary category (for example `Dentist`, `Plumber`, `HairSalon`, `Restaurant`, `LegalService`). Fall back to `LocalBusiness` only if none fits.
3. **Build the JSON-LD** with: `@context`, `@type`, `@id` (site URL + `#business`), `name`, `url`, `telephone`, `email` (if public), `image`, `logo`, `priceRange`, `address` (`PostalAddress`, omitted or reduced to city/region for an SAB that hides its address), `geo` (storefront only), `openingHoursSpecification`, `areaServed` (cities / postcodes from the profile), `hasOfferCatalog` or `makesOffer` for priority services, and `sameAs` (GBP, Facebook, Yelp, other key profiles).
4. **Page-specific blocks** when asked: `Service` with `areaServed` for service-area pages, `FAQPage` only where the FAQ is visible on the page, `BreadcrumbList` for location hierarchies.
5. **Rules**: values must match visible page content and the canonical NAP; do not add `aggregateRating` or `review` markup for the business's own reviews (self-serving, not eligible for rich results); one consistent `@id` across pages.
6. **Validate**: check the JSON parses, then tell the user to confirm with Google's Rich Results Test and the Schema Markup Validator (validator.schema.org). Give CMS-specific install steps (for example a header/footer code plugin, the SEO plugin's schema settings, or the theme's custom code area) and warn about duplicate plugin output.

Do not install markup on a live site without an explicit yes (conventions §4).

## Output template

````
# Local schema — {{business}} — {{date}}
Summary: type {{@type}} | pages: {{list}} | issues fixed: {{n}}

## Existing markup issues
## JSON-LD — {{page}}
```html
<script type="application/ld+json">
{ ... }
</script>
```
## Install steps ({{CMS}})
## Validation checklist
````
