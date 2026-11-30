# Choga with VictoriAnn: website

Source for **[thechogachannel.com](https://thechogachannel.com)**, the home of Choga (chair yoga) with VictoriAnn, from Envigado, Colombia.

*"Come as you are. Bring a chair."*

## Case study

**Challenge.** A yoga teacher with 16 years of teaching, a published book and a loyal local following had a scattered brand: three business names (Wholistic Journey, NamaStay Seated, Yoga Mobile Studio), an older site with stale schedules, no email list, and close to zero budget.

**My role.** Product lead and builder. I directed a team of 16 specialised AI agent roles (brand strategist, compliance reviewer, SEO, content, and others). A person approved every publish, every spend and every health-related claim.

**Approach.**
1. Brand audit, then one master brand: **Choga**, with VictoriAnn as its face and Envigado as its home.
2. A channel style guide covering YouTube, Instagram, Facebook, Insight Timer, WhatsApp and email.
3. A 7-page static site built with a small Python generator, with no framework and no paid tools.
4. An expert review covering design, accessibility (WCAG 2.2 AA basics), on-page SEO and conversion. Fixes are in this repo; see [docs/web-review.html](docs/web-review.html).
5. n8n automations that only ever produce drafts for a person to approve: see [n8n/README.md](n8n/README.md).

Full write-up with before/after screenshots: **[docs/case-study.md](docs/case-study.md)**.

**Constraints we designed for.**
- Zero cost: Cloudflare Pages, Google Fonts, free tiers only.
- Health language: no cure, heal or treat claims, a safety note on the pages, and testimonials used only when they make no outcome claims.
- Privacy: Colombia's Ley 1581 (consent before email), and no personal data or keys in this repo.

**Results so far.**
- The site is about 1.2 MB in total.
- Every page has exactly one H1 and alt text on every image.
- The brand colours pass contrast checks.
- Every page has structured data (Person, Book), a sitemap, and short links (`/book-amazon`, `/youtube`, `/insight-timer`).
- Metrics like PageSpeed, sign-ups and weekly engaged audience will be added after launch.

## Structure

```
site/            the deployable static site (Cloudflare Pages output directory)
scripts/build.py generates the HTML pages into site/ (images, 404 and _redirects live in site/)
docs/            review and case-study material
```

## Build and deploy

```bash
python3 scripts/build.py        # rewrites the pages in site/
```

Hosted on **Cloudflare Workers (static assets)**, connected to this repo. `wrangler.jsonc` sets the asset folder (`site/`), the 404 page and trailing-slash handling. Cloudflare's build runs `npx wrangler deploy` on every push to `main`; other branches get preview URLs.

## Roadmap

- **Email sign-up.** Built (with consent checkbox and privacy notice); switches to the Kit form once `KIT_FORM_ID` is set.
- **Analytics and search.** Cloudflare Web Analytics (cookieless), Search Console and Bing Webmaster Tools.
- **n8n workflows.** Built and inactive until credentials are added (see [n8n/README.md](n8n/README.md)).
- **Spanish pages,** after a fluent reviewer has checked them.

---
Code: MIT (see [LICENSE](LICENSE)). Content, photos and the Choga brand: © Wholistic Journey / VictoriAnn Mellah, all rights reserved.
