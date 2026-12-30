(() => {
  'use strict';
  const root = document.documentElement;
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} },
  };
  const toggle = document.querySelector('[data-theme-toggle]');
  const applyTheme = (dark) => {
    root.classList.toggle('dark', dark);
    if (toggle) toggle.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
  };
  if (toggle) toggle.addEventListener('click', () => {
    const dark = !root.classList.contains('dark');
    applyTheme(dark);
    store.set('theme', dark ? 'dark' : 'light');
  });
  applyTheme(root.classList.contains('dark'));

  const menuBtn = document.querySelector('[data-menu-toggle]');
  const links = document.getElementById('primary-links');
  if (menuBtn && links) {
    menuBtn.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    links.addEventListener('click', () => {
      links.classList.remove('open');
      menuBtn.setAttribute('aria-expanded', 'false');
    });
  }

  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });
  document.querySelectorAll('[data-format-date]').forEach((el) => {
    const d = new Date(el.getAttribute('datetime'));
    if (!Number.isNaN(d.getTime())) el.textContent = d.toLocaleDateString();
  });

  const grid = document.querySelector('[data-repo-grid]');
  const search = document.querySelector('[data-repo-search]');
  const sort = document.querySelector('[data-repo-sort]');
  if (!grid || !search || !sort) return;
  const cards = Array.from(grid.querySelectorAll('[data-repo]'));
  const total = cards.length;
  const empty = document.querySelector('[data-repo-empty]');
  const visible = document.querySelector('[data-count-visible]');
  const totalEl = document.querySelector('[data-count-total]');
  if (totalEl) totalEl.textContent = String(total);
  const collator = new Intl.Collator('en', { sensitivity: 'base' });
  let query = '';
  const compare = {
    updated: (a, b) => Number(b.dataset.updated || 0) - Number(a.dataset.updated || 0),
    stars: (a, b) => Number(b.dataset.stars || 0) - Number(a.dataset.stars || 0),
    name: (a, b) => collator.compare(a.dataset.name || '', b.dataset.name || ''),
  };
  const render = () => {
    const q = query.trim().toLowerCase();
    const mode = sort.value in compare ? sort.value : 'updated';
    const filtered = cards.filter((c) => !q || (c.dataset.search || '').includes(q));
    filtered.sort(compare[mode]);
    const seen = new Set(filtered);
    cards.forEach((c) => { if (!seen.has(c)) c.hidden = true; });
    const frag = document.createDocumentFragment();
    filtered.forEach((c) => { c.hidden = false; frag.appendChild(c); });
    grid.appendChild(frag);
    if (empty) empty.hidden = filtered.length !== 0;
    if (visible) visible.textContent = String(filtered.length);
  };
  let timer = 0;
  search.addEventListener('input', () => { query = search.value; clearTimeout(timer); timer = setTimeout(render, 40); });
  sort.addEventListener('change', render);
  render();
})();
