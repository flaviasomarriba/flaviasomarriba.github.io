// Carton à dessins de la page Atelier : il s'ouvre, on prend les feuilles et on les pose à côté.
// La liste des dessins est dans source/build.py (bloc "carton"), les textes dans source/textes.py,
// les couleurs et la vitesse d'ouverture en haut de assets/carton.css.
{
  const DISPERSION = 4; // inclinaison des feuilles posées à côté : 0 = toutes droites, 8 = très en désordre
  const DEPASSE = .62;  // part d'une feuille posée à gauche qui reste visible (0 à 1), sur ordinateur

  const carton = document.querySelector('.carton');
  const T = JSON.parse(carton.dataset.textes), DESSINS = JSON.parse(carton.dataset.dessins);
  const calm = matchMedia('(prefers-reduced-motion: reduce)'), touch = matchMedia('(pointer: coarse)');
  const fleche = (id, d, nom) => `<button id="${id}" type="button" aria-label="${nom}"><svg viewBox="0 0 20 20"><path d="${d}"/></svg></button>`;
  document.body.insertAdjacentHTML('beforeend', `<div class="folio" id="folio" role="dialog" aria-modal="true" aria-label="${T.nom}" hidden>
    <button class="fermer" id="fermer" type="button">${T.fermer}</button>
    <div class="chemise" id="chemise" tabindex="0" role="group" aria-label="${T.nom}"><div class="fond"></div>${DESSINS.map((d) => `<div class="dessin"><img data-src="${d.src}" alt="${d.alt}" draggable="false"></div>`).join('')}<div class="rabat"><div class="dedans"></div>${carton.querySelector('.plat').outerHTML}</div>${[...carton.querySelectorAll('.elastique')].map((e) => e.outerHTML).join('')}</div>
    <div class="barre">${fleche('avant', 'M12.5 4 6.5 10l6 6', T.precedent)}<output id="rang" aria-live="polite"></output>${fleche('apres', 'm7.5 4 6 6-6 6', T.suivant)}</div>
    <p class="aide" id="aide">${touch.matches ? T.aideMobile : T.aide}</p></div>`);
  const $ = (id) => document.getElementById(id);
  const folio = $('folio'), chemise = $('chemise'), feuilles = [...chemise.querySelectorAll('.dessin')];
  const reste = [...document.body.children].filter((e) => e !== folio);
  let pile = [], out = [], FW, slim, held = null, busy = false; // pile : du dessus vers le dessous ; out : feuilles posées à côté
  const wait = (ms) => new Promise((ok) => setTimeout(ok, calm.matches ? 0 : ms));

  // Taille du carton et des feuilles selon l'écran
  function measure() {
    const vw = document.documentElement.clientWidth;
    slim = vw <= 700;
    const ratio = slim ? .78 : 1.36;
    FW = Math.round(Math.min(slim ? vw - 40 : vw * .54, (innerHeight - 215) * ratio));
    chemise.style.setProperty('--fw', FW + 'px');
    chemise.style.left = slim ? 0 : Math.round(vw * .1) + 'px';
    DESSINS.forEach((d, i) => {
      const k = Math.min(.94 * FW / d.w, .94 * FW / ratio / d.h);
      d.sw = d.w * k; d.sh = d.h * k;
      Object.assign(feuilles[i].style, { width: d.sw + 'px', height: d.sh + 'px', marginLeft: -d.sw / 2 + 'px', marginTop: -d.sh / 2 + 'px' });
    });
    out.forEach((o) => aside(o, o.side));
    arrange();
  }
  const pose = (i, x, y, a) => { feuilles[i].style.transform = `translate(${x}px,${y}px) rotate(${a}deg)`; };
  // Place d'une feuille sortie : sur le rabat à gauche, ou à droite du carton
  function aside(o, side, y) {
    const vw = document.documentElement.clientWidth, d = DESSINS[o.i], shift = slim ? 0 : vw * .1;
    const edge = side < 0 ? -vw / 2 - shift : vw / 2 - shift, show = slim ? 26 : Math.min(d.sw * DEPASSE, side < 0 ? 330 : 130);
    o.side = side;
    o.x = edge - side * show + side * d.sw / 2;
    if (!slim && side < 0) o.x = Math.min(o.x, -FW / 2 - 24 - d.sw / 2);
    o.y = y ?? o.y ?? ((o.i * 37) % 50 - 25);
    o.a = ((o.i * 53) % 9 - 4) * .2 * DISPERSION;
  }
  function arrange() {
    pile.forEach((i, d) => { feuilles[i].style.zIndex = 60 - d; pose(i, ((i * 29) % 7 - 3) * .8, ((i * 17) % 7 - 3) * .8, ((i * 41) % 9 - 4) * .14); });
    out.forEach((o, k) => { feuilles[o.i].style.zIndex = 10 + k; pose(o.i, o.x, o.y, o.a); });
    $('rang').textContent = `${out.length + 1} ${T.sur} ${DESSINS.length}`;
    $('avant').disabled = !out.length;
    $('apres').disabled = pile.length < 2;
  }
  // Une feuille en mouvement passe au-dessus de tout, puis se pose
  function above(i) {
    const e = feuilles[i];
    e.style.zIndex = 150;
    clearTimeout(e.timer);
    e.timer = setTimeout(arrange, calm.matches ? 0 : 420);
  }
  function takeOut(side = -1, y) {
    if (pile.length < 2 || busy) return;
    const o = { i: pile.shift() };
    aside(o, side, y);
    out.push(o);
    arrange();
    above(o.i);
  }
  function putBack(k = out.length - 1) {
    if (k < 0 || busy) return;
    const [o] = out.splice(k, 1);
    pile.unshift(o.i);
    arrange();
    above(o.i);
  }

  // Prendre une feuille à la souris ou au doigt
  feuilles.forEach((e, i) => {
    e.addEventListener('pointerdown', (ev) => {
      if (ev.button || busy || held) return;
      const at = out.findIndex((o) => o.i === i);
      if (at < 0 && pile[0] !== i) return;
      const o = out[at] ?? { x: 0, y: 0, a: 0 }, r = chemise.getBoundingClientRect();
      held = { i, at, o, x: ev.clientX, y: ev.clientY, dx: 0, dy: 0, v: 0, px: ev.clientX, time: ev.timeStamp, grip: (ev.clientY - r.top - r.height / 2) / r.height };
      e.setPointerCapture(ev.pointerId);
    });
    e.addEventListener('pointermove', (ev) => {
      if (held?.i !== i) return;
      held.dx = ev.clientX - held.x; held.dy = ev.clientY - held.y;
      if (!held.on && Math.hypot(held.dx, held.dy) < 6) return;
      if (!held.on) { held.on = true; clearTimeout(e.timer); e.classList.add('pris'); e.style.zIndex = 150; }
      held.v = .6 * held.v + .4 * (ev.clientX - held.px) / Math.max(1, ev.timeStamp - held.time);
      held.px = ev.clientX; held.time = ev.timeStamp;
      pose(i, held.o.x + held.dx, held.o.y + held.dy, held.o.a - held.grip * held.dx * .035);
    });
    const release = (ev) => {
      if (held?.i !== i) return;
      const h = held, x = h.o.x + h.dx + h.v * 160;
      held = null;
      e.classList.remove('pris');
      if (!h.on) { if (ev.type === 'pointerup') { if (h.at < 0) takeOut(); else putBack(h.at); } return; }
      const far = Math.abs(x) > FW * .3, y = Math.max(-FW * .3, Math.min(FW * .3, h.o.y + h.dy));
      if (h.at < 0) { if (far && pile.length > 1) takeOut(Math.sign(x), y); else { arrange(); above(i); } }
      else if (far) { aside(h.o, Math.sign(x), y); arrange(); above(i); }
      else putBack(h.at);
    };
    e.addEventListener('pointerup', release);
    e.addEventListener('pointercancel', release);
  });

  // Ouverture et fermeture : le carton quitte la page, vient au centre, puis y retourne
  const ease = 'cubic-bezier(.3,.7,.2,1)';
  const fade = (list, opening, ms) => list.forEach((e) => e.animate(opening ? [{ opacity: 0 }, {}] : [{}, { opacity: 0 }], { duration: ms }));
  function atRest() {
    const a = carton.getBoundingClientRect(), b = chemise.getBoundingClientRect();
    return `translate(${a.left + a.width / 2 - b.left - b.width / 2}px,${a.top + a.height / 2 - b.top - b.height / 2}px) scale(${a.width / b.width})`;
  }
  const page = document.querySelector('main'), autour = [folio.querySelector('.barre'), $('aide')];
  async function openFolder() {
    if (busy || !folio.hidden) return;
    busy = true;
    pile = DESSINS.map((_, i) => i);
    out = [];
    feuilles.forEach((e) => { const im = e.firstChild; im.src = im.dataset.src; });
    folio.hidden = false;
    folio.classList.add('clair');
    measure();
    document.body.classList.add('lecture');
    reste.forEach((e) => { e.inert = true; });
    carton.classList.add('parti');
    chemise.focus({ preventScroll: true });
    const ms = calm.matches ? 0 : 640;
    fade(autour, true, ms * 1.6);
    reste.forEach((e) => e.animate([{ opacity: 1 }, { opacity: 0 }], ms));
    await chemise.animate([{ transform: atRest() }, { transform: 'none' }], { duration: ms, easing: ease }).finished;
    folio.classList.remove('clair');
    chemise.classList.add('ouvert');
    await wait(1020);
    chemise.classList.add('pose');
    busy = false;
  }
  async function closeFolder() {
    if (busy || folio.hidden) return;
    busy = true;
    pile = DESSINS.map((_, i) => i);
    out = [];
    arrange();
    await wait(380);
    chemise.classList.remove('pose', 'ouvert');
    await wait(1120);
    folio.classList.add('clair');
    const ms = calm.matches ? 0 : 520;
    fade(autour, false, ms);
    reste.forEach((e) => e.animate([{ opacity: 0 }, { opacity: 1 }], ms));
    await chemise.animate([{ transform: 'none' }, { transform: atRest() }], { duration: ms, easing: ease }).finished;
    folio.hidden = true;
    document.body.classList.remove('lecture');
    reste.forEach((e) => { e.inert = false; });
    carton.classList.remove('parti');
    carton.focus({ preventScroll: true });
    busy = false;
  }
  carton.onclick = openFolder;
  $('fermer').onclick = closeFolder;
  $('apres').onclick = () => takeOut();
  $('avant').onclick = () => putBack();
  // Un clic à côté du carton le ferme (pas un glissement qui finit là)
  let beside = false;
  const empty = (e) => e.target === folio || e.target === $('aide');
  folio.addEventListener('pointerdown', (e) => { beside = empty(e); });
  folio.addEventListener('click', (e) => { if (beside && empty(e)) closeFolder(); });
  addEventListener('keydown', (e) => {
    if (folio.hidden) return;
    if (e.key === 'Escape') closeFolder(); else if (e.key === 'ArrowRight') takeOut(); else if (e.key === 'ArrowLeft') putBack(); else return;
    e.preventDefault();
  });
  let size = '';
  addEventListener('resize', () => { const s = document.documentElement.clientWidth + (touch.matches ? '' : 'x' + innerHeight); if (s !== size) { size = s; if (!folio.hidden) measure(); } });
}
