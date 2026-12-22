# PPTX Colour Semantics Checklist

GPS-AI presentations use colour as a communication system, not just decoration. This checklist audits whether the emotional signal carried by each colour aligns with the content it frames.

Load this file for **Mode 3 (PPTX Audit)** and **Mode 3B (PPTX Build)** - run checks G1-G8 after completing sections A-F.

## Contents
1. Colour Signal Rules (copied from the style system)
2. G1 - Teal on danger content
3. G2 - Danger Red applied consistently to risk slides
4. G3 - IS vs ISN'T colour contrast
5. G4 - Amber text on navy only
6. G5 - White icons on light backgrounds
7. G6 - Activity slides correctly amber
8. G7 - Danger-red icon contrast on pale red cards
9. G8 - Icon circle backgrounds solid
10. Reporting Format (Section G)

---

## Colour Signal Rules (copied from the style system)

The owner is `gps-ai-document-style-system`, "PowerPoint colour system"; contrast figures are in `gps-ai-html-design-system` Section 4. This checklist names the values it checks. If the owner ever differs, the owner wins: report it and correct this table.

| Colour | Hex | Signal | Permitted use | Prohibited use |
|---|---|---|---|---|
| Teal | `#007C8A` | Trust, safety, confirmation | IS panels, affirmative statements, CTA elements, positive feature highlights, tick/check icons | Danger/risk content, hallucination slides, error states, ISN'T panels, warnings |
| Amber | `#F5A623` | Action, participation, energy | Activity slide backgrounds, timer graphics, action highlights on navy | Text on white (2.0:1), teal (2.4:1) or danger red (2.7:1) - all fail WCAG AA; calm instructional content |
| Navy | `#1F3864` | Authority, depth, structure | Dark slide backgrounds, headings, structural shapes | Approachable or warm content that needs softening |
| Danger Red | `#C0392B` | Risk, caution, scepticism required | Risk/failure/hallucination slides, ISN'T panels, warning banners, error/failure-mode cards | Trust content, CTA buttons, general emphasis, positive framing |
| White | `#FFFFFF` | Clarity, space | Icon colour on dark/coloured backgrounds; content slide backgrounds | Icon colour on light/pale/cream card backgrounds (invisible - contrast < 1.5:1) |

---

## G1 - Teal on danger content

**Check:** Does any slide about hallucination, AI risk, data errors, failure modes, compliance violations, or ISN'T content use teal as its primary card background, panel colour, or header colour?

- ✅ PASS: Danger/risk slides use Danger Red (`#C0392B`) and pale red (`#FDECEA`) - not teal
- 🔴 FAIL: Teal card backgrounds or teal structural colour on any hallucination, error, risk, or ISN'T slide

**Why this matters:** Teal signals safety. Using it on risk content tells participants the material is safe when it isn't. This is a design-level misinformation failure.

---

## G2 - Danger Red applied consistently to risk slides

**Check:** Every slide whose primary subject is risk, failure, hallucination, or scepticism-required content uses Danger Red (`#C0392B`) as its accent or structural colour.

- ✅ PASS: Risk slides have danger-red headers, card borders, card titles, and/or footer banners
- 🟡 WARN: Risk slide uses neutral grey - no signal either way (misses the opportunity)
- 🔴 FAIL: Risk slide uses teal, green, or any trust-signal colour as its structural colour

---

## G3 - IS vs ISN'T colour contrast

**Check:** Where a slide compares AI capabilities vs limitations, or correct vs incorrect content, the IS/affirmative panel uses teal and the ISN'T/deny panel uses Danger Red.

- ✅ PASS: Two-panel comparison uses teal (IS) and danger-red (ISN'T), clearly differentiated
- 🟡 WARN: Both panels use neutral colours - contrast exists but signal is lost
- 🔴 FAIL: ISN'T panel uses teal or any trust-signal colour

---

## G4 - Amber text on navy only

**Check:** Amber (`#F5A623`) is only used as text or icon colour on navy, or as a background colour for activity slides. Amber on teal (2.4:1) or danger red (2.7:1) fails.

Amber on white: contrast ratio 2.0:1 - fails WCAG AA.
Amber on light (`#F4F6F9`): contrast ratio 1.9:1 - fails WCAG AA.

- ✅ PASS: Amber text appears only on navy; amber used as background only on activity slides
- 🔴 FAIL: Amber text on white, cream, or light card backgrounds anywhere in the deck

---

## G5 - White icons on light backgrounds

**Check:** No icon rendered as white (`#FFFFFF`) appears on a white, cream, pale red, or other light-coloured background.

White icon on `#FDECEA` (pale red): contrast ratio < 1.5:1 - invisible.
White icon on `#FFFFFF` (white): contrast ratio 1:1 - completely invisible.

- ✅ PASS: Icons on light/pale backgrounds use a coloured variant - danger-red (`#B91C1C`) on pale-red cards, teal (`#007C8A`) on white cards, navy on amber slides
- 🔴 FAIL: White icon on any non-dark background

**Common failure mode:** A deck built primarily with white icons for dark slides reuses those same icon definitions on light-background cards. Every icon definition must specify its background context and be assigned the correct colour for that context.

---

## G6 - Activity slides correctly amber

**Check:** Every timed participant activity slide uses amber as its background - not white, not navy.

- ✅ PASS: All activity/exercise/reflection slides have amber background (`#F5A623`)
- 🟡 WARN: Some activity slides are white - participants won't recognise the activity signal consistently
- 🔴 FAIL: No amber activity slides exist in a workshop or training deck

---

## G7 - Danger-red icon contrast on pale red cards

**Check:** Warning/alert icons on pale red card backgrounds (`#FDECEA`) use Danger Red (`#B91C1C`) - not white.

This is a specialisation of G5 for the specific case of warning-triangle or alert icons on hallucination/risk cards.

- ✅ PASS: `FaExclamationTriangle` or equivalent warning icon rendered as `#B91C1C` on `#FDECEA` cards
- 🔴 FAIL: Warning icon rendered as white on pale red background - effectively invisible

---

## G8 - Icon circle backgrounds solid

**Check:** Where icons appear inside coloured circles, the circle shape is a solid filled shape (rendered as a separate layer behind the icon). Some icons have hollow centres (FaBan, FaTimesCircle, ring shapes) - any element placed behind them shows through.

- ✅ PASS: Icon circles use a solid `pres.shapes.OVAL` or `RECTANGLE` with solid fill rendered behind the icon; no text or numbers placed inside the same layer as the icon
- 🟡 WARN: Icon placement untested for hollow-centre icons - verify with visual QA
- 🔴 FAIL: Number or text visible through the hollow centre of an icon (e.g. "03" showing through FaBan's hollow), or number label placed inside the circle layer

**Fix pattern:** Move number labels outside the circle entirely - render them as a small text element in the top corner of the card. Never place a label in the same XY area as the icon.

---

## Reporting Format (Section G)

Add to the Mode 3 report after Section F (Voice):

```
COLOUR SEMANTICS:
  [G1] Teal/danger separation    ✅ / 🟡 / 🔴
  [G2] Danger Red on risk slides ✅ / 🟡 / 🔴
  [G3] IS vs ISN'T contrast      ✅ / 🟡 / 🔴
  [G4] Amber text on navy only   ✅ / 🟡 / 🔴
  [G5] White icons/light bg      ✅ / 🟡 / 🔴
  [G6] Activity slides amber     ✅ / 🟡 / 🔴
  [G7] Danger icon contrast      ✅ / 🟡 / 🔴
  [G8] Icon circle solidity      ✅ / 🟡 / 🔴
```

**Delivery gate:** Any 🔴 in G1, G4, or G5 blocks delivery - these are direct brand and legibility failures. All others are strong warnings: resolve before the next version, recommend fix if source is available.
