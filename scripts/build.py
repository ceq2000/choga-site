import os, shutil
import os as _os
OUT=_os.environ.get('OUT', _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'site'))
OLD='https://www.wholisticjourney.co/images/'
YT='https://youtube.com/@TheChogaChannel'; IT='https://insighttimer.com/VictoriAnn'; CAL='https://calendly.com/hi-wholisticjourney'
MAIL='hello@thechogachannel.com'
# Kit (free plan) form id, from the form's embed code: https://app.kit.com/forms/<ID>/subscriptions
# Leave empty until the Kit account and form exist; the sign-up then falls back to an email link.
KIT_FORM_ID=os.environ.get('KIT_FORM_ID','10261085')  # Kit form "Choga Notes – website" (double opt-in on)
LETTER='Choga Notes'
MARK='<svg width="40" height="40" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#2F5D50"/><path d="M20 18v28M20 34h22v12M42 34V30" stroke="#FAF5EC" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="26" cy="20" r="5" fill="#E8A93B"/><circle cx="35" cy="22" r="4" fill="#B5573B"/></svg>'
def img(name,alt,cls='',eager=False):
    load='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="/images/{name}" alt="{alt}" {load} data-old="{OLD}{name}">'
LD={'/':'''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"VictoriAnn Mellah","jobTitle":"Yoga teacher and creator of Choga","url":"https://thechogachannel.com/","address":{"@type":"PostalAddress","addressLocality":"Envigado","addressRegion":"Antioquia","addressCountry":"CO"},"sameAs":["https://youtube.com/@TheChogaChannel","https://instagram.com/thechogachannel","https://insighttimer.com/VictoriAnn","https://www.facebook.com/WholisticJourney.co/"]}</script>''','/book/':'''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Book","name":"Choga: Rehabilitation Chair Yoga for Recovery from Surgery, Illness, and Life's Hardest Seasons","author":{"@type":"Person","name":"VictoriAnn Mellah"},"bookFormat":["https://schema.org/EBook","https://schema.org/Paperback"],"url":"https://thechogachannel.com/book/","sameAs":"https://www.amazon.com/dp/B0HLC9CJMN"}</script>'''}
NAV=[('/classes/','Classes'),('/book/','The book'),('/work/','Choga at Work'),('/about/','About'),('/faq/','FAQ'),('/contact/','Contact')]
def page(path,title,desc,body):
    ld=LD.get(path,"")
    nav=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==path else ""}>{t}</a>' for h,t in NAV)
    html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="https://thechogachannel.com{path}"><meta property="og:image" content="https://thechogachannel.com/images/class-arms-raised.jpg">
<link rel="canonical" href="https://thechogachannel.com{path}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/images/choga-logo-180.png">
<link rel="preload" href="/fonts/dm-serif-display-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap"><a class="logo" href="/"><img src="/images/choga-namastay-badge.png" width="72" height="72" alt="Choga chair yoga, NamaStay Seated with VictoriAnn: home"></a><nav>{nav}</nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<p><a href="{YT}">YouTube</a> · <a href="https://instagram.com/thechogachannel">Instagram</a> · <a href="https://www.facebook.com/WholisticJourney.co/">Facebook</a> · <a href="{IT}">Insight Timer</a> · <a href="mailto:{MAIL}">{MAIL}</a></p>
<p class="note">Choga is a gentle movement practice that complements medical care; it does not replace it. Check with your doctor or physical therapist before starting, especially after surgery or injury, move within your own range, and stop if anything hurts.</p>
<p><a href="/notes/">Get {LETTER}</a> · <a href="/privacy/">Privacy</a></p>
<p class="note">© 2026 Wholistic Journey · Envigado, Antioquia, Colombia · Classes are taught in English.</p>
</div></footer>
<script>document.querySelectorAll('img[data-old]').forEach(function(i){{i.addEventListener('error',function(){{if(i.dataset.old&&i.src!==i.dataset.old){{i.src=i.dataset.old;i.dataset.old='';}}}});}});</script>
</body></html>'''
    d=OUT+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(html)

CTA_LIVE=f'<div class="btns"><a class="btn primary" href="{IT}">Join a live class on Insight Timer</a><a class="btn ghost" href="{YT}">Practice free on YouTube</a></div>'
CTA_FREE=f'<div class="btns"><a class="btn primary" href="{YT}">Try a free class</a><a class="btn ghost" href="/classes/">Join a live class</a></div>'
T=[("Victoria is not only an instructor she is a people person who is loving and caring to your needs. For instance, if you can't get into one of her poses she will go above and beyond to modify it so you can reach your upmost potential.","Patricia G."),
("Victoria is such a great teacher! She is able to modify the class for both beginners and advanced yogis alike! She brings a calming presence to the class, as well as some lighthearted and loosen-up quips that help you not take yourself and your practice so seriously and enjoy all aspects of the class in the best way possible!","Lauren D."),
("Victoria is a very competent and compassionate teacher. Perfect for beginners to experts. I absolutely love her!","Amanda K."),
("Victoria comes to our Community twice a month and our residents thoroughly enjoy their Yoga class. The room is always jammed pack and they are eager to get started. Highly recommend Victoria for all ages as I sat in her class as well and would love to go to her classes outside of work.","Lisa, Community Program Director"),
("I never practiced Yoga but decided to give it a try at the beach on Saturday mornings. Victoria makes it fun, lighthearted and challenging. I recommend her classes to anyone wanting to try it out!!","Ellie M.")]
def signup(src):
    consent=(f'I agree to receive {LETTER} by email from Wholistic Journey (VictoriAnn Mellah) and to my email address being used as the '
             'privacy notice explains. I can unsubscribe at any time.')
    if KIT_FORM_ID:
        form=f'''<form class="signup" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post">
<label for="em-{src}">Email address</label>
<div class="row"><input id="em-{src}" type="email" name="email_address" autocomplete="email" required placeholder="you@example.com"></div>
<input type="hidden" name="fields[source]" value="{src}">
<label class="consent"><input type="checkbox" name="fields[consent]" value="yes" required><span>{consent} <a href="/privacy/">Privacy notice</a>.</span></label>
<button class="btn primary" type="submit">Sign up</button>
</form>'''
    else:
        form=f'''<p><a class="btn primary" href="mailto:{MAIL}?subject=Sign%20me%20up%20for%20{LETTER.replace(' ','%20')}&body=Please%20add%20me%20to%20{LETTER.replace(' ','%20')}.%20I%20agree%20to%20my%20email%20being%20used%20as%20the%20privacy%20notice%20explains%20(thechogachannel.com/privacy/).">Sign up by email</a></p>
<p class="note">Sending this email is how you say yes. You can unsubscribe any time. <a href="/privacy/">Privacy notice</a>.</p>'''
    return f'''<section class="letter" id="letter"><div class="wrap narrow">
<h2>Get {LETTER}</h2>
<p>One short email a week from VictoriAnn: a new free chair yoga class, a breathing break for your day, and news about live classes. Free, and easy to leave.</p>
{form}</div></section>'''

def quotes(n):
    return '<div class="quotes">'+''.join(f'<figure><blockquote>“{q}”</blockquote><figcaption>{a}</figcaption></figure>' for q,a in T[:n])+'</div>'
STEPS='''<ol class="steps">
<li><b>Take a seat.</b> Settle into your chair with your feet grounded. No mat, nothing to prepare.</li>
<li><b>Breathe together.</b> We open with slow, mindful breathing to help you arrive.</li>
<li><b>Gentle, guided movement.</b> Seated stretches paced for your body. Nothing to keep up with, nothing is a test.</li>
<li><b>Rest.</b> We close with a quiet, dreamlike Yoga Nidra meditation.</li></ol>'''
WHO='''<ul class="who"><li>People recovering from surgery, illness or injury, with their care team's OK</li><li>Anyone with limited mobility, including wheelchair users</li><li>People who find sitting or reclining more comfortable</li><li>Desk workers who want a reset between meetings</li><li>Beginners with "zero flexibility" (this is built for you)</li><li>All ages and all abilities</li></ul>'''

# HOME
page('/','Choga · Chair yoga with VictoriAnn','Choga is chair yoga for real bodies on real chairs, taught by VictoriAnn Mellah from Envigado, Colombia. Live and free classes, the book, and Choga at Work.',f'''
<div class="hero"><div class="wrap">
<div><p class="eyebrow">Chair yoga from Envigado, Colombia</p>
<h1>Come as you are. Bring a chair.</h1>
<p class="lead">Choga is chair yoga for real bodies on real chairs: seated movement, mindful breathing and a restful meditation, taught by VictoriAnn Mellah. No mat. No flexibility required.</p>
{CTA_FREE}</div>
<div class="photo">{img('victoriann-guiding.jpg','VictoriAnn Mellah guiding a seated class with both arms stretched overhead',eager=True)}</div>
</div></div>
<div class="strip"><div class="wrap"><span>16 years teaching</span><span>Author of <i>Choga: Rehabilitation Chair Yoga</i></span><span>Voted #1 for Yoga by readers of <i>Fairfield Living</i>, Fairfield County, CT (2019)</span><span>Teaching from Envigado, Colombia</span></div></div>
<section class="band"><div class="wrap">
<h2>Three ways to practice</h2>
<div class="cards">
<div class="card lavender"><h3>NamaStay Seated</h3><p>Free everyday chair yoga and breathing on The Choga Channel, for any age, any desk, any day.</p><a href="{YT}">Watch on YouTube →</a></div>
<div class="card clay"><h3>Live with VictoriAnn</h3><p>Live online Choga classes on Insight Timer, plus private and group classes. USD 25 or COP 80,000 a class.</p><a href="/classes/">See classes →</a></div>
<div class="card orchid"><h3>The book</h3><p><i>Choga: Rehabilitation Chair Yoga</i> puts a full seated practice beside your favourite chair, in as little as five minutes.</p><a href="/book/">About the book →</a></div>
</div></div></section>
<section><div class="wrap split">
<div><h2>What a class feels like</h2>{STEPS}<p><a href="/faq/">New to this? Read the questions everyone asks →</a></p></div>
<div class="photo tall">{img('class-arms-raised.jpg','A seated group class in a bright room, everyone reaching both arms overhead from their chairs')}</div>
</div></section>
<section class="band"><div class="wrap"><h2>Who it's for</h2>{WHO}</div></section>
<section><div class="wrap"><h2>What students say</h2>{quotes(4)}</div></section>
{signup('home')}
<section class="green"><div class="wrap split">
<div><h2>Choga at Work</h2><p>Desk yoga and breath breaks that fit between meetings, and VictoriAnn live on stage at your conference or offsite.</p><a class="btn light" href="/work/">For teams and events</a></div>
<div><h2>Teach Choga</h2><p>Choga Teacher Training is coming: Level 1 Choga Loving Helper and Level 2 Certified Choga Teacher.</p><a class="btn light" href="mailto:{MAIL}?subject=Teacher%20Training">Hear about it first</a></div>
</div></section>''')

# CLASSES
page('/classes/','Online chair yoga classes · Choga','Live online Choga chair yoga classes with VictoriAnn Mellah on Insight Timer, private classes, and free classes on YouTube.',f'''
<div class="pagehead"><div class="wrap"><h1>Classes</h1><p class="lead">Seated movement, mindful breathing and a restful meditation. Nothing to prove, and no mat required.</p>{CTA_LIVE}</div></div>
<section class="band"><div class="wrap split">
<div><h2>How classes work</h2>
<p>Every class happens in a chair: a kitchen chair, a wheelchair, or the recliner you're resting in. We move at whatever range your body has today. You never have to stand, and your version of each movement is the right version.</p>{STEPS}</div>
<div><h2>Who it's for</h2>{WHO}</div></div></section>
<section><div class="wrap">
<h2>Live classes</h2>
<p>VictoriAnn teaches live Choga classes online through Insight Timer. New dates are posted on her Insight Timer profile; follow <a href="{IT}">@VictoriAnn</a> to be told when one is scheduled. You may need the free Insight Timer app.</p>
<ol><li>Open <a href="{IT}">VictoriAnn's Insight Timer profile</a> and choose a live class.</li><li>Pay for your spot (below).</li><li>Bring a chair. That's it.</li></ol>
<h3>Price and how to pay</h3>
<p><b>USD 25 per class</b> by PayPal, or <b>COP 80,000 per class</b> by Bancolombia QR. Questions or want to reserve a spot? <a href="/contact/">Write to VictoriAnn</a>.</p>
<div class="qrs"><figure>{img('paypal-qr.png','PayPal QR code to pay Victoria Ann Mellah; enter 25 US dollars','qr')}<figcaption>PayPal · USD 25<br>Scan with your phone camera or the PayPal app, then enter 25.</figcaption></figure>
<figure>{img('bancolombia-qr-80000.png','Bancolombia QR code for a COP 80,000 payment','qr')}<figcaption>Bancolombia · COP 80,000<br>Scan with your Bancolombia app.</figcaption></figure></div>
</div></section>
<section class="band"><div class="wrap cards two">
<div class="card"><h3>Private and group classes</h3><p>One-to-one, family, care-community and company classes, online or in Envigado and the Medellín area. Book a free 15-minute chat and VictoriAnn will send you a quote.</p><a class="btn primary" href="{CAL}">Book a free 15-minute chat</a></div>
<div class="card clay"><h3>Free on YouTube</h3><p>Prefer to practice in your own time? NamaStay Seated classes are free on The Choga Channel.</p><a class="btn ghost" href="{YT}">Visit The Choga Channel</a></div>
</div></section>''')

# BOOK
page('/book/','Choga: the book · Rehabilitation Chair Yoga','Choga: Rehabilitation Chair Yoga by VictoriAnn Mellah. A full seated practice you can do from any chair, in as little as five minutes. Kindle and paperback on Amazon.',f'''
<div class="hero"><div class="wrap">
<div><p class="eyebrow">The book</p><h1>You don't have to get up from your chair to change the direction of your life.</h1>
<p class="lead"><i>Choga: Rehabilitation Chair Yoga for Recovery from Surgery, Illness, and Life's Hardest Seasons</i> is the practice VictoriAnn teaches, in a book you can keep beside your favourite chair.</p>
<div class="btns"><a class="btn primary" href="/book-amazon">Buy on Amazon</a></div><p class="note">Kindle and paperback, exclusively on Amazon.</p></div>
<div class="cover">{img('choga-cover.jpg','Cover of Choga: Rehabilitation Chair Yoga. A woman with curly hair smiles in a white chair, hands over her heart.')}</div>
</div></div>
<section class="band"><div class="wrap">
<h2>Why VictoriAnn wrote it</h2>
<p class="lead">Some days, just sitting up straight feels like an accomplishment. This book was written for that day, the one that keeps coming back.</p>
<p>Any chair works: a kitchen chair, a wheelchair, or the recliner you're resting in. No mat, no equipment, no wondering if you're doing it "right". It's written for anyone going through recovery or a hard season who finds more comfort sitting or reclining, as a gentle practice alongside the care they already have.</p>
<p class="facts"><span>12 seated poses</span><span>10 chapters</span><span>Pick One five-minute guide</span><span>No equipment</span></p>
</div></section>
<section><div class="wrap"><h2>The Choga difference</h2>
<p>Most chair yoga uses the chair as a prop on the way to a pose. In Choga the chair is your foundation and you never leave it. The practice rests on three principles from the book:</p>
<div class="cards"><div class="card"><h3>Non-strain</h3><p>Each posture is taken to the best of your ability today and held without force, guided by breath rather than pushed by muscle.</p></div>
<div class="card clay"><h3>Visualisation</h3><p>Directing attention with the mind leads the movement, rather than effort alone.</p></div>
<div class="card orchid"><h3>Compassion</h3><p>The practice fits how you are today, physically and emotionally, not a fixed standard of poses.</p></div></div>
</div></section>
<section class="band"><div class="wrap"><h2>What's inside</h2>
<ol class="steps"><li><b>A complete guided practice, all seated.</b> Twelve poses from opening breath to closing rest, and you never have to stand.</li>
<li><b>Five minutes is a full practice.</b> A "Pick One" guide lets you choose by what you want today: a tight neck and shoulders, stiff hands, tired eyes, legs that need to move, a restless mind, or just one breath.</li>
<li><b>Breathwork, explained simply.</b> Belly breathing, box breathing and alternate nostril breathing.</li>
<li><b>Non-strain, not pose perfection.</b> Guided by breath and visualisation, so your version of a pose is the right version.</li>
<li><b>Company on the hard days.</b> A gentle chapter for when recovery feels heavy, with places to reach out.</li></ol>
<blockquote class="pull">"Healing isn't a straight line, and showing up 'imperfectly' still counts as showing up."<br><span>VictoriAnn Mellah, <i>Choga</i></span></blockquote>
<div class="btns"><a class="btn primary" href="/book-amazon">Buy on Amazon</a><a class="btn ghost" href="/classes/">Practice live with VictoriAnn</a></div>
<div class="care"><b>A note on your care</b> (from the book): This book offers gentle movement and general information. It is not medical advice and does not replace your doctor, surgeon, or physical therapist. Check with your healthcare provider before you begin, go at your own pace, and stop and get medical help if you have pain, dizziness, or trouble breathing.</div>
</div></section>
{signup('book')}''')

# WORK
page('/work/','Choga at Work · Desk yoga and breath breaks','Choga at Work: desk yoga and breath breaks for teams, workshops, and VictoriAnn Mellah live at your conference or offsite.',f'''
<div class="pagehead"><div class="wrap"><p class="eyebrow">Choga at Work</p><h1>Ten minutes. One chair. Back to work lighter.</h1>
<p class="lead">Desk yoga and breath breaks that fit between meetings, with no mat and no changing clothes.</p>
<div class="btns"><a class="btn primary" href="{CAL}">Book a free 15-minute chat</a><a class="btn ghost" href="mailto:{MAIL}?subject=Choga%20at%20Work">Email us</a></div></div></div>
<section class="band"><div class="wrap"><h2>Three ways to bring Choga to work</h2><div class="cards">
<div class="card"><h3>Desk breaks</h3><p>Short live or recorded seated sessions for your team, online across time zones or on site in Envigado and Medellín.</p></div>
<div class="card clay"><h3>Workshops</h3><p>Breath and seated-movement workshops for teams large and small, built on VictoriAnn's workplace breathing program.</p></div>
<div class="card orchid"><h3>Live keynote</h3><p>VictoriAnn on stage, leading a whole room through desk yoga from their seats at your conference, offsite or retreat.</p></div>
</div></div></section>
<section><div class="wrap split"><div><h2>Why VictoriAnn</h2>
<p>Sixteen years of teaching yoga, two to three classes a day, in community rooms, care communities, companies, parks and beaches. For more than 15 years she has also worked with corporate and private clients on their wellness goals.</p>
{quotes(4)[:0]}<figure class="single"><blockquote>“VictoriAnn comes to our Community twice a month and our residents thoroughly enjoy their Yoga class. The room is always jammed pack and they are eager to get started.”</blockquote><figcaption>Lisa, Community Program Director</figcaption></figure></div>
<div class="photo tall">{img('outdoor-class.jpg','VictoriAnn smiling on a low outdoor stage while a large class practices on the lawn behind her')}</div></div></section>''')

# ABOUT
page('/about/','About VictoriAnn Mellah · Choga','VictoriAnn Mellah has practised yoga for nearly 30 years and taught for 16. She created Choga and teaches from Envigado, Colombia.',f'''
<div class="hero"><div class="wrap">
<div><p class="eyebrow">Founder and teacher</p><h1>Hi, I'm VictoriAnn.</h1>
<p class="lead">I've practised yoga for nearly 30 years and taught it for 16. These days I teach a gentle, seated practice I created, because I believe every body deserves a way in.</p>{CTA_LIVE}</div>
<div class="photo">{img('victoriann-meditation.jpg','VictoriAnn seated outdoors in white with palms together at her heart, a lake and hills behind her')}</div></div></div>
<section class="band"><div class="wrap split"><div>
<h2>How it began</h2>
<p>I came to teaching from a career in law, where I kept noticing how much easier life gets when people can breathe deeply and handle stress. I trained as a yoga teacher in 2010, and in 2011 I started Yoga Mobile Studio to bring yoga to people who couldn't get to traditional studios: community rooms, care communities, companies, parks and beaches.</p>
<p>Chair yoga captured my heart because anyone can do it. That same year, 2011, I created Choga, a practice done entirely seated, with mindful breathing and a restful meditation. It's for people with limited mobility, people in recovery, and anyone who simply prefers to practise sitting down. In 2019, readers of <i>Fairfield Living</i> voted Yoga Mobile Studio #1 for Yoga in Fairfield County, Connecticut.</p>
<p>Today I live in Envigado, Colombia, and its mountains and gardens inspire the work. When I'm not teaching, you'll find me on a motorcycle, on a hiking trail, in the pool or in my garden. I love to cook, I write, and yes, I'm a bookworm.</p></div>
<div><h2>Training</h2><ul>
<li>200-hour yoga teacher training, Kaia Yoga, Greenwich CT (2010)</li>
<li>Kids yoga teacher training (2010) and kids breathwork teacher training (2023)</li>
<li>20-hour intensive chair yoga teacher training (2023)</li>
<li>50-hour pranayama and 30-hour Yoga Nidra teacher trainings (2023)</li>
<li>Breathwork teacher training (2023)</li>
<li>Holistic health and wellness coach (2024)</li>
<li>Author of <i>Choga: Rehabilitation Chair Yoga</i> and of a teacher training manual for chair yoga</li><li>Voted #1 for Yoga by readers of <i>Fairfield Living</i>, Fairfield County, CT (Readers’ Picks, May/June 2019), as Yoga Mobile Studio</li></ul>
<p class="note">These are movement and wellness trainings, not medical licences.</p></div></div></section>
<section><div class="wrap"><h2>The journey so far</h2>
<div class="gallery">{img('beach-class.jpg','A morning class on the beach, everyone reaching one arm overhead beside the water')}{img('class-arms-raised.jpg','A seated group class in a community room, all with arms raised')}{img('outdoor-class.jpg','Teaching on a park lawn with the class behind')}{img('victoriann-lunge.jpg','VictoriAnn in a low lunge, one arm reaching to the sky, a lake and hills behind')}</div>
<h2>What students say</h2>{quotes(5)}</div></section>
<section class="green"><div class="wrap"><h2>Retreats in Colombia</h2><p>Retreats and excursions in the mountains and cloud forest around Envigado and Medellín are being planned. Nothing to book yet; <a href="/contact/">tell VictoriAnn you're interested</a> and where you'd travel from.</p></div></section>''')

# FAQ
faqs=[("Do I need special equipment?","Just a regular chair, the kind already in your kitchen or living room. No mat, no props, nothing to buy."),
("What if I have zero flexibility?","Perfect, that's exactly who Choga is built for. We breathe and stretch within whatever range your body has today. No judgement, no pretzel poses."),
("Is this only for older or disabled people?","No. It's for all ages and abilities: anyone who wants gentle, seated movement, including people with limited mobility and people who simply don't want a \"yoga body\" workout."),
("I'm recovering from surgery or living with a health condition. Can I join?","Choga is a gentle wellness practice that complements medical care; it isn't medical treatment. Please check with your doctor or physical therapist first, move within your own range, and stop if anything hurts. VictoriAnn will gladly offer alternatives in class."),
("Who's teaching?",f"VictoriAnn Mellah has practised yoga for nearly 30 years and taught for 16. She trained at 200 hours in 2010 and has since trained in chair yoga, pranayama, breathwork and Yoga Nidra, and as a holistic health and wellness coach. She is the author of <i>Choga: Rehabilitation Chair Yoga</i>. <a href=\"/about/\">More about VictoriAnn</a>."),
("What happens in a class?","You take a seat with your feet grounded. We open with mindful breathing, move through gentle, guided stretches paced for your body, and close with a restful Yoga Nidra meditation."),
("Where are the classes?",f"Live classes are online through <a href=\"{IT}\">Insight Timer</a>. Free classes are on <a href=\"{YT}\">The Choga Channel</a> on YouTube. Private, group and company classes can be online or in Envigado and the Medellín area. <a href=\"/classes/\">See classes</a>."),
("How much is a class and how do I pay?","Live classes are USD 25 (PayPal) or COP 80,000 (Bancolombia QR). The QR codes are on the <a href=\"/classes/\">Classes page</a>. Write to VictoriAnn if you'd like to reserve a spot."),
("What language are classes in?","Classes are taught in English. Spanish classes are coming."),
("Is the book only sold on Amazon?","Yes. <i>Choga: Rehabilitation Chair Yoga</i> is available on Kindle and in paperback, exclusively on Amazon. <a href=\"/book/\">About the book</a>.")]
page('/faq/','Questions · Choga chair yoga','Answers to the questions everyone asks before their first Choga chair yoga class.',f'''
<div class="pagehead"><div class="wrap"><h1>You probably have a few questions.</h1><p class="lead">Good. Here are honest answers to the questions almost everyone asks before their first class.</p></div></div>
<section class="band"><div class="wrap faq">'''+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)+f'''
<p>Still wondering? <a href="/contact/">Ask away</a>. No question is too small.</p></div></section>''')

# CONTACT
page('/contact/','Contact · Choga','Write to VictoriAnn Mellah or book a free 15-minute chat about classes, Choga at Work or teacher training.',f'''
<div class="pagehead"><div class="wrap"><h1>Let's say hello.</h1><p class="lead">Questions, ideas, or just curious about Choga? VictoriAnn writes back personally.</p></div></div>
<section class="band" id="write"><div class="wrap"><div class="cards two">
<div class="card"><h2>Write to VictoriAnn</h2>
<p class="formerr" id="formerr" role="alert" hidden></p>
<form class="contactform" action="/api/contact" method="post">
<label for="c-name">Your name</label><input id="c-name" name="name" autocomplete="name" maxlength="100" required>
<label for="c-email">Your email</label><input id="c-email" name="email" type="email" autocomplete="email" maxlength="200" required>
<label for="c-topic">What's it about?</label><select id="c-topic" name="topic">
<option>Live classes</option><option>Private class</option><option>Choga at Work</option><option>Teacher training</option><option>Retreats</option><option>Something else</option></select>
<label for="c-msg">Your message</label><textarea id="c-msg" name="message" rows="6" maxlength="5000" required placeholder="No medical details needed. A short note like &quot;recovering from knee surgery&quot; is enough."></textarea>
<div class="hp" aria-hidden="true"><label for="c-web">Leave this empty</label><input id="c-web" name="website" tabindex="-1" autocomplete="off"></div>
<label class="consent"><input type="checkbox" name="consent" value="yes" required><span>I agree to my details being used to answer me, as the <a href="/privacy/">privacy notice</a> explains.</span></label>
<button class="btn primary" type="submit">Send message</button>
</form>
<p class="note">Prefer email? Write to <a href="mailto:{MAIL}">{MAIL}</a>.</p></div>
<div class="card clay"><h3>Talk first</h3><p>Book a free 15-minute call to see if Choga is a good fit for you, your family, your care community or your team.</p><a class="btn primary" href="{CAL}">Book a free 15-minute chat</a></div>
</div></div></section>
<script>(function(){{var e=new URLSearchParams(location.search).get('error');if(!e)return;var m={{missing:'Please fill in your name, a valid email, your message, and tick the privacy box.',send:'Sorry, your message could not be sent just now. Please email {MAIL} instead.',form:'Sorry, something went wrong. Please try again.'}};var p=document.getElementById('formerr');p.textContent=m[e]||m.form;p.hidden=false;}})();</script>
<section><div class="wrap"><h2>Find VictoriAnn online</h2><ul>
<li><a href="{IT}">Insight Timer @VictoriAnn</a>: live classes and guided meditations</li>
<li><a href="{YT}">YouTube @TheChogaChannel</a>: free classes</li>
<li><a href="https://instagram.com/thechogachannel">Instagram @thechogachannel</a></li>
<li><a href="/book/">The book</a> on Amazon</li></ul></div></section>''')

page('/contact/thanks/','Message sent · Choga','Thank you for writing to VictoriAnn.',f'''
<div class="pagehead"><div class="wrap narrow"><h1>Thank you. Your message is on its way.</h1><p class="lead">VictoriAnn usually writes back within two working days, from {MAIL}.</p><p><a class="btn primary" href="/">Back to the home page</a> <a class="btn" href="{YT}">Try a free class meanwhile</a></p></div></div>''')

# LETTER
page('/notes/',f'{LETTER} · Choga',f'Sign up for {LETTER}: one short email a week from VictoriAnn Mellah with a free chair yoga class and news about live classes.',f'''
<div class="pagehead"><div class="wrap"><p class="eyebrow">Free weekly email</p><h1>{LETTER}</h1><p class="lead">A little Choga in your inbox: a new free class, a breathing break, and what's coming up. Written by VictoriAnn, from Envigado.</p></div></div>
{signup('letter')}
<section class="band"><div class="wrap narrow"><h2>What you can expect</h2><ul>
<li>About one email a week. Never more than two.</li>
<li>Free classes first. Paid classes, the book and trainings are mentioned, never pushed.</li>
<li>Every email has a one-click unsubscribe link.</li>
<li>We don't sell or share your email address.</li></ul></div></section>''')

page('/notes/thanks/',f'Check your email · {LETTER}',f'One more step to join {LETTER}.',f'''
<div class="pagehead"><div class="wrap narrow"><p class="eyebrow">One more step</p><h1>Check your email to confirm.</h1><p class="lead">We've just sent you a short email. Tap the button inside to confirm, and {LETTER} will start arriving. If it isn't there in a few minutes, look in your spam or "Promotions" folder.</p><p><a class="btn primary" href="{YT}">Try a free class meanwhile</a> <a class="btn" href="/">Back to the home page</a></p></div></div>''')

page('/notes/welcome/',f'Welcome to {LETTER}',f'You are subscribed to {LETTER}.',f'''
<div class="pagehead"><div class="wrap narrow"><p class="eyebrow">You're in</p><h1>Welcome to {LETTER}.</h1><p class="lead">Thank you for confirming. Your first letter from VictoriAnn arrives with the next weekly send. Until then, take a seat and try a free class.</p><p><a class="btn primary" href="{YT}">Watch a free class</a> <a class="btn" href="/classes/">See live classes</a></p></div></div>''')

# PRIVACY (Ley 1581 de 2012 / Decreto 1377 de 2013). Placeholders in [brackets] are filled by the owner before launch.
page('/privacy/','Privacy notice · Choga','How Wholistic Journey collects and uses personal data on thechogachannel.com, and how to exercise your rights under Colombian law (Ley 1581 de 2012).',f'''
<div class="pagehead"><div class="wrap narrow"><h1>Privacy notice</h1><p class="lead">The short version: we only collect what you send us, we use it to send you what you asked for, and you can ask us to stop or delete it at any time.</p><p class="note">Last updated: 29 November 2026</p></div></div>
<section class="band"><div class="wrap narrow prose">
<h2>Who is responsible for your data</h2>
<p>VictoriAnn Mellah, trading as Wholistic Journey (cédula de extranjería 7601847), Envigado, Antioquia, Colombia. Email: <a href="mailto:{MAIL}">{MAIL}</a>. This notice follows Colombian data protection law (Ley 1581 de 2012 and Decreto 1377 de 2013, now part of Decreto 1074 de 2015).</p>
<h2>What we collect and why</h2>
<ul>
<li><b>{LETTER} sign-up:</b> your email address, the page you signed up on, and the date and record of your consent. Used only to send you the newsletter and to keep proof that you said yes.</li>
<li><b>Messages you send us</b> (by email or the contact form): your name, email address, topic and what you write. Used to reply to you and, if you ask, to arrange classes, Choga at Work sessions or trainings.</li>
<li><b>Bookings:</b> when you book a call through Calendly, Calendly collects the details on its form under its own privacy policy, and shares them with us so we can meet you.</li>
<li><b>Site statistics:</b> we use Cloudflare Web Analytics, which counts visits without cookies and without identifying you.</li>
</ul>
<p>We do not collect health information through this website. Please don't send medical details by email; if a class needs adapting, a short note like "recovering from knee surgery" is enough, and your care team stays your source of medical advice.</p>
<p>We never sell or rent your personal data.</p>
<h2>Cookies</h2>
<p>This site does not set advertising or tracking cookies. Sites we link to, like YouTube, Instagram, Insight Timer, Amazon and Calendly, have their own cookie and privacy policies.</p>
<h2>Who helps us process it</h2>
<p>We use a few trusted services to run the site and newsletter: Kit (newsletter, United States), Cloudflare (hosting and email forwarding), Google (email inbox) and Calendly (bookings). Some of them store data outside Colombia. By signing up, you authorise that transfer for the purposes above. Each service protects data under its own terms.</p>
<h2>How long we keep it</h2>
<p>Newsletter data is kept while you are subscribed. When you unsubscribe we keep only the record of your consent and of your unsubscribe, as proof. Emails are kept as long as needed to help you, and no longer than 2 years after our last contact unless the law requires longer.</p>
<h2>Your rights</h2>
<p>You can at any time: know what data we hold about you; update or correct it; ask for proof of your consent; be told how we used it; withdraw your consent or ask us to delete your data (unless a legal duty requires us to keep it); and file a complaint with Colombia's Superintendencia de Industria y Comercio (SIC) after first contacting us.</p>
<h2>How to use your rights</h2>
<p>Write to <a href="mailto:{MAIL}">{MAIL}</a> with your name, the email address you used, and what you would like. We answer questions within 10 business days and requests to correct, update or delete within 15 business days, as the law requires. To leave the newsletter, use the unsubscribe link in any email.</p>
<h2>Children</h2>
<p>{LETTER} is for adults. Families who want classes for children can write to us.</p>
<h2>Changes</h2>
<p>If we change how we use your data in a meaningful way, we'll update this page and tell subscribers by email.</p>
</div></section>''')

css='''
:root{--green:#2F5D50;--clay:#B5573B;--coffee:#3E2C23;--gold:#E8A93B;--plum:#5B2150;--violet:#8E4FB0;--lavender:#B973E3;--lavender-tint:#F3E8FA;--amber:#E4833F;--cream:#FAF5EC;--white:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--cream);color:var(--coffee);font:18px/1.6 Nunito,Arial,sans-serif}
h1,h2,h3{font-family:"DM Serif Display",Georgia,serif;font-weight:400;line-height:1.15;margin:0 0 .45em}
h1{font-size:clamp(36px,5.5vw,58px);color:var(--plum)}h2{font-size:clamp(28px,3.6vw,38px)}h3{font-size:25px;color:var(--green)}
a{color:var(--green)}img{max-width:100%;display:block}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px;z-index:9}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header{padding:10px 0;border-bottom:3px solid var(--lavender);background:var(--cream)}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.logo img{width:72px;height:72px;display:block}.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--green);font-family:"DM Serif Display",Georgia,serif;font-size:30px}
nav{display:flex;flex-wrap:wrap;gap:4px 18px}nav a{text-decoration:none;font-weight:700;font-size:16px}nav a[aria-current]{border-bottom:3px solid var(--gold)}
.hero{padding:44px 0 56px}.hero .wrap,.split{display:grid;grid-template-columns:1.1fr .9fr;gap:44px;align-items:center}
.pagehead{padding:44px 0 36px}
.eyebrow{text-transform:uppercase;letter-spacing:.08em;font-size:14px;font-weight:700;color:var(--violet);margin:0 0 8px}
.lead{font-size:21px;max-width:36em}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0 8px}
.btn{display:inline-block;padding:13px 22px;border-radius:999px;font-weight:700;text-decoration:none;min-height:44px;max-width:100%;box-sizing:border-box;text-align:center}
.btn.primary{background:var(--clay);color:#fff}.btn.ghost{border:2px solid var(--green);color:var(--green)}.btn.light{background:var(--cream);color:var(--green)}
.photo{border-radius:28px;overflow:hidden;background:var(--green);aspect-ratio:4/5}.hero .photo{box-shadow:0 0 0 4px var(--cream),0 0 0 8px var(--lavender)}.photo.tall{aspect-ratio:4/5}
.photo img{width:100%;height:100%;object-fit:cover}
.cover img{max-width:340px;margin:auto;border-radius:8px;box-shadow:0 12px 30px rgba(62,44,35,.25)}
section{padding:56px 0}.band{background:var(--white)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:20px}.cards.two{grid-template-columns:1fr 1fr}
.card{background:var(--cream);border-radius:20px;padding:24px;border-top:6px solid var(--green)}
.card.clay{border-color:var(--clay)}.card.orchid{border-color:var(--plum)}.card.lavender{border-color:var(--lavender)}
.steps{padding-left:22px}.steps li{margin-bottom:10px}
.who{columns:2;padding-left:20px}.who li{break-inside:avoid;margin-bottom:6px}
.quotes{display:grid;grid-template-columns:1fr 1fr;gap:20px}
figure{margin:0}.quotes figure,.single{background:var(--white);border-left:5px solid var(--gold);padding:18px 20px;border-radius:12px}
.band .quotes figure{background:var(--cream)}
blockquote{margin:0 0 8px;font-size:17px}figcaption{font-weight:700;font-size:15px}
.pull{font-family:"DM Serif Display",Georgia,serif;font-size:26px;color:var(--green);border-left:5px solid var(--gold);padding-left:18px;margin:28px 0}.pull span{font-family:Nunito,Arial,sans-serif;font-size:15px;color:var(--coffee)}
.strip{background:var(--green);color:var(--cream);padding:14px 0;font-weight:700;font-size:15px}.strip .wrap{display:flex;flex-wrap:wrap;gap:8px 28px;justify-content:center}.strip span::before{content:'✿ ';color:var(--gold)}
.care{background:var(--cream);border-left:5px solid var(--green);padding:14px 18px;border-radius:12px;font-size:16px;margin-top:20px}
.facts{display:flex;flex-wrap:wrap;gap:10px}.facts span{background:var(--cream);border-radius:999px;padding:6px 14px;font-weight:700}
.qrs{display:flex;gap:28px;flex-wrap:wrap;margin-top:12px}.qrs figure{max-width:220px}.qr{width:200px;height:200px;object-fit:contain;background:#fff;border-radius:12px}
.gallery{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:40px}.gallery img{aspect-ratio:1;object-fit:cover;border-radius:16px;width:100%}
.faq details{background:var(--cream);border-radius:14px;padding:14px 18px;margin-bottom:12px}.faq summary{font-weight:700;cursor:pointer}
.green{background:var(--green);color:var(--cream)}.green h2,.green h3{color:var(--cream)}.green a{color:var(--gold)}.green .btn.light{color:var(--green)}
footer{padding:32px 0;font-size:15px}footer p a,.card>a:not(.btn),.cards a:not(.btn){display:inline-block;padding:10px 0}
:focus-visible{outline:3px solid var(--clay);outline-offset:3px;border-radius:4px}.note{font-size:15px;opacity:.9}
@font-face{font-family:"DM Serif Display";font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/dm-serif-display-400-latin.woff2) format("woff2")}
@font-face{font-family:Nunito;font-style:normal;font-weight:400 700;font-display:swap;src:url(/fonts/nunito-latin.woff2) format("woff2")}
.narrow>*{max-width:740px}.prose h2{font-size:28px;margin-top:1.4em}
.letter{background:var(--plum);color:var(--cream);border-top:6px solid var(--gold)}.letter h2{color:var(--cream)}.letter a:not(.btn){color:var(--lavender-tint)}.letter .btn.primary{background:var(--gold);color:var(--coffee)}.letter .signup input[type=email]{border-color:var(--lavender)}
.contactform label{font-weight:700;display:block;margin:14px 0 6px}.contactform input:not([type=checkbox]),.contactform select,.contactform textarea{width:100%;min-height:48px;padding:10px 14px;border:2px solid var(--green);border-radius:12px;font:inherit;background:#fff;box-sizing:border-box}.contactform .consent{font-weight:400;font-size:15px;display:flex;gap:10px;align-items:flex-start;margin:16px 0}.contactform button{border:0;cursor:pointer;font:inherit;font-weight:700}.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}.formerr{background:#FBE9E4;border-left:4px solid var(--clay);padding:10px 14px;border-radius:8px}
.signup label{font-weight:700;display:block;margin-bottom:6px}.signup .row{display:flex;gap:10px;flex-wrap:wrap}
.signup input[type=email]{flex:1 1 240px;min-height:48px;padding:10px 16px;border:2px solid var(--green);border-radius:999px;font:inherit;background:#fff}
.signup button{border:0;cursor:pointer;font:inherit;font-weight:700}
.signup .consent{font-weight:400;font-size:15px;display:flex;gap:10px;align-items:flex-start;margin-top:14px}.consent input{width:22px;height:22px;flex:none;margin-top:2px}
@media(max-width:780px){.hero .photo{order:-1;aspect-ratio:16/10}.hero .photo img{object-position:60% 15%}.hero{padding-top:20px}.hero .wrap,.split,.cards,.cards.two,.quotes{grid-template-columns:1fr}.who{columns:1}.gallery{grid-template-columns:1fr 1fr}.photo{aspect-ratio:4/3}}
'''
open(OUT+'/style.css','w').write(css)
open(OUT+'/favicon.svg','w').write(MARK.replace('width="40" height="40" ','').replace('aria-hidden="true"','xmlns="http://www.w3.org/2000/svg"'))
os.makedirs(OUT+'/images',exist_ok=True)
if False: open(OUT+'/images/PUT-PHOTOS-HERE.txt','w').write('''Save these files from the old site into this folder (right-click each link, "Save link as", keep the same file name):
https://www.wholisticjourney.co/images/victoriann-guiding.jpg
https://www.wholisticjourney.co/images/class-arms-raised.jpg
https://www.wholisticjourney.co/images/victoriann-meditation.jpg
https://www.wholisticjourney.co/images/outdoor-class.jpg
https://www.wholisticjourney.co/images/beach-class.jpg
https://www.wholisticjourney.co/images/victoriann-lunge.jpg
https://www.wholisticjourney.co/images/choga-cover.jpg
https://www.wholisticjourney.co/images/paypal-qr.png
https://www.wholisticjourney.co/images/bancolombia-qr-80000.png
Until you do, the pages load these photos straight from wholisticjourney.co, so they still show.
''')
open(OUT+'/_redirects','w').write(f'''/letter/* /notes/:splat 301
/letter /notes/ 301
/book-amazon https://www.amazon.com/dp/B0HLC9CJMN 302
/youtube {YT} 302
/instagram https://instagram.com/thechogachannel 302
/facebook https://www.facebook.com/WholisticJourney.co/ 302
/insight-timer {IT} 302
/chat {CAL} 302
/choga/ /book/ 301
/more-about-me/ /about/ 301
/journey/ /about/ 301
/excursions/ /about/ 301
/es/* / 302
''')

# SEO basics
pages=['/','/classes/','/book/','/work/','/about/','/faq/','/contact/','/notes/','/privacy/']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://thechogachannel.com{p}</loc></url>' for p in pages)+'</urlset>\n')
open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://thechogachannel.com/sitemap.xml\n')
