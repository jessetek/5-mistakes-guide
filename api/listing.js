// Listing page photo gate (jessetek.net/<address-slug>, built by
// Jessetek/skills/listing-page/build.py).
// A visitor who wants photos 7+ sends first name, phone and email. We screen it
// like every other site form, upsert the contact in the Jessetek CRM, tag it with
// the listing so a workflow can text them and alert Jesse, and leave a note that
// says which home they unlocked.
import { screen } from './_form-guard.js';
import { saveAttribution } from './_attribution.js';

const GHL = 'https://services.leadconnectorhq.com';
const LISTING_VIEWED_FIELD = 'PIikk8xKC2SJKe6hn4W8';   // contact.listing_viewed (Jessetek CRM, made 2026-12-11)
const LISTING_STATUS_FIELD = 'oPLiXt7kFQboLwEx4nvU';   // contact.listing_status
const LISTING_TEXT_FIELD = 'bIGN4hjlHmKsxFm0NQKt';     // contact.listing_text: the workflow's first text is {{contact.listing_text}}

// The first text by the home's status (Jesse 2026-12-11). The page only sends the status key
// (data-state, kept current from Zillow by status_check.py); the words live here, so nobody can
// make Jesse's number send other text by posting to this endpoint.
const HI = 'Hey this is Jesse save my number!';
const STATUS = {
  for_sale:    ['For sale',    `${HI} Do you want to go tour the property?`],
  coming_soon: ['Coming soon', `${HI} Do you want to go tour the property?`],
  pending:     ['Pending',     `${HI} That one's in escrow, want me to find you one like it?`],
  sold:        ['Sold',        `${HI} That one just sold, want me to find you one like it?`],
  off_market:  ['Off market',  `${HI} That one's off the market, want me to find you one like it?`],
};

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const b = req.body || {};
  const firstName = String(b.firstName || '').trim().slice(0, 60);
  const email = String(b.email || '').trim().slice(0, 120);
  const phone = String(b.phone || '').trim().slice(0, 30);
  const slug = String(b.slug || '');
  const address = String(b.address || '').slice(0, 120);
  const [statusLabel, firstText] = STATUS[String(b.state || '')] || STATUS.for_sale;

  // Bots get a 200 so they stop retrying; nothing is created.
  const verdict = screen({ firstName, email, phone }, { honeypot: b.website, elapsed: b.elapsed });
  if (!verdict.ok) {
    console.warn('listing blocked:', slug, verdict.reasons.join(','));
    return res.status(200).json({ success: true });
  }
  if (!firstName || !email || !phone) return res.status(400).json({ error: 'firstName, phone and email are required' });
  if (!/^[a-z0-9-]{5,80}$/.test(slug)) return res.status(400).json({ error: 'bad listing' });

  const headers = {
    Authorization: `Bearer ${process.env.JTEK_API_KEY || ''}`,
    'Content-Type': 'application/json',
    Version: '2021-07-28',
  };

  try {
    // Upsert, so a returning visitor (or one who unlocks a second home) updates
    // the same contact instead of failing as a duplicate.
    const up = await fetch(`${GHL}/contacts/upsert`, {
      method: 'POST',
      headers,
      body: JSON.stringify({
        firstName, email, phone,
        locationId: process.env.JTEK_LOCATION_ID || '',
        source: 'Listing page',
      }),
    });
    if (!up.ok) return res.status(500).json({ error: 'Failed to save contact', details: await up.text() });
    const contactId = (await up.json())?.contact?.id || '';

    // Best effort from here on: the contact already exists.
    // 1) Fields (address, status, first text) + note + attribution first, so the workflow's
    //    text to the lead ({{contact.listing_text}}) and alert to Jesse are filled in when it fires.
    await Promise.allSettled([
      fetch(`${GHL}/contacts/${contactId}`, {
        method: 'PUT', headers,
        body: JSON.stringify({ customFields: [
          { id: LISTING_VIEWED_FIELD, field_value: address || `jessetek.net/${slug}` },
          { id: LISTING_STATUS_FIELD, field_value: statusLabel },
          { id: LISTING_TEXT_FIELD, field_value: firstText },
        ] }),
      }),
      fetch(`${GHL}/contacts/${contactId}/notes`, {
        method: 'POST', headers,
        body: JSON.stringify({ body: `Unlocked the address and photos for ${address || slug} on jessetek.net/${slug} (${statusLabel})` }),
      }),
      saveAttribution(contactId, { ...(b.attribution || {}), page: `/${slug}` }, headers),
    ]);
    // 2) Then the tags. Tag "listing-page" starts workflow "Listing page lead" (5 min wait,
    //    text to the lead, text alert to Jesse). Tags are added, never replaced.
    //    A returning contact already has the tag, so take it off first: "tag added" fires again.
    await fetch(`${GHL}/contacts/${contactId}/tags`, {
      method: 'DELETE', headers, body: JSON.stringify({ tags: ['listing-page'] }),
    }).catch(() => {});
    await fetch(`${GHL}/contacts/${contactId}/tags`, {
      method: 'POST', headers, body: JSON.stringify({ tags: ['listing-page', `listing-${slug}`] }),
    }).catch(() => {});
    return res.status(200).json({ success: true });
  } catch (err) {
    return res.status(500).json({ error: 'Server error', details: err.message });
  }
}
