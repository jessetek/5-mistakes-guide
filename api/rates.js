// Live MORTGAGE30US (Freddie Mac PMMS, weekly Thursday release) via FRED
// Public API — https://fred.stlouisfed.org/series/MORTGAGE30US
//
// Vercel env var required: FRED_API_KEY
// Set it in: Vercel dashboard → Project → Settings → Environment Variables
//
// Cron: vercel.json fires this endpoint weekly on Thursday at 22:00 UTC.
// 22:00 UTC is 2:00 PM Pacific Standard Time (UTC-8). Vercel cron is UTC and
// does not follow daylight saving time, so during PDT (UTC-7) this runs at
// 3:00 PM Pacific, one hour later. Both times are after Freddie Mac's
// Thursday morning PMMS publish, so the warm still sees the new rate.

export default async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');

  if (req.method === 'OPTIONS') return res.status(200).end();
  if (req.method !== 'GET') return res.status(405).json({ error: 'Method not allowed' });

  // Edge cache: 12 hours fresh, 7 days stale-while-revalidate.
  // Fresh lifetime is 12 hours, shorter than the weekly gap, but the entry
  // stays servable for 12h + 7d (7.5 days), so it does not drop off before
  // the next Thursday run. A cache miss still runs this handler, which
  // fetches FRED live (or returns the static fallback below), so the site
  // is not left without a rate.
  res.setHeader('Cache-Control', 'public, s-maxage=43200, stale-while-revalidate=604800');

  // Cron requests come from Vercel with this header — log them so we can
  // verify in Vercel logs that the weekly warm-up actually ran
  const isCron = req.headers['user-agent']?.includes('vercel-cron') === true ||
                 req.headers['x-vercel-cron'] != null;
  if (isCron) console.log('[rates.js] cron warm-up firing');

  const apiKey = process.env.FRED_API_KEY;

  // Static fallback — used if FRED is down or env var is missing.
  // Real Freddie Mac weeks. seo-engine/tools/refresh_rates.py rewrites these, do not type them.
  const fallback = {
    current: 7.15,
    delta: -0.08,
    asOf: '2026-12-17',
    points: [
      { date: '2026-09-24', value: 7.03 },
      { date: '2026-10-01', value: 7.28 },
      { date: '2026-10-08', value: 7.40 },
      { date: '2026-10-15', value: 7.40 },
      { date: '2026-10-22', value: 7.32 },
      { date: '2026-10-29', value: 7.24 },
      { date: '2026-11-05', value: 7.18 },
      { date: '2026-11-12', value: 7.11 },
      { date: '2026-11-19', value: 7.28 },
      { date: '2026-11-25', value: 7.21 },
      { date: '2026-12-03', value: 7.21 },
      { date: '2026-12-10', value: 7.23 },
      { date: '2026-12-17', value: 7.15 }
    ],
    source: 'fallback',
  };

  // Window: how many weekly observations to return. Default 13 (one quarter).
  // Cap at 60 weeks so the response stays small (~1.5KB).
  const requestedWeeks = Math.min(60, Math.max(13, parseInt(req.query.weeks, 10) || 13));

  if (!apiKey) {
    // Trim fallback to requested window to match shape
    const slice = fallback.points.slice(-requestedWeeks);
    return res.status(200).json({ ...fallback, points: slice });
  }

  try {
    const url =
      `https://api.stlouisfed.org/fred/series/observations` +
      `?series_id=MORTGAGE30US` +
      `&api_key=${apiKey}` +
      `&file_type=json` +
      `&sort_order=desc` +
      `&limit=${requestedWeeks + 5}`; // +5 buffer for missing values

    const r = await fetch(url, { headers: { Accept: 'application/json' } });
    if (!r.ok) return res.status(200).json(fallback);

    const data = await r.json();
    const obs = (data && data.observations) || [];

    // FRED returns descending. Filter out missing values (".") and reverse to ascending.
    const cleaned = obs
      .filter((o) => o && o.value && o.value !== '.')
      .map((o) => ({ date: o.date, value: parseFloat(o.value) }))
      .filter((o) => Number.isFinite(o.value));

    if (cleaned.length < 2) return res.status(200).json(fallback);

    const ascending = cleaned.slice(0, requestedWeeks).reverse();
    const last = ascending[ascending.length - 1];
    const prev = ascending[ascending.length - 2];

    // 15-yr fixed from the same Freddie Mac survey (MORTGAGE15US), for the /rates hero row.
    // Optional: if this call fails the page simply hides the 15-yr line. The other loan types
    // (FHA, VA, Jumbo, ARM) are not in this survey, so the site no longer shows them (2026-12-13:
    // they were hardcoded and went stale).
    let rate15 = null, delta15 = null;
    try {
      const r15 = await fetch(
        `https://api.stlouisfed.org/fred/series/observations?series_id=MORTGAGE15US&api_key=${apiKey}` +
        `&file_type=json&sort_order=desc&limit=6`,
        { headers: { Accept: 'application/json' } }
      );
      if (r15.ok) {
        const o15 = ((await r15.json()).observations || [])
          .filter((o) => o && o.value && o.value !== '.')
          .map((o) => parseFloat(o.value))
          .filter(Number.isFinite);
        if (o15.length >= 2) {
          rate15 = o15[0];
          delta15 = Math.round((o15[0] - o15[1]) * 100) / 100;
        }
      }
    } catch (e) { /* keep rate15 null */ }

    return res.status(200).json({
      current: last.value,
      delta: Math.round((last.value - prev.value) * 100) / 100,
      asOf: last.date,
      points: ascending,
      rate15,
      delta15,
      source: 'fred',
    });
  } catch (err) {
    return res.status(200).json(fallback);
  }
}
