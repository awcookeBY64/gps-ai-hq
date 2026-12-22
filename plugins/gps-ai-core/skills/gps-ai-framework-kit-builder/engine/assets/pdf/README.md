# PDF branding assets (Framework Kit Engine v1.9, 23 Nov 2026)

Used by `pdf-brand.js` (injected into every kit page by `build_page.py`) so every kit PDF is GPS-AI branded.

| File | What it is |
|---|---|
| `Barlow-Regular-latin1.ttf`, `Barlow-Bold-latin1.ttf` | Barlow 400 and 700, cut down to the Latin-1 characters the PDF prints (about 21 KB each). Barlow: Copyright 2017 The Barlow Project Authors, SIL Open Font License 1.1, which allows embedding |
| `gpsai-logo-reverse.png` | The white GPS-AI logo for the navy header band, from the GPS-AI public site template (`src/static/assets/gpsai-logo-reverse.png`), resized to 410 x 157 |
| `discovery-qr.png` | Andrew's discovery session QR code (supplied 23 Nov 2026). It points to https://qrau.co/ynN8P6, a QR service short link that forwards to the booking page. If that service or the booking link changes, replace this file and rebuild. Printed only on lead magnet PDFs, beside the booking line |
| `pdf-brand.js` | The shared drawing code: Barlow, the logo band, the opening section (What it is, Why it matters, When to use it, How to use it; When added in engine v1.10) and the QR code |
