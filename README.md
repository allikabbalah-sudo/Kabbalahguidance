# Practical Kabbalah Guidance Website

A static multi page site. No server code is required.

## Folders

| Folder or file | Purpose |
| --- | --- |
| `site/` | The finished website. Upload its contents. |
| `drafts/` | Ten unpublished articles. Do not upload. |
| `build.py` | Page layout and page text |
| `articles.py` | Knowledge Center articles |
| `assets/`, `fonts/` | Styles, script and locally hosted fonts |

Edit the source files, then rebuild. Changes made directly in `site/` are overwritten.

## Add the Contact Address (Required)

Pages currently show `[Contact Email]`. Choose one method:

1. Rebuild with the `CONTACT_EMAIL` environment variable:
   * Mac or Linux: `CONTACT_EMAIL="your address" python3 build.py`
   * Windows PowerShell: `$env:CONTACT_EMAIL="your address"; python build.py`
2. Or search the files in `site/` for `[Contact Email]` and replace every occurrence.

The second method does not add an email link or the address in structured data.

## Publish on GitHub and Vercel

1. Delete the old `index.html` and `privacy.html` from the repository.
2. Upload the **contents** of `site/` to the top level of the repository, keeping the folders.
3. In Vercel use Framework Preset **Other**, with Root Directory, Build Command and Output Directory empty.
4. Open every menu link and send a test request.

## Canonical Addresses and Sitemap

Rebuild with your exact public address:

`python3 build.py [https://kabbalahguidance.vercel.app](https://kabbalahguidance.vercel.app)`

This adds canonical tags, `og:url`, breadcrumb data, `sitemap.xml` and the sitemap line in `robots.txt`. Include `CONTACT_EMAIL` as shown above if you use that method. Repeat when you move to your own domain, and redirect the old address to the new one in Vercel under **Settings**, then **Domains**.

Then add the site to Google Search Console and submit `sitemap.xml`.

## Publish a Draft Article

1. In `articles.py`, add the family's material and exact source references.
2. Remove the `needs` text and add `published=True`.
3. Set that article's real publication date: `build.py` currently uses one date (`DATE` and `ISO`) for all articles, so give later articles their own date first.
4. Rebuild and upload.

## Form

Requests go to `https://formspree.io/f/xppdeper` (`ENDPOINT` in `build.py` and `CONFIG` in `assets/site.js`). Name is required, plus a WhatsApp number or an email. For error 403, check reCAPTCHA and domain restrictions in the Formspree settings.

## Measurement

Google Tag Manager `GTM-5BJ6KJS8` is on all published pages. In the container, create Custom Event triggers and publish.

| Event | Meaning |
| --- | --- |
| `form_start` | Visitor starts the form |
| `form_submit` | A valid submission is attempted |
| `generate_lead` | Formspree accepted the request |
| `whatsapp_click` | A WhatsApp link was clicked |
| `cta_click`, `form_invalid`, `form_error` | Extra diagnostics |

If you use Google Analytics enhanced measurement, turn off its form interactions to avoid counting `form_submit` twice. Never send names, numbers, birth dates or form text to analytics.

## Before Launch

* [ ] Add the contact address
* [ ] Confirm every statement about the family, method, consent, cost and services
* [ ] Check each article's sources against your editions
* [ ] Have the Privacy Policy reviewed, and delete data after 12 months in Formspree and email
* [ ] Send test requests and confirm they arrive
* [ ] Run PageSpeed Insights on the live site
* [ ] Add real photographs, family history and practitioner details to the About page
