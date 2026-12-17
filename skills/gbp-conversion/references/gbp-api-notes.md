# Google Business Profile API: what it can and cannot do

Checked against Google's developer documentation in December 2026. Re-check before relying on a detail; the APIs change.

## Access

- The Business Profile APIs are not open by default. The Google Cloud project must apply for access; Google says requests are reviewed within 14 days and need a legitimate business reason.
- Access is per Cloud project, and the caller still needs owner or manager rights on each profile. Agencies should ask to be added as a **manager**, not an owner.
- Calls use OAuth 2.0 with the `https://www.googleapis.com/auth/business.manage` scope.
- Without approved access, Pinwright works from public pages, what the user pastes, and exports from the GBP dashboard.

## Reading performance (for call leaks)

- Business Profile Performance API, `locations.fetchMultiDailyMetricsTimeSeries`: daily values only (no hourly data). Metrics include impressions (Search / Maps, desktop / mobile), `CALL_CLICKS`, `WEBSITE_CLICKS`, direction requests and bookings.
- "Call clicks" count taps on the call button, not answered calls or booked jobs. Say so in reports; real call outcomes need call tracking.

## Posts

- `accounts.locations.localPosts` (v4): create, update (PATCH with `updateMask`), delete.
- Call-to-action button types: `BOOK`, `ORDER`, `SHOP`, `LEARN_MORE`, `SIGN_UP`, `CALL`.
- Event and offer posts are supported; product posts cannot be created through the API.
- **Post photos must be given as a URL** ("media for local posts must be uploaded from a URL"), so an image in a local folder has to be hosted at a public HTTPS address first.
- The API publishes when called. It has no "publish on this date" field; a posting calendar needs a scheduler outside Pinwright.

## Photos

- `accounts.locations.media`: upload profile photos from a URL in one call, or from bytes in three steps (`media:startUpload`, upload, then create with `dataRef`).
- Google's photo rules for profiles: JPG or PNG, 10 KB to 5 MB, at least 250×250 px, 720×720 px recommended. Videos up to 30 seconds, up to 75 MB, 720p or higher.

## What no tool can honestly promise

- "Scheduling calls" or guaranteeing calls: no API makes customers call. Pinwright removes the reasons they don't.
- Fully unattended posting: every live post still needs the owner's yes (conventions §4), and Google can reject posts that break its content policy.

## Sources

- Business Profile APIs FAQ: https://developers.google.com/my-business/content/faq
- Posts: https://developers.google.com/my-business/content/posts-data
- Upload media: https://developers.google.com/my-business/content/upload-photos
- Performance API: https://developers.google.com/my-business/reference/performance/rest/v1/locations/fetchMultiDailyMetricsTimeSeries
- Photo and video rules: https://support.google.com/business/answer/6103862
