# Case study: rebranding a chair-yoga teacher on a zero budget

**Client:** VictoriAnn Mellah, creator of Choga (chair yoga), Envigado, Colombia
**My role:** product lead and builder, directing a team of specialised AI agents, with a human approving every publish, spend and health-related claim
**Timeline:** brand audit to live site in one day (29 Nov 2026)
**Budget:** domain only (about USD 10/year); everything else on free tiers

## The challenge
- **A scattered brand.** Three names were in use (Wholistic Journey, Namastay Seated, Yoga Mobile Studio), and the old site leaned on stale schedules.
- **No way to stay in touch.** Visitors had no option to join an email list, so anyone who wasn't ready to book was simply lost.
- **Sensitive subject matter.** Many students are recovering from surgery or illness, so every word had to stay clear of medical claims.
- **Colombian privacy law.** Ley 1581 requires prior, express and informed consent before collecting an email address.

## Approach
1. **Brand audit and architecture.** One master brand, **Choga**, with VictoriAnn as its face and Envigado as its home. The other names became program lines: Namastay Seated, Choga Recovery, Choga at Work and Teacher Training. The tagline is her own words: "Come as you are. Bring a chair."
2. **Style guide for every channel:** YouTube, Instagram, Facebook, Insight Timer, WhatsApp and email.
3. **Static site, no framework.** A 300-line Python generator builds the pages. The site is hosted on Cloudflare from GitHub, so every push deploys.
4. **Expert review in four parts:** design, accessibility (WCAG 2.2 AA basics), SEO and conversion. Each fix was then re-tested in a real browser at phone and desktop widths.
5. **Compliance designed in:**
   - a safety note in the footer and the book's own care note on the book page;
   - only testimonials that make no outcome claims;
   - a banned-word scan, run on AI drafts and monthly on the live site;
   - a Ley 1581 privacy notice;
   - a consent checkbox plus double opt-in, with a separate consent log.
6. **Automation with a human in the loop.** Six n8n workflows: drafts, reports and alerts only. See [n8n/README.md](../n8n/README.md).

## Before and after

| | Before | After |
|---|---|---|
| Home page (desktop) | ![before](screenshots/before-desktop.png) | ![after](screenshots/after-desktop.png) |
| Home page (phone) | ![before](screenshots/before-phone.png) | ![after](screenshots/after-phone.png) |

| Measure | Before | After |
|---|---|---|
| Home page weight (local test) | 431 KB + 4 third-party requests | 239 KB, 0 third-party requests |
| Image folder | 2.5 MB | 1.2 MB |
| Email sign-up | none | on home, book and /letter/, with consent |
| Privacy notice | none | Ley 1581 notice |
| Brand on the home page | "Wholistic Journey" logo with "Rehabilitation Choga" | "choga", one name everywhere |
| Structured data | none | Person and Book JSON-LD, sitemap, canonical tags |

## Results to add after launch
- PageSpeed scores for mobile and desktop.
- Choga Letter sign-up rate.
- Search Console impressions and click-through rate (target: 3% by day 90).
- Weekly engaged audience (from the n8n scoreboard).

## What I'd show in an interview
- **Separating roles.** The AI agents research and draft; a person approves.
- **Designing for vulnerable users.** Readable type, large tap targets, keyboard focus, no pressure tactics, and safety notes.
- **Zero-budget engineering.** A static site, free hosting and free tools, with an upgrade path only once revenue covers it.
