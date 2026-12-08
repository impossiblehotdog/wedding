"""Builds every page of the site (index, venue, details, show, faq, rsvp) from this one file,
so the header, nav, footer and shared pieces stay consistent.

Usage, from the repo root:   python3 tools/build_pages.py
It overwrites the six .html files in the repo root. Edit page copy HERE, not in the .html files,
or your edits will be lost the next time this runs.
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PH = "assets/img/photos/"

NAV = [
    ("index.html", "Home"),
    ("venue.html", "The Ranch"),
    ("details.html", "Details"),
    ("show.html", "Variety Show"),
    ("faq.html", "FAQ"),
    ("rsvp.html", "RSVP"),
]

SEARCH = ('<meta name="claude:search" content="A wedding website for a May weekend at a ranch outside Ellensburg, Washington, '
          'with pages for the venue and its hand-drawn map, the schedule, travel and lodging, a variety show, FAQs, registry and RSVP. '
          'Hand-lettered brush headings on off-white paper with ink line details and canyon landscape photos.">')

def esc(s): return s.replace("&", "&amp;")

def page(fname, title, body, extra_js=""):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == fname else ""
        cls = ' class="nav-rsvp"' if href == "rsvp.html" else ""
        links.append(f'<li><a href="{href}"{cur}{cls}>{esc(label)}</a></li>')
    nav = "\n        ".join(links)
    foot = " ".join(f'<a href="{h}">{esc(l)}</a>' for h, l in NAV[:-1]) + ' <a href="faq.html#registry">Registry</a> <a href="rsvp.html">RSVP</a>'
    search = "\n  " + SEARCH if fname == "index.html" else ""
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <!-- Unlisted: ask search engines not to index the site -->
  <meta name="robots" content="noindex, nofollow">
  <title>{esc(title)} · Gina &amp; David · May 15, 2027</title>{search}
  <meta name="description" content="Gina and David are getting married outside of Ellensburg, Washington on May 15, 2027.">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
  <header class="site-header">
    <div class="wrap">
      <a class="logo" href="index.html">Gina &amp; David</a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
      <ul class="nav" id="nav">
        {nav}
      </ul>
    </div>
  </header>

  <main>
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <img class="tree-mark grow" src="assets/img/lettering/tree.png" alt="" style="filter:invert(1) brightness(.92)">
      <nav>{foot}</nav>
    </div>
  </footer>
  <script src="assets/js/main.js"></script>{extra_js}
</body>
</html>
'''
    open(os.path.join(OUT, fname), "w").write(html)

def photo(name, alt, cap="", cls=""):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure class="print {cls}"><img src="{PH}{name}.jpg" alt="{alt}" loading="lazy">{c}</figure>'

def doodle(label, cls=""):
    return f'<div class="doodle {cls}" role="img" aria-label="Space for a drawing: {label}"><div>{label}<small>drawing to come</small></div></div>'

def ph(label, cls=""):
    return f'<div class="ph {cls}"><div>{label}<small>to come</small></div></div>'

def top(kicker, h1, lede=""):
    l = f'\n        <p class="lede">{lede}</p>' if lede else ""
    return f'''    <section class="page-top">
      <div class="wrap">
        <span class="caps">{kicker}</span>
        <h1><span class="stroke">{h1}</span></h1>{l}
      </div>
    </section>
'''

RSVP_BAND = '''    <section class="band-dusk center">
      <div class="wrap">
        <span class="caps">Kindly reply by</span>
        <h2 style="margin-top:10px">April 1, 2027</h2>
        <p class="script">because we&rsquo;re April Fools for love</p>
        <div class="btn-row"><a class="btn light" href="rsvp.html">RSVP</a></div>
      </div>
    </section>
'''

L = "assets/img/lettering/"
def let(name, alt, cls):
    return f'<img class="{cls}" src="{L}{name}.png" alt="{alt}">'

# ------------------------------------------------------------------ HOME
home = f'''    <section class="hero">
      <img src="{PH}canyon-sunset.jpg" alt="Sagebrush and the Kittitas Valley at sunset, seen from the canyon">
      <div class="hero-text">
        <h1>Gina &amp; David</h1>
        <span class="getting">are getting</span>
        <div class="married"><span class="stroke">Married</span></div>
        <p class="where"><small>Outside of Ellensburg, WA</small>May 15th 2027</p>
        <div class="btn-row" style="justify-content:center"><a class="btn light" href="rsvp.html">RSVP</a><a class="btn ghost light" href="details.html">The details</a></div>
      </div>
    </section>

    <section class="invite" style="padding-bottom:clamp(36px,5vw,64px)">
      <div class="wrap">
        <div class="invite-art">
          {let("names", "Gina and David", "l-names reveal")}
          {let("delighted", "are delighted to invite you to their", "l-delighted reveal")}
          <div class="tree-row">
            {let("tree", "Ink drawing of the ponderosa pine in the Meadow", "l-tree grow")}
            {let("may15", "May 15th", "l-may reveal")}
            {let("y2027", "2027", "l-year reveal")}
          </div>
          {let("wedding", "Wedding", "l-wedding reveal")}
          {let("ceremony", "Ceremony in the Meadow", "l-ceremony reveal")}
          {let("followed", "followed by", "l-followed reveal")}
          {let("ddd", "Dinner! Drinks! Dancing!", "l-ddd reveal")}
          {let("elkhorn", "Elkhorn Ranch", "l-elkhorn reveal")}
        </div>
      </div>
    </section>

    <div class="trio-break">
      <div class="wrap trio">
        {photo("us-canyon", "Gina and David laughing in front of a red canyon wall")}
        {photo("us-glacier", "Gina and David in red jackets and helmets, straddling a crevasse on a glacier", "", "r")}
        {photo("us-kiss", "Black and white photo of Gina kissing David on the cheek")}
      </div>
    </div>

    <section class="band-deep after-trio">
      <div class="wrap">
        <div class="with-doodle" style="margin-bottom:34px">
          {doodle("Freyja", "l")}
          <div class="center"><h2 style="margin:0"><span class="stroke">The weekend</span></h2></div>
          {doodle("ranch dog friend", "r")}
        </div>
        <div class="cols">
          <div class="box reveal">
            <span class="caps">Friday, May 14 · 5 to 9pm</span>
            <h3 style="margin-top:8px">Welcome &amp; Variety Show</h3>
            <p>In the backyard at Kittitas Cafe. A light dinner is provided, dress is dressy casual, and the stage is yours if you want it.</p>
            <a href="show.html">Call for acts</a>
          </div>
          <div class="box reveal">
            <span class="caps">Saturday, May 15 · arrive by 3pm</span>
            <h3 style="margin-top:8px">The Wedding</h3>
            <p>At the Ranch. Snacks and drinks when you arrive, a 4pm ceremony in the Meadow, then dinner, dancing and s'mores at the fire pits.</p>
            <a href="details.html#schedule">Full schedule</a>
          </div>
        </div>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div>{photo("hike-hills", "Gina and David on a hike in the sagebrush hills above the canyon", "", "wide")}</div>
        <div class="reveal">
          <span class="caps">The venue</span>
          <h2 style="margin-top:10px">The Ranch</h2>
          <p class="lede">A private home in a canyon near Ellensburg, about two hours from Seattle.</p>
          <p>We're looking forward to a relaxed and playful weekend in the country with our people!</p>
          <div class="btn-row"><a class="btn" href="venue.html">See the map</a><a class="btn ghost" href="details.html#getting-here">Getting there</a></div>
        </div>
      </div>
    </section>

    <section style="padding-top:0">
      <div class="wrap">
        <div class="strip three wide3">
          {photo("ponderosa", "A tall ponderosa pine in the meadow", "the ceremony tree")}
          {photo("meadow", "Sagebrush and pines in the meadow", "the Meadow")}
          {photo("apples", "Red apples on the tree in the orchard", "The Orchard")}
        </div>
      </div>
    </section>

{RSVP_BAND}'''
page("index.html", "Home", home)

# ------------------------------------------------------------------ VENUE
critters = ["Elk", "Bear", "Deer", "Cougar", "Wolves", "Coyote", "Fishers", "Badgers", "Bobcat", "Wild turkeys", "Owls",
            "Blue racer snakes <small>(not dangerous)</small>", "Horny toads"]
venue = '<div class="band-map">' + top("The Venue", "The Ranch") + f'''    <section style="padding-top:0;padding-bottom:40px">
      <div class="wrap" style="max-width:1320px;padding:0 8px">
        <figure class="map"><img src="assets/img/ranch-map.jpg" alt="Hand-drawn map of the Ranch showing the shuttle stop on Secret Canyon Road, the main house where dinner, drinks and dancing happen, the walk down the Old Ranch Road, the bridge over the creek, the Shed with cocktails and games, the ceremony spot in the Meadow, and camping"></figure>
        <div class="hosts">
          {photo("sara-jeffrey", "Sara and Jeffrey at their kitchen table with a big cheese board", "", "r")}
          <p class="lede">Thank you to our hosts and celebrants Sara and Jeffrey!</p>
        </div>
      </div>
    </section></div>

    <section>
      <div class="wrap split top">
        <div>
          <div class="besties">
            <p class="lede">About 2 hours east of Seattle in a rural area, Sara and Jeffrey's &ldquo;ranch&rdquo; is a special place to us. We've spent a lot of time here over the years, and our dogs have become besties.</p>
            {photo("dogs-pinecones", "Two black and white dogs grinning among pinecones under the pines at the Ranch", "", "r")}
          </div>
          <p>The property is a parcel on Elkhorn Ranch, which is no longer an active cattle ranch but a wilderness preserve shared by about 20 families. Sara and Jeffrey bought the land in 2005, built the house in 2010, and made it their primary residence and happy place in 2019. As long-time environmentalists and hikers, they've made intentional choices about how the home is set up and how the land is taken care of.</p>
        </div>
        <div>
          <h2>How the day moves</h2>
          <ol class="steps">
            <li><b>Shuttle stop.</b> You'll be dropped at the top of the driveway on the main road and walk down the gravel to the house.</li>
            <li><b>By the main house.</b> Snacks and drinks with the couple while everyone arrives.</li>
            <li><b>The walk.</b> We head down the Old Ranch Road together, and cross the bridge over the creek.</li>
            <li><b>The Meadow.</b> Ceremony under the pines at 4pm, then cocktails and games by the Shed.</li>
            <li><b>Back up the hill.</b> Dinner, drinks and dancing next to the house, and s'mores at the fire pits.</li>
          </ol>
          <div class="with-doodle start" style="margin-top:20px">{doodle("the house", "l")}{doodle("stock tank &amp; fire pit", "sm r")}</div>
        </div>
      </div>
    </section>

    <section class="band-deep">
      <div class="wrap">
        <div class="with-doodle">
          {doodle("elk", "l")}
          <div class="center"><h2 style="margin:0">Neighboring Animals</h2></div>
          {doodle("horny toad", "sm r")}
        </div>
        <ul class="critters" style="max-width:760px;margin:28px auto 0">
          {"".join(f"<li>{c}</li>" for c in critters)}
        </ul>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div class="shoe-photo">{photo("grass-track", "A rough two-track path through dry golden grass", "sensible shoe territory")}</div>
        <div>
          <div class="with-doodle start"><h2 style="margin:0">A note on shoes</h2>{doodle("boots", "sm r")}</div>
          <p class="lede" style="margin-top:14px">This is an outdoor wedding. The ground is uneven, unmanicured and gravelly.</p>
          <p>You'll walk from the shuttle stop down a long gravel driveway, and later down a rocky dirt path to the Meadow. Leave your stilettos at home in favor of flats and block heels. Cowboy boots welcome!</p>
          <p class="script">Watch your step for cow patties.</p>
          <p><a href="details.html#dress">See the dress code</a></p>
        </div>
      </div>
    </section>

    <section style="padding-top:0">
      <div class="wrap cols three">
        <div class="box">
          <h3>Weather</h3>
          <p>We're on the eastern side of the state, which means we're in the desert, and we're up high at 2,850 feet. Expect sun and wind in the day and a chill once the sun drops. Bring a warm layer.</p>
        </div>
        <div class="box">
          <h3>Dogs</h3>
          <p>Freyja and her ranch dog friends Gus and Milo will be free-roaming all weekend, so keep an eye out for them.</p>
          <div class="with-doodle start" style="gap:10px;margin-top:14px">{doodle("Freyja", "sm l")}{doodle("Gus", "sm")}{doodle("Milo", "sm r")}</div>
        </div>
        <div class="box">
          <h3>Wifi &amp; signal</h3>
          <p>There's wifi near the house, though it may be spotty. There is no wifi, no power and no cell service in the Meadow.</p>
        </div>
      </div>
    </section>
'''
page("venue.html", "The Ranch", venue)

# ------------------------------------------------------------------ DETAILS
details = f'''    <section id="schedule" class="photo-band pines" style="background-image:url('assets/img/photos/dog-house-pines.jpg')">
      <div class="wrap narrow">
        <div class="center band-title">
          <span class="caps">Schedule, travel &amp; where to stay</span>
          <h1><span class="stroke">Details</span></h1>
          <nav class="jump" aria-label="On this page">
            <a href="#schedule-days">Schedule</a><a href="#dress">Dress code</a><a href="#stay">Where to stay</a><a href="#getting-here">Getting here</a><a href="#pack">What to bring</a>
          </nav>
        </div>
        <div class="day" id="schedule-days">
          <div class="day-head"><h2>Friday, May 14</h2><span>Kittitas Cafe &amp; Backyard · dressy casual</span></div>
          <ul class="sched">
            <li><time>5 to 9pm</time><span><b>Welcome &amp; Variety Show</b><span>A light dinner is provided. Park on the street. <a href="show.html">Sign up to perform.</a></span></span></li>
          </ul>
        </div>

        <div class="day" style="margin-bottom:0">
          <div class="day-head"><h2>Saturday, May 15</h2><span>The Ranch · ranch dressy, sensible shoes</span></div>
          <ul class="sched">
            <li><time>By 3pm</time><span><b>Arrive at the Ranch</b><span>Snacks and drinks provided.</span></span></li>
            <li><time>3-ish</time><span><b>Walk down to the Meadow</b><span>A rocky dirt path, taken at a stroll.</span></span></li>
            <li><time>4pm</time><span><b>Meadow Ceremony</b><span>It could be windy, so bring something warm.</span></span></li>
            <li><time>5pm</time><span><b>Cocktail Hour</b><span>Cocktails and games by the Shed.</span></span></li>
            <li><time>6:30pm</time><span><b>Dinner</b><span>Under the tent by the house.</span></span></li>
            <li><time>8pm</time><span><b>Dancing</b></span></li>
            <li><time>11pm</time><span><b>Quiet Hours</b><span>S'mores at the fire pits.</span></span></li>
          </ul>
          <p style="margin-top:20px"><span class="todo">Shuttle pickup and return times to come.</span></p>
        </div>
      </div>
    </section>

    <section id="dress" class="band-deep">
      <div class="wrap split">
        <div>
          <span class="caps">What to wear</span>
          <h2 style="margin-top:10px"><span class="stroke">Dress code</span></h2>
          <p class="lede"><b>Friday:</b> dressy casual. <b>Saturday:</b> ranch dressy, sensible shoes.</p>
          <p>Think dresses and jumpsuits, slacks and blazers, or suits if you insist. Bring a layer for the evening and shoes that can handle gravel, grass, and a dirt path. Cowboy boots welcome!</p>
        </div>
        <div class="with-doodle">{doodle("dress &amp; boots", "l")}{doodle("jumpsuit", "sm")}{doodle("slacks &amp; a blazer", "r")}</div>
      </div>
    </section>

    <section id="stay">
      <div class="wrap">
        <div class="with-doodle">
          {doodle("tent", "sm l")}
          <div class="center"><span class="caps">Accommodations</span><h2 style="margin:10px 0 0">Where to stay</h2></div>
          {doodle("hotel pool", "sm r")}
        </div>
        <div class="cols four" style="margin-top:36px">
          <div><h3>TownePlace Suites</h3><p>By Marriott, in Ellensburg, though not in the walkable downtown area. Newly constructed with a gym and a pool.</p><p><a href="https://www.marriott.com/en-us/hotels/ykmts-towneplace-suites-ellensburg/overview/" target="_blank" rel="noopener">Visit the hotel site</a></p></div>
          <div><h3>Hotel Windrow</h3><p>In Ellensburg's downtown. Highly walkable.</p><p><a href="https://hotelwindrow.com/" target="_blank" rel="noopener">Visit the hotel site</a></p></div>
          <div><h3>Airbnbs</h3><p>There are plenty in and around Ellensburg if you'd like a kitchen or a group house.</p></div>
          <div><h3>Camping at the Ranch</h3><p>There's room for about 8 tents, in close quarters, in the upper meadow for wedding helpers. Bring your tent, bedding, a headlamp, and a towel, and tell us on your RSVP.</p></div>
        </div>
      </div>
    </section>

    <section id="getting-here" class="band-deep">
      <div class="wrap split top">
        <div>
          <h2>Flights</h2>
          <p>Seattle-Tacoma International Airport (SEA) is about a 2.5 hour drive from the venue, and the easiest airport for most people.</p>
          <p>The closest commercial airport to Ellensburg is Yakima Air Terminal (YKM), about 50 minutes south by car. Pangborn Memorial in Wenatchee (EAT) is about an hour and 40 minutes away. Both are small airports with flights mostly through Seattle, and you'd need a car from either one.</p>
          <p>Driving over from Seattle? You can offer or ask for a carpool on your <a href="rsvp.html#carpool">RSVP</a>.</p>
          <h2 style="margin-top:36px">Driving from Sea-Tac</h2>
          <ol class="steps">
            <li>Leave the airport on <b>WA-518 East</b>, then take <b>I-405 North</b> toward Renton.</li>
            <li>After about 10 miles, take the exit for <b>I-90 East</b> toward Spokane.</li>
            <li>Stay on I-90 East for about 100 miles, over Snoqualmie Pass, to <b>Ellensburg</b>.</li>
          </ol>
          <p>That's about 1 hour 45 minutes to Ellensburg without traffic, and the Ranch is about 25 minutes past town. Friday afternoon traffic leaving Seattle can add a lot of time. Check pass conditions before you go at <a href="https://wsdot.com/travel/real-time/mountainpasses/snoqualmie" target="_blank" rel="noopener">WSDOT</a>.</p>
          <p>While Ellensburg does have Uber and Lyft, drivers are very limited. It's often better to call a taxi. Ellensburg Taxi Service: <a href="tel:+15098998340">509-899-8340</a>.</p>
        </div>
        <div>
          <div class="with-doodle start"><h2 style="margin:0">Getting to the Ranch</h2>{doodle("the shuttle", "sm r")}</div>
          <p style="margin-top:14px">The canyon has one paved, single-lane road, and cars have to pull over to let each other pass, so we've hired a shuttle. There is no parking directly at the house.</p>
          <ol class="steps">
            <li><b>Hop on the downtown shuttle.</b> It runs from Ellensburg to the top of the Ranch driveway, so you don't have to drive at all. You'll need to sign up for a specific shuttle time. <span class="todo">Stops, times and sign-up</span></li>
            <li><b>Or drive to the Ranch Gate.</b> Park there and a shuttle takes you the rest of the way up the canyon.</li>
          </ol>
          <p>We'll email the exact address and gate details to everyone who RSVPs.</p>
          <div style="max-width:340px;margin-top:26px">{photo("us-tube", "Gina and David taking a selfie on a crowded subway train", "", "r")}</div>
        </div>
      </div>
    </section>

    <section id="pack" class="band-pine">
      <div class="wrap split">
        <div>
          <span class="caps" style="color:#cfc9b8">Pack list</span>
          <h2 style="margin-top:10px">What to bring</h2>
          <ol class="steps">
            <li><b>Comfortable, sensible shoes.</b> We'll be on grass, dirt and gravel most of the time.</li>
            <li><b>A jacket and rain gear.</b> There's still a chance of rain, and it gets chilly with the wind in the evening.</li>
            <li><b>A flashlight or headlamp.</b> The paths aren't lit after dark.</li>
            <li><b>Sun protection.</b> It's high desert and there isn't much shade.</li>
          </ol>
        </div>
        <div style="max-width:420px;justify-self:center">{photo("snow-laughing", "Gina and David laughing in winter hats under snowy pines", "bring a layer")}</div>
      </div>
    </section>

    <section>
      <div class="wrap narrow center">
        <h2>Things to do in and around Ellensburg</h2>
        <p><span class="todo">Your recommendations go here.</span></p>
      </div>
    </section>

{RSVP_BAND}'''
page("details.html", "Details", details)

# ------------------------------------------------------------------ SHOW
show = top("Friday, May 14 · 5 to 9pm", "Variety Show", "A call for acts! Join us in the backyard at Kittitas Cafe for a welcome party with a stage.") + f'''    <section style="padding-top:16px">
      <div class="wrap">
        <div class="strip three">
          {photo("cafe-stage", "A band playing on the covered stage in the Kittitas Cafe backyard while people watch from the lawn", "", "square")}
          {photo("cafe-band", "Musicians playing guitar and saxophone under string lights and a disco ball", "", "square")}
          {photo("cafe-dancing", "Two people dancing on the lawn in front of the stage", "", "square")}
        </div>
      </div>
    </section>

    <section style="padding-top:0">
      <div class="wrap narrow">
        <div class="qa">
          <div class="qa-photo">
            <div>
              <h2>Why are we doing this?</h2>
              <p class="lede">Because David thinks you won't participate, and Gina knows you'll prove him wrong! This is a &ldquo;Yes And&rdquo; crowd, right?</p>
            </div>
            {photo("us-damn-gina", "David in a Damn Gina! t-shirt and Gina in an Ew, David sweatshirt", "", "r")}
          </div>
        </div>
        <div class="qa">
          <h2>What kind of acts?</h2>
          <p class="lede">Musical performances, comedic monologues, skits, bad juggling... no real talent required.</p>
          <p class="caps" style="margin:26px 0 12px">Examples</p>
          <div class="ph wide video-slot"><div>video: examples of acts<small>to come</small></div></div>
        </div>
        <div class="qa">
          <h2>How long do I have?</h2>
          <p class="lede">Try to keep things around 5 mins or less to start.</p>
        </div>
        <div class="qa">
          <h2>Is there A/V available?</h2>
          <p class="lede">Yes! We even went so far as to hire an A/V guy! Just let us know what you need, and we'll try to make it happen.</p>
        </div>
        <div class="qa">
          <h2>Will you love me forever if I do this?</h2>
          <div class="with-doodle start">{doodle("Freyja saying yes")}</div>
        </div>
      </div>
    </section>

    <section class="band-deep">
      <div class="wrap narrow">
        <ul class="sched">
          <li><time>When</time><span><b>Friday, May 14, 5 to 9pm</b></span></li>
          <li><time>Where</time><span><b>Kittitas Cafe &amp; Backyard</b><span>Light dinner provided. Dressy casual.</span></span></li>
          <li><time>Sign up</time><span><b>On your RSVP</b><span>Tell us what you're thinking for your act and what A/V you'll need.</span></span></li>
        </ul>
        <div class="btn-row center" style="justify-content:center"><a class="btn" href="rsvp.html#talent">Sign up</a></div>
      </div>
    </section>
'''
page("show.html", "Variety Show", show)

# ------------------------------------------------------------------ FAQ
faqs = [
    ("Are kids welcome?", "Yes! They should be included in your invite or as a +1. Reminder that you will need to catch the shuttle to get back to your car/lodging."),
    ("Are dogs welcome?", "If we don't already know that Freyja is friends with your dog, please leave your pets at home. Freyja, Gus and Milo will be freely roaming the Ranch all weekend."),
    ("What should I wear?", "Friday is dressy casual. Saturday is ranch dressy with sensible shoes: think garden cocktail attire like dresses and jumpsuits, slacks and blazers or suits. Bolos and cowboy boots welcome. Bring a layer in case it's windy or chilly. See the <a href='details.html#dress'>dress code</a>."),
    ("What kind of shoes should I wear?", "Sensible shoes. No heels. We're walking on rocky ground, gravel and unmanicured grass."),
    ("What will the weather be like?", "TBD, but hopefully sunny and dry! We'll update as the date gets closer. Ellensburg has a desert climate and can get windy, so bring a warmer layer. We chose this month because the creek is running, we're clear of wildfire season, and the wildflowers will be in bloom."),
    ("Where should I park?", "For Friday, you can park on the street. For Saturday, you can park at the Ranch Gate, or just take the shuttle so you don't have to drive at all. The shuttle will pick up from the TownePlace Suites and from the Windrow. Times to be published based on signups."),
    ("Is the wedding indoors or outdoors?", "Our ceremony and reception will be outdoors, but there will be a tent in case of rain. Meals will be under the tent."),
    ("I'm camping. What should I bring?", "Bring your tent, bedding, a headlamp and a towel. You'll have access to outdoor (rented) bathrooms and the outdoor shower (bring your swimsuit)."),
    ("When is the RSVP deadline?", "April 1, 2027, because we're April Fools for love. But the earlier the better."),
    ("Can I change my RSVP?", "Yes. Your confirmation email has a link that opens your RSVP so you can update it. If you've lost it, the <a href='rsvp.html'>RSVP page</a> can send it again."),
    ("Is there a gift registry?", "Your presence is more than enough of a present to us! But for those of you who are stubborn, we have a couple of suggestions in the <a href='#registry'>Registry</a> below."),
    ("How do I find a carpool?", "Use the carpool section of the <a href='rsvp.html#carpool'>RSVP</a>. Drivers with open seats and people who'd like a ride both tell us there, and we'll connect you."),
    ("Is there wifi at the venue?", "Yes, but only near the house, and it may be spotty. There is no wifi, no power and no cell service in the Meadow."),
    ("What kinds of acts are good for the variety show?", "Musical performances, comedic monologues, skits, bad juggling... no real talent required. Try to keep it around 5 minutes or less. More on the <a href='show.html'>Variety Show</a> page."),
    ("Is there A/V for the variety show?", "Yes! We even went so far as to hire an A/V guy! Just let us know what you need on your RSVP, and we'll try to make it happen."),
]
fq = "\n".join(f'        <details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
faq = top("FAQ", "Good Questions") + f'''    <section style="padding-top:16px">
      <div class="wrap narrow faq">
{fq}
      </div>
    </section>

    <section id="registry" class="band-deep">
      <div class="wrap narrow center">
        <div class="with-doodle">{doodle("a present, badly wrapped", "sm l")}<h2 style="margin:0"><span class="stroke">Registry</span></h2>{doodle("Gus", "sm r")}</div>
        <p class="lede" style="margin-top:20px">Your presence is more than enough of a present to us! But for those of you who are stubborn, we have a couple of suggestions.</p>
        <div style="max-width:250px;margin:30px auto 0">{photo("us-korea", "Gina and David in a Korean bathhouse, Gina in a towel hat blowing a kiss")}</div>
        <div class="cols" style="margin-top:28px">
          <div class="box">
            <h3>Honeymoon Fund</h3>
            <p>Venmo <a href="https://venmo.com/u/Gina-Phillips-1" target="_blank" rel="noopener">@Gina-Phillips-1</a></p>
          </div>
          <div class="box">
            <h3>Home Improvement Fund</h3>
            <p>Venmo <a href="https://venmo.com/u/Gina-Phillips-1" target="_blank" rel="noopener">@Gina-Phillips-1</a></p>
          </div>
        </div>
        <p class="caps" style="margin:48px 0 18px">A few things we'd love</p>
        <div class="cols three registry-items">
          {"".join(f'''<div class="item">{ph("photo: item " + str(i), "square")}<h3>Item name</h3><p><span class="todo">Short note and where to buy</span></p></div>''' for i in (1, 2, 3))}
        </div>
      </div>
    </section>
'''
page("faq.html", "FAQ", faq)

# ------------------------------------------------------------------ RSVP
rsvp = top("RSVP", "Will you join us?", "One form per household. Please reply by April 1, 2027.") + f'''    <section style="padding-top:16px">
      <div class="wrap">
        <div style="max-width:220px;margin:0 auto 40px">{photo("us-eggs", "Two hard-boiled eggs with doodled faces of David and Gina, about to kiss", "", "r")}</div>
        <div class="form-card">
          <div class="box hidden" id="editing-note" style="margin-bottom:36px">
            <h3>Welcome back</h3>
            <p>This is the RSVP you sent<span id="editing-when"></span>. Change anything you like and send it again. Your new answers replace the old ones.</p>
          </div>

          <details class="lookup" id="lookup">
            <summary>Already replied and want to change something?</summary>
            <p>Your confirmation email has a personal link that opens your RSVP. If you can't find it, enter the email you used and we'll send the link again.</p>
            <form id="lookup-form" class="row" style="align-items:end" novalidate>
              <div><label for="lookup-email">Email</label><input type="email" id="lookup-email" autocomplete="email"></div>
              <div><button class="btn ghost" type="submit">Email me my link</button></div>
            </form>
            <p class="form-status" id="lookup-status" role="status"></p>
          </details>
        </div>

        <form class="form-card" id="rsvp-form" novalidate>
          <fieldset>
            <legend>Who's joining?</legend>
            <p class="field-help">Add everyone you're replying for, and mark which days each person will be there.</p>
            <div id="guests"></div>
            <button type="button" class="btn ghost" id="add-guest">+ Add another person</button>
          </fieldset>

          <fieldset>
            <legend>How do we reach you?</legend>
            <div class="row">
              <div><label for="name_check">Your name</label><input type="text" id="name_check" name="submitted_by" required autocomplete="name"></div>
              <div><label for="email">Email</label><input type="email" id="email" name="email" required autocomplete="email"></div>
            </div>
            <div class="row one"><div><label for="phone">Phone, for day-of shuttle texts</label><input type="tel" id="phone" name="phone" autocomplete="tel"></div></div>
          </fieldset>

          <fieldset>
            <legend>Where will you be staying?</legend>
            <div class="pills">
              <label class="pill"><input type="radio" name="lodging" value="TownePlace Suites"><span>TownePlace Suites</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Hotel Windrow"><span>Hotel Windrow</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Airbnb"><span>An Airbnb</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Camping at the Ranch"><span>Camping at the Ranch (wedding helpers)</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Home or elsewhere"><span>Home or elsewhere</span></label>
              <label class="pill"><input type="radio" name="lodging" value="Not sure yet"><span>Not sure yet</span></label>
            </div>
          </fieldset>

          <fieldset>
            <legend>How will you get to the Ranch?</legend>
            <div class="pills">
              <label class="pill"><input type="radio" name="transport" value="Downtown shuttle"><span>Hopping on the downtown shuttle</span></label>
              <label class="pill"><input type="radio" name="transport" value="Driving to the Ranch Gate"><span>Driving to the Ranch Gate</span></label>
              <label class="pill"><input type="radio" name="transport" value="Not sure yet"><span>Not sure yet</span></label>
            </div>
            <div class="with-doodle start" style="margin-top:20px">
              {doodle("the shuttle", "sm l")}
              <p style="margin:0"><b>Heads up:</b> if you're riding the shuttle, you'll need to sign up for a specific shuttle time. <span class="todo">How and when the sign-up opens</span></p>
            </div>
          </fieldset>

          <fieldset id="carpool">
            <legend>Carpooling from Seattle?</legend>
            <p class="field-help">Optional. If you're driving over and have room, or hoping for a ride, tell us here and we'll connect drivers and riders.</p>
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
              <label class="pill"><input type="radio" name="talent" value="Maybe"><span>Maybe</span></label>
              <label class="pill"><input type="radio" name="talent" value="No" checked><span>I'll cheer</span></label>
            </div>
            <div id="talent-details" class="hidden">
              <div class="row one"><div><label for="act_people">Who's performing?</label><input type="text" id="act_people" name="act_people"></div></div>
              <div class="row one"><div><label for="act_desc">Tell us about it</label><textarea id="act_desc" name="act_desc"></textarea></div></div>
              <div class="row one"><div><label for="av_needs">What A/V do you need?</label><textarea id="av_needs" name="av_needs" placeholder="Microphone, speaker for a phone or laptop, instrument input, a screen, nothing at all..."></textarea></div></div>
            </div>
          </fieldset>

          <fieldset>
            <legend>Anything else?</legend>
            <div class="row one"><div><label for="notes">Notes for us</label><textarea id="notes" name="notes"></textarea></div></div>
          </fieldset>

          <button class="btn" type="submit" id="rsvp-submit">Send RSVP</button>
          <p class="form-status" id="form-status" role="status"></p>
        </form>

        <div class="form-card center hidden" id="rsvp-thanks">
          <div class="with-doodle" style="margin-bottom:10px">{doodle("Freyja", "sm l")}{doodle("ranch dog friend", "sm r")}</div>
          <p class="script">yeehaw!</p>
          <h2>Thank you</h2>
          <p class="lede" id="thanks-note">We got your RSVP.</p>
          <div class="btn-row"><a class="btn" href="details.html">See the details</a><a class="btn ghost" href="rsvp.html">Change my RSVP</a></div>
        </div>
      </div>
    </section>

    <template id="guest-template">
      <div class="guest">
        <div class="guest-head"><h4>Guest</h4><button type="button" class="remove-guest">Remove</button></div>
        <div class="row">
          <div><label>Full name</label><input type="text" data-field="name" required></div>
          <div><label>Dietary needs</label><input type="text" data-field="dietary"></div>
        </div>
        <div class="pills">
          <label class="pill"><input type="checkbox" data-event="friday"><span>Friday variety show</span></label>
          <label class="pill"><input type="checkbox" data-event="saturday"><span>Saturday wedding</span></label>
          <label class="pill"><input type="checkbox" data-event="none"><span>Can't make it</span></label>
        </div>
      </div>
    </template>
'''
page("rsvp.html", "RSVP", rsvp, '\n  <script src="assets/js/config.js"></script>\n  <script src="assets/js/rsvp.js"></script>')
print("pages written")
