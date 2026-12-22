/* COPIED VERBATIM from contact standards Reference 04 s2. Do not edit here: change the source skill, then re-copy. */
/* Andrew photo fallback (gps-ai-contact-and-cta-standards, Reference 04). No inline handlers. */
(function () {
  // Photo loaded: hide the "AC" initials. Photo failed: remove the image so "AC" shows.
  function settle(img, ok) {
    const initials = img.parentElement && img.parentElement.querySelector('.avatar-fallback-text');
    if (ok) { if (initials) initials.hidden = true; } else img.remove();
  }
  const isPhoto = (t) => t && t.matches && t.matches('.avatar-img');
  // Load and error events do not bubble, so listen in the capture phase: this also catches images added later.
  document.addEventListener('load', (e) => { if (isPhoto(e.target)) settle(e.target, true); }, true);
  document.addEventListener('error', (e) => { if (isPhoto(e.target)) settle(e.target, false); }, true);
  // Images that finished before this script ran.
  window.wireAndrewPhotos = () => document.querySelectorAll('.avatar-img').forEach((i) => { if (i.complete) settle(i, i.naturalWidth > 0); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wireAndrewPhotos); else wireAndrewPhotos();
})();
