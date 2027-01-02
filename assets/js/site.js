(() => {
  const ZAP = '5511964807702', PADRAO = 'Olá! Vim pelo site e gostaria de um orçamento de painel elétrico.';
  const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches, fino = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const lim = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), estreito = () => innerWidth <= 900;
  const por = (a, m) => { a.href = `https://wa.me/${ZAP}?text=${encodeURIComponent(m)}`; };
  $$('[data-wa]').forEach(a => { por(a, a.dataset.wa || PADRAO); a.target = '_blank'; a.rel = 'noopener'; });

  /* ---------- entradas ---------- */
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { const a = e.target; a.classList.add('viu'); setTimeout(() => a.classList.add('fim'), 1500); io.unobserve(a); } }), { threshold: .12 });
  $$('[data-v]').forEach(e => { e.style.setProperty('--d', [...e.parentElement.children].filter(x => x.matches('[data-v]')).indexOf(e) * .1 + 's'); io.observe(e); }); $$('.passo').forEach(e => io.observe(e));

  /* ---------- abertura: vídeo em looping, que toca enquanto carrega; as falas seguem o tempo dele ---------- */
  const filme = $('.filme'), tela = $('.filme__v'), vert = innerWidth / innerHeight < .95, INFO = window.FILME[vert ? 'cel' : 'pc'];
  const textos = Object.fromEntries($$('.txt').map(e => [e.dataset.f, e])), svg = $('.linha'), traco = $('path', svg), [aro, ponto] = $$('circle', svg);
  let fala = '', ini = null, trocou = 0, perto = true, pausado = false, mapa = null;
  const tamanho = () => {
    const W = tela.clientWidth, H = tela.clientHeight, e = Math.max(W / INFO.w, H / INFO.h), w = INFO.w * e, h = INFO.h * e;
    mapa = { x: (W - w) * (vert ? .5 : .8), y: (H - h) * (vert ? .5 : .28) + tela.offsetTop, w, h }; ini = null;
  };
  const acompanha = t => {
    requestAnimationFrame(acompanha); if (!perto || tela.readyState < 2) return;
    const s = tela.currentTime, f = (INFO.falas.find(x => s >= x[0] && s < x[1]) || [0, 0, ''])[2], c = INFO.pontos[Math.min(INFO.pontos.length - 1, Math.round(s / INFO.passo))];
    if (f !== fala) { textos[fala].classList.remove('on'); textos[f].classList.add('on'); fala = f; svg.classList.toggle('on', !!f); trocou = t; }
    if (!f || !c) return;
    /* a linha contorna o texto: no computador sai reta até passar do título; no celular nasce abaixo da frase */
    if (!ini || t - trocou < 700) {
      const e = textos[f], r = $('b', e).getBoundingClientRect(), o = filme.getBoundingClientRect(), h = $('.fala h1').getBoundingClientRect(), g = document.createRange(); g.selectNodeContents(e); const fim = g.getBoundingClientRect().bottom;
      ini = vert ? [r.left - o.left + 12, fim - o.top + 14, 0] : [r.right - o.left + 14, r.top - o.top + r.height / 2, Math.max(h.left + h.width * .99, r.right + 30) - o.left + 12];
    }
    const A = mapa.x + c[0] * mapa.w, B = mapa.y + c[1] * mapa.h, qx = vert ? ini[0] : Math.min(ini[2], A - 60), dx = A - qx, dy = B - ini[1], L = Math.hypot(dx, dy) || 1;
    traco.setAttribute('d', `M${ini[0]} ${ini[1]} ${vert ? '' : `H${qx}`} L${A - dx / L * 26} ${B - dy / L * 26}`); aro.setAttribute('cx', A); aro.setAttribute('cy', B); ponto.setAttribute('cx', ini[0]); ponto.setAttribute('cy', ini[1]);
  };
  const toca = () => { if (!pausado && perto && !calmo) { const r = tela.play(); if (r) r.catch(() => {}); } };
  if (!calmo) {
    tamanho(); addEventListener('resize', tamanho); document.fonts.ready.then(() => { ini = null; }); requestAnimationFrame(acompanha);
    new IntersectionObserver(es => { perto = es[0].isIntersecting; if (perto) toca(); else tela.pause(); }).observe(filme);
    /* celular em economia de bateria não toca sozinho: começa no primeiro toque */
    ['touchstart', 'click'].forEach(n => addEventListener(n, toca, { passive: true, once: true })); addEventListener('pageshow', toca);
  }
  const pausa = $('.pausa'); pausa.addEventListener('click', () => { pausado = !pausado; if (pausado) tela.pause(); else toca(); pausa.setAttribute('aria-pressed', pausado); pausa.setAttribute('aria-label', pausado ? 'Continuar a animação' : 'Pausar a animação'); });

  /* um gesto de rolagem na abertura leva direto para a seção de baixo */
  const desce = $('#precisa'), vai = y => scrollTo({ top: y, behavior: calmo ? 'auto' : 'smooth' }); let indo = 0;
  filme.addEventListener('wheel', e => {
    if (e.ctrlKey || e.deltaY <= 0 || scrollY >= desce.offsetTop - 4) return; e.preventDefault();
    if (performance.now() - indo > 900) { indo = performance.now(); vai(desce.offsetTop); }
  }, { passive: false });
  { let y0 = 0, toca = false, esp, destino = null, quando = 0;   // no celular o dedo manda; ao soltar, a página completa o caminho
    const assenta = () => { clearTimeout(esp); esp = setTimeout(() => {
      const y = scrollY, fim = desce.offsetTop; if (toca) return;
      if (destino !== null) { if (Math.abs(y - destino) < 6 || performance.now() - quando > 1500) destino = null; else assenta(); return; }   // ainda indo: não interfere
      if (y < 24 || y > fim - 6) return; destino = y > y0 ? fim : 0; quando = performance.now(); vai(destino);
    }, 110); };
    addEventListener('touchstart', () => { toca = true; destino = null; y0 = scrollY; }, { passive: true });
    ['touchend', 'touchcancel'].forEach(n => addEventListener(n, () => { toca = false; if (scrollY < desce.offsetTop) assenta(); }, { passive: true }));
    if (matchMedia('(pointer: coarse)').matches) addEventListener('scroll', () => { if (!toca && scrollY < desce.offsetTop) assenta(); }, { passive: true }); }

  /* ---------- o que você precisa: nunca troca sozinho ---------- */
  const minis = $$('.mini[aria-controls]'), barraZap = $('.flut'), cena = b => document.getElementById(b.getAttribute('aria-controls'));
  const filma = c => { $$('video', c.closest('.palco')).forEach(v => v.pause()); const v = $('video', c); if (v) v.play().catch(() => {}); };
  const escolhe = b => {
    if (b.classList.contains('on')) return;
    minis.forEach(o => { const s = o === b; o.classList.toggle('on', s); o.setAttribute('aria-pressed', s); cena(o).classList.toggle('on', s); });
    const c = cena(b); por(barraZap, $('[data-wa]', c).dataset.wa); filma(c);
  };
  minis.forEach(b => {
    b.addEventListener('click', () => {
      escolhe(b); if (estreito()) $('.palco__c').scrollIntoView({ behavior: calmo ? 'auto' : 'smooth', block: 'start' });
      $('h3', cena(b)).focus({ preventScroll: true });
    });
    /* mouse: basta passar por cima. A espera curta evita trocar quando o mouse só atravessa os cartões */
    let espera; b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') espera = setTimeout(escolhe, 110, b); });
    b.addEventListener('pointerleave', () => clearTimeout(espera));
  });
  /* fundo em vídeo, quando existir o arquivo listado em VIDEOS */
  if (!calmo) (window.VIDEOS || []).forEach(n => { const i = $(`#c-${n} .cena__bg img`), v = document.createElement('video'); Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'none', poster: i.dataset.src || i.src, src: i.dataset.video }); i.replaceWith(v); });
  const maq = $$('.maq__b');
  maq.forEach(m => m.addEventListener('click', () => {
    maq.forEach(o => o.setAttribute('aria-pressed', o === m));
    const a = $('#c-maquina [data-wa]'), n = m.textContent;
    a.dataset.wa = n === 'Outra' ? 'Olá! Vim pelo site. Preciso de um painel para uma máquina. Vou mandar uma foto.' : `Olá! Vim pelo site. Preciso de um painel para esta máquina: ${n}.`;
    por(a, a.dataset.wa); por(barraZap, a.dataset.wa);
  }));

  /* ---------- antes e depois ---------- */
  const comp = $('.compara'), faixa = $('input', comp); let mexeu = false;
  const abre = v => comp.style.setProperty('--x', v + '%'), meio = estreito() ? 50 : 64; faixa.value = meio; abre(meio);
  faixa.addEventListener('input', () => { mexeu = true; abre(faixa.value); });
  comp.addEventListener('pointerdown', e => { mexeu = true; const r = comp.getBoundingClientRect(); faixa.value = (e.clientX - r.left) / r.width * 100; abre(faixa.value); });
  new IntersectionObserver((es, o) => es.forEach(e => {
    if (!e.isIntersecting || calmo) return; o.disconnect(); const t0 = performance.now();
    const vai = t => { if (mexeu) return; const p = (t - t0) / 2600; if (p >= 1) return abre(meio); abre(meio + Math.sin(p * Math.PI * 2) * 22 * (1 - p * .3)); requestAnimationFrame(vai); }; requestAnimationFrame(vai);
  }), { threshold: .6 }).observe(comp);

  /* ---------- pedir é simples: a energia corre sozinha, para em cada luz e solta faíscas ---------- */
  const como = $('.como'), trilho = $('.trilho'), [cf, cl] = $$('.cabo path'), cabeca = $('.cabo__p'), passos = $$('.passo'), tf = $('.faiscas'), fx = tf.getContext('2d');
  const TRECHO = 1900, PAUSA = 480; let total = 0, marcos = [], centros = [], onde = 0, comecou = false;
  const poeCabo = t => { onde = t; cl.style.strokeDashoffset = total * (1 - t); const q = cl.getPointAtLength(total * t); cabeca.setAttribute('cx', q.x); cabeca.setAttribute('cy', q.y); return q; };
  const cabo = () => {
    const R = trilho.getBoundingClientRect(), p = centros = $$('.piloto').map(e => { let x = e.offsetWidth / 2, y = e.offsetHeight / 2, o = e; while (o && o !== trilho) { x += o.offsetLeft; y += o.offsetTop; o = o.offsetParent; } return [x, y]; });
    const d = estreito() ? `M${p[0][0]} -6 L${p[0]} L${p[1]} L${p[2]}` : `M${-R.left - 20} ${p[0][1] + 34} C${p[0][0] - 220} ${p[0][1] + 34} ${p[0][0] - 160} ${p[0][1]} ${p[0]} S${(p[0][0] + p[1][0]) / 2 + 40} ${p[1][1] + 26} ${p[1]} S${(p[1][0] + p[2][0]) / 2 + 40} ${p[2][1] - 26} ${p[2]}`;
    [cf, cl].forEach(e => e.setAttribute('d', d)); total = cl.getTotalLength(); cl.style.strokeDasharray = total;
    marcos = p.map(([x, y]) => { let m = 0, b = 1e9; for (let i = 0; i <= 200; i++) { const q = cl.getPointAtLength(total * i / 200), h = Math.hypot(q.x - x, q.y - y); if (h < b) { b = h; m = i / 200; } } return m; });
    const k = Math.min(devicePixelRatio || 1, 2); tf.width = tf.clientWidth * k; tf.height = tf.clientHeight * k; fx.setTransform(k, 0, 0, k, -tf.offsetLeft * k, -tf.offsetTop * k); poeCabo(onde);
  };
  /* faíscas: riscos curtos com peso, que esfriam do branco ao dourado (ou verde) e somem */
  let fa = [], rodaF = false, ultF = 0;
  const solta = (x, y, n, forca, verde) => {
    for (let i = 0; i < n; i++) { const a = Math.random() * Math.PI * 2, v = forca * (.35 + Math.random()); fa.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - forca * .45, t: 0, d: .45 + Math.random() * .75, c: Math.random() < verde ? '70,255,170' : '255,190,40', l: 1 + Math.random() * 1.6 }); }
    if (!rodaF) { rodaF = true; ultF = performance.now(); requestAnimationFrame(quadroF); }
  };
  const quadroF = t => {
    const dt = Math.min(.033, (t - ultF) / 1000); ultF = t; fx.clearRect(tf.offsetLeft, tf.offsetTop, tf.clientWidth, tf.clientHeight); fx.globalCompositeOperation = 'lighter'; fx.lineCap = 'round';
    fa = fa.filter(p => (p.t += dt) < p.d);
    fa.forEach(p => { p.vy += 620 * dt; p.vx *= 1 - 1.6 * dt; p.x += p.vx * dt; p.y += p.vy * dt; const k = 1 - p.t / p.d; fx.strokeStyle = k > .75 ? `rgba(255,250,225,${k})` : `rgba(${p.c},${k})`; fx.lineWidth = p.l * (.5 + k); fx.beginPath(); fx.moveTo(p.x, p.y); fx.lineTo(p.x - p.vx * .035, p.y - p.vy * .035); fx.stroke(); });
    if (fa.length) requestAnimationFrame(quadroF); else rodaF = false;
  };
  const corre = () => {
    if (comecou) return; comecou = true; trilho.classList.add('corre'); let i = 0, de = 0, t0 = performance.now(), solto = 0;
    const anda = t => {
      const k = lim((t - t0) / TRECHO), s = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2, q = poeCabo(de + (marcos[i] - de) * s);
      if (k > 0 && k < 1 && t - solto > 70) { solto = t; solta(q.x, q.y, 1, 70, 0); }
      if (k < 1) return requestAnimationFrame(anda);
      passos[i].classList.add('on'); solta(...centros[i], estreito() ? 24 : 38, 270, .4); de = marcos[i]; i++;
      if (i < passos.length) { t0 = performance.now() + PAUSA; requestAnimationFrame(anda); } else trilho.classList.remove('corre');
    }; requestAnimationFrame(anda);
  };
  cabo(); addEventListener('resize', cabo); addEventListener('load', cabo); document.fonts.ready.then(cabo);
  if (calmo) { poeCabo(1); passos.forEach(p => p.classList.add('on')); }
  else new IntersectionObserver((es, o) => es.forEach(e => { if (e.isIntersecting) { o.disconnect(); setTimeout(corre, 500); } }), { rootMargin: '-38% 0px -38% 0px' }).observe(como);

  /* ---------- topo ---------- */
  const topo = $('.topo'); let pede = false;
  const rola = () => { pede = false; topo.classList.toggle('cheio', scrollY > 60); };
  addEventListener('scroll', () => { if (!pede) { pede = true; requestAnimationFrame(rola); } }, { passive: true }); rola();
  const ficha = $('.fichad'); if (innerWidth <= 640) ficha.open = false;

  /* ---------- luz e inclinação com o mouse ---------- */
  if (fino && !calmo) {
    $$('.luz').forEach(e => e.addEventListener('pointermove', v => { const r = e.getBoundingClientRect(), x = v.clientX - r.left, y = v.clientY - r.top; e.style.setProperty('--mx', x + 'px'); e.style.setProperty('--my', y + 'px'); if (e.matches('.passo__f')) { e.style.setProperty('--ry', (x / r.width - .5) * 12 + 'deg'); e.style.setProperty('--rx', (.5 - y / r.height) * 9 + 'deg'); } }));
    $$('.passo__f').forEach(e => e.addEventListener('pointerleave', () => { e.style.setProperty('--ry', '0deg'); e.style.setProperty('--rx', '0deg'); }));
    const pal = $('.palco'); pal.addEventListener('pointermove', v => { const r = pal.getBoundingClientRect(), p = $('.cena.on .peca'); p.style.setProperty('--ry', ((v.clientX - r.left) / r.width - .5) * 16 + 'deg'); p.style.setProperty('--rx', (.5 - (v.clientY - r.top) / r.height) * 7 + 'deg'); });
  }

  /* ---------- entenda o painel ---------- */
  const vista = $('.vista'), porta = $('.bt--porta');
  const marca = c => $$('.pt,.lg', vista).forEach(e => e.classList.toggle('on', e.dataset.c === c));
  $$('.pt,.lg', vista).forEach(e => e.addEventListener('click', () => marca(e.dataset.c))); marca('verde');
  porta.addEventListener('click', () => {
    const a = vista.dataset.estado === 'fechado'; vista.dataset.estado = a ? 'aberto' : 'fechado';
    porta.setAttribute('aria-pressed', a); $('span', porta).textContent = a ? 'Fechar a porta' : 'Abrir a porta'; marca(a ? 'cont' : 'verde');
    
  });

  /* ---------- botão verde: o clique fica exatamente em cima do botão da imagem ---------- */
  const ap = $('.aperte'), apb = $('.aperte__b');
  const encaixa = () => {
    const B = window.FILME.botao[estreito() ? 'cel' : 'pc'], W = ap.clientWidth, H = ap.clientHeight, e = Math.max(W / B.w, H / B.h), px = estreito() ? .5 : .8, py = estreito() ? 1 : .5;
    apb.style.setProperty('--bx', (W - B.w * e) * px + B.x * e + 'px'); apb.style.setProperty('--by', (H - B.h * e) * py + B.y * e + 'px'); apb.style.setProperty('--bd', B.d * e + 'px');
  };
  encaixa(); addEventListener('resize', encaixa);
  apb.addEventListener('click', () => { ap.classList.add('ap'); setTimeout(() => ap.classList.remove('ap'), 500); });

  { const l = $('.letreiro'); new IntersectionObserver((es, o) => es.forEach(e => { if (e.isIntersecting) { l.classList.add('viu'); o.disconnect(); } }), { threshold: .5 }).observe(l); }
})();
