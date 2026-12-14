"""Builds every page of the site (index, venue, details, show, faq, rsvp) from this one file,
so the header, nav, footer and shared pieces stay consistent.

Usage, from the repo root:   python3 tools/build_pages.py
It overwrites the six .html files in the repo root. Edit page copy HERE, not in the .html files,
or your edits will be lost the next time this runs. Styling is in assets/css/style.css
(the current look is the "Style B" block at the end of that file).
"""
import os, sys
D = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.abspath(D)
PH = "assets/img/photos/"
NAV = [("venue.html","The Ranch"),("details.html","Details"),("show.html","Variety Show"),("faq.html","FAQ"),("rsvp.html","RSVP")]
SEARCH = ('<meta name="claude:search" content="A wedding website for a May weekend at a ranch outside Ellensburg, Washington, '
          'with pages for the venue and its hand-drawn map, the schedule, travel and lodging, a variety show, FAQs, registry and RSVP. '
          'Large serif capitals on off-white paper with edge-to-edge photos, and the hand-lettered invitation in a pop-up.">')


# ------------------------------------------------------------------ SHARED COPY
FAQS = [('Are kids welcome?',
  "Yes! Though keep a close eye, as there are hazards on the ranch. And reminder that you will need to catch the shuttle to get back to your car/lodging. If you'd rather have a night off, "
  "let us know and we'll share babysitter recommendations in Ellensburg."),
 ("Can I bring a date you don't know?",
  "We'd love to look out at our wedding and know and love every face there, and space at the Ranch is limited. If we aren't on a hugging basis "
  "with your +1 yet, we'd be grateful if you'd come solo so we can invite another friend from our list. You'll be in very good company. We promise."),
 ('Are dogs welcome?', 'No, sorry, all the dog spots have been taken by ranch dogs.'),
 ('What should I wear?',
  "Friday is loud and playful: get out your funky textures, bold colors and prints, or cowboy flair. More is more! Wear whatever makes you feel fabulous and festive.</p><p>"
  "Saturday is garden cocktail attire with ranch-friendly shoes. Think dresses and jumpsuits, slacks and blazers or suits. Bolos and cowboy boots "
  "welcome. Bring a layer in case it's windy or chilly. See the <a href='details.html#dress'>dress code</a>."),
 ('What kind of shoes should I wear?', "Ranch-friendly shoes. No heels. We're walking on rocky ground, gravel and unmanicured grass. Watch out for cowpies."),
 ('Can I get some help with all this walking?', 'Yes! We have a golf cart/ranger that can assist. Just wave down Cousin Andy. He looooves it when you call him Andy Pandy Pudding Pie.'),
 ('What will the weather be like?',
  "TBD, but hopefully sunny and dry! We'll update as the date gets closer. Ellensburg has a desert climate and can get windy, so bring a warmer layer. We "
  "chose this month because the creek is running, we're clear of wildfire season, and the wildflowers will be in bloom."),
 ('Where should I park?',
  "For Friday's variety show at the Kittitas Cafe, there's free street parking. For Saturday, you can park at the Ranch Gate, or just take the shuttle so you don't have to drive at all. The "
  'shuttle will pick up from the TownePlace Suites and from the Windrow. Times to be published based on signups. There is no parking directly at the venue/house. Everyone will need to be shuttled at least as far as from the Ranch Gate to the House.'),
 ('Is the wedding indoors or outdoors?',
  'Outdoors. Dinner will be under the tent canopy.'),
 ('Is the house open to us?',
  "Yes, though primarily we'll be outdoors. Please avail yourself of the outdoor bathroom trailer we rented so we don't overwhelm the house's systems. "
  "Please keep an eye on any kids or drunkards. Don't damage anything and make us sad."),
 ('How can I help at the wedding?',
  'Thank you for offering! We have a place in the RSVP to volunteer for more specific jobs. Evergreen helpful things: tidying up, refilling water jugs, '
  "helping people get to the right place, taking photos and video, befriending people you don't know and telling Gina about it because it will make "
  'her happy, and general Yes Anding.'),
 ("I'm camping. What should I bring?",
  "Arrive Friday, May 14, between 10am and 3pm to set up before the welcome party, and camp Friday and Saturday nights, heading out sometime Sunday. "
  "Please don't plan to arrive Saturday: the Ranch will be busy getting ready for the wedding. "
  "Bring your tent, bedding, a headlamp and a towel. You'll have access to outdoor (rented) bathrooms and the outdoor shower (bring your swimsuit)."),
 ('When is the RSVP deadline?', "April 1, 2027, because we're April Fools for love. But the earlier the better."),
 ('Can I change my RSVP?',
  "Yes. Your confirmation email has a link that opens your RSVP so you can update it. If you've lost it, the <a href='rsvp.html'>RSVP page</a> can send it "
  'again.'),
 ('Is there a gift registry?',
  'Your presence is more than enough of a present to us! But for those of you who are stubborn, we have suggestions in the <a '
  "href='#registry'>Registry</a> below."),
 ('How do I find a carpool?',
  "Use the carpool section of the <a href='rsvp.html#carpool'>RSVP</a>. Drivers with open seats and people who'd like a ride both tell us there. "
  "Closer to the date, we'll email drivers and riders heading the same way to introduce you."),
 ('Is there wifi at the venue?', 'Yes, but only near the house, and it may be spotty. There is no wifi, no power and no cell service in the Meadow.'),
 ('What kinds of acts are good for the variety show?',
  'Musical performances, comedic monologues, skits, bad juggling, dads telling dad jokes... no real talent required. Try to keep things around 5 mins or less. More on the <a '
  "href='show.html'>Variety Show</a> page."),
 ('Is there A/V for the variety show?',
  "Yes! We have microphones for sure, but just let us know what you need on your RSVP, and we'll try to make it happen.")]

CRITTERS = ['Elk',
 'Bear',
 'Deer',
 'Cougar',
 'Wolves',
 'Coyote',
 'Fishers',
 'Badgers',
 'Bobcat',
 'Wild turkeys',
 'Owls',
 'Blue racer snakes <small>(not dangerous)</small>',
 'Horny toads']

# The RSVP form. Field names and ids must match assets/js/rsvp.js and apps-script/Code.gs.
RSVP_FORM = '''<div class="form-card">
          <div class="box hidden" id="editing-note" style="margin-bottom:36px">
            <h3>Welcome back</h3>
            <p>This is the RSVP you sent<span id="editing-when"></span>. Change anything you like and send it again. Your new answers replace the old ones.</p>
          </div>

          <details class="lookup" id="lookup">
            <summary>Already RSVPd and want to update your answers?</summary>
            <p>Your confirmation email has a personal link that opens your RSVP. If you can't find it, enter the email you used and we'll send the link again.</p>
            <form id="lookup-form" class="row" style="align-items:end" novalidate>
              <div><label for="lookup-email">Email</label><input type="email" id="lookup-email" autocomplete="email"></div>
              <div><button class="btn" type="submit">Email me my link</button></div>
            </form>
            <p class="form-status" id="lookup-status" role="status"></p>
          </details>
        </div>

        <form class="form-card" id="rsvp-form" novalidate>
          <fieldset>
            <legend>Who's joining?</legend>
            <div id="guests"></div>
            <div class="plus-guests" id="plus-wrap">
              <label for="plus-count">Plus how many guests?</label>
              <select id="plus-count">
                <option value="0">Just me</option>
                <option value="1">1</option><option value="2">2</option><option value="3">3</option><option value="4">4</option>
              </select>
            </div>
          </fieldset>

          <fieldset>
            <legend>How do we reach you?</legend>
            <div class="hidden"><input type="text" id="name_check" name="submitted_by" tabindex="-1" aria-hidden="true"></div>
            <div class="row one"><div><label for="email">Email</label><input type="email" id="email" name="email" required autocomplete="email"></div></div>
            <div class="row one"><div><label for="phone">Phone, for day-of shuttle texts</label><input type="tel" id="phone" name="phone" autocomplete="tel"></div></div>
          </fieldset>

          <fieldset id="lodging-set">
            <legend>Where will you be staying?</legend>
            <div class="pills">
              <label class="pill"><input type="radio" name="lodging" value="TownePlace Suites"><span>TownePlace Suites</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Hotel Windrow"><span>Hotel Windrow</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Airbnb"><span>An Airbnb</span></label>
              <label class="pill" id="camp-pill"><input type="radio" name="lodging" value="Camping at the Ranch"><span>Camping at the Ranch (wedding helpers)</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Not sure yet"><span>Not sure yet</span></label>
            </div>
            <p class="field-help" id="camp-note" style="margin-top:12px">Campers arrive Friday between 10am and 3pm and camp Friday and Saturday nights. No Saturday arrivals, please.</p>
          </fieldset>

          <fieldset id="transport-set">
            <legend>How will you get to the Ranch Saturday?</legend>
            <div class="pills">
              <label class="pill"><input type="radio" name="transport" value="Downtown shuttle"><span>Hopping on the downtown shuttle</span></label>
              <label class="pill"><input type="radio" name="transport" value="Driving to the Ranch Gate"><span>Driving to the Ranch Gate</span></label>
              <label class="pill"><input type="radio" name="transport" value="Not sure yet"><span>Not sure yet</span></label>
            </div>
            <p style="margin:20px 0 0"><b>Heads up:</b> We'll send out the shuttle schedule and signup closer to the date, based on RSVPs.</p>
          </fieldset>

          <fieldset id="carpool">
            <legend>Carpooling from Seattle?</legend>
            <p class="field-help">If you're driving over and have room, or hoping for a ride, tell us here. Closer to the date, we'll email drivers and riders heading the same way to introduce you.</p>
            <div class="pills" style="margin-bottom:18px">
              <label class="pill"><input type="radio" name="carpool" value="Driver"><span>I'm driving and have open seats</span></label>
              <label class="pill"><input type="radio" name="carpool" value="Rider"><span>I'd like a ride</span></label>
              <label class="pill"><input type="radio" name="carpool" value=""><span>No thanks</span></label>
            </div>
            <div id="carpool-details" class="hidden">
              <div class="row">
                <div class="cp-driver"><label for="carpool_seats">How many open seats?</label>
                  <select id="carpool_seats" name="carpool_seats"><option value="">Choose</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6+</option></select></div>
                <div class="cp-rider"><label for="carpool_riders">How many of you need a ride?</label>
                  <select id="carpool_riders" name="carpool_riders"><option value="">Choose</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5+</option></select></div>
                <div><label for="carpool_from">Leaving from</label><input type="text" id="carpool_from" name="carpool_from" placeholder="Neighborhood or city"></div>
              </div>
              <div class="row">
                <div><label for="carpool_depart">When are you heading over?</label><input type="text" id="carpool_depart" name="carpool_depart" placeholder="e.g. Friday around 1pm"></div>
                <div><label for="carpool_return">When are you heading back?</label><input type="text" id="carpool_return" name="carpool_return" placeholder="e.g. Sunday morning"></div>
              </div>
              <div class="row one"><div><label for="carpool_notes">Anything else? (luggage room, a dog, flexible on timing...)</label><input type="text" id="carpool_notes" name="carpool_notes"></div></div>
            </div>
          </fieldset>

          <fieldset id="talent">
            <legend>What are you thinking for your variety show act?</legend>
            <p class="field-help">Friday, 5 to 9pm. Performing is optional and cheering counts.</p>
            <div class="pills" style="margin-bottom:18px">
              <label class="pill"><input type="radio" name="talent" value="Yes"><span>I've got an act</span></label>
              <label class="pill"><input type="radio" name="talent" value="Maybe"><span>I'll think of something</span></label>
              <label class="pill"><input type="radio" name="talent" value="No"><span>I'll cheer</span></label>
            </div>
            <p id="talent-maybe" class="field-help hidden">Great! Come back and tell us the gist of it when you're ready.</p>
            <div id="talent-details" class="hidden">
              <div class="row one yes-only"><div><label for="act_people">Who's performing?</label><input type="text" id="act_people" name="act_people"></div></div>
              <div class="row one"><div><label for="act_desc" id="act-desc-label">Tell us about it</label><textarea id="act_desc" name="act_desc"></textarea></div></div>
              <div class="row one yes-only"><div><label for="av_needs">What A/V do you need?</label><textarea id="av_needs" name="av_needs" placeholder="Microphone, speaker for a phone or laptop, instrument input, a screen, nothing at all..."></textarea></div></div>
            </div>
          </fieldset>

          <fieldset id="volunteer">
            <legend>Want to lend a hand?</legend>
            <div class="pills">
              <label class="pill"><input type="checkbox" name="volunteer" value="Yes"><span>I'm up for volunteering during the wedding</span></label>
            </div>
            <p class="field-help" style="margin-top:12px">We'll reach out if we have a job for you.</p>
          </fieldset>

          <fieldset id="song-set">
            <legend>What is a song that gets you onto the dance floor?</legend>
            <div class="row one"><div><label for="song">Song and artist</label><input type="text" id="song" name="song"></div></div>
          </fieldset>

          <fieldset>
            <legend>Anything else?</legend>
            <div class="row one"><div><label for="notes">Notes for us</label><textarea id="notes" name="notes"></textarea></div></div>
          </fieldset>

          <button class="btn" type="submit" id="rsvp-submit">Send RSVP</button>
          <p class="form-status" id="form-status" role="status"></p>
        </form>

        <div class="form-card hidden" id="rsvp-thanks">
          <h2>Thank you</h2>
          <p class="lede" id="thanks-note">We got your RSVP.</p>
          <div class="btn-row"><a class="btn" href="details.html">See the details</a><a class="btn" href="rsvp.html">Change my RSVP</a></div>
        </div>
      '''

GUEST_TEMPLATE = '''    <template id="guest-template">
      <div class="guest">
        <div class="guest-head"><h4>Guest</h4><button type="button" class="remove-guest">Remove</button></div>
        <div class="row">
          <div><label>Full name</label><input type="text" data-field="name" required></div>
          <div><label>Dietary needs</label><input type="text" data-field="dietary"></div>
        </div>
        <p class="days-label">Coming to</p>
        <div class="pills">
          <label class="pill"><input type="checkbox" data-event="friday"><span>Friday welcome &amp; variety show</span></label>
          <label class="pill"><input type="checkbox" data-event="saturday"><span>Saturday wedding</span></label>
          <label class="pill"><input type="checkbox" data-event="none"><span>Can't make it</span></label>
        </div>
      </div>
    </template>
'''

def page(fname, title, body, extra_js=""):
    li = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{l}</a></li>' for h,l in NAV)
    foot = '<a href="index.html">Home</a> ' + " ".join(f'<a href="{h}">{l}</a>' for h,l in NAV[:-1]) + ' <a href="faq.html#registry">Registry</a> <a href="rsvp.html">RSVP</a>'
    t = f"{title} · Gina &amp; David · May 15, 2027"
    search = "\n  " + SEARCH if fname == "index.html" else ""
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>{t}</title>{search}
  <meta name="description" content="Gina and David are getting married outside of Ellensburg, Washington on May 15, 2027.">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body class="page-{fname[:-5]}">
  <header class="site-header">
    <div class="top">
      <a class="wm wm-a" href="index.html" aria-label="Gina and David, home">Gina <i>&amp;</i><span class="rest"> David</span></a>
      <div class="bar">
        <ul class="nav" id="nav">{li}</ul>
        <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span></button>
      </div>
    </div>
    <a class="wm wm-b" href="index.html" aria-hidden="true" tabindex="-1">David</a>
  </header>

  <main>
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <img class="tree-mark grow" src="assets/img/lettering/tree.png" alt="">
      <nav>{foot}</nav>
    </div>
  </footer>
  <script src="assets/js/main.js"></script>{extra_js}
</body>
</html>
'''
    open(os.path.join(D, fname), "w").write(html)

def shot(name, alt, cls=""):
    return f'<figure class="shot {cls} reveal"><img src="{PH}{name}.jpg" alt="{alt}" loading="lazy"></figure>'
def doodle(label, cls=""):
    return f'<div class="doodle {cls}" role="img" aria-label="Space for a drawing: {label}"><div>{label}<small>drawing to come</small></div></div>'
def drawing(name, alt, cls=""):
    return f'<img class="drawing {cls}" src="assets/img/drawings/{name}.png" alt="{alt}" loading="lazy">'
def ph(label, cls=""):
    return f'<div class="ph {cls}"><div>{label}<small>to come</small></div></div>'
def opening(kicker, h1, inner, name, alt, pos="", extra="", pin=False):
    st = f' style="object-position:{pos}"' if pos else ""
    photo = f'<figure class="ob-photo"><img src="{PH}{name}.jpg" alt="{alt}"{st}></figure>'
    if extra:
        photo = f'<div class="ob-side">{photo}{extra}</div>'
    return f'''    <section class="open-b{" pin" if pin else ""}">
      <div class="ob-text"><div class="col">
        <span class="caps">{kicker}</span>
        <h1>{h1}</h1>
{inner}
      </div></div>
      {photo}
    </section>
'''
def split(inner, fig, flip=False, cls=""):
    return f'''    <section class="split-b{" flip" if flip else ""} {cls}">
      <div class="sb-text"><div class="col">
{inner}
      </div></div>
      {fig}
    </section>
'''
REPLY = '''    <section class="text-b reply">
      <div class="col">
        <span class="caps">Kindly reply by</span>
        <h2 class="reveal">April 1, 2027<br><i>because we&rsquo;re April Fools for love</i></h2>
        <div class="btn-row"><a class="btn" href="rsvp.html">RSVP</a></div>
      </div>
    </section>
'''
L = "assets/img/lettering/"
def let(name, alt, cls): return f'<img class="{cls}" src="{L}{name}.png" alt="{alt}">'


# ------------------------------------------------------------------ ADD TO CALENDAR
from urllib.parse import quote
CAL = {
    "friday": dict(title="Gina & David: Welcome Party & Variety Show",
        start="20270514T170000", end="20270514T210000",
        utc=("20270515T000000Z", "20270515T040000Z"),
        loc="Kittitas Cafe, 301 Main St, Kittitas, WA 98934",
        desc="In the backyard at Kittitas Cafe. Dress code: loud and playful. Breakfast (for dinner) burritos and lemonade on us. Outdoors, so bring a warm layer. Details: https://ginaanddavid.com/details.html"),
    "saturday": dict(title="Gina & David's Wedding",
        start="20270515T150000", end="20270515T230000",
        utc=("20270515T220000Z", "20270516T060000Z"),
        loc="Elkhorn Ranch, Ellensburg, WA 98926",
        desc="Arrive by 3pm (as early as 1pm for cocktails with the couple). Ceremony in the Meadow at 4pm, then cocktails, BBQ dinner and dancing. Garden cocktail attire with ranch-friendly shoes. No parking at the house: we'll email shuttle and parking details closer to the date. Full schedule: https://ginaanddavid.com/details.html"),
}
def _iso(t): return f"{t[:4]}-{t[4:6]}-{t[6:8]}T{t[9:11]}:{t[11:13]}:00-07:00"
def _ics_text(t): return t.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")
def write_ics():
    os.makedirs(os.path.join(D, "assets/cal"), exist_ok=True)
    for key, e in CAL.items():
        lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ginaanddavid.com//Wedding//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
                 "BEGIN:VEVENT", f"UID:{key}-2027@ginaanddavid.com", "DTSTAMP:20261214T000000Z",
                 f"DTSTART:{e['utc'][0]}", f"DTEND:{e['utc'][1]}", f"SUMMARY:{_ics_text(e['title'])}",
                 f"LOCATION:{_ics_text(e['loc'])}", f"DESCRIPTION:{_ics_text(e['desc'])}", "URL:https://ginaanddavid.com",
                 "END:VEVENT", "END:VCALENDAR"]
        out = []
        for l in lines:  # fold long lines at 74 octets
            b = l.encode()
            while len(b) > 74:
                cut = 74
                while (b[cut] & 0xC0) == 0x80: cut -= 1
                out.append(b[:cut].decode()); b = b" " + b[cut:]
            out.append(b.decode())
        open(os.path.join(D, f"assets/cal/{key}.ics"), "w", newline="").write("\r\n".join(out) + "\r\n")
def addcal(key, cls=""):
    e = CAL[key]
    g = ("https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + quote(e["title"]) +
         f"&dates={e['start']}/{e['end']}&ctz=America/Los_Angeles&location=" + quote(e["loc"]) + "&details=" + quote(e["desc"]))
    o = ("https://outlook.live.com/calendar/0/action/compose?subject=" + quote(e["title"]) +
         "&startdt=" + quote(_iso(e["start"])) + "&enddt=" + quote(_iso(e["end"])) +
         "&location=" + quote(e["loc"]) + "&body=" + quote(e["desc"]))
    return (f'<details class="addcal {cls}"><summary>Add to calendar &raquo;</summary><div class="addcal-menu">'
            f'<a href="{g.replace("&", "&amp;")}" target="_blank" rel="noopener">Google Calendar</a>'
            f'<a href="assets/cal/{key}.ics" download="gina-and-david-{key}.ics">Apple or Outlook (.ics file)</a>'
            f'<a href="{o.replace("&", "&amp;")}" target="_blank" rel="noopener">Outlook.com</a>'
            f'</div></details>')
write_ics()

# ------------------------------------------------------------------ HOME
home = f'''    <section class="hero-b">
      <figure class="hb-left"><img src="{PH}canyon-sunset.jpg" alt="Sagebrush and the Kittitas Valley at sunset, seen from the canyon"></figure>
      <figure class="hb-right"><img src="{PH}sunset-ridge.jpg" alt="Gina and David cheek to cheek on a ridge at sunset, with an orange sky over the mountains and a river below" style="object-position:66% 45%"></figure>
    </section>

    <section class="slogan">
      <div class="col">
        <h1 class="reveal">Gina &amp; David are getting married<br><i>May 15th, 2027, outside of Ellensburg</i></h1>
        <div class="btn-row"><a class="btn" href="rsvp.html">RSVP</a><a class="btn" href="details.html">The details</a><button class="btn" type="button" data-open-invite>See the invitation</button></div>
      </div>
    </section>

    <section class="pair">
      {shot("us-kiss", "Black and white photo of Gina kissing David on the cheek", "p-left")}
      {shot("us-glacier", "Gina and David in red jackets and helmets, straddling a crevasse on a glacier", "p-right low")}
    </section>

    <section class="text-b">
      <div class="col">
        <h2 class="reveal">The weekend</h2>
        <div class="events">
          <div class="reveal">
            <span class="caps">Friday, May 14 · 5 to 9pm</span>
            <h3>Welcome &amp; Variety Show</h3>
            <p>In the backyard at Kittitas Cafe. Dress code: loud and playful. The stage is yours if you want it.</p>
            <a class="btn sm" href="show.html">Call for acts</a>
            {addcal("friday")}
          </div>
          <div class="reveal">
            <span class="caps">Saturday, May 15 · arrive by 3pm</span>
            <h3>The Wedding</h3>
            <p>At the Ranch. Arrive by 3 for cocktail hour with the couple. Stroll to the Meadow for the 4pm ceremony.</p>
            <a class="btn sm" href="details.html#schedule">Full schedule</a>
            {addcal("saturday")}
          </div>
        </div>
      </div>
    </section>

    <section class="pair flip">
      {shot("apples", "Red apples on the tree in the orchard", "p-right up")}
      {shot("ponderosa", "The twin-trunked ponderosa pine in the Meadow where the ceremony will be", "p-left")}
    </section>

''' + split('''        <h2 class="reveal">The Ranch</h2>
        <p>A private home in a canyon near Ellensburg, about two hours from Seattle.</p>
        <p>We're looking forward to a relaxed and playful weekend in the country with our people!</p>
        <div class="btn-row"><a class="btn" href="venue.html">See the map</a></div>''',
    shot("deck-sunrise", "The sun low over the canyon from the Ranch's wraparound deck, with pine-covered hills and a side-by-side parked on the gravel below", "p-right wide")) + f'''

    <section class="pair">
      {shot("elk-sunset", "Four bull elk in the sagebrush beyond a split-rail fence at sunset, with the valley and hills glowing behind them", "p-left wide")}
      {shot("elkhorn-sign", "Weathered wooden sign on a post: Welcome to Elkhorn Ranch, property owners and guests only, carved with an elk and a pine tree", "p-right low")}
    </section>

    <section class="sec-b">
      <h2 class="reveal">Coming from out of town</h2>
      <div class="cols three ruled">
        <div class="reveal"><h3>Flying in</h3><p>Seattle-Tacoma International Airport (SEA) is about a 2.5 hour drive from the venue, and the easiest airport for most people. No car? The Bellair Airporter bus runs from Sea-Tac to Ellensburg, and FlixBus and Greyhound run from downtown Seattle.</p><a class="btn sm" href="details.html#getting-here">Flights, buses and driving</a></div>
        <div class="reveal"><h3>Where to stay</h3><p>TownePlace Suites and Hotel Windrow in Ellensburg, or one of the plenty of Airbnbs in and around town. A few helper folks are welcome to tent camp at the Ranch.</p><a class="btn sm" href="details.html#stay">Where to stay</a></div>
        <div class="reveal"><h3>Getting to the Ranch</h3><p>There is no parking directly at the house, so we've hired a shuttle. Hop on downtown, or drive to the Ranch Gate and hop on the shuttle from there.</p><a class="btn sm" href="details.html#ranch-shuttle">Shuttle and parking</a></div>
      </div>
    </section>

''' + split('''        <span class="caps">Kindly reply by</span>
        <h2 class="reveal">April 1, 2027<br><i>because we&rsquo;re April Fools for love</i></h2>
        <div class="btn-row"><a class="btn" href="rsvp.html">RSVP</a></div>''',
    shot("us-lake", "Gina and David in sunglasses, taking a selfie beside a clear blue mountain lake", "p-right wide"), cls="reply") + f'''    <div class="popup" id="invite" role="dialog" aria-modal="true" aria-label="The invitation" hidden>
      <div class="popupframe">
        <button class="close" type="button" aria-label="Close the invitation">&times;</button>
        <div class="invite-art">
          {let("names", "Gina and David", "l-names")}
          {let("delighted", "are delighted to invite you to their", "l-delighted")}
          <div class="tree-row">
            {let("tree", "Ink drawing of the ponderosa pine in the Meadow", "l-tree")}
          </div>
          {let("wedding", "Wedding", "l-wedding")}
          <div class="date-row">
            {let("may15", "May 15th", "l-may")}
            {let("y2027", "2027", "l-year")}
          </div>
        </div>
      </div>
    </div>'''
page("index.html", "Home", home)

# ------------------------------------------------------------------ VENUE
venue = opening("The venue", "The Ranch", '''        <p>About 2 hours east of Seattle in a rural area, Sara and Jeffrey's &ldquo;ranch&rdquo; is a special place to us. We've spent a lot of time here over the years, and our dogs have become besties.</p>
        <p>The property is a parcel of Elkhorn Ranch, which is no longer one cattle ranch but a canyon wilderness preserve shared by about 20 families. Sara and Jeffrey bought the land in 2005, built the house in 2010, and made it their primary residence and happy place in 2019. As long-time environmentalists and hikers, they've made intentional choices about how the home is set up and how the land is taken care of.</p>
        <div class="btn-row"><a class="btn" href="#map">See the map</a><a class="btn" href="details.html#getting-here">Getting there</a></div>''',
    "house-hill", "The house with its wraparound deck and solar roof, up on a rise behind a split-rail fence, under a deep blue sky with clouds") + f'''    <section class="band-map" id="map">
      <figure class="map"><img src="assets/img/ranch-map.jpg" alt="Hand-drawn map of the Ranch: the shuttle stop on Secret Canyon Road, the drive down to the main house (dinner, drinks and dancing) with restrooms beside it, the walk to the ceremony along the Old Ranch Road with a rest stop, the bridge over Caribou Creek, the Shed with cocktails and games, the W.C., camping, and the ceremony spot in the Meadow"></figure>
    </section>
''' + split(f'''        <h2 class="reveal">How the day moves</h2>
        <ol class="steps">
          <li><b>Shuttle stop.</b> You'll be dropped at the top of the driveway on the main road and walk down the gravel to the house.</li>
          <li><b>By the house.</b> Cocktails with the couple while everyone arrives.</li>
          <li><b>The walk.</b> We head down the Old Ranch Road together, and cross the bridge over the creek.</li>
          <li><b>The Meadow.</b> Ceremony under the pines at 4pm, then cocktails and games by the Shed.</li>
          <li><b>Back up the hill.</b> Dinner, drinks, and dancing next to the house, and s'mores at the fire pits.</li>
        </ol>''',
    shot("gravel-drive", "The gravel driveway curving down through sagebrush toward a house in the pines, under a blue sky", "p-right wide")) + f'''    <section class="text-b hosts-b">
      <div class="col">
        <h2 class="reveal">Thank you to our dear friends, hosts, and celebrants <i>Sara and Jeffrey!</i></h2>
      </div>
      <div class="side hosts-photos">
        {shot("sara-jeffrey", "Sara and Jeffrey at their kitchen table with a big cheese board", "")}
        {shot("pasta-david-jeffrey", "David and Jeffrey making fresh pasta in the Ranch kitchen", "")}
        {shot("firepit-sara-david", "Sara lighting the fire pit outside the Shed while David looks on", "span2")}
      </div>
    </section>

''' + split(f'''        <div class="with-doodle start"><h2 style="margin:0">A note on shoes</h2></div>
        <p style="margin-top:14px">This is an outdoor wedding. The ground is uneven, unmanicured and gravelly.</p>
        <p>You'll walk from the shuttle stop down a long gravel driveway, and later down a rocky dirt path to the Meadow. Leave your stilettos at home in favor of flats and block heels. Cowboy boots welcome!</p>
        <p class="script">Watch your step for cow patties.</p>
        <div class="btn-row"><a class="btn" href="details.html#dress">See the dress code</a></div>''',
    shot("grass-track", "A rough two-track path through dry golden grass", "p-left wide"), flip=True) + split(f'''        <h2 class="reveal">Dogs</h2>
        <p>Freyja and her ranch dog friends Gus and Milo will be free-roaming all weekend, so keep an eye out for them.</p>''',
    shot("dogs-woodpile", "Two ranch dogs grinning by a pile of fresh-cut pine logs next to a split-rail fence", "p-right wide")) + split('''        <h2 class="reveal">Weather</h2>
        <p>We're on the eastern side of the state, which means we're in the desert, and we're up high at 2,850 feet. Expect sun and wind in the day and a chill once the sun drops. Ellensburg has a reputation for being windy. Bring a warm layer.</p>
        <h2 class="reveal" style="margin-top:44px">Wifi &amp; signal</h2>
        <p>There's wifi near the house, though it may be spotty. There is no wifi, no power and no cell service in the Meadow.</p>''',
    shot("us-winter", "Gina and David bundled up in a beanie, scarves and a winter coat, grinning into the sun", "p-left"), flip=True)
page("venue.html", "The Ranch", venue)

# ------------------------------------------------------------------ DETAILS
details = f'''    <section id="schedule" class="photo-band pines" style="background-image:url('{PH}dog-house-pines.jpg')">
      <div class="wrap narrow">
        <div class="band-title">
          <span class="caps">Schedule, travel &amp; where to stay</span>
          <h1>Details</h1>
          <nav class="jump" aria-label="On this page">
            <a href="#schedule-days">Schedule</a><a href="#dress">Dress code</a><a href="#stay">Where to stay</a><a href="#getting-here">Getting here</a><a href="#things-to-do">Things to do</a>
          </nav>
        </div>
        <div class="day" id="schedule-days">
          <div class="day-head"><h2>Friday, May 14</h2><span>Kittitas Cafe &amp; Backyard · loud and playful</span></div>
          <ul class="sched">
            <li><time>5 to 9pm</time><span><b>Welcome &amp; Variety Show</b><span>Breakfast (for dinner) burritos and lemonade on us. Beer and wine available for purchase. Feel free to potluck anything additional. 301 Main St, Kittitas, WA 98934. Park on the street. <a href="show.html">Delight Gina and sign up to perform!</a></span></span></li>
          </ul>
          {addcal("friday", "in-day")}
        </div>
        <div class="day" style="margin-bottom:0">
          <div class="day-head"><h2>Saturday, May 15</h2><span>The Ranch · garden cocktail attire, ranch-friendly shoes</span></div>
          <ul class="sched">
            <li><time>By 3pm</time><span><b>Arrive at the Ranch</b><span>As early as 1pm, join for cocktails with the couple while everyone arrives.</span></span></li>
            <li><time>3-ish</time><span><b>Walk down to the Meadow</b><span>A group stroll down a rocky dirt path.</span></span></li>
            <li><time>4pm</time><span><b>Meadow Ceremony</b><span>Under the Ponderosa pines.</span></span></li>
            <li><time>5pm</time><span><b>Cocktail Hour</b><span>Cocktails, water colors, and games by the Shed.</span></span></li>
            <li><time>6:30pm</time><span><b>BBQ Dinner</b><span>Under the tent by the house.</span></span></li>
            <li><time>8pm</time><span><b>Dancing</b></span></li>
            <li><time>11pm</time><span><b>Quiet Hours</b><span>S'mores at the fire pits.</span></span></li>
          </ul>
          {addcal("saturday", "in-day")}
          <p style="margin-top:20px">We'll send out the shuttle schedule and signup closer to the date, based on RSVPs.</p>
        </div>
      </div>
    </section>

    <div id="dress"></div>
''' + split('''        <span class="caps">What to wear</span>
        <h2 class="reveal">Dress code</h2>
        <p><b>Friday:</b> Loud and playful: get out your funky textures, bold colors and prints, or cowboy flair. More is more! Wear whatever makes you feel fabulous and festive.</p>
        <p><b>Saturday:</b> Garden cocktail attire with ranch-friendly shoes.</p>
        <p>Think dresses and jumpsuits, slacks and blazers, or suits if you insist. Bring a layer for the evening and shoes that can handle gravel, grass, and a dirt path. Cowboy boots welcome!</p>''',
    shot("party-selfie", "Gina in a summer dress and David in a blazer and button-down, grinning at a lakeside party", "p-left wide"), flip=True) + f'''

    <div id="stay"></div>
''' + split('''        <span class="caps">Accommodations</span>
        <h2 class="reveal">Where to stay</h2>
        <div class="cols ruled stay-cards">
          <div><h3>TownePlace Suites</h3><p>By Marriott, in Ellensburg, though not in the walkable downtown area. Newly constructed with a gym and a pool. Use our booking link to reserve under the wedding block.</p><a class="btn sm" href="https://app.marriott.com/resview2?id=1793223626021&amp;key=GRP&amp;app=resvlink" target="_blank" rel="noopener">Book in our wedding block</a></div>
          <div><h3>Hotel Windrow</h3><p>In Ellensburg's downtown. Highly walkable. Mention the Phillips/Wykes wedding for a discount.</p><a class="btn sm" href="https://hotelwindrow.com/" target="_blank" rel="noopener">Visit the hotel site</a></div>
          <div><h3>Airbnbs</h3><p>There are plenty in and around Ellensburg if you'd like a kitchen or a group house.</p></div>
          <div><h3>Camping at the Ranch</h3><p>There's room for about 8 tents, in close quarters, in the upper meadow for wedding helpers. Arrive Friday, May 14, between 10am and 3pm to set up before the welcome party, and camp Friday and Saturday nights, heading out sometime Sunday. Please don't plan to arrive Saturday: the Ranch will be busy getting ready for the wedding. Bring your tent, bedding, a headlamp, and a towel, and tell us on your RSVP.</p></div>
        </div>''',
    shot("rain-camp", "Gina and David soaked and laughing in rain jackets at a forest campsite, with a rooftop tent trailer behind them", "p-right"), cls="band-deep top") + f'''

    <div id="getting-here"></div>
''' + split('''        <span class="caps">Getting here</span>
        <h2 class="reveal">Flights</h2>
        <p>Seattle-Tacoma International Airport (SEA) is about a 2.5 hour drive from the venue, and the easiest airport for most people.</p>
        <p>The closest commercial airport to Ellensburg is Yakima Air Terminal (YKM), about 50 minutes south by car. It's a small airport with flights mostly through Seattle, and you'd need a car from there.</p>
        <p>Driving over from Seattle? You can offer or ask for a carpool on your <a href="rsvp.html#carpool">RSVP</a>.</p>
        <h2 class="reveal" style="margin-top:44px">No car? Take the bus</h2>
        <p><b>From Sea-Tac:</b> the <a href="https://airporter.com/shuttle/schedules/yakima-to-sea-tac/" target="_blank" rel="noopener">Bellair Airporter Shuttle</a> runs from the airport to Ellensburg four times a day, about 2.5 hours and roughly $55 each way, with stops at Love's Travel Stop and the CWU Starbucks. It leaves from the Arrivals curb near Door 02 at the south end of baggage claim. Book online at least 24 hours ahead. To make the Friday welcome party at 5pm, take an early-afternoon departure or earlier.</p>
        <p><b>From downtown Seattle:</b> Greyhound and FlixBus each run a few buses a day to Ellensburg, about 2 hours and usually $25 to $45 each way. Book through <a href="https://www.greyhound.com/bus-routes/seattle-wa-ellensburg-wa" target="_blank" rel="noopener">Greyhound</a> or <a href="https://www.flixbus.com/bus-routes/bus-seattle-wa-ellensburg-wa" target="_blank" rel="noopener">FlixBus</a>.</p>
        <p>Once you're in town, a taxi or a friend with a car can get you to your hotel (see the taxi number below).</p>
        <h2 class="reveal" style="margin-top:44px">Driving from Sea-Tac</h2>
        <ol class="steps">
          <li>Leave the airport on <b>WA-518 East</b>, then take <b>I-405 North</b> toward Renton.</li>
          <li>After about 10 miles, take the exit for <b>I-90 East</b> toward Spokane.</li>
          <li>Stay on I-90 East for about 100 miles, over Snoqualmie Pass, to <b>Ellensburg</b>.</li>
        </ol>
        <p>That's about 1 hour 45 minutes to Ellensburg without traffic, and the Ranch is about 25 minutes past town. Friday afternoon traffic leaving Seattle can add a lot of time. Check pass conditions before you go at <a href="https://wsdot.com/travel/real-time/mountainpasses/snoqualmie" target="_blank" rel="noopener">WSDOT</a>.</p>
        <p>While Ellensburg does have Uber and Lyft, drivers are very limited. It's often better to call a taxi. Ellensburg Taxi Service: <a href="tel:+15098998340">509-899-8340</a>.</p>
        <div id="ranch-shuttle" style="margin-top:56px"></div>
        <h2 class="reveal">Getting to the Ranch</h2>
        <p>The canyon has one paved, single-lane road, and cars have to pull over to let each other pass, so we've hired a shuttle. There is no parking directly at the house.</p>
        <ol class="steps">
          <li><b>Hop on the downtown shuttle.</b> It runs from Ellensburg to the top of the Ranch driveway, so you don't have to drive at all. We'll send out the shuttle schedule and signup closer to the date, based on RSVPs.</li>
          <li><b>Or drive to the Ranch Gate.</b> Park there and a shuttle takes you ~9 mins the rest of the way up the canyon.</li>
        </ol>
        <p>Campers will get the address by email. Everyone else will get parking and shuttle details by email closer to the date.</p>''',
    shot("us-tube", "Gina and David taking a selfie on a crowded subway train", "p-right"), cls="top") + f'''

    <div id="things-to-do"></div>
''' + split('''        <h2 class="reveal">Things to do in and around Ellensburg</h2>
        <p>Ellensburg is a small college town with deep cowboy roots. It's home to Central Washington University and the Ellensburg Rodeo, one of the biggest in the country, held every Labor Day weekend. The historic brick downtown is full of old painted murals.</p>
        <h3 class="picks-head">Our favorites</h3>
        <ul class="picks">
          <li><b>Breakfast:</b> Fidelina's Taqueria for breakfast burritos after 11am (closed on Sundays). Or Early Bird. And of course Kittitas Cafe.</li>
          <li><b>Sweet caffeine:</b> Winegar's for an espresso milkshake.</li>
          <li><b>Lunch:</b> On the Hook Fish and Chips food truck (moves around). Or U-Tote-Em, the walk-up burger stand, for a Campus Burger.</li>
          <li><b>Cowboy life:</b> Ranch &amp; Home for boots, hats, tack and feed.</li>
        </ul>
        <h3 class="picks-head">If you have time</h3>
        <ul class="picks">
          <li><b>Farmers market:</b> the Ellensburg Farmers Market runs Saturday mornings, 9am to 1pm, on 4th Avenue downtown. It's open the morning of the wedding.</li>
          <li><b>Fly fishing:</b> Red's Fly Shop in the Yakima River Canyon runs casting lessons and half or full day guided float trips on the Yakima, Washington's only Blue Ribbon trout river. The Canyon River Grill next door is a good lunch stop even if you don't fish.</li>
          <li><b>Scenic drive:</b> Canyon Road (Highway 821) winds south of town through the Yakima River Canyon between basalt cliffs, with wildflowers in spring and lots of hawks and eagles.</li>
        </ul>
        <div class="reply" style="margin-top:clamp(80px, 10vw, 140px)">
          <span class="caps">Kindly reply by</span>
          <h2 class="reveal">April 1, 2027<br><i>because we&rsquo;re April Fools for love</i></h2>
          <div class="btn-row"><a class="btn" href="rsvp.html">RSVP</a></div>
        </div>''',
    shot("utote-horses", "Two riders on horseback ordering at the walk-up window of Williams Campus U-Tote-Em, home of the Campus Burger, in Ellensburg", "p-left"), flip=True, cls="top pin-left")
page("details.html", "Details", details)

# ------------------------------------------------------------------ SHOW
show = opening("Friday, May 14 · 5 to 9pm", "Variety Show<br><i>a call for acts!</i>", '''        <p>Join us in the backyard at Kittitas Cafe for a welcome party with a stage. The party is outdoors and it gets chilly once the sun goes down, so bring a warm layer.</p>
        <ul class="sched">
          <li><time>When</time><span><b>Friday, May 14, 5 to 9pm</b></span></li>
          <li><time>Where</time><span><b>Kittitas Cafe &amp; Backyard</b><span>Outdoors, so bring a layer. Breakfast (for dinner) burritos and lemonade on us. Beer and wine available for purchase. Feel free to potluck anything additional. Loud and playful.</span></span></li>
          <li><time>Sign up</time><span><b>On your RSVP</b><span>Tell us what you're thinking for your act and what A/V you'll need.</span></span></li>
        </ul>
        <div class="btn-row"><a class="btn" href="rsvp.html#talent">Sign up</a></div>''',
    "cafe-stage", "A band playing on the covered stage in the Kittitas Cafe backyard while people watch from the lawn") + f'''    <section class="twoup one">
      {shot("cliff-dance", "Gina striking a dramatic dance pose in a puffy coat while David stands behind her on a grassy clifftop above the sea", "pos-cliff")}
    </section>
''' + split(f'''        <div class="qa">
          <h2>Why are we doing this?</h2>
          <p>Because David thinks you won't participate, and Gina knows you'll prove him wrong! This is a &ldquo;Yes And&rdquo; crowd, right? We're inviting you out to play.</p>
        </div>
        <div class="qa">
          <h2>What kind of acts?</h2>
          <p>Musical performances, comedic monologues, skits, bad juggling, dads telling dad jokes... no real talent required.</p>
          <p>Here's a throwback to my synchronized swimming team at a WeWork talent show. Additional acts included &ldquo;Quickly Naming Dogs I've Never Seen Before&rdquo; and &ldquo;Why All Food is Soup.&rdquo;</p>
          <video class="act-video" controls playsinline preload="none" poster="assets/video/synchro-swim-thumb.jpg" aria-label="Video of a past act: synchronized swimming behind a blue tarp, in green swim caps"><source src="assets/video/synchro-swim.mp4" type="video/mp4"></video>
          <p class="video-note"><i>psst.. Camp JP, I'm counting on you for some throwbacks.</i></p>
        </div>
        <div class="qa">
          <h2>How long do I have?</h2>
          <p>Try to keep things around 5 mins or less.</p>
        </div>
        <div class="qa">
          <h2>Is there A/V available?</h2>
          <p>Yes! We have microphones for sure, but just let us know what you need, and we'll try to make it happen.</p>
        </div>
        <div class="qa">
          <h2>Will you love me forever if I do this?</h2>
          <p>You bet your bottom!</p>
        </div>
        <div class="btn-row"><a class="btn" href="rsvp.html#talent">Sign up</a></div>''',
    shot("us-damn-gina", "David in a Damn Gina! t-shirt and Gina in an Ew, David sweatshirt", "p-right sq"), cls="top")
page("show.html", "Variety Show", show)

# ------------------------------------------------------------------ FAQ
fq = "\n".join(f'          <details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
faq = opening("FAQ", "Good questions", f'''        <div class="faq">
{fq}
        </div>''', "love-wall", "Gina and David on either side of the painted words i love you so much on a mint green wall", "50% 100%", pin=True) + f'''    <div id="registry"></div>
''' + split(f'''        <h2 class="reveal">Registry</h2>
        <p style="margin-top:20px">Your presence is more than enough of a present to us! But for those of you who are stubborn, we have a few suggestions.</p>
        <h3 class="picks-head">Cash funds</h3>
        <p class="picks-note">Venmo <a href="https://venmo.com/u/Gina-Phillips-1" target="_blank" rel="noopener">@Gina-Phillips-1</a> toward any of these.</p>
        <ul class="picks">
          <li><b>Our honeymoon.</b> We will seek: good food and coffee, inspiring art and design, and some active adventure. If you've got ideas or connections, let us know!</li>
          <li><b>Home improvement projects.</b> David bears some grudges against our cabinets, bathrooms, and fireplace.</li>
          <li><b>Printing photos from our wedding</b> and mailing them to you because you are so beautiful and cherished.</li>
        </ul>
        <h3 class="picks-head">A few things we'd love</h3>
        <p class="picks-note">Getting us one of these? Mark it here so nobody doubles up.</p>
        <ul class="picks gifts" id="gifts">
          <li class="gift" data-gift="towels"><span class="gift-text">Because we are serious sauna babes: <b>100% cotton bath towels</b></span></li>
          <li class="gift" data-gift="csa"><span class="gift-text">Because we like to cook and host at home: <b>a Seattle-area fruit and veg CSA share</b></span></li>
          <li class="gift" data-gift="curtains"><span class="gift-text">Because we love a good night's sleep: <b>extra long blackout curtains</b></span></li>
          <li class="gift" data-gift="lamp"><span class="gift-text">To put something designer-ridiculous on here: <b>Green Snoopy Table Lamp</b></span></li>
        </ul>
        <h3 class="picks-head">Adopt us for experiences</h3>
        <p class="picks-note">Invite us to activities you plan or we plan together.</p>
        <ul class="picks">
          <li><b>Comedy shows.</b> Let's put some giggling on the calendar.</li>
          <li><b>Fishing.</b> David's into fly fishing. Gina wants to catch a salmon.</li>
          <li><b>Rally driving.</b> This is on David's bucket list.</li>
          <li><b>40 for 40.</b> Gina has a list of goals to accomplish this year she could use your help with!</li>
        </ul>''',
    shot("pasta-laugh", "David running a pasta cutter along a sheet of ravioli while Gina, in a red mushroom apron, doubles over laughing", "p-right"), cls="band-deep top")
page("faq.html", "FAQ", faq, '\n  <script src="assets/js/config.js"></script>\n  <script src="assets/js/registry.js"></script>')

# ------------------------------------------------------------------ RSVP
form = RSVP_FORM
rsvp = opening("RSVP for your household by April 1, 2027", "Will you join us?", f'''        <div class="rsvp-b">
        {form}
        </div>''', "us-eggs", "Two hard-boiled eggs with doodled faces of David and Gina, about to kiss", pin=True) + GUEST_TEMPLATE
page("rsvp.html", "RSVP", rsvp, '\n  <script src="assets/js/config.js"></script>\n  <script src="assets/js/rsvp.js"></script>')

print("pages written")
