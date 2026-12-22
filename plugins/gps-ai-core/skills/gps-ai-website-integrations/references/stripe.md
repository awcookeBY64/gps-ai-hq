# Stripe

Read for anything about taking payment on a GPS-AI public site: set-up, test, switching to live, charge day, refunds, cancellations, receipts and tax invoices.

## Contents
1. How it works on a GPS-AI site
2. Set up and test
3. Switch to live
4. Charge day (save-a-card mode)
5. Refunds and cancellations
6. Receipts and tax invoices
7. Known problems and watch-outs

## 1. How it works on a GPS-AI site

- The public site template does the Stripe work in two functions (`enrol.js` starts the checkout; `enrol-confirm.js` confirms it and writes the `<prefix>-enrolled` tag). Both read prices, codes, dates and the mode from `site.json` through `lib/pricing.js` and `lib/facts.js`. Never type a price or code into a page or function.
- **Two modes** (`enrolment.mode`): `setup` saves a card and charges nothing until charge day (the sprint pattern); `pay` takes payment at once (simple paid events).
- **One key**, `STRIPE_SECRET_KEY`: the live key (`sk_live_`) in the **Production** context only; the test key (`sk_test_`) in every other context. The template refuses a live key on a practice copy. A test key on the live site (unless the tag prefix is `zz-`, a rehearsal) is not used: the person is tagged `<prefix>-enrol-manual` and followed up by hand.
- **Customer metadata** written on every checkout: `site`, `org`, `people`, `team`, `code`, `code_valid`, `list_total_aud`, `amount_due_aud`, `charge_at`, `ref`, `partner`, `commission_pct`. `enrol-confirm` only tags people whose checkout carries this site's `site` value.
- **The `enrolled` tag** is written only after Stripe confirms the card or payment. If the card step could not open, the person gets `<prefix>-enrol-manual` and is told they are not enrolled yet.
- Prices are whole dollars, GST-inclusive. **No card surcharges** on Australian cards (banned from 1 October 2026).
- Some older GPS-AI sites (for example the ADM webinar) use a Stripe **payment link** instead of Checkout. That is fine for a one-price sale with no codes; for codes, people counts or save-a-card, use the template's Checkout.

**Reading Stripe.** Claude may not be able to read Stripe directly. If not, Andrew exports **Customers** as a CSV with the metadata columns (Stripe, **Customers**, **Export**) to his folder, and Claude works from that.

## 2. Set up and test

1. Facts first: `enrolment` (`mode`, `opensAt`, `closesAt`, `places`, `startsAt`, `chargeAt`, `cancelBy`) and `pricing` in `site.json`, agreed with Andrew and in Part 2 of the Notion page.
2. **Andrew, in Stripe** (Test mode switched on, top right): **Developers**, **API keys**, reveal the test secret key and copy it.
3. **Andrew, in Netlify**: **Project configuration**, **Environment variables**, add `STRIPE_SECRET_KEY`, choose **Different value for each deploy context**, paste the test key into **Branch deploys** and **Deploy previews** (and the other non-production contexts). Leave Production empty for now. Save, then rebuild the practice copy (an empty commit to `preview`; `environment-variables.md`).
4. Test with `gps-ai-website-testing` (enrolment script) on the practice copy: Stripe's page shows the test label; card `4242 4242 4242 4242`, any future expiry, any CVC. Expect the thank-you page, a test customer with the right metadata, and the tags `<prefix>-enrol-started`, `<prefix>-code-<code>` (if a code), `<prefix>-enrolled`.

## 3. Switch to live

1. **Check it is a real site first.** A rehearsal site (tag prefix starting `zz-`, for example the "GPS-AI Test Workshop") never goes live: its build refuses `liveReady`, and its test key is allowed everywhere on purpose. Say so and stop.
2. **Check the test really passed**, from evidence rather than "it worked": a Stripe test customer with this `site` and the right metadata, the tags `<prefix>-enrol-started` and `<prefix>-enrolled` on the test contact, and the clean-up list from `gps-ai-website-testing` empty. Then Andrew's yes.
3. Check Stripe has the business details and tax invoice settings (ABN, GST) under **Settings**, **Business**; this was confirmed for GPS-AI on 4 Nov 2026, so check rather than redo. Stripe's checkout shows the registered trading name, Blue Sky GPS (`legal.tradingName`): that is correct (decided 6 Nov 2026), and the enrolment page explains it in one line beside the payment button ("Payments are taken by Blue Sky GPS, the business behind GPS-AI.").
4. **Receipt emails, before the first real paid site** (both modes: the charge on charge day sends one too): **Andrew**, in Stripe with Test mode off: **Settings**, **Customer emails**, switch on **Successful payments**. Without it no receipt is sent, although the thank-you page says one is coming (section 6). If Stripe's screens have moved, ask for a screenshot.
5. Going live with Stripe goes together with the site going live (`site.liveReady`, owned by `gps-ai-public-site-builder` with Andrew's yes): until then `main` shows only a holding page, so the live key can be added early but cannot be used.
6. **Andrew**: in Stripe with Test mode off, copy the live secret key; in Netlify, paste it into the **Production** value of `STRIPE_SECRET_KEY` only. Then a new deploy of `main` (with Andrew's yes if the site is already live; `gps-ai-website-publish-and-verify`).
7. Live check with `gps-ai-website-publish-and-verify`. To prove the live set-up, and only once enrolment is open (the live site enforces the dates): Andrew enrols once with his own card and a live-test identity from `gps-ai-website-testing` (for example `+livetest1`). First confirm with `mailchimp-journey-builder` which Journey the `<prefix>-enrolled` tag starts. In save-a-card mode nothing is charged: check the customer appears in live mode; Andrew then deletes it the same day (his click, after his yes: Claude never deletes a live-mode customer) and the tags are removed (testing clean-up). In pay-now mode, Andrew refunds it the same day. Never a test card on the live site.

## 4. Charge day (save-a-card mode)

After `enrolment.chargeAt` (and after `enrolment.cancelBy` has passed):
1. Claude prepares the list from Stripe (customers with this `site` value and a saved card), showing organisation, people, code, partner and `amount_due_aud`, and excluding test addresses. A hand-built site names its fields differently: read its README and functions (the AI Rollout Sprint's customers have no `site` field, and their amount is in `charge_on_19_feb_aud`, watch-out 7).
2. Andrew checks the list against cancellations received by `enrolment.cancelBy`.
3. **Andrew**, in Stripe, for each customer: open the customer, charge the saved card for `amount_due_aud` with the description "<site name>: <organisation>". The exact clicks are in the newest Enrolment and Stripe Pack (section 03, in the sprint's Marketing folder); if Stripe's screens have changed, ask Andrew for a screenshot and talk him through what he sees. One customer at a time; Claude reads out the next one. Practise one charge on a test customer before the first real charge day.
4. Afterwards Claude checks every payment succeeded and lists any failed card for Andrew to follow up by email.

## 5. Refunds and cancellations

- **Before charge day (setup mode)**: a cancellation means simply not charging. Andrew adds a note on the customer ("Cancelled <date>, not charged"); nothing is refunded because nothing was taken. Remove the `<prefix>-enrolled` tag in Mailchimp so no further participant emails go out (ask `mailchimp-journey-builder` if a Journey is mid-way).
- **After payment**: the site's terms decide (for the sprint: no refund after the charge; the participant keeps recordings and materials or takes a credit towards a future cohort). Claude quotes the terms page; the decision is Andrew's.
- **A refund Andrew approves**: in Stripe, **Payments**, open the payment, **Refund**, full or partial amount, reason, **Refund**. Stripe emails the receipt. Then remove the participant's tags and hub access (`gps-ai-member-hub-builder`) if they are leaving.
- **Partner commission** on a refunded place is not paid; note it on the customer.

## 6. Receipts and tax invoices

- Pay-now: Stripe emails receipts only when **Settings**, **Customer emails**, **Successful payments** is on (never in test mode; switched on in section 3 step 4). The thank-you page says: "Your payment has gone through. Your receipt will come by email from Stripe. If it hasn't arrived within an hour, email Andrew." So a missing receipt reaches Andrew rather than being lost.
- Save-a-card: the receipt comes from the charge on charge day.
- A receipt is a valid tax invoice only if Stripe holds the supplier name, ABN and GST settings. The supplier on GPS-AI terms pages is in `site.json` `legal`: `legal.supplier` is the legal entity, and `legal.tradingName` (Blue Sky GPS) is added to the supplier line in the terms and privacy policy. Keep the trading name out of `legal.supplier`.

## 7. Known problems and watch-outs

1. **Places are shown, not counted** (`enrolment.places`). Watch the number of enrolments in Stripe and set `enrolment.closesAt` to now when full.
2. **Leaving Stripe drops `?preview=`** from the address when testing the enrolment page, so the return page shows today's state. Expected; add the switch again by hand.
3. **People tagged `<prefix>-enrol-manual`**: their details are in Netlify Forms and Mailchimp; send each a Stripe payment link or invoice by hand within one working day.
4. **Settings apply only after a new deploy.**
5. **Apple Pay and Link** may show on Stripe's checkout. Both are card payments, so money, refunds and save-a-card work the same way; they stay on (decided 6 Nov 2026). In every test, untick "Save my information with Link" (`gps-ai-website-testing`).
6. **Mailchimp status does not stop an enrolment.** Someone who unsubscribed can still enrol: their tags are written for the record and their status is not changed, so they get no participant emails, and the enrolment page does not flag them in Netlify Forms (only registration and recording requests do). Tag counts miss them too once archived. The check is `gps-ai-website-testing` Workflow 4, "Once per cohort" (Andrew, 11 Nov 2026): after enrolment closes and before the hub invitations, each of this site's live Stripe customers is looked up in Mailchimp (on a hand-built site with no `site` field, as its README says); anyone unsubscribed, archived, cleaned (bounced) or pending gets nothing added and nothing changed (a tag can start a Journey or re-subscribe someone who opted out), and Andrew emails them the joining details himself. Follow the steps there (who opens what, `find` only, test addresses excluded, counts only), not this summary.
7. A date inside a metadata field name (the live sprint's `charge_on_19_feb_aud`) is the old pattern: the template uses `amount_due_aud` plus `charge_at`.
