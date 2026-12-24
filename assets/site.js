// En-tête qui s'efface au défilement, apparition douce des blocs, flèches des diaporamas.
(() => {
  const EFFACEMENT = 0.35; // l'en-tête disparaît après ce défilement (0.35 = un tiers de l'écran), sur ordinateur
  const APPARITION = 8;    // un bloc apparaît quand il a dépassé de 8 % le bas de l'écran

  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const head = document.querySelector('.head');
  const phone = matchMedia('(max-width: 700px)');
  const fade = () => {
    const o = phone.matches ? 1 : Math.max(0, 1 - scrollY / (innerHeight * EFFACEMENT));
    head.style.opacity = o;
    head.classList.toggle('off', o === 0);
  };
  addEventListener('scroll', fade, { passive: true });
  phone.addEventListener('change', fade);
  fade();

  if (!calm && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('js');
    const io = new IntersectionObserver((es) => es.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.remove('wait'); io.unobserve(e.target); }
    }), { rootMargin: `0px 0px -${APPARITION}% 0px` });
    document.querySelectorAll('.page > *').forEach((el) => {
      if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('wait'); io.observe(el); }
    });
  }

  // Tampons : choisir un tirage change la grande image.
  document.querySelectorAll('.tirage').forEach((t) => {
    const big = t.querySelector('img'), all = [...t.querySelectorAll('button')];
    const show = (b) => {
      big.src = b.firstChild.src;
      all.forEach((o) => o.setAttribute('aria-pressed', o === b));
    };
    all.forEach((b) => { b.onclick = () => show(b); });
    big.style.cursor = 'pointer';
    big.onclick = () => show(all[(all.findIndex((b) => b.getAttribute('aria-pressed') === 'true') + 1) % all.length]);
  });

  document.querySelectorAll('.slides').forEach((s) => {
    const track = s.querySelector('.track'), n = track.children.length, count = s.querySelector('.count');
    const at = () => Math.round(track.scrollLeft / track.clientWidth);
    const go = (d) => track.scrollTo({ left: ((at() + d + n) % n) * track.clientWidth, behavior: calm ? 'auto' : 'smooth' });
    s.querySelector('.prev').onclick = () => go(-1);
    s.querySelector('.next').onclick = () => go(1);
    track.addEventListener('scroll', () => { count.textContent = `${at() + 1}/${n}`; }, { passive: true });
  });
})();
