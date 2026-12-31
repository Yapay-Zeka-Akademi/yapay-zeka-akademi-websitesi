const filters = document.querySelector('.filters');
filters.hidden = false;
filters.addEventListener('click', event => {
  const selected = event.target.dataset.filter;
  if (!selected) return;
  for (const button of filters.children) {
    button.setAttribute('aria-pressed', button.dataset.filter === selected);
  }
  for (const card of document.querySelectorAll('[data-cat]')) {
    card.hidden = selected !== 'all' && selected !== card.dataset.cat;
  }
  document.querySelector('.cards').classList.toggle('filtered', selected !== 'all');
});
