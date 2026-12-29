'use strict';
const find = selector => document.querySelector(selector);
const search = find('#search');
const controls = [...document.querySelectorAll('.filters button')];
const cards = [...document.querySelectorAll('.card')];
const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
const index = cards.map(card => normalize([card.dataset.id, card.dataset.category,
  ...[...card.querySelectorAll('h3,p,.kind,.tags span')].map(el => el.textContent)].join(' ')));
let current = controls[0];
function filter(selected = current) {
  current = selected;
  controls.forEach(button => button.setAttribute('aria-pressed', String(button === current)));
  const terms = normalize(search.value).split(/\s+/);
  let count = 0;
  cards.forEach((card, i) => {
    const category = current === controls[0] || card.dataset.category === current.textContent;
    card.hidden = !(category && terms.every(term => index[i].includes(term)));
    if (!card.hidden) count++;
  });
  find('.counter').textContent = count;
  find('#results').textContent = count + (count === 1 ? ' project' : ' projects');
  find('#empty').hidden = count !== 0;
}
function reset() {
  search.value = '';
  filter(controls[0]);
}
controls.forEach(button => button.addEventListener('click', () => filter(button)));
search.addEventListener('input', () => filter());
find('#reset').addEventListener('click', () => { reset(); search.focus(); });
document.querySelectorAll('.services a').forEach(link => link.addEventListener('click', reset));
window.addEventListener('hashchange', () => {
  const target = document.getElementById(location.hash.slice(1));
  if (target && cards.includes(target) && target.hidden) {
    reset();
    target.scrollIntoView();
  }
});
const menu = find('.menu');
const nav = find('#nav');
function toggleMenu(open) {
  menu.setAttribute('aria-expanded',String(open));
  nav.classList.toggle('open',open);
}
menu.addEventListener('click', () => toggleMenu(!nav.classList.contains('open')));
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) toggleMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    toggleMenu(false);
    menu.focus();
  }
  if (event.key === '/' && !event.ctrlKey && !event.metaKey && !event.altKey && document.activeElement !== search) {
    event.preventDefault();
    search.focus();
  }
});
document.documentElement.classList.add('js');
for (const element of [menu,find('.search'),find('.filters')]) element.hidden = false;
filter();
