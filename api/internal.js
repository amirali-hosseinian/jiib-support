'use strict'
// Password-protected internal page: /internal/new-design
// Checked on the server (HTTP Basic Auth). The page itself is stored encrypted
// in the repo and is only decrypted after a correct login.
const crypto = require('crypto')
const zlib = require('zlib')
const blob = require('./_new-design.js')

let cached = null
function page() {
  if (cached) return cached
  const d = crypto.createDecipheriv('aes-256-cbc', Buffer.from(process.env.INTERNAL_PAGE_KEY, 'hex'), Buffer.from(blob.iv, 'hex'))
  const raw = Buffer.concat([d.update(Buffer.from(blob.data, 'base64')), d.final()])
  cached = zlib.gunzipSync(raw)
  return cached
}

function same(a, b) {
  const ha = crypto.createHash('sha256').update(String(a)).digest()
  const hb = crypto.createHash('sha256').update(String(b)).digest()
  return crypto.timingSafeEqual(ha, hb)
}

module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'private, no-store')
  res.setHeader('X-Robots-Tag', 'noindex, nofollow, noarchive')
  const user = process.env.INTERNAL_USER
  const pass = process.env.INTERNAL_PASS
  if (!user || !pass || !process.env.INTERNAL_PAGE_KEY) {
    res.statusCode = 503
    return res.end('Not configured')
  }
  const h = req.headers.authorization || ''
  let ok = false
  if (h.startsWith('Basic ')) {
    const t = Buffer.from(h.slice(6), 'base64').toString('utf8')
    const i = t.indexOf(':')
    if (i >= 0) ok = same(t.slice(0, i), user) & same(t.slice(i + 1), pass)
  }
  if (!ok) {
    res.statusCode = 401
    res.setHeader('WWW-Authenticate', 'Basic realm="JIIB internal", charset="UTF-8"')
    res.setHeader('Content-Type', 'text/plain; charset=utf-8')
    return res.end('Login required')
  }
  res.statusCode = 200
  res.setHeader('Content-Type', 'text/html; charset=utf-8')
  res.end(page())
}
