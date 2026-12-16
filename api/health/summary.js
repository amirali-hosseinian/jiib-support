'use strict'
// Public, read-only, counts-only summary for the iPhone widget.
// Uses only the site's public (publishable) Supabase key; the database
// function itself caches for 60 s and returns numbers only.
const base = 'https://pvcskreqzrmhriiigllr.supabase.co'
// Same public key the site already serves in public-config.js.
const publishableKey = 'sb_publishable_2DU78Wjy1JL_h74FyEaZqQ_1WuqdCiS'

function tehranIso(date) {
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Asia/Tehran', hour12: false, year: 'numeric', month: '2-digit',
    day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit'
  }).formatToParts(date).map(x => [x.type, x.value]))
  const h = p.hour === '24' ? '00' : p.hour
  return `${p.year}-${p.month}-${p.day}T${h}:${p.minute}:${p.second}+03:30`
}

module.exports = async (req, res) => {
  res.setHeader('Content-Type', 'application/json')
  if (req.method !== 'GET') {
    res.setHeader('Allow', 'GET')
    res.setHeader('Cache-Control', 'no-store')
    res.statusCode = 405
    return res.end(JSON.stringify({ error: 'Method not allowed' }))
  }
  try {
    const key = publishableKey
    const r = await fetch(base + '/rest/v1/rpc/jiib_health_summary_v1', {
      method: 'POST',
      headers: { apikey: key, 'Content-Type': 'application/json' },
      body: '{}',
      signal: AbortSignal.timeout(8000)
    })
    if (!r.ok) throw new Error('upstream')
    const d = await r.json()
    const out = {}
    for (const k of ['activeToday', 'weeklyActive', 'monthlyActive', 'registeredUsers', 'registeredToday']) {
      if (!Number.isInteger(d[k])) throw new Error('bad')
      out[k] = d[k]
    }
    const at = new Date(d.at)
    out.updatedAt = tehranIso(isNaN(at) ? new Date() : at)
    res.setHeader('Cache-Control', 'public, max-age=60, s-maxage=60')
    res.statusCode = 200
    res.end(JSON.stringify(out))
  } catch {
    res.setHeader('Cache-Control', 'no-store')
    res.statusCode = 502
    res.end(JSON.stringify({ error: 'Unavailable' }))
  }
}
