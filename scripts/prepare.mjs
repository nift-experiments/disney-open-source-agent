#!/usr/bin/env node
// Stage: data preparation. Freeze/validate upstream GitHub catalogue and emit
// explicit structured render data plus route metadata. No network access.
import fs from 'node:fs'
import path from 'node:path'
const root = path.resolve(import.meta.dirname, '..')
const write = (rel, data) => {
  const p = path.join(root, rel)
  fs.mkdirSync(path.dirname(p), { recursive: true })
  const buf = Buffer.isBuffer(data) ? data : Buffer.from(data)
  if (fs.existsSync(p) && fs.readFileSync(p).equals(buf)) return false
  fs.writeFileSync(p, buf)
  return true
}
const owners = {
  disney: 'Disney', wdas: 'Walt Disney Animation Studios', lucasfilm: 'Lucasfilm',
  pixaranimationstudios: 'Pixar Animation Studios', hulu: 'Hulu', fxnetworks: 'FX Networks',
  espn: 'ESPN', disneystreaming: 'Disney Streaming',
}
const reposPath = process.env.REPOSITORIES_JSON || path.join(root, 'data/repositories.json')
const raw = JSON.parse(fs.readFileSync(reposPath, 'utf8'))
if (!Array.isArray(raw)) throw new Error('repositories data must be an array')
const safe = (u) => {
  if (!u) return '#'
  const t = String(u).trim().replace(/[\u0000-\u001F\u007F]/g, '')
  if (/^(https?:|mailto:|tel:)/i.test(t)) return t
  if (t.startsWith('/') || t.startsWith('#') || !/^[a-z][a-z0-9+.-]*:/i.test(t)) return t
  return '#'
}
const fmt = (n) => Number(n || 0).toLocaleString('en-US')
const fmtDate = (iso) => {
  const d = new Date(iso)
  return Number.isNaN(d.getTime()) ? '' : d.toLocaleDateString('en-US')
}
const render = raw.map((r) => {
  const topics = Array.isArray(r.topics) ? r.topics.filter((t) => typeof t === 'string') : []
  return {
    id: r.id, name: r.name, full_name: r.full_name, owner: r.owner,
    owner_display: owners[r.owner] || r.owner,
    description: r.description || '', language: r.language || '',
    html_url: safe(r.html_url),
    stars: Number(r.stargazers_count || 0), stars_display: fmt(r.stargazers_count),
    forks: Number(r.forks_count || 0), forks_display: fmt(r.forks_count),
    updated_at: r.updated_at || '', updated_display: fmtDate(r.updated_at),
    updated_ms: Date.parse(r.updated_at) || 0,
    topics: topics.slice(0, 3), extra_topics: Math.max(0, topics.length - 3),
    search: [r.name, r.owner, owners[r.owner] || r.owner, r.description || '', r.language || '', ...topics].join(' ').toLowerCase(),
  }
}).sort((a, b) => b.updated_ms - a.updated_ms)
write('generated/data/repositories.render.json', JSON.stringify(render))
write('public/data/repositories.json', JSON.stringify(raw))
const img = process.env.DISNEY_HERO || path.join(root, 'assets-src/disney-hero.jpg')
if (fs.existsSync(img)) write('public/images/disney-hero.jpg', fs.readFileSync(img))
const meta = {
  index: { title: 'Disney Open Source Program Office', description: 'Learn about open source policies at The Walt Disney Company', canonical: 'https://disney.github.io/' },
  policies: { title: 'Policies · Disney Open Source Program Office', description: 'Open source policies and guidelines at The Walt Disney Company', canonical: 'https://disney.github.io/policies' },
  '404': { title: 'Not Found · Disney Open Source Program Office', description: 'Page not found', canonical: 'https://disney.github.io/404' },
}
for (const [name, m] of Object.entries(meta)) write(`generated/meta/${name}.json`, JSON.stringify(m, null, 2))
console.log(`prepared ${render.length} repositories`)
