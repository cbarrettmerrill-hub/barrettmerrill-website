"""Generates the static pages for barrettmerrill.com into the site folder."""
import html, sys, pathlib

OUT = pathlib.Path(sys.argv[1])

CDN = "https://images.squarespace-cdn.com/content/v1/68d97e0beb41724752bdf1dd/"
IMG = {
    "laughing": "/images/barrett-laughing.webp",
    "headshot": "/images/barrett-headshot.webp",
    "book": "/images/sacred-gatherings-book.webp",
    "chalk": "/images/sidewalk-chalk.webp",
    "shabbat": "/images/shabbat-guide.webp",
    "planning": "/images/proximity-planning.webp",
    "steps": "/images/15-steps.webp",
    "apest": "/images/apest-assessment.webp",
    "ruleoflife": "/images/rule-of-life-grid.webp",
    "porch": "/images/porch-neighbors.webp",
}
AMAZON = "https://www.amazon.com/dp/B0HFVQP8NF"
SUBSTACK = "https://livingwholly.substack.com"
PROX = "https://liveproximate.com"

NAV = [
    ("about", "About"),
    ("sacred-gatherings", "Sacred Gatherings"),
    ("featured", "Writing"),
    ("speaking", "Speaking"),
    ("favorites", "Favorites"),
    ("free-stuff", "Free Stuff"),
    ("contact", "Contact"),
]
TAGLINE = "Writing about the good, beautiful, and true."


def page(slug, title, desc, body, extra_js=""):
    links = "\n".join(
        f'        <li><a href="/{s}"{" aria-current=\"page\"" if s == slug else ""}>{n}</a></li>'
        for s, n in NAV
    )
    full_title = "Barrett Merrill | Author + Speaker" if slug == "index" else f"{title} | Barrett Merrill"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://barrettmerrill.com/{'' if slug == 'index' else slug}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Gloock&family=Jost:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <div class="stripe" aria-hidden="true"></div>
  <header class="site-header">
    <nav class="wrap nav" aria-label="Main">
      <a class="brand" href="/">Barrett Merrill</a>
      <button class="menu-toggle" aria-expanded="false" aria-controls="nav-links">Menu</button>
      <ul class="nav-links" id="nav-links">
{links}
        <li><a class="btn" href="{SUBSTACK}" target="_blank" rel="noopener">Subscribe</a></li>
      </ul>
    </nav>
  </header>

  <main>
{body}
  </main>

  <footer class="site-footer">
    <div class="wrap foot">
      <div>
        <a class="brand" href="/">Barrett Merrill</a>
        <p>{TAGLINE}</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="/about">About</a></li>
          <li><a href="/sacred-gatherings">Sacred Gatherings</a></li>
          <li><a href="/featured">Writing</a></li>
          <li><a href="/favorites">Favorites</a></li>
        </ul>
      </div>
      <div>
        <h4>Connect</h4>
        <ul>
          <li><a href="/contact">Contact</a></li>
          <li><a href="/speaking">Book Barrett to speak</a></li>
          <li><a href="{SUBSTACK}" target="_blank" rel="noopener">Wholly on Substack</a></li>
          <li><a href="{PROX}" target="_blank" rel="noopener">Proximate Communities</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap foot-bottom">&copy; <span id="yr">2026</span> Barrett Merrill</div>
  </footer>
  <div class="stripe" aria-hidden="true"></div>

  <script>
    const t = document.querySelector(".menu-toggle"), l = document.getElementById("nav-links");
    t.addEventListener("click", () => {{ const o = l.classList.toggle("open"); t.setAttribute("aria-expanded", o); }});
    document.getElementById("yr").textContent = new Date().getFullYear();
  </script>{extra_js}
</body>
</html>
"""


def newsletter(cls="alt"):
    return f"""    <section class="{cls} newsletter">
      <div class="wrap narrow">
        <p class="label">Wholly, the newsletter</p>
        <h2>Read things I write</h2>
        <p class="lede" style="margin-top:16px">Essays on faith, neighborliness, the brain, and the long, slow work of living near your people. Free, in your inbox.</p>
        <iframe class="substack-frame" src="{SUBSTACK}/embed" title="Subscribe to Wholly on Substack" scrolling="no" loading="lazy"></iframe>
      </div>
    </section>"""


# ------------------------------------------------------------------ HOME
home = f"""    <section class="hero">
      <div class="wrap split">
        <div>
          <p class="label">Author + speaker</p>
          <h1>Finding the sacred in <em>ordinary</em> gatherings.</h1>
          <p class="lede">I write and speak about theology, church history, neuroscience, and the beauty of living close to your neighbors.</p>
          <div class="actions">
            <a class="btn" href="/sacred-gatherings">Get the book</a>
            <a class="btn ghost" href="/contact">Let's connect</a>
          </div>
        </div>
        <div class="photo portrait"><img src="{IMG['laughing']}" alt="Barrett Merrill laughing, wearing a ball cap" width="1020" height="1360"></div>
      </div>
    </section>

    <div class="wrap"><div class="photo band"><img src="{IMG['chalk']}" alt="Barrett and his son drawing with sidewalk chalk" width="2000" height="1328" loading="lazy"></div></div>

    <section class="dark">
      <div class="wrap split">
        <div><div class="book-shot"><img src="{IMG['book']}" alt="Sacred Gatherings hardcover on a coffee table" width="1448" height="1086" loading="lazy"></div></div>
        <div>
          <p class="label">Out now</p>
          <h2>Sacred Gatherings</h2>
          <p class="lede" style="margin-top:14px">Finding Rabbi Jesus in the Feasts and Festivals. An approachable, illustrated guide to the holidays that shaped Jesus' life, and how to celebrate them around your own table.</p>
          <blockquote class="quote">&ldquo;This book is a wise, well-researched, and accessible introduction to the biblical feasts.&rdquo;<cite>Blaine Eldredge, author of <i>The Paradise King</i></cite></blockquote>
          <a class="btn" style="background:var(--cream);color:var(--ink);border-color:var(--cream)" href="{AMAZON}" target="_blank" rel="noopener">Order on Amazon</a>
          <a class="text-link" style="color:var(--gold);margin-left:18px" href="/sacred-gatherings">More about the book</a>
        </div>
      </div>
    </section>

    <section>
      <div class="wrap split reverse">
        <div>
          <p class="label">Meet Barrett</p>
          <h2>Writer, connector, neighbor.</h2>
          <p class="lede" style="margin-top:18px">I'm drawn to the places where faith, history, and the brain meet everyday life, and to the question of what it looks like to actually share life with the people around you.</p>
          <p class="muted" style="margin-top:16px">I live in Atlanta with my wife and our two sons.</p>
          <p style="margin-top:26px"><a class="text-link" href="/about">Read my story</a></p>
        </div>
        <div class="photo wide"><img src="{IMG['headshot']}" alt="Portrait of Barrett Merrill" width="1600" height="1063" loading="lazy"></div>
      </div>
    </section>

    <section class="alt">
      <div class="wrap">
        <p class="label">Work together</p>
        <h2>Three ways to connect</h2>
        <div class="cards">
          <div class="card">
            <p class="num">01</p>
            <h3>Writing</h3>
            <p>Guest posts, essays, and co-authored projects on faith, community, and formation.</p>
            <a class="text-link" href="/contact?topic=writing">Ask about writing</a>
          </div>
          <div class="card">
            <p class="num">02</p>
            <h3>Speaking</h3>
            <p>Keynotes, panels, podcasts, and breakout sessions that leave people with something to practice.</p>
            <a class="text-link" href="/speaking">See speaking topics</a>
          </div>
          <div class="card">
            <p class="num">03</p>
            <h3>Coaching</h3>
            <p>Helping teams communicate clearly and get on the same page about where they're headed.</p>
            <a class="text-link" href="/contact?topic=coaching">Ask about coaching</a>
          </div>
        </div>
      </div>
    </section>

{newsletter("")}"""

# ------------------------------------------------------------------ ABOUT
about = f"""    <section class="page-head">
      <div class="wrap split">
        <div>
          <p class="label">About</p>
          <h1>Meet Barrett</h1>
          <p class="lede">Writer, speaker, and marketing lead with a soft spot for theology, church history, neuroscience, and intentional community.</p>
        </div>
        <div class="photo portrait"><img src="{IMG['laughing']}" alt="Barrett Merrill" width="1020" height="1360"></div>
      </div>
    </section>

    <section class="alt">
      <div class="wrap narrow">
        <p>I studied economics at Samford University, then spent several years living in intentional community in inner-city Birmingham. Those years changed how I read Scripture, how I think about the church, and what I believe a good life looks like.</p>
        <p>Today I lead marketing at a mental health software company, and I write and speak on the side about faith, formation, and the practice of neighborliness. My first book, <a class="text-link" href="/sacred-gatherings"><i>Sacred Gatherings</i></a>, is a guide to the biblical feasts and festivals and how to celebrate them in community.</p>
        <div class="photo wide" style="margin:40px 0"><img src="{IMG['chalk']}" alt="Barrett and his son drawing with sidewalk chalk" width="2000" height="1328" loading="lazy"></div>
        <p>My wife and I live with our two sons in a refugee resettlement neighborhood in East Atlanta, where we're learning, slowly and imperfectly, what it means to live near our people.</p>
      </div>
    </section>

    <section>
      <div class="wrap">
        <p class="label">Work together</p>
        <h2>How I can help</h2>
        <div class="cards">
          <div class="card"><h3>Writing</h3><p>Guest posts, essays, and co-authoring on faith, community, and formation.</p><a class="text-link" href="/contact?topic=writing">Get in touch</a></div>
          <div class="card"><h3>Speaking</h3><p>Keynotes, panels, podcasts, and workshops for churches, conferences, and teams.</p><a class="text-link" href="/speaking">Speaking topics</a></div>
          <div class="card"><h3>Coaching</h3><p>Team communication and shared vision, including 5 Voices coaching groups.</p><a class="text-link" href="/contact?topic=coaching">Get in touch</a></div>
        </div>
      </div>
    </section>

{newsletter()}"""

# ------------------------------------------------------------------ BOOK
book = f"""    <section class="page-head">
      <div class="wrap split">
        <div><div class="book-shot"><img src="{IMG['book']}" alt="Sacred Gatherings hardcover on a coffee table" width="1448" height="1086"></div></div>
        <div>
          <p class="label">The book</p>
          <h1>Sacred Gatherings</h1>
          <p class="lede">Finding Rabbi Jesus in the Feasts and Festivals</p>
          <p class="muted" style="margin-top:6px">An approachable, liturgical guide &middot; Illustrated by Jenny Kafer &amp; Adele Fogle</p>
          <blockquote class="quote">&ldquo;This book is a wise, well-researched, and accessible introduction to the biblical feasts.&rdquo;<cite>Blaine Eldredge, author of <i>The Paradise King</i> and co-host of the And Sons podcast</cite></blockquote>
          <a class="btn" href="{AMAZON}" target="_blank" rel="noopener">Order on Amazon</a>
        </div>
      </div>
    </section>

    <section class="alt">
      <div class="wrap narrow">
        <h2>Why don't Christians celebrate the feasts Jesus kept?</h2>
        <p style="margin-top:24px">Have you ever wondered why most Christians don't seem to engage with the various feasts and festivals laid out in Scripture? Or how to even start the process of incorporating these ancient traditions in your family and church?</p>
        <p>In <i>Sacred Gatherings</i>, Barrett Merrill invites readers into the rich rhythms, practices, and sacred celebrations that shaped the life of Jesus and the people of God throughout Scripture. Blending historical context, biblical reflection, practical guidance, and thoughtful illustration, this approachable liturgical guide explores holidays such as Shabbat, Passover, Shavuot, Yom Kippur, Sukkot, and many more through the lens of Rabbi Jesus and the story of God's people.</p>
        <p>Designed as both a teaching resource and a visually engaging coffee-table style book, <i>Sacred Gatherings</i> helps modern individuals, families, and communities rediscover ancient practices in accessible and meaningful ways. Whether hosting a Sabbath meal, learning the story behind Passover, or exploring the deeper rhythms woven throughout Scripture, readers are invited not simply to study these traditions, but to experience them around the table and within community.</p>
        <ul class="tags">
          <li>Shabbat</li><li>Passover</li><li>Shavuot</li><li>Yom Kippur</li><li>Sukkot</li><li>and more</li>
        </ul>
      </div>
    </section>

    <section>
      <div class="wrap split">
        <div>
          <p class="label">Who it's for</p>
          <h2>For readers interested in</h2>
          <ul class="check-list">
            <li>The Jewish roots of Christianity</li>
            <li>Biblical feasts and festivals</li>
            <li>Sabbath practices and sacred rhythms</li>
            <li>Liturgical and communal spirituality</li>
            <li>Rabbi Jesus and first-century context</li>
            <li>Faith formation through intentional gathering</li>
          </ul>
          <a class="btn" href="{AMAZON}" target="_blank" rel="noopener">Order on Amazon</a>
        </div>
        <div class="card">
          <p class="label">Start this week</p>
          <h3>Free Shabbat dinner guide</h3>
          <p>A simple, family-friendly liturgy for your first Shabbat meal. A good taste of what the book walks you through.</p>
          <a class="text-link" href="/free-stuff#shabbat">Get the guide</a>
        </div>
      </div>
    </section>

    <section class="dark tight">
      <div class="wrap" style="text-align:center">
        <h2>Bring Sacred Gatherings to your church or group</h2>
        <p class="lede" style="margin:16px auto 28px">I lead feast gatherings and teaching sessions for churches, small groups, and conferences.</p>
        <a class="btn" style="background:var(--cream);color:var(--ink);border-color:var(--cream)" href="/contact?topic=speaking">Invite Barrett</a>
      </div>
    </section>"""

# ------------------------------------------------------------------ FEATURED
ARTICLES = [
    ("What If We All Lived Next Door?", "The Remarkable Ordinary", "https://theremarkableordinary.substack.com/p/what-if-we-all-lived-next-door"),
    ("So&hellip; Want to Live Among the Poor?", "Wholly", "https://livingwholly.substack.com/p/so-want-to-live-among-the-poor"),
    ("How Healthy Is Your Practice?", "Thrizer", "https://www.thrizer.com/post/how-healthy-is-your-practice-find-out-with-this-new-tool"),
    ("So&hellip; Want To Be Neighbors?", "Wholly", "https://livingwholly.substack.com/p/so-want-to-be-neighbors"),
]
arts = "\n".join(
    f"""          <li><a href="{u}" target="_blank" rel="noopener"><div><h3>{t}</h3><p class="where">Featured on {w}</p></div><span class="arrow" aria-hidden="true">&rarr;</span></a></li>"""
    for t, w, u in ARTICLES
)
featured = f"""    <section class="page-head">
      <div class="wrap narrow">
        <p class="label">Writing</p>
        <h1>Featured articles</h1>
        <p class="lede">A few pieces published here and there. For everything else, the newsletter is where I write most.</p>
        <ul class="articles">
{arts}
        </ul>
        <p style="margin-top:36px"><a class="btn ghost" href="{SUBSTACK}" target="_blank" rel="noopener">Read more on Wholly</a></p>
      </div>
    </section>

{newsletter()}"""

# ------------------------------------------------------------------ SPEAKING
speaking = f"""    <section class="page-head">
      <div class="wrap split">
        <div>
          <p class="label">Speaking</p>
          <h1>Fresh frameworks for faith and life together.</h1>
          <p class="lede">Book me for a keynote, podcast, conference, or gathering. I like taking simple ideas and turning them into creative, practical alternatives people can actually try.</p>
          <div class="actions" style="margin-top:30px"><a class="btn" href="/contact?topic=speaking">Check availability</a></div>
        </div>
        <div class="photo wide"><img src="{IMG['headshot']}" alt="Portrait of Barrett Merrill" width="1600" height="1063"></div>
      </div>
    </section>

    <section class="alt">
      <div class="wrap">
        <p class="label">Topics + formats</p>
        <h2>What I speak on</h2>
        <div class="cards two">
          <div class="card"><h3>Biblical holiday gatherings</h3><p>Teaching and hosting around the feasts of Scripture, from a Shabbat dinner to a full Passover seder, drawn from <i>Sacred Gatherings</i>.</p></div>
          <div class="card"><h3>Conference breakouts</h3><p>Sessions on proximate community, neighborliness, and the early church's way of life.</p></div>
          <div class="card"><h3>5 Voices coaching groups</h3><p>Leadership and communication coaching that helps teams understand each other and work better together.</p></div>
          <div class="card"><h3>Wedding officiating</h3><p>Thoughtful, personal ceremonies for couples who want their wedding rooted in something deeper.</p></div>
        </div>
      </div>
    </section>

    <section>
      <div class="wrap narrow" style="text-align:center">
        <p class="label">What people leave with</p>
        <h2>A fresh perspective, more kindness, and a next step.</h2>
        <p class="lede" style="margin:18px auto 30px">Every talk aims to leave people seeing something old in a new way, a little more compassionate toward others, and holding something practical to do this week.</p>
        <a class="btn" href="/contact?topic=speaking">Let's work together</a>
      </div>
    </section>"""

# ------------------------------------------------------------------ FAVORITES
SHELVES = [
    ("community", "Communal Life &amp; the Church", [
        ("The New Parish", "Tim Soerens"), ("Slow Church", "Christopher Smith"),
        ("House Church and Mission", "Roger Gehring"), ("The Patient Ferment of the Early Church", "Alan Kreider"),
        ("The First Urban Christians", "Wayne Meeks"), ("Paul's Idea of Community", "Robert Banks"),
        ("Life Together", "Dietrich Bonhoeffer"), ("12 Marks of a New Monasticism", "Rutba House"),
        ("Reimagining Church", "Frank Viola"), ("The Art of Community", "Christopher Vogl"),
        ("Center Church", "Tim Keller"), ("Underground Church", "Brian Sanders"),
        ("Grace Can Lead You Home", "Kevin Nye"), ("When the Church Was a Family", "Joseph Hellerman"),
        ("The Life We're Looking For", "Andy Crouch"), ("Letters to the Church", "Francis Chan"),
        ("Confessions of an Ex-Evangelical", "A.D. Thomason"), ("The Prophetic Imagination", "Walter Brueggemann"),
        ("Practicing the King's Economy", "Michael Rhodes"),
    ]),
    ("mental-health", "Mental Health &amp; Neurobiology", [
        ("The Body Keeps the Score", "Bessel van der Kolk"), ("The Body Remembers", "Babette Rothschild"),
        ("Anatomy of the Soul", "Curt Thompson"), ("The Healing Path", "Dan Allender"),
        ("The Cry of the Soul", "Dan Allender"), ("Boundaries of the Soul", "Alison Cook"),
        ("Try Softer", "Aundi Kolber"), ("Lost Connections", "Johann Hari"),
        ("What Happened to You?", "Bruce Perry"), ("My Grandmother's Hands", "Resmaa Menakem"),
        ("Healing Racial Trauma", "Sheila Wise Rowe"), ("In the Realm of Hungry Ghosts", "Gabor Maté"),
        ("Unwanted", "Jay Stringer"), ("The Soul of Desire", "Curt Thompson"),
        ("Hold Me Tight", "Sue Johnson"), ("Attached to God", "Krispin Mayfield"),
        ("This Too Shall Last", "K.J. Ramsey"), ("The Whole-Brain Child", "Dan Siegel"),
        ("When Narcissism Comes to Church", "Chuck DeGroat"), ("Redeeming Power", "Diane Langberg"),
        ("The Deepest Place", "Curt Thompson"), ("Why We Sleep", "Matthew Walker"),
        ("The Brain-Based Enneagram", "Jerome Lubbe"), ("Boundaries", "Henry Cloud"),
        ("The Wounded Heart", "Dan Allender"), ("Trauma and Recovery", "Judith Herman"),
    ]),
    ("justice", "Faith, Justice, Politics &amp; American History", [
        ("Compassion &amp; Conviction", "Justin Giboney"), ("The Church Politics Podcast", None, "Podcast"),
        ("Unsettling Truths", "Mark Charles"), ("Disunity in Christ", "Christena Cleveland"),
        ("The Color of Compromise", "Jemar Tisby"), ("Narrative of the Life of Frederick Douglass", "Frederick Douglass"),
        ("Reparations", "Duke Kwon"), ("Welcoming the Stranger", "Matthew Soerens"),
        ("Refugee Workforce", "Chris Chancey"), ("Fight", "Preston Sprinkle"),
        ("Embodied", "Preston Sprinkle"), ("Rescuing the Gospel from the Cowboys", "Richard Twiss"),
        ("Slavery and the Churches in Early America, 1619&ndash;1819", "Lester Scherer"),
        ("Stamped from the Beginning", "Ibram X. Kendi"), ("The Condemnation of Blackness", "Khalil Gibran Muhammad"),
        ("Just Mercy", "Bryan Stevenson"), ("The New Fight for Life", "Benjamin Watson"),
        ("The Unsettling of America", "Wendell Berry"), ("American Holocaust", "David Stannard"),
        ("The Color of Money", "Mehrsa Baradaran"),
        ("Why Are All the Black Kids Sitting Together in the Cafeteria?", "Beverly Daniel Tatum"),
        ("The Color of Christ", "Paul Harvey"), ("The Unspoken", None, "Documentary"),
        ("A Just Mission", "Mekdes Haddis"), ("The Making of Biblical Womanhood", "Beth Allison Barr"),
        ("The Color of Law", "Richard Rothstein"), ("Prophetic Lament", "Soong-Chan Rah"),
    ]),
    ("jesus", "Jesus &amp; the Hebrew Scriptures", [
        ("BEMA Podcast", None, "Podcast"), ("The Bible Project", None, "Podcast"),
        ("The Paradise King", "Blaine Eldredge"), ("Walking in the Dust of Rabbi Jesus", "Lois Tverberg"),
        ("Sabbath", "Dan Allender"), ("Invitations to Abundance", "Alicia Akins"),
        ("The Sabbath", "Abraham Joshua Heschel"), ("Jesus Through Middle Eastern Eyes", "Kenneth Bailey"),
        ("Misreading Scripture with Western Eyes", "E. Randolph Richards"),
        ("Asking Better Questions of the Bible", "Marty Solomon"), ("Practicing the Way", "John Mark Comer"),
        ("The Rock, the Road, and the Rabbi", "Kathie Lee Gifford"),
    ]),
]


def item(entry):
    t, a = entry[0], entry[1]
    kind = entry[2] if len(entry) > 2 else None
    s = f'<span class="t">{t}</span>'
    if a:
        s += f' <span class="a">&middot; {a}</span>'
    if kind:
        s += f'<span class="kind">{kind}</span>'
    return f"            <li>{s}</li>"


shelf_nav = "\n".join(f'          <a class="btn ghost small" href="#{i}">{n}</a>' for i, n, _ in SHELVES)
shelves = "\n".join(
    f"""        <div class="shelf" id="{i}">
          <h2>{n}</h2>
          <p class="shelf-count">{len(items)} picks</p>
          <ul class="books">
{chr(10).join(item(e) for e in items)}
          </ul>
        </div>"""
    for i, n, items in SHELVES
)
favorites = f"""    <section class="page-head">
      <div class="wrap">
        <p class="label">Favorites</p>
        <h1>Books + podcasts that shaped me</h1>
        <p class="lede">The reading behind a lot of what I write and teach, grouped by the questions they helped me ask.</p>
        <div class="shelf-nav">
{shelf_nav}
        </div>
{shelves}
      </div>
    </section>

{newsletter()}"""

# ------------------------------------------------------------------ FREE STUFF
# Each: id, image, title, text, button label, href (None = coming soon)
FREE = [
    ("shabbat", "shabbat", "Shabbat Guide", "A simple, family-friendly liturgy for hosting a Shabbat dinner at home.", "Download the guide", "/downloads/shabbat-guide.pdf"),
    ("planning", "planning", "Proximity Planning Tool", "A neighborhood evaluation and priority-mapping workbook for planning a move toward your people.", "Get the planning tool", f"{PROX}/planning-workbook.html"),
    ("steps", "steps", "15 Steps to Proximity", "A high-level, one-page guide to the journey toward living near your people.", "Get the one-pager", f"{PROX}/15-steps.html"),
    ("rule-of-life", "ruleoflife", "Community Rule of Life Grid", "A printable grid for your community's vision, shared values, and practices across daily to annual rhythms.", "Get the grid", f"{PROX}/rule-of-life.html"),
    ("apest", "apest", "APEST Gift Assessment", "A three-minute, 60-question assessment with a report on your missional tendencies.", "Take the assessment (beta)", None),
    ("live-proximate", "porch", "Live Proximate Newsletter", "Stories, ideas, and practical help for living near your people, on Substack.", "Subscribe on Substack", "https://liveproximate.substack.com/"),
]


def free_card(fid, img, title, text, label, href):
    if label and href:
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        cta = f'<a class="btn small" href="{href}"{ext}>{label}</a>'
        badge = ""
    elif label:
        cta = f'<a class="btn small" aria-disabled="true">{label}</a>'
        badge = ""
    else:
        cta = ""
        badge = '<span class="badge">Coming soon</span>'
    return f"""          <div class="card media" id="{fid}">
            {f'<div class="card-img{" fit" if img == "ruleoflife" else ""}"><img src="{IMG[img]}" alt="{title}" loading="lazy" width="1597" height="985"></div>' if IMG[img] else f'<div class="card-img placeholder" aria-hidden="true"><span>{title}</span></div>'}
            <div class="card-body">{badge}<h3>{title}</h3><p>{text}</p>{cta}</div>
          </div>"""


free = f"""    <section class="page-head">
      <div class="wrap">
        <p class="label">Free stuff</p>
        <h1>Tools for gathering + living near your people</h1>
        <p class="lede">Guides and templates I've made for my own family and community. Take them, use them, adapt them.</p>
        <div class="cards">
{chr(10).join(free_card(*f) for f in FREE)}
        </div>
      </div>
    </section>

{newsletter()}"""

# ------------------------------------------------------------------ CONTACT
contact = f"""    <section class="page-head">
      <div class="wrap split" style="align-items:start">
        <div>
          <p class="label">Contact</p>
          <h1>Let's connect!</h1>
          <p class="lede">Questions about the book, speaking, writing, or coaching, or just want to say hi? Send a note and I'll do my best to reply within a week.</p>
          <div class="photo wide" style="margin-top:40px;max-width:440px"><img src="{IMG['headshot']}" alt="Barrett Merrill" width="1600" height="1063"></div>
        </div>
        <div class="form-card">
          <form id="contactForm" novalidate>
            <div class="row">
              <div class="field"><label for="name">Name</label><input id="name" name="name" autocomplete="name" required></div>
              <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
            </div>
            <div class="field">
              <label for="topic">What's this about?</label>
              <select id="topic" name="topic">
                <option value="general">Just saying hi</option>
                <option value="book">Sacred Gatherings</option>
                <option value="speaking">Speaking</option>
                <option value="writing">Writing</option>
                <option value="coaching">Coaching</option>
              </select>
            </div>
            <div class="field"><label for="message">Message</label><textarea id="message" name="message" required></textarea></div>
            <label class="check"><input type="checkbox" name="subscribe_wholly"> Also send me Wholly, the newsletter.</label>
            <input class="hp" name="website_url" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="form-error" id="formError" role="alert" hidden></p>
            <button class="btn" type="submit">Send message</button>
          </form>
          <div class="form-done" id="formDone" hidden>
            <h3>Thanks, got it.</h3>
            <p class="muted">I'll get back to you within a week.</p>
          </div>
        </div>
      </div>
    </section>"""

contact_js = """
  <script>
    // Set to the deployed Supabase edge function URL.
    const ENDPOINT = "";
    const form = document.getElementById("contactForm");
    const err = document.getElementById("formError");
    const t = new URLSearchParams(location.search).get("topic");
    if (t && form.topic.querySelector(`option[value="${CSS.escape(t)}"]`)) form.topic.value = t;
    form.addEventListener("submit", async e => {
      e.preventDefault();
      err.hidden = true;
      for (const i of form.querySelectorAll("[required]")) {
        if (!i.value.trim() || (i.type === "email" && !/^\\S+@\\S+\\.\\S+$/.test(i.value))) {
          err.textContent = "Please fill in your name, a valid email, and a message.";
          err.hidden = false; i.focus(); return;
        }
      }
      const btn = form.querySelector("button");
      btn.disabled = true; btn.textContent = "Sending…";
      try {
        if (!ENDPOINT) throw new Error("not configured");
        const res = await fetch(ENDPOINT, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            name: form.name.value.trim(), email: form.email.value.trim(),
            topic: form.topic.value, message: form.message.value.trim(),
            subscribe_wholly: form.subscribe_wholly.checked,
            website_url: form.website_url.value
          })
        });
        if (!res.ok) throw new Error(res.status);
        form.hidden = true;
        document.getElementById("formDone").hidden = false;
      } catch (_) {
        err.textContent = "Sorry, that didn't send. Please try again in a moment.";
        err.hidden = false;
        btn.disabled = false; btn.textContent = "Send message";
      }
    });
  </script>"""

# ------------------------------------------------------------------ 404
notfound = """    <section class="page-head" style="text-align:center;padding:140px 0">
      <div class="wrap narrow">
        <p class="label">404</p>
        <h1>This page wandered off.</h1>
        <p class="lede" style="margin:18px auto 30px">It may have moved when the site did.</p>
        <a class="btn" href="/">Back home</a>
      </div>
    </section>"""

PAGES = [
    ("index", "Home", "Barrett Merrill is an author and speaker writing about faith, community, neuroscience, and the biblical feasts. Author of Sacred Gatherings.", home, ""),
    ("about", "About", "Barrett Merrill is a writer, speaker, and marketing lead living in East Atlanta with his wife and two sons.", about, ""),
    ("sacred-gatherings", "Sacred Gatherings", "Sacred Gatherings: Finding Rabbi Jesus in the Feasts and Festivals. An approachable, illustrated liturgical guide by Barrett Merrill.", book, ""),
    ("featured", "Writing", "Featured articles by Barrett Merrill on neighborliness, proximity, and community.", featured, ""),
    ("speaking", "Speaking", "Book Barrett Merrill for a keynote, podcast, conference breakout, or feast gathering.", speaking, ""),
    ("favorites", "Favorites", "Books and podcasts Barrett Merrill recommends on community, mental health, justice, and the Hebrew Scriptures.", favorites, ""),
    ("free-stuff", "Free Stuff", "Free guides and tools from Barrett Merrill: a Shabbat dinner guide, proximity planning resources, and more.", free, ""),
    ("contact", "Contact", "Get in touch with Barrett Merrill about speaking, writing, coaching, or Sacred Gatherings.", contact, contact_js),
    ("404", "Page not found", "Page not found.", notfound, ""),
]

for slug, title, desc, body, js in PAGES:
    (OUT / f"{slug}.html").write_text(page(slug, title, desc, body, js))
print("wrote", len(PAGES), "pages")
