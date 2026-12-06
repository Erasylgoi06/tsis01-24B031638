'use strict';
const supported = ['kk','ru','en'];
const content = window.PORTFOLIO;
const buttons = [...document.querySelectorAll('[data-testid^="lang-"]')];
function list(id, items) {
  const nodes = items.map(text => { const li = document.createElement('li'); li.textContent = text; return li; });
  document.getElementById(id).replaceChildren(...nodes);
}
function render(lang, announce = false) {
  if (!supported.includes(lang)) lang = 'en';
  const d = content[lang];
  document.documentElement.lang = lang;
  document.title = d.title;
  document.querySelector('meta[name="description"]').content = d.intro;
  document.querySelectorAll('[data-copy]').forEach(el => { el.textContent = d[el.dataset.copy]; });
  document.querySelectorAll('#nav a').forEach((el, i) => { el.textContent = d.nav[i]; });
  document.querySelector('#nav').setAttribute('aria-label', d.nav.join(' / '));
  document.querySelector('.languages').setAttribute('aria-label', d.lang);
  list('subjectItems', d.subjectItems); list('activityItems', d.activityItems);
  document.getElementById('projectItems').replaceChildren(...d.projectItems.map(([name, description]) => {
    const article = document.createElement('article');
    const h = document.createElement('h3'); h.textContent = name;
    const p = document.createElement('p'); p.textContent = description;
    article.append(h,p); return article;
  }));
  buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.testid === 'lang-'+lang)));
  if (announce) document.getElementById('status').textContent = d.status;
  try { localStorage.setItem('portfolio-language', lang); } catch (_) { /* preference is optional */ }
}
buttons.forEach(b => b.addEventListener('click', () => render(b.dataset.testid.slice(5), true)));
let initial = 'en';
try { initial = localStorage.getItem('portfolio-language') || 'en'; } catch (_) { /* use default */ }
render(initial);
