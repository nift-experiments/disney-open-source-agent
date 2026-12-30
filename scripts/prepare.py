#!/usr/bin/env python3
"""Dependency-aware Disney OSPO data preparation (Round 2).

Reads the frozen catalogue JSON, derives display/search fields and route meta,
and writes outputs only when inputs change. No Node runtime in the hot path.
"""
from __future__ import annotations
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from r2lib import read_json, write_json_if_changed, write_bytes_if_changed, sha256_file, load_manifest, save_manifest

ROOT = Path(__file__).resolve().parents[1]
OWNERS = {
    'disney': 'Disney', 'wdas': 'Walt Disney Animation Studios', 'lucasfilm': 'Lucasfilm',
    'pixaranimationstudios': 'Pixar Animation Studios', 'hulu': 'Hulu', 'fxnetworks': 'FX Networks',
    'espn': 'ESPN', 'disneystreaming': 'Disney Streaming',
}
META = {
    'index': {'title': 'Disney Open Source Program Office', 'description': 'Learn about open source policies at The Walt Disney Company', 'canonical': 'https://disney.github.io/'},
    'policies': {'title': 'Policies · Disney Open Source Program Office', 'description': 'Open source policies and guidelines at The Walt Disney Company', 'canonical': 'https://disney.github.io/policies'},
    '404': {'title': 'Not Found · Disney Open Source Program Office', 'description': 'Page not found', 'canonical': 'https://disney.github.io/404'},
}

def safe_url(u):
    if not u: return '#'
    t = ''.join(ch for ch in str(u).strip() if ord(ch) >= 32 and ord(ch) != 127)
    if t.startswith(('http:', 'https:', 'mailto:', 'tel:')): return t
    if t.startswith('/') or t.startswith('#'): return t
    import re
    if not re.match(r'^[a-z][a-z0-9+.-]*:', t, re.I): return t
    return '#'

def fmt_num(n):
    try: return f"{int(n or 0):,}"
    except Exception: return str(n or 0)

def render_repo(r):
    topics = [t for t in (r.get('topics') or []) if isinstance(t, str)]
    owner = r.get('owner', '')
    desc = r.get('description') or ''
    name = r.get('name', '')
    lang = r.get('language') or ''
    updated = r.get('updated_at') or ''
    try:
        from datetime import datetime
        dt = datetime.fromisoformat(updated.replace('Z', '+00:00'))
        display_date = f"{dt.month}/{dt.day}/{dt.year}"
        updated_ms = int(dt.timestamp() * 1000)
    except Exception:
        display_date = ''; updated_ms = 0
    return {
        'id': r.get('id'), 'name': name, 'full_name': r.get('full_name', ''), 'owner': owner,
        'owner_display': OWNERS.get(owner, owner), 'description': desc, 'language': lang,
        'html_url': safe_url(r.get('html_url')), 'stars': int(r.get('stargazers_count') or 0),
        'stars_display': fmt_num(r.get('stargazers_count')), 'forks': int(r.get('forks_count') or 0),
        'forks_display': fmt_num(r.get('forks_count')), 'updated_at': updated,
        'updated_display': display_date, 'updated_ms': updated_ms,
        'topics': topics[:3], 'extra_topics': max(0, len(topics) - 3),
        'search': ' '.join([name, owner, OWNERS.get(owner, owner), desc, lang, *topics]).lower(),
    }

def prepare(root=None, data_path=None, quiet=False):
    root = Path(root or ROOT)
    src = Path(data_path or root / 'data' / 'repositories.json')
    t0 = time.perf_counter()
    raw_bytes = src.read_bytes()
    raw_hash = __import__('hashlib').sha256(raw_bytes).hexdigest()
    manifest = load_manifest(root)
    prev = manifest.get('disney', {})
    changed = []
    impl_hash = sha256_file(__file__)
    if prev.get('data_sha256') != raw_hash or prev.get('impl_hash') != impl_hash or not (root / 'generated/data/repositories.render.json').exists():
        raw = json.loads(raw_bytes)
        if not isinstance(raw, list): raise SystemExit('repositories data must be an array')
        render = sorted((render_repo(r) for r in raw), key=lambda x: -x['updated_ms'])
        if write_json_if_changed(root / 'generated/data/repositories.render.json', render, compact=True): changed.append('repositories.render.json')
        if write_bytes_if_changed(root / 'public/data/repositories.json', raw_bytes): changed.append('public/data/repositories.json')
        manifest['disney'] = {**prev, 'data_sha256': raw_hash, 'impl_hash': impl_hash, 'repo_count': len(raw)}
    for name, meta in META.items():
        if write_json_if_changed(root / f'generated/meta/{name}.json', meta): changed.append(f'meta/{name}.json')
    hero = root / 'assets-src' / 'disney-hero.jpg'
    if hero.exists():
        hb = hero.read_bytes(); hh = __import__('hashlib').sha256(hb).hexdigest()
        dst = root / 'public/images/disney-hero.jpg'
        if prev.get('hero_sha256') != hh or not dst.exists():
            if write_bytes_if_changed(dst, hb): changed.append('images/disney-hero.jpg')
            manifest['disney'] = {**manifest.get('disney', {}), 'hero_sha256': hh}
    save_manifest(root, manifest)
    res = {'seconds': round(time.perf_counter() - t0, 4), 'changed': changed, 'repos': manifest.get('disney', {}).get('repo_count', 0)}
    if not quiet: print(json.dumps(res))
    return res

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('--root'); ap.add_argument('--data'); ap.add_argument('--quiet', action='store_true')
    a = ap.parse_args(); prepare(a.root, a.data, a.quiet)
