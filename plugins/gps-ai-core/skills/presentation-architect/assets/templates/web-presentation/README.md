# Web Presentation Template (reveal.js)

A GPS-AI HTML presentation starter using the reveal.js framework. Its colours and font are copies of `gps-ai-html-design-system` (Sections 2 and 3).

## Features

- Responsive design that works on any device
- Keyboard navigation (arrow keys, space bar)
- Slide numbers
- Print-friendly (print to PDF in browser)
- GPS-AI colours and Barlow font
- No installation required - uses CDN links

## Usage

### Basic customisation

1. **Change Title & Content**: Edit text within `<section>` tags
2. **Colours:** the `:root` block is a verbatim copy of `gps-ai-html-design-system` Section 2; do not edit it. Use only colour pairs from its Section 4 (amber is a fill or border on light slides, never text).

3. **Add Slides**: Create new `<section>` blocks within `<div class="slides">`

### Slide Types Included

- **Title Slide**: Opening slide with main title
- **Agenda**: Numbered list of topics
- **Content**: Bulleted points
- **Two Column**: Side-by-side comparison
- **Data/Stat**: Large number with context
- **Quote**: Blockquote with attribution
- **Next Steps**: Action items
- **Thank You/Q&A**: Closing slide

### Navigation

- **Next Slide**: Right arrow, space bar, or click right edge
- **Previous Slide**: Left arrow or click left edge
- **Slide Overview**: Press ESC (press ESC again to exit)
- **Full Screen**: Press F key
- **Print to PDF**: Add `?print-pdf` to URL, then print from browser

### Advanced customisation

**Theme:** keep `white.min.css`; other themes break GPS-AI colours.

**Responsive and analytics blocks:** reveal.js scales each slide to the screen itself, so the design system's Section 12 responsive block and Section 13 analytics block are not added to this starter. A deck published as a GPS-AI web page for the public adds the Section 13 block before it goes live.

**Add Transitions**: Modify `transition` in Reveal.initialize():
- `'slide'` (default)
- `'fade'`
- `'convex'`
- `'zoom'`

**Enable Fragments** (progressive reveal):
```html
<ul>
    <li class="fragment">Appears first</li>
    <li class="fragment">Then this</li>
    <li class="fragment">Finally this</li>
</ul>
```

## Browser Compatibility

Works in all modern browsers:
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

## Documentation

Full reveal.js documentation: https://revealjs.com/
