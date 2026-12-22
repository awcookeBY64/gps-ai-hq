/* Framework Kit Engine v1.9 (23 Nov 2026; opening section v1.10, 26 Nov 2026): GPS-AI branding for every kit PDF. build_page.py adds PDFB (fonts, logo,
   and the discovery QR code on lead magnet pages) before this. Every function falls back to the plain v1.8 look if an
   asset is missing, so a PDF is never lost to branding. */
function pdfFont(doc) {
  try {
    if (typeof PDFB !== 'undefined' && PDFB.r && PDFB.b) {
      doc.addFileToVFS('Barlow-Regular.ttf', PDFB.r); doc.addFont('Barlow-Regular.ttf', 'Barlow', 'normal');
      doc.addFileToVFS('Barlow-Bold.ttf', PDFB.b); doc.addFont('Barlow-Bold.ttf', 'Barlow', 'bold');
      return 'Barlow';
    }
  } catch (e) { /* plain font below */ }
  return 'helvetica';
}
function pdfBand(doc, W, M, label, font, navy) {
  doc.setFillColor(...navy); doc.rect(0, 0, W, 18, 'F');
  let logo = false;
  if (typeof PDFB !== 'undefined' && PDFB.logo) { try { doc.addImage(PDFB.logo, 'PNG', M, 4, 26.1, 10); logo = true; } catch (e) { logo = false; } }
  doc.setTextColor(255, 255, 255);
  if (!logo) { doc.setFont(font, 'bold'); doc.setFontSize(12); doc.text('GPS-AI', M, 11); }
  doc.setFont(font, 'normal'); doc.setFontSize(10);
  const L = doc.splitTextToSize(label, W - 2 * M - 34);
  doc.text(L.slice(0, 2), W - M, L.length > 1 ? 8.5 : 11, {align: 'right'});
}
/* The opening section on page 1, from the wording already approved on the page: the lede, Why it matters, When to use it
   (v1.10, in the page's own order) and How to use it. `when` is optional, so older callers still work. */
function pdfIntro(api, what, why, how, col, when) {
  if (!what && !(why || []).length && !(how || []).length && !(when || []).length) return;
  if (what) { api.heading('What it is', col, null); api.para(what, 10.5); }
  if ((why || []).length) { api.heading('Why it matters', col, null); why.forEach(([h, t]) => api.item('•', h, t)); }
  if ((when || []).length) { api.heading('When to use it', col, null); when.forEach(([h, t]) => api.item('•', h, t)); }
  if ((how || []).length) { api.heading('How to use it', col, null); how.forEach(([h, t], i) => api.item((i + 1) + '.', h, t)); }
  api.rule();
}
function pdfHasQr() { return typeof PDFB !== 'undefined' && !!PDFB.qr; }
/* v1.9: the booking invitation that ends every lead magnet PDF. A tinted box: the edition's own heading and paragraph,
   who the session is with, three benefits (contact standards Reference 03, General / First contact), a clickable button
   and booking link (tracked as utm_medium=pdf), a clickable email, and the QR code (also clickable). */
function pdfBooking(api, o) {
  const doc = api.doc, M = api.M, W = api.W, F = o.font, NAVY = o.navy, TEAL = o.teal, BODY = o.body;
  const qr = pdfHasQr(), qw = 30, inner = W - 2 * M - 12 - (qr ? qw + 8 : 0);
  doc.setFontSize(14); const H = doc.splitTextToSize(o.clean(o.heading), inner);
  doc.setFontSize(10.5); const B = o.body_text ? doc.splitTextToSize(o.clean(o.body_text), inner) : [];
  doc.setFontSize(11); const WHO = doc.splitTextToSize(o.clean(o.who), inner);
  const bens = (o.benefits || []).map(b => doc.splitTextToSize(o.clean(b), inner - 6));
  /* the box's height, measured the same way the drawing below moves down the page */
  const h = 6 + H.length * 6.2 + 2 + (B.length ? B.length * 5 + 3 : 0) + WHO.length * 5.4 + bens.reduce((s, l) => s + l.length * 5 + 1, 0) + 3 + 14 + 5.5 + 5;
  api.keep(Math.max(h, qr ? qw + 22 : 0) + 6);
  let y = api.at() + 2; const top = y - 6, x = M + 6;
  doc.setFillColor(230, 244, 244); doc.rect(M, top, W - 2 * M, Math.max(h, qr ? qw + 22 : 0), 'F');
  doc.setFillColor(...TEAL); doc.rect(M, top, 2.2, Math.max(h, qr ? qw + 22 : 0), 'F');
  doc.setFont(F, 'bold'); doc.setFontSize(14); doc.setTextColor(...NAVY); doc.text(H, x, y + 2); y += H.length * 6.2 + 2;
  if (B.length) { doc.setFont(F, 'normal'); doc.setFontSize(10.5); doc.setTextColor(...BODY); doc.text(B, x, y); y += B.length * 5 + 3; }
  doc.setFont(F, 'bold'); doc.setFontSize(11); doc.setTextColor(...NAVY); doc.text(WHO, x, y); y += WHO.length * 5.4;
  doc.setFont(F, 'normal'); doc.setFontSize(10.5); doc.setTextColor(...BODY);
  bens.forEach(L => { doc.setTextColor(...TEAL); doc.text('•', x + 1, y); doc.setTextColor(...BODY); doc.text(L, x + 6, y); y += L.length * 5 + 1; });
  y += 3;
  /* the button */
  doc.setFont(F, 'bold'); doc.setFontSize(11); const bt = o.clean(o.button), bw = doc.getTextWidth(bt) + 12;
  doc.setFillColor(...TEAL); doc.roundedRect(x, y - 1, bw, 9, 1.5, 1.5, 'F'); doc.setTextColor(255, 255, 255); doc.text(bt, x + 6, y + 5);
  doc.link(x, y - 1, bw, 9, {url: o.url}); y += 14;
  /* the link and the email, both clickable */
  doc.setFont(F, 'normal'); doc.setFontSize(10); doc.setTextColor(11, 110, 112);
  doc.textWithLink(o.clean(o.link_text), x, y, {url: o.url}); const lw = doc.getTextWidth(o.clean(o.link_text)); doc.setDrawColor(11, 110, 112); doc.setLineWidth(0.2); doc.line(x, y + 0.8, x + lw, y + 0.8); y += 5.5;
  doc.setTextColor(...BODY); const pre = o.clean(o.email_pre); doc.text(pre, x, y); const pw = doc.getTextWidth(pre);
  doc.setTextColor(11, 110, 112); doc.textWithLink(o.clean(o.email), x + pw, y, {url: 'mailto:' + o.email});
  if (qr) {
    const qx = W - M - qw - 5, qy = top + 6;
    try { doc.addImage(PDFB.qr, 'PNG', qx, qy, qw, qw); doc.link(qx, qy, qw, qw, {url: o.url}); } catch (e) { /* no QR, the link still works */ }
    doc.setFont(F, 'bold'); doc.setFontSize(9.5); doc.setTextColor(...NAVY); doc.text(doc.splitTextToSize(o.clean(o.qr_caption), qw + 4), qx + qw / 2, qy + qw + 5, {align: 'center'});
  }
  api.move(top + Math.max(h, qr ? qw + 22 : 0) + 6);
}
