// The page works without this. It only lets a film point out its rows in the playlist.
(() => {
  const box = document.querySelector('.rows'), films = [...document.querySelectorAll('.films button')];
  if (!box) return;
  const list = box.querySelector('ol'), rows = [...list.children];
  const show = film => {
    for (const row of rows) row.classList.toggle('on', row.dataset.f === film);
    for (const button of films) button.setAttribute('aria-pressed', button.dataset.f === film);
    // Where the list is low, as on a phone, it slides to where most of the film's rows are in view.
    const line = rows[0].offsetHeight, room = Math.floor(box.clientHeight * .8 / line), last = Math.max(0, rows.length - Math.floor(box.clientHeight / line));
    let best = 0, most = -1;
    for (let from = 0; from <= last; from++) {
      const seen = rows.slice(from, from + room).filter(row => row.dataset.f === film).length;
      if (seen > most) { most = seen; best = from; }
    }
    list.style.transform = `translateY(${-best * line}px)`;
  };
  for (const button of films) {
    button.addEventListener('click', () => show(button.dataset.f));
    button.addEventListener('focus', () => show(button.dataset.f));
    button.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') show(button.dataset.f); });
  }
})();
