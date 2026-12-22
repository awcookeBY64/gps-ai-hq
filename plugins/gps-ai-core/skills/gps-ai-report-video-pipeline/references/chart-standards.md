# Chart Standards - GPS-AI Report-Video Pipeline

Validated against a real overlap bug (July 2026 pilot): an early chart
version placed the "Overall" reference-line label directly on the plot
area, where it collided with the x-axis band labels. Fixed by reserving
dedicated headroom rather than trying to nudge text positions by eye.

## R/A/G colour mapping

GPS-AI's existing brand tokens already function as a Red/Amber/Green
system - do not invent a separate green:

```python
# Copied from gps-ai-document-style-system (brand.js); keep in step if it changes.
NAVY = "#1F3864"
TEAL = "#007C8A"     # = "Green" equivalent: High / Ready / Leading
AMBER = "#F5A623"    # = Medium: Emerging / Developing
DANGER = "#C0392B"   # = Low: Not Ready

def rag_color(score, low_max=3.0, high_min=4.8):
    if score <= low_max:
        return DANGER
    elif score < high_min:
        return AMBER
    else:
        return TEAL
```

Band thresholds vary by instrument - confirm the actual band boundaries
against the specific report's own scoring table (Ref: diagnostic
analyser's locked Q-Dimension mapping) rather than assuming the AI
Readiness Diagnostic's 3.0/4.8 split applies universally.

## Overlap prevention checklist

Before finalising any chart:

1. **Reserve headroom.** Set `ylim`/`xlim` with explicit padding for any
   reference-line label, title, or subtitle - never let auto-layout
   place them flush against data.
2. **Separate the legend into its own reserved band** below the plot
   (`bbox_to_anchor` with a negative y-offset), never overlapping tick
   labels.
3. **Verify text width programmatically**, not by eye:
   ```python
   from PIL import ImageDraw, ImageFont, Image
   img = Image.new("RGB", (10, 10))
   d = ImageDraw.Draw(img)
   f = ImageFont.truetype(FONT_PATH, size)
   assert d.textlength(text, font=f) < available_width
   ```
   This caught a real bug: the full Calendly URL (`calendly.com/growth-
   and-profit/gps-ai-discovery-session`) overflowed a 900px CTA button at
   26pt - fixed by widening the button and dropping to 24pt, with an
   explicit assertion left in the build script so it fails loudly if it
   recurs on a different URL length.
4. **Spot-check the rendered image** before presenting - view it, don't
   just trust the code ran without error.

## Slide type / colour semantics (from gps-ai-document-style-system)

| Slide type | Background | Use for |
|---|---|---|
| DARK | Navy | Title, section dividers, CTA, stage/methodology markers |
| WHITE | White/light grey | Content, charts, analytical insight, quotes |
| AMBER | Amber | Action/priority content ONLY - never calm analytical content |

Never use Amber as body text on a white/light background (contrast
failure) - Amber is a background-fill colour paired with Navy text, not
a text colour on light backgrounds.
