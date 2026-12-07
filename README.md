# Gina & David's wedding site

Live at **henandbean.com** (unlisted: search engines are asked not to index it).

Plain HTML, CSS and a little JavaScript. No build step: edit a file, commit, and GitHub Pages republishes in a minute or two.

## Where things are

| What | File |
| --- | --- |
| Pages | `index.html`, `story.html`, `venue.html`, `schedule.html`, `travel.html`, `show.html`, `faq.html`, `registry.html`, `rsvp.html` |
| Colors, fonts, all styling | `assets/css/style.css` (palette is at the top) |
| Photos | `assets/img/photos/` |
| Ranch map | `assets/img/ranch-map.jpg` |
| Fonts (hand lettering and Garamond, open licensed) | `assets/fonts/` |
| RSVP endpoint setting | `assets/js/config.js` |
| RSVP → Google Sheets script | `apps-script/Code.gs` |

Anything still to fill in is wrapped in `<span class="todo">…</span>`, which shows up in orange with a dashed underline. Photo spots still waiting for an image are `<div class="ph">` boxes with a dashed outline. Search for `todo` to find them all.

## Swapping photos

Drop a photo into `assets/img/photos/` and change the file name in the page's `<img src="assets/img/photos/...">`. Keep photos under ~500 KB each (export at about 1600px on the long side).

## Set up the RSVP sheet (one time, ~15 minutes)

1. Create a new Google Sheet in your account called **Wedding RSVPs**.
2. In the sheet: **Extensions → Apps Script**. Delete what's there and paste in all of `apps-script/Code.gs`. Click Save.
3. Click **Deploy → New deployment**. Click the gear and choose **Web app**.
   - Execute as: **Me**
   - Who has access: **Anyone**
4. Click **Deploy**, approve the permissions prompt (Google warns it's an unverified app because you wrote it; choose Advanced → Go to project).
5. Copy the **Web app URL** (ends in `/exec`).
6. Paste it into `assets/js/config.js` between the quotes and commit.

Submit a test RSVP. You should see `Responses`, `Guests` and (if you signed up for the show) `Talent` tabs appear.

If you later edit `Code.gs`, use **Deploy → Manage deployments → Edit → New version** so the URL stays the same.

## Custom domain (henandbean.com)

The `CNAME` file tells GitHub Pages to serve the site at henandbean.com. In your domain's DNS settings (Squarespace Domains):

- Four **A** records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
- One **CNAME** record for `www` → `impossiblehotdog.github.io`

Then in the repo: **Settings → Pages**, Source = Deploy from a branch, `main` / root. Enter `henandbean.com` as the custom domain and check **Enforce HTTPS** once it's available.

## Privacy

The venue address is intentionally not on the site. The repo is public, so keep anything private (addresses, phone numbers, the RSVP sheet link) out of these files.
