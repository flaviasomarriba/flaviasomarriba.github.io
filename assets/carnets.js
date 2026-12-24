// Carnets de la page Atelier : une étagère vue de côté. Un carnet pivote au survol, s'ouvre au clic et se feuillette.
// Les carnets (période, couleurs, pages) sont dans source/build.py, à CARNETS ; les textes dans source/textes.py,
// à "atelier.carnets" ; la taille, l'angle et la vitesse en haut de assets/carnets.css.
{
  const DUREE = 720; // durée pour tourner une page, en millièmes de seconde
  const COURBE = 44; // courbure de la page qui tourne : 0 = rigide comme du carton, 60 = très souple

  const shelf = document.querySelector('.shelf'), main = document.querySelector('main');
  const T = JSON.parse(shelf.dataset.textes), BOOKS = JSON.parse(shelf.dataset.carnets);
  const SIGNS = [...document.querySelectorAll('.signatures symbol')];
  const sign = (k) => { const s = SIGNS.find((e) => e.id === `nom-${k}`); return `<svg class="sign" viewBox="${s.getAttribute('viewBox')}" role="img" aria-label="Flavia-Luna"><use href="#nom-${k}"/></svg>`; };
  const fleche = (c, d, nom) => `<button class="${c}" type="button" aria-label="${nom}"><svg viewBox="0 0 20 20"><path d="${d}"/></svg></button>`;
  document.body.insertAdjacentHTML('beforeend', `<div class="lecteur" role="dialog" aria-modal="true" aria-label="${T.carnet}" hidden>
    <button class="all" type="button">${T.tous}</button>
    <div class="stage"><div class="book" tabindex="0" role="group"></div></div>
    <div class="bar">${fleche('prev', 'M12.5 4 6.5 10l6 6', T.precedente)}<output class="pos" aria-live="polite"></output>${fleche('next', 'm7.5 4 6 6-6 6', T.suivante)}</div>
    <p class="hint"></p></div>`);
  const reader = document.querySelector('.lecteur'), $ = (q) => reader.querySelector(q);
  const STRIPS = 16; // la page qui tourne est découpée en bandes pour pouvoir se courber
  const book = $('.book');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const touch = matchMedia('(pointer: coarse)');
  let current = null, IMAGES = [], single, W, faces, last, spread = 0, turn = null, frame = 0;

  const name = (b) => b.period + (b.no ? `, ${T.numero} ${b.no}` : '');
  const skin = (b) => 'cover' + (b.cloth ? ' cloth' : '');
  const front = (b) => `<div class="${skin(b)}"><p>${T.carnet}<br>${b.period}${b.no ? `<br><small>${T.numero} ${b.no}</small>` : ''}</p>${b.images.length ? '' : `<span class="bientot">${T.bientot}</span>`}${sign(b.sign)}</div>`;
  const spine = (b) => `<div class="spine"><span>${b.period}${b.no ? `<small>${T.numero} ${b.no}</small>` : ''}</span></div>`;
  const back = (b) => `<div class="${skin(b)} back"></div>`;
  const page = (im) => (side) => `<div class="face ${side}"><div class="sheet"><img class="scan" src="${im.src}" alt="${im.alt}" draggable="false"></div></div>`;
  const blank = (side) => `<div class="face ${side}"><div class="sheet"></div></div>`;
  const lining = (side) => `<div class="face ${side}"><div class="sheet lining"></div></div>`;
  const outside = (html) => (side) => `<div class="face ${side}">${html}</div>`;

  // Deux pages côte à côte ; sur un écran étroit, une seule page et un verso blanc.
  function build() {
    if (!current) return;
    const vw = document.documentElement.clientWidth, narrow = vw <= 700;
    if (narrow !== single) {
      const seen = single === undefined ? 0 : single ? spread : Math.max(0, spread * 2 - 1);
      single = narrow;
      const shots = IMAGES.map((im, i) => page(im));
      faces = single ? [outside(front(current)), ...shots.flatMap((s, i) => [i ? blank : lining, s])]
        : [outside(front(current)), lining, ...shots, ...(shots.length % 2 ? [blank] : []), lining, outside(back(current))];
      last = single ? IMAGES.length : faces.length / 2;
      spread = Math.min(last, single ? seen : Math.ceil(seen / 2));
    }
    const h = Math.max(260, Math.min(innerHeight - 210, 900));
    W = Math.round(Math.min(h * current.ratio, single ? vw - 40 : (vw - 110) / 2));
    book.style.setProperty('--w', W + 'px');
    book.style.setProperty('--h', Math.round(W / current.ratio) + 'px');
    book.style.setProperty('--s', W / STRIPS + 'px');
    show();
  }

  const half = (i, side) => (faces[i] ? faces[i](side) : '');
  function lay(l, r) {
    book.innerHTML = `<div class="edge l"></div><div class="edge r"></div><div class="side l">${half(l, 'l')}</div><div class="side r">${half(r, 'r')}</div>`;
    if (single) book.querySelectorAll('.side.l,.edge.l').forEach((e) => { e.style.visibility = 'hidden'; });
  }
  // at : position dans le carnet, 0 = fermé, last = dernière page tournée
  function place(at) {
    const shift = single ? -W / 2 : (at < 1 ? (at - 1) * W / 2 : at > last - 1 ? (at - last + 1) * W / 2 : 0);
    book.style.transform = `translateX(${shift}px)`;
    book.style.setProperty('--el', 1 + at * 1.3 + 'px');
    book.style.setProperty('--er', 1 + (last - at) * 1.3 + 'px');
    book.querySelector('.edge.l').style.opacity = at < .5 ? 0 : 1;
    book.querySelector('.edge.r').style.opacity = !single && at > last - .5 ? 0 : 1;
  }
  function show() {
    cancelAnimationFrame(frame);
    turn = null;
    lay(spread * 2 - 1, spread * 2);
    place(spread);
    const n = IMAGES.length, seen = (single ? [spread] : [spread * 2 - 2, spread * 2 - 1]).filter((k) => k > 0 && k <= n);
    $('.pos').textContent = spread === 0 ? T.couverture : seen.length ? `${seen.join(T.et)} ${T.sur} ${n}` : T.fin;
    $('.prev').disabled = spread === 0;
    $('.next').disabled = spread === last;
  }

  // Soulève une page. dir 1 : vers la gauche, -1 : retour en arrière.
  function lift(dir) {
    const from = dir > 0 ? spread : spread - 1;
    if (from < 0 || from >= last) return false;
    lay(from * 2 - 1, from * 2 + 2);
    const w = W / STRIPS, recto = half(from * 2, 'r'), verso = half(from * 2 + 1, 'l');
    let parent = document.createElement('div');
    parent.className = 'leaf';
    book.append(parent);
    const strips = [];
    for (let i = 0; i < STRIPS; i++) {
      const s = document.createElement('div');
      s.className = 'strip';
      s.style.left = i ? w + 'px' : 0;
      s.innerHTML = `<div class="cut">${recto}<i class="shade"></i></div><div class="cut back">${verso}<i class="shade"></i></div>`;
      s.querySelector('.cut .face').style.left = -i * w + 'px';
      const b = s.querySelector('.back');
      b.querySelector('.face').style.left = -(W - (i + 1) * w) + .6 + 'px';
      parent.append(s);
      parent = s;
      strips.push({ el: s, shades: s.querySelectorAll(':scope > .cut > .shade') });
    }
    const under = [...book.querySelectorAll('.side')].map((e) => { const i = document.createElement('i'); i.className = 'shade'; if (e.firstChild) e.append(i); return i; });
    turn = { dir, from, strips, under, t: dir > 0 ? 0 : 1 };
    bend(turn.t);
    return true;
  }
  // t : 0 = page à droite, 1 = page à gauche. Le bord libre part devant, la reliure suit.
  function bend(t) {
    turn.t = t;
    const stiff = turn.from === 0 || (!single && turn.from === last - 1); // la couverture se plie moins
    const arch = Math.sin(Math.PI * t), curl = stiff ? Math.min(5, COURBE) : COURBE, base = -180 * t + curl * arch, step = -2 * curl * arch / STRIPS;
    turn.strips.forEach(({ el, shades }, i) => {
      el.style.transform = `rotateY(${i ? step : base + step / 2}deg)`;
      const a = (base + step * (i + .5)) * Math.PI / 180, tilt = 1 - Math.abs(Math.cos(a));
      shades[0].style.opacity = tilt * .34;
      shades[1].style.opacity = tilt * .2;
    });
    turn.under[1].style.opacity = t < .5 ? .3 * (1 - t) : .3 * (1 - t);
    turn.under[0].style.opacity = .3 * t * arch;
    place(turn.from + t);
  }
  function settle(to, done) {
    const from = turn.t, ms = calm.matches ? 0 : 260 + DUREE * Math.abs(to - from), t0 = performance.now();
    cancelAnimationFrame(frame);
    turn.to = to;
    const tick = (now) => {
      const p = ms ? Math.min(1, Math.max(0, (now - t0) / ms)) : 1, e = p < .5 ? 2 * p * p : 1 - (2 - 2 * p) ** 2 / 2;
      bend(from + (to - from) * e);
      if (p < 1) frame = requestAnimationFrame(tick); else done();
    };
    frame = requestAnimationFrame(tick);
  }
  const land = () => { spread = turn.from + turn.to; show(); };
  // Un nouveau geste pendant une animation la termine tout de suite.
  const finish = () => { if (turn) { turn.to ??= turn.dir > 0 ? 0 : 1; land(); } };
  function go(dir) {
    if (!current || flight) return;
    finish();
    if (lift(dir)) settle(dir > 0 ? 1 : 0, land);
  }

  // L'étagère. De côté, on voit le dos des carnets et le dernier de trois quarts ; celui qu'on désigne se tourne de face.
  
  let picks = [], facing = null;
  function shelve() {
    shelf.innerHTML = BOOKS.map((b) => `<li style="${b.look};--r:${b.ratio};--k:${b.size};--deep:${b.deep}"><button class="pick${b.cloth ? ' cloth' : ''}" type="button" aria-label="${b.images.length ? T.ouvrir : T.carnet} ${name(b)}${b.images.length ? '' : `, ${T.bientot}`}">${spine(b)}<div class="turn">${front(b)}</div></button></li>`).join('');
    picks = [...shelf.children].map((li) => li.firstChild);
    face(null);
    lead();
  }
  function face(k) {
    facing = k;
    const narrow = document.documentElement.clientWidth <= 700;
    picks.forEach((p, i) => {
      p.classList.toggle('facing', i === k);
      p.classList.toggle('third', i !== k && i === picks.length - 1 && (k === null || !narrow));
    });
  }
  // Marge de gauche : l'étagère au repos est centrée, et garde la place d'un carnet tourné de face. Elle ne bouge pas pendant qu'on la parcourt.
  function lead() {
    const all = shelf.clientWidth, narrow = document.documentElement.clientWidth <= 700;
    const H = picks[1].offsetHeight, gap = parseFloat(getComputedStyle(shelf).columnGap), deep = BOOKS.map((b) => H * b.size * b.deep), wide = BOOKS.map((b) => H * b.size * b.ratio), n = BOOKS.length - 1;
    const thin = deep.reduce((x, y) => x + y) + gap * n, rad = parseFloat(getComputedStyle(shelf).getPropertyValue('--dernier')) * Math.PI / 180, third = deep[n] * Math.sin(rad) + wide[n] * Math.cos(rad) - deep[n];
    const most = thin + Math.max(...wide.map((w, i) => w - deep[i])) + (narrow ? 0 : third);
    shelf.style.setProperty('--room', Math.max(...wide.map((w, i) => w - deep[i])) + 'px');
    shelf.style.setProperty('--lead', Math.max(0, Math.min((all - thin - third) / 2, all - most)) + 'px');
  }
  const which = (e) => [...shelf.children].indexOf(e.target.closest?.('li'));
  shelf.addEventListener('pointerover', (e) => { const k = which(e); if (e.pointerType === 'mouse' && k >= 0 && k !== facing && !flight && !current) face(k); });
  shelf.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse' && !flight && !current) face(null); });
  shelf.addEventListener('focusin', (e) => { if (!current && e.target.matches(':focus-visible')) face(which(e)); });
  shelf.addEventListener('focusout', (e) => { if (!shelf.contains(e.relatedTarget) && !current && !flight) face(null); });
  addEventListener('pointerdown', (e) => { if (!current && !flight && facing !== null && e.pointerType !== 'mouse' && !shelf.contains(e.target)) face(null); });
  shelf.addEventListener('click', (e) => {
    const k = which(e);
    if (!e.target.closest('.pick')) return;
    if (facing !== k && e.detail) face(k); else open(k); // au doigt : un premier toucher montre la couverture
  });

  // Le carnet choisi quitte l'étagère, vient vers nous et s'ouvre. À la fermeture, il y retourne.
  let flight = null;
  const ease = 'cubic-bezier(.3,.7,.2,1)';
  // Pose du carnet fermé quand il est à sa place sur l'étagère
  function resting(k) {
    const r = picks[k].getBoundingClientRect(), s = $('.stage').getBoundingClientRect();
    return `translate(${r.left + r.width / 2 - s.left - s.width / 2}px,${r.top + r.height / 2 - s.top - s.height / 2}px) scale(${picks[k].offsetWidth / W})`;
  }
  async function fly(k, opening) {
    const ms = calm.matches ? 0 : opening ? 760 : 600, there = { transform: resting(k) }, here = { transform: 'none' };
    ['all', 'pos', 'prev', 'next', 'hint'].forEach((c) => $(`.${c}`).animate(opening ? [{ opacity: 0 }, { opacity: 0, offset: .6 }, {}] : [{}, { opacity: 0, offset: .3 }, { opacity: 0 }], ms));
    main.animate(opening ? [{ opacity: 1 }, { opacity: 0 }] : [{ opacity: 0 }, { opacity: 1 }], ms);
    flight = $('.stage').animate(opening ? [there, here] : [here, there], { duration: ms, easing: ease });
    await flight.finished;
    flight = null;
  }
  async function open(k) {
    if (flight || current || !BOOKS[k].images.length) return; // pas encore de pages : le carnet montre juste sa couverture
    current = BOOKS[k];
    face(k); // le carnet finit de se tourner avant de quitter l'étagère
    await Promise.all(shelf.getAnimations({ subtree: true }).map((a) => a.finished.catch(() => 0)));
    IMAGES = current.images;
    single = undefined;
    spread = 0;
    book.style.cssText = current.look;
    book.setAttribute('aria-label', `${T.carnet} ${name(current)}`);
    reader.hidden = false;
    reader.classList.add('clear');
    document.body.classList.add('lecture-carnet');
    fixes.forEach((e) => { e.inert = true; });
    picks[k].classList.add('gone');
    build();
    book.focus({ preventScroll: true });
    await fly(k, true);
    reader.classList.remove('clear');
    if (spread === 0 && !turn) go(1);
  }
  async function close() {
    if (!current || flight) return;
    const k = BOOKS.indexOf(current);
    cancelAnimationFrame(frame);
    spread = 0;
    show();
    reader.classList.add('clear');
    await fly(k, false);
    current = null;
    reader.hidden = true;
    document.body.classList.remove('lecture-carnet');
    fixes.forEach((e) => { e.inert = false; });
    picks[k].classList.remove('gone');
    picks[k].focus({ preventScroll: true });
    if (!picks[k].matches(':hover,:focus-visible')) face(null);
  }
  $('.all').onclick = close;
  // Un clic à côté du carnet le ferme (pas un glissement qui finit là)
  let beside = false;
  const empty = (e) => e.target === reader || e.target.matches('.stage, .book, .hint'); // .book : la moitié vide, sans page
  reader.addEventListener('pointerdown', (e) => { beside = empty(e); });
  reader.addEventListener('click', (e) => { if (beside && empty(e)) close(); });

  $('.prev').onclick = () => go(-1);
  $('.next').onclick = () => go(1);
  addEventListener('keydown', (e) => {
    if (!current) return;
    if (e.key === 'Escape') return close();
    if (e.key === 'ArrowRight') go(1); else if (e.key === 'ArrowLeft') go(-1); else return;
    e.preventDefault();
  });

  let drag = null;
  book.addEventListener('pointerdown', (e) => {
    if (e.button || flight || e.target === book) return;
    finish();
    const r = book.getBoundingClientRect();
    drag = { x: e.clientX, right: single || e.clientX > r.left + r.width / 2, px: e.clientX, v: 0, time: e.timeStamp };
    book.setPointerCapture(e.pointerId);
  });
  book.addEventListener('pointermove', (e) => {
    if (!drag) return;
    const dx = e.clientX - drag.x;
    if (!drag.on) {
      if (Math.abs(dx) < 6) return;
      drag.on = true;
      drag.ok = lift(dx < 0 ? 1 : -1);
      if (drag.ok) book.classList.add('held');
    }
    if (!drag.ok) return;
    const dt = Math.max(1, e.timeStamp - drag.time);
    drag.v = .6 * drag.v + .4 * (e.clientX - drag.px) / dt;
    drag.px = e.clientX; drag.time = e.timeStamp;
    const way = -dx / (W * (single ? 1.1 : 1.7));
    bend(Math.min(1, Math.max(0, turn.dir > 0 ? way : 1 + way)));
  });
  const drop = (e) => {
    if (!drag) return;
    const d = drag;
    drag = null;
    book.classList.remove('held');
    if (d.on) {
      if (!d.ok || !turn) return;
      const flick = Math.abs(d.v) > .45;
      settle(flick ? (d.v < 0 ? 1 : 0) : turn.dir > 0 ? (turn.t > .3 ? 1 : 0) : (turn.t < .7 ? 0 : 1), land);
    } else if (e.type === 'pointerup') go(d.right ? 1 : -1);
  };
  book.addEventListener('pointerup', drop);
  book.addEventListener('pointercancel', drop);

  const fixes = [...document.body.children].filter((e) => e !== reader); // ce qui est derrière le carnet ouvert
  $('.hint').textContent = touch.matches ? T.aidePagesMobile : T.aidePages;
  document.querySelector('.aide-carnets').textContent = touch.matches ? T.aideMobile : T.aide;
  shelve();
  addEventListener('resize', () => { build(); lead(); });
}
