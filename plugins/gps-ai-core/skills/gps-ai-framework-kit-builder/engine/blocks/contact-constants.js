/* COPIED VERBATIM from gps-ai-contact-and-cta-standards Reference 01. Do not edit here: change the source skill, then re-copy. */
/* ── GPS-AI Contact Constants ────────────────────────────────────────────
   Source of truth: gps-ai-contact-and-cta-standards skill, Reference 01
   Update here only - never hardcode these values elsewhere in this file.  */
const CONTACT = {
  email:       'andrew.cooke@business-gps.com.au',
  calendlyBase:'https://calendly.com/growth-and-profit/gps-ai-discovery-session',
  website:     'https://gps-ai.com.au',
  name:        'Andrew Cooke',
  titleShort:  'Founder & MD, GPS-AI',
  titleLong:   'Founder & Managing Director, GPS-AI',
  location:    'Bunbury / Perth, Western Australia',
  brand:       'GPS-AI'
};

/* Build the Calendly URL for THIS tool - replace tool-name with the tool slug */
const CALENDLY = `${CONTACT.calendlyBase}?utm_source=tool&utm_medium=web&utm_campaign=tool-name`;
