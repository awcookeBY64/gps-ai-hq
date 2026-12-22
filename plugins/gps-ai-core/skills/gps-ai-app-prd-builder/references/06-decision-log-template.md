# 06 - Decision log

A dated record of every choice and why it was made. It saves re-arguing old decisions and tells a
future builder (or a client) why the app is the way it is.

## 1. Rules

1. **Append-only.** Never delete or rewrite an entry. If a decision changes, add a new entry and
   mark the old one "Superseded by D<n>".
2. **Log at the moment of decision,** not at the end of the session.
3. **Every Claude default is logged** so Andrew can review them in one place.
4. **Inherited decisions** from existing materials are logged once, with their source file.
5. **Provisional entries** (high-stakes, Andrew not yet asked or not yet answered) are logged
   with type "PROVISIONAL - awaiting Andrew's call" and the recommendation. They become
   "Andrew's call" when he answers.

## 2. Entry format (five fields)

```
# Decision Log - <App name> (<Project ID>)

| # | Date | Decision | Options considered | Reason | Type |
|---|---|---|---|---|---|
| D1 | 2026-10-01 | Tier 2 (small app with stored data) | Tier 1; Tier 2 | Saves email addresses | Andrew's call |
| D2 | 2026-10-01 | Payments via Stripe, built so other providers can be added | Stripe; PayPal; Square | Lowest setup effort, AUD support; no lock-in | Andrew's call |
| D3 | 2026-10-01 | Button wording "Get my report" | "Submit"; "Get my report" | Clearer action | Claude default - review if needed |
| D4 | 2026-10-01 | Data stored in Supabase Sydney region | Sydney; US | Keeps personal data in Australia | PROVISIONAL - awaiting Andrew's call |
```

Type is exactly one of: **Andrew's call** · **Client's call** · **Claude default - review if
needed** · **PROVISIONAL - awaiting Andrew's call** · **Inherited - confirmed <date> in <file>**.

## 3. What counts as high stakes (stop and ask)

Money (prices, payment providers, fees) · personal data (what, where, how long) · security
(access, logins, secrets) · ongoing costs · legal obligations (privacy, spam, consumer law) ·
anything clients or the public see (wording of promises, branding, results).
When in doubt, treat it as high stakes.
