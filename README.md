# Gina & David's wedding site

Live at **henandbean.com** (unlisted: search engines are asked not to index it).

Plain HTML, CSS and a little JavaScript. No build step: edit a file, commit, and GitHub Pages republishes in a minute or two.

## Where things are

| What | File |
| --- | --- |
| Pages | `index.html` (Home), `venue.html` (The Ranch), `details.html`, `show.html` (Variety Show), `faq.html` (FAQ and Registry), `rsvp.html` |
| Colors, fonts, all styling | `assets/css/style.css` (palette is at the top) |
| Photos | `assets/img/photos/` |
| Ranch map | `assets/img/ranch-map.jpg` |
| Hand lettering and the tree, cut from the invitation | `assets/img/lettering/` |
| Fonts (hand lettering and Garamond, open licensed) | `assets/fonts/` |
| RSVP endpoint setting | `assets/js/config.js` |
| RSVP → Google Sheets script | `apps-script/Code.gs` |

Anything still to fill in is wrapped in `<span class="todo">…</span>`, which shows up in orange with a dashed underline. Spots waiting for a hand drawing are `<div class="doodle">` blobs with a dashed outline: replace the whole div with `<img src="assets/img/drawings/your-file.png" width="150" alt="...">`. Search for `todo` to find them all.

## Swapping photos

Drop a photo into `assets/img/photos/` and change the file name in the page's `<img src="assets/img/photos/...">`. Keep photos under ~500 KB each (export at about 1600px on the long side).

## RSVPs

Until the steps below are done the form is in preview mode: it saves to the visitor's own browser and nowhere else.

Once connected, every RSVP lands in a Google Sheet in your account, on four tabs: `Responses` (one row per household), `Guests` (one row per person, with Friday and Saturday attendance and dietary needs), `Variety` (acts and A/V needs) and `Carpool` (drivers with open seats and people who want a ride, so you can match them up).

- **You get an email** for every new or changed RSVP, sent to the Google account that owns the sheet. To send it elsewhere, set `NOTIFY_EMAIL` at the top of the script. To turn it off, set `NOTIFY_ME = false`.
- **Guests get a confirmation email** with a personal link that reopens their RSVP for editing. Saving again replaces their old rows. A guest who lost the link can enter their email on the RSVP page to have it sent again. To turn guest emails off, set `EMAIL_GUESTS = false` (guests can then only edit from the same browser they used).
- Emails are sent from your Gmail address. Gmail allows about 100 a day from a script, which is plenty here.

### Connect the form (one time, ~15 minutes)

1. Create a new Google Sheet in your account called **Wedding RSVPs**.
2. In the sheet: **Extensions → Apps Script**. Delete what's there and paste in all of `apps-script/Code.gs`. Check `SITE_URL` at the top matches where the site lives. Click Save.
3. Click **Deploy → New deployment**. Click the gear and choose **Web app**.
   - Execute as: **Me**
   - Who has access: **Anyone**
4. Click **Deploy** and approve the permissions prompt. It asks to edit this spreadsheet and send email as you. Google warns it's an unverified app because you wrote it; choose Advanced → Go to project.
5. Copy the **Web app URL** (ends in `/exec`).
6. Paste it into `assets/js/config.js` between the quotes and commit.

Then send yourself a test RSVP on the live site. You should get two emails (the notification and the guest confirmation), see the tabs appear in the sheet, and be able to open the edit link and change your answers.

If you later edit `Code.gs`, use **Deploy → Manage deployments → Edit → New version** so the URL stays the same.

## Custom domain (henandbean.com)

The `CNAME` file tells GitHub Pages to serve the site at henandbean.com. In your domain's DNS settings (Squarespace Domains):

- Four **A** records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
- One **CNAME** record for `www` → `impossiblehotdog.github.io`

Then in the repo: **Settings → Pages**, Source = Deploy from a branch, `main` / root. Enter `henandbean.com` as the custom domain and check **Enforce HTTPS** once it's available.

## Privacy

The venue address is intentionally not on the site. The repo is public, so keep anything private (addresses, phone numbers, the RSVP sheet link) out of these files.
