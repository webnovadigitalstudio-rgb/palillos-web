(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const quiet = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const es = document.documentElement.lang === 'es';

  /* Obert o tancat, sempre amb l'hora de Catalunya. 0 = diumenge */
  const HORARI = { 5: [750, 990], 6: [750, 990], 0: [750, 990] };
  const DIES = es ? ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'] : ['diumenge', 'dilluns', 'dimarts', 'dimecres', 'dijous', 'divendres', 'dissabte'];
  const hora = m => `${Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}`;
  const estat = () => {
    const ara = new Date(new Date().toLocaleString('en-US', { timeZone: 'Europe/Madrid' }));
    const d = ara.getDay(), m = ara.getHours() * 60 + ara.getMinutes(), avui = HORARI[d];
    let t;
    if (avui && m >= avui[0] && m < avui[1]) t = es ? `Abierto ahora, hasta las ${hora(avui[1])}` : `Obert ara, fins a les ${hora(avui[1])}`;
    else if (avui && m < avui[0]) t = es ? `Hoy abrimos a las ${hora(avui[0])}` : `Avui obrim a les ${hora(avui[0])}`;
    else { let k = 1; while (!HORARI[(d + k) % 7]) k++; const p = (d + k) % 7; t = es ? `Abrimos el ${DIES[p]} a las ${hora(HORARI[p][0])}` : `Obrim ${DIES[p]} a les ${hora(HORARI[p][0])}`; }
    $$('[data-estat]').forEach(e => e.textContent = t);
  };
  estat(); setInterval(estat, 60000);

  /* Persiana de llistons del heroi */
  const ll = document.createElement('div'); ll.className = 'llistons'; ll.setAttribute('aria-hidden', 'true');
  for (let i = 0; i < (innerWidth < 900 ? 8 : 11); i++) { const s = document.createElement('i'); s.style.setProperty('--i', i); ll.append(s); }
  $('[data-persiana]').append(ll);

  /* Els mesos: cada llistó gira, tapa la foto i n'ensenya la següent */
  const sec = $('[data-mesos]'), vidre = $('[data-vidre]'), fotos = $$('img', vidre), retols = $$('li', sec);
  const CELS = ['#23807f', '#1a7391', '#1a55a3', '#596268'], N = innerWidth < 900 ? 7 : 9;
  const tires = Array.from({ length: N }, (_, i) => {
    const t = document.createElement('div'); t.className = 'tira'; t.setAttribute('aria-hidden', 'true');
    t.style.setProperty('--n', N); t.style.setProperty('--i', i);
    const ims = fotos.map(f => { const c = f.cloneNode(); c.alt = ''; c.loading = 'lazy'; t.append(c); return c; });
    const b = document.createElement('b'); t.append(b); vidre.append(t);
    return { ims, b, k: -1 };
  });
  let actiu = -1, viu = false;
  const pinta = () => {
    const r = sec.getBoundingClientRect(), p = Math.min(1, Math.max(0, -(r.top - 64) / (r.height - innerHeight)));
    const v = Math.min(p * 4, 3.999), pas = Math.floor(v), f = v - pas;      // 4 trams; el gir és al final de cada un
    const gir = pas < 3 ? Math.max(0, (f - .45) / .55) : 0;
    tires.forEach((t, i) => {
      const q = quiet ? (gir > .5 ? 1 : 0) : Math.min(1, Math.max(0, gir * 1.7 - i / (N - 1) * .7));
      const k = pas + (q >= .5 ? 1 : 0);
      if (k !== t.k) { t.ims.forEach((m, j) => m.classList.toggle('ara', j === k)); t.k = k; }
      t.b.style.transformOrigin = q < .5 ? '0 50%' : '100% 50%';
      t.b.style.transform = `scaleX(${(1 - Math.abs(2 * q - 1)).toFixed(3)})`;
    });
    const a = pas + (gir > .5 ? 1 : 0);
    if (a !== actiu) { actiu = a; retols.forEach((l, j) => l.classList.toggle('ara', j === a)); sec.style.setProperty('--cel', CELS[a]); }
  };
  const roda = () => { if (!viu) return; pinta(); requestAnimationFrame(roda); };
  pinta();
  new IntersectionObserver(([e]) => { const abans = viu; viu = e.isIntersecting; if (viu && !abans) roda(); }).observe(sec);

  /* Broqueta: fletxes i arrossegar amb el ratolí */
  const br = $('[data-broqueta]'), fl = $('.fletxes'), bts = $$('button', fl); fl.hidden = false;
  const limits = () => { bts[0].disabled = br.scrollLeft < 8; bts[1].disabled = br.scrollLeft > br.scrollWidth - br.clientWidth - 8; };
  bts.forEach(b => b.onclick = () => br.scrollBy({ left: b.dataset.mou * br.clientWidth * .6, behavior: quiet ? 'auto' : 'smooth' }));
  br.addEventListener('scroll', limits, { passive: true }); limits();
  let ini = null;
  br.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse' && e.button === 0) { ini = [e.clientX, br.scrollLeft]; br.style.scrollSnapType = 'none'; } });
  addEventListener('pointermove', e => { if (ini) br.scrollLeft = ini[1] - (e.clientX - ini[0]); });
  addEventListener('pointerup', () => { if (ini) { ini = null; br.style.scrollSnapType = ''; } });
  br.addEventListener('dragstart', e => e.preventDefault());

  /* Entrades */
  $$('.caliu figure').forEach(f => f.dataset.entra = '');
  const io = new IntersectionObserver(l => l.forEach(e => { if (e.isIntersecting) { e.target.classList.add('vist'); io.unobserve(e.target); } }), { threshold: .2 });
  $$('[data-entra],[data-mapa]').forEach(e => io.observe(e));
})();
