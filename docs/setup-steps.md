# Setup steps for CEQ (all free)

Each of these needs your logins, so only you can do them. Do them in this order. Each one takes 2 to 10 minutes.

## 1. Merge the pull request
On GitHub, open **"Website review updates: sign-up, privacy, fonts, phone layout"**. Check the preview link Cloudflare posts on the PR, then merge it. The site redeploys by itself.

## 2. Custom domain
1. In Cloudflare, go to **Workers & Pages** and open `choga-site`.
2. Go to **Settings**, then **Domains & Routes**, then **Add**, then **Custom domain**.
3. Add `thechogachannel.com`.
4. Add `www.thechogachannel.com` too if you want it.

## 3. Email forwarding (if not done yet)
1. In Cloudflare, open `thechogachannel.com` and go to **Email**, then **Email Routing**.
2. Create the address `hello@` and forward it to the inbox VictoriAnn reads. The suggestion is Hi.WholisticJourney@gmail.com.

## 4. Cloudflare Web Analytics (cookieless, no banner needed)
1. In Cloudflare, go to **Analytics & Logs**, then **Web Analytics**, then **Add a site**.
2. Choose `thechogachannel.com` and pick **automatic setup**.
3. Nothing changes in the code.

## 5. Google Search Console
1. Go to search.google.com/search-console and add a property.
2. Choose **Domain** and enter `thechogachannel.com`.
3. Pick the Cloudflare option to add the verification record automatically.
4. Go to **Sitemaps**, submit `https://thechogachannel.com/sitemap.xml`, and confirm it shows **Success**.

## 6. Bing Webmaster Tools
1. Go to bing.com/webmasters.
2. Choose **Import from Google Search Console**. It takes about a minute.

## 7. Google Business Profile (local listing for Envigado)
1. Go to business.google.com and choose **Add business**.
   - Name: **Choga with VictoriAnn**.
   - Category: **Yoga instructor**.
   - Set it up as a **service-area business** that serves Envigado, Medellín and online. Hide the street address.
   - Add the website, Instagram, YouTube and the Calendly link.
2. Description (draft, about 600 characters, no health claims):

   > Choga is chair yoga for real bodies on real chairs, taught in English by VictoriAnn Mellah from Envigado. Gentle seated movement, mindful breathing and a restful guided meditation, with no mat and no flexibility required. Join a live online class, book a private or small-group class in Envigado or Medellín, or bring Choga at Work to your team with desk yoga and breath breaks. VictoriAnn has taught yoga for 16 years and is the author of *Choga: Rehabilitation Chair Yoga*. Come as you are. Bring a chair.

3. Google will ask to verify by video or postcard. Follow its steps.

## 8. Kit (The Choga Letter)
1. Create a free account at kit.com, ideally with the email VictoriAnn will send from.
2. Kit asks for a mailing address for the email footer, as the law requires. Use a business or P.O. address, not a home address if you can avoid it.
3. Go to **Grow**, then **Landing Pages & Forms**, then **Create new**, choose **Form** then **Inline**, and name it "The Choga Letter".
4. In the form's **Settings**:
   - Turn **Send incentive email** on. This is the double opt-in, where people click to confirm.
   - Write the confirmation email in VictoriAnn's voice.
5. Go to **Subscribers**, then **Custom fields**, and add two fields: `source` and `consent`.
6. Open the form's embed code and copy the number in `app.kit.com/forms/NUMBER/subscriptions`. **Send me that number.** I'll switch the site's sign-up from the email link to the real form.

## 9. Fill the privacy notice blanks
Send me these four things and I'll fill them in:
- The legal name and NIT or ID of Wholistic Journey.
- A postal address.
- How long to keep email conversations. Two years is suggested.
- The publication date.

Have the compliance reviewer, or a Colombian lawyer when budget allows, give it a final read.

## 10. Turn on the n8n workflows
Open the folder **Choga with VictoriAnn** in n8n. For each workflow:
- Open the sticky note on its canvas.
- Connect the credentials it lists.
- Replace `REPLACE_WITH_ALERT_EMAIL` with your alert inbox.
- Click **Activate**.

Suggested order:
1. Uptime check.
2. Monthly site sweep.
3. Weekly scoreboard. This needs a free YouTube Data API key from console.cloud.google.com.
4. New video announcer. Put the YouTube channel ID in the feed URL. You'll find it in YouTube Studio under Settings, then Channel, then Advanced settings.
5. Consent log. Turn this on once Kit is ready.
6. Export to GitHub. This needs a fine-grained GitHub token for `choga-site` only, with Contents set to read and write.
