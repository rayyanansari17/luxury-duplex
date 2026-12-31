# Landmark Constructions website

Plain HTML, CSS and JavaScript. There is no build step. Upload this folder to Vercel and it runs.

## Before you go live

1. Open `config.js` and fill in WhatsApp number, phone, email, office address, hours, registered name and GSTIN. The site reads everything from there.
2. Paste your map: Google Maps, Share, Embed a map, copy only the `src` address into `mapEmbed`.
3. Search all files for `https://landmark-constructions.vercel.app` and replace it if the final domain differs. It appears in the canonical, sharing and sitemap addresses.
4. Read `privacy.html` and have the owner confirm it is true for the business.

## Enquiry form

`api/lead.mjs` sends each enquiry, with the floor plan attached, to your inbox through Resend. Nothing is saved on the website and no floor plan gets a public link.

Set these in Vercel, Project settings, Environment variables:

| Name | Value |
| --- | --- |
| `RESEND_API_KEY` | Key from resend.com |
| `LEAD_TO` | Inbox that receives enquiries |
| `LEAD_FROM` | A sender on your verified domain, such as `website@yourdomain` |

Then set `formEndpoint: '/api/lead'` in `config.js`. Until this works, the form opens WhatsApp with the details filled in, so no enquiry is lost. A floor plan cannot be passed that way: the visitor is asked to attach it in the chat.

Uploads are limited to 4 MB. PDF, JPG and PNG only.

## Tracking

Paste the IDs in `config.js`: `gtm`, `ga4`, `metaPixel`, `googleAdsConversion`. Leave blank to switch one off. If you use Tag Manager to load GA4, leave `ga4` blank so visits are not counted twice.

## Test before spending on ads

- Send one enquiry with a PDF attached and check that it reaches the inbox.
- Press every WhatsApp and call button on a real phone.
- Confirm the lead event in GA4 DebugView, Meta Test Events and Google Ads.
- Run PageSpeed Insights on the live address, mobile first.
- Share the link on WhatsApp and check the picture.

## Editing

- Words: `index.html`, `white-label-3d-visualisation.html`, `privacy.html`
- Colours, type and spacing: top of `style.css`
- Pictures: `img/`, each in 800, 1400 and 2200 px widths. Replace all three with the same names.
