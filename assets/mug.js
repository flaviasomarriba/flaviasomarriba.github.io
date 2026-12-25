// Mug en 3D : on le fait tourner à la souris, au doigt ou avec les flèches du clavier.
// Les dessins sont dans assets/img : other-mug-tour.webp (tour de la tasse) et other-mug-anse.webp (anse).
// Leur épaisseur est dans other-mug-tour-relief.webp et other-mug-anse-relief.webp (blanc = plus épais).
// Sans 3D, l'image fixe other-mug-fixe.webp reste affichée. La taille se règle dans mug.css.
document.querySelectorAll('.mug').forEach((mug) => {
  const VITESSE = 0.35;   // rotation lente au départ, en radians par seconde (0 = immobile)
  const DEPART = -1.6;   // angle de départ, en radians
  const canvas = mug.querySelector('canvas'), fixe = mug.querySelector('img');
  const demarrer = () => {
  const gl = canvas.getContext('webgl2', { antialias: true, alpha: true, premultipliedAlpha: true });
  if (!gl) { fixe.alt = canvas.getAttribute('aria-label'); canvas.remove(); return; }
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- Forme. Hauteur 1, axe vertical y. u fait le tour, 0.5 = côté de l'anse.
  const lerp = (a, b, t) => a + (b - a) * t;
  const PROFIL = [[0, .982], [.03, .989], [.09, .977], [.18, .954], [.3, .922], [.42, .883], [.55, .827], [.67, .765], [.77, .694], [.86, .615], [.93, .54], [.975, .485], [1, .45]];
  const spline = (P, t) => {   // courbe lisse par tous les points
    let i = 1; while (i < P.length - 2 && P[i + 1][0] < t) i++;
    if (t <= P[1][0]) i = 0;
    const p = (k) => P[Math.max(0, Math.min(P.length - 1, k))], [x0, y0] = p(i), [x1, y1] = p(i + 1), s = (t - x0) / (x1 - x0);
    const m = (a, b) => (b[1] - a[1]) / (b[0] - a[0] || 1) * (x1 - x0), a = m(p(i - 1), p(i + 1)), b = m(p(i), p(i + 2));
    return (2 * s ** 3 - 3 * s * s + 1) * y0 + (s ** 3 - 2 * s * s + s) * a + (3 * s * s - 2 * s ** 3) * y1 + (s ** 3 - s * s) * b;
  };
  const LONG = .775, LARGE = .715;   // la tasse est un peu ovale, plus longue du côté de l'anse
  const ring = (a, k, y) => {
    const c = Math.cos(a), s = Math.sin(a), n = 2.25;   // un peu plus carrée qu'un cercle
    const q = (Math.abs(s) ** n + Math.abs(c) ** n) ** (-1 / n), hand = 1 + .008 * Math.sin(2 * a + 1) + .006 * Math.sin(3 * a);
    return [s * q * k * LARGE * hand * creux(a, y), y, c * q * k * LONG * hand * creux(a, y)];
  };
  const creux = (a, y) => 1 + .011 * Math.sin(2 * a + 5 * y + .4) * Math.sin(3 * y) + .006 * Math.sin(5 * a - 6 * y) + .004 * Math.sin(9 * a + 7 * y);   // parois un peu irrégulières
  const bord = (a) => .019 * Math.sin(a + .6) + .013 * Math.sin(2 * a + 2) + .005 * Math.sin(5 * a);   // bord irrégulier, fait main

  const pos = [], uv = [], part = [], idx = [];
  const grid = (nu, nv, f) => {
    const base = pos.length / 3;
    for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const [p, t, k] = f(i / nu, j / nv); pos.push(...p); uv.push(...t); part.push(k); }
    for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = base + j * (nu + 1) + i, b = a + nu + 1; idx.push(a, b, a + 1, a + 1, b, b + 1); }
    return [base, pos.length / 3, nu];
  };
  const A = (u) => u * 2 * Math.PI, N = 144, ep = .056, parts = [];
  parts.push(grid(N, 60, (u, t) => { const a = A(u); return [ring(a, spline(PROFIL, t), 1 - t + bord(a) * (1 - t) ** 2), [u, t], 0]; }));
  parts.push(grid(N, 16, (u, s) => {   // lèvre arrondie
    const a = A(u), r = Math.PI * s, e = ep / 2 / .74; return [ring(a, .982 - e + e * Math.cos(r), 1 + bord(a) + .03 * Math.sin(r)), [u, 0], 1]; }));
  parts.push(grid(N, 48, (u, t) => {   // intérieur
    const a = A(u), v = t * .93; return [ring(a, Math.max(.0, spline(PROFIL, v) - .0757) * (t > .86 ? Math.sqrt(Math.max(0, 1 - ((t - .86) / .14) ** 2)) * .999 + .001 : 1), 1 - v + bord(a) * (1 - v) ** 2), [u, t], 2]; }));
  parts.push(grid(N, 4, (u, s) => [ring(A(u), .45 * (1 - s) + .0001, -.004 * s), [u, 1], 3]));   // dessous

  // Anse : ligne du milieu [distance à l'axe, hauteur]
  const L = [[.705, .782], [.765, .79], [.88, .77], [.985, .705], [1.06, .6], [1.09, .47], [1.06, .34], [.985, .245], [.87, .195], [.74, .195], [.62, .22], [.535, .24]].map(([r, y], i, T) => [i / (T.length - 1), r, y]);
  const bosse = (t, c, l) => Math.exp(-(((t - c) / l) ** 2));   // renflement aux attaches
  const mid = (t) => [spline(L.map((p) => [p[0], p[1]]), t), spline(L.map((p) => [p[0], p[2]]), t)];
  parts.push(grid(40, 90, (u, t) => {
    const [r, y] = mid(t), [r1, y1] = mid(Math.min(1, t + .004)), [r0, y0] = mid(Math.max(0, t - .004)), l = Math.hypot(r1 - r0, y1 - y0);
    const nr = -(y1 - y0) / l, ny = (r1 - r0) / l, w = 2 * Math.PI * u, joint = 1 + .42 * bosse(t, .05, .06) + .12 * bosse(t, .93, .06);
    const c = -Math.cos(w), s = -Math.sin(w), f = .05 * joint * c, g = .112 * joint * Math.sign(s) * Math.abs(s) ** .85;
    return [[g, y + ny * f, -(r + nr * f)], [1 - u, t], 4];
  }));

  // Normales : moyenne des faces, avec la couture refermée
  const nor = new Float32Array(pos.length);
  for (let i = 0; i < idx.length; i += 3) {
    const [a, b, c] = [idx[i] * 3, idx[i + 1] * 3, idx[i + 2] * 3], e = [0, 1, 2].map((k) => pos[b + k] - pos[a + k]), f = [0, 1, 2].map((k) => pos[c + k] - pos[a + k]);
    const n = [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]];
    for (const v of [a, b, c]) for (let k = 0; k < 3; k++) nor[v + k] += n[k];
  }
  parts.forEach(([from, to, nu]) => { for (let v = from; v < to; v += nu + 1) for (let k = 0; k < 3; k++) { const a = v * 3 + k, b = (v + nu) * 3 + k; nor[a] = nor[b] = nor[a] + nor[b]; } });

  // ---- Rendu
  const VS = `#version 300 es
  in vec3 p; in vec3 n; in vec2 t; in float k; uniform mat4 cam; uniform mat3 rot; out vec3 N; out vec3 P; out vec2 T; flat out float K; out float Y;
  void main(){ vec3 q = rot * (p - vec3(0,.5,0)); N = rot * n; P = q; T = t; K = k; Y = p.y; gl_Position = cam * vec4(q, 1.); }`;
  // RELIEF : épaisseur de la peinture ; ONDES : irrégularité du vernis (0 = parfaitement lisse)
  const RELIEF = 0.0075, ONDES = 0.05;
  const FS = `#version 300 es
  precision highp float; in vec3 N; in vec3 P; in vec2 T; flat in float K; in float Y; uniform sampler2D body, hand, bodyH, handH; uniform vec3 eye; uniform mat3 rot; out vec4 o;
  float hash(vec3 p){ p = fract(p * .3183 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
  float noise(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f);
    return mix(mix(mix(hash(i), hash(i + vec3(1,0,0)), f.x), mix(hash(i + vec3(0,1,0)), hash(i + vec3(1,1,0)), f.x), f.y),
               mix(mix(hash(i + vec3(0,0,1)), hash(i + vec3(1,0,1)), f.x), mix(hash(i + vec3(0,1,1)), hash(i + vec3(1,1,1)), f.x), f.y), f.z); }
  float box(vec3 r, vec3 c, vec3 x, vec3 y, float w, float h, float s){ float d = dot(r, c); if (d <= 0.) return 0.; vec2 q = vec2(dot(r, x), dot(r, y)) / d;
    return smoothstep(w + s, w - s, abs(q.x)) * smoothstep(h + s, h - s, abs(q.y)); }
  float lampe(vec3 r, vec3 c, float s){ return exp((dot(r, normalize(c)) - 1.) / s); }
  float haut(vec2 t){ return K < .5 ? texture(bodyH, t).r : texture(handH, t).r; }
  void main(){
    vec3 m = transpose(rot) * P, v = normalize(eye - P), g = normalize(N); if (dot(g, v) < 0.) g = -g;
    vec3 n = g;
    bool peint = K < .5 || K > 3.5;
    if (peint) {                                                  // relief de la peinture
      vec2 e = K < .5 ? vec2(1. / 2880., 1. / 960.) : vec2(1. / 768., 1. / 1536.);
      vec2 tx = T, dx = dFdx(T), dy = dFdy(T); vec3 px = dFdx(P), py = dFdy(P);
      float det = dx.x * dy.y - dx.y * dy.x;
      if (abs(det) > 1e-12 && abs(dx.x) < .1 && abs(dy.x) < .1) {
        vec3 tu = (px * dy.y - py * dx.y) / det, tv = (py * dx.x - px * dy.x) / det;
        float hu = (haut(tx + vec2(e.x, 0.) * 1.5) - haut(tx - vec2(e.x, 0.) * 1.5)) / (3. * e.x), hv = (haut(tx + vec2(0., e.y) * 1.5) - haut(tx - vec2(0., e.y) * 1.5)) / (3. * e.y);
        vec3 gr = tu * hu / dot(tu, tu) + tv * hv / dot(tv, tv);
        gr *= ${RELIEF}; float lg = length(gr); n = normalize(n - gr * min(1., .55 / max(lg, 1e-5)));
      }
    }
    vec3 q = m * 5.; vec3 wv = vec3(noise(q), noise(q + 31.), noise(q + 67.)) - .5 + .35 * (vec3(noise(m * 19.), noise(m * 19. + 13.), noise(m * 19. + 41.)) - .5);
    vec3 nv = normalize(mix(g, n, .75) + wv * ${ONDES} * 1.6);     // le vernis ondule et suit la peinture
    n = normalize(n + wv * ${ONDES} * .5);

    vec3 c = K < .5 ? texture(body, T).rgb : K > 3.5 ? texture(hand, T).rgb : K > 2.5 ? vec3(.24, .42, .68) : vec3(.925, .893, .828);
    c = pow(c, vec3(2.2));
    float bleu = smoothstep(.0, .12, c.b - c.r);
    c *= 1. + (noise(m * 2.6) - .5) * mix(.09, .42, bleu) + (noise(m * vec3(6., 15., 6.)) - .5) * mix(.035, .3, bleu);   // émail posé à la main
    c = mix(c, c * vec3(1.03, 1., .93), .7 * noise(m * 1.7 + 9.));
    c = mix(c, vec3(dot(c, vec3(.3, .6, .1))), .12 * bleu);

    vec3 l = normalize(vec3(-.7, .62, .62)); float d = dot(n, l);
    vec3 fenetre = vec3(.98, 1., 1.03) * .66 * smoothstep(-.35, 1., d) * smoothstep(-.35, 1., d);
    vec3 piece = vec3(1.04, .99, .92) * (.36 + .12 * n.y + .10 * n.x);
    vec3 sol = vec3(1., .99, .97) * .10 * max(0., -n.y + .2);
    float ao = 1.;
    if (K > 1.5 && K < 2.5) { ao = mix(.6, 1., smoothstep(.0, 1.05, Y)); fenetre *= mix(.35, 1., smoothstep(.15, 1., Y + .35 * dot(normalize(vec3(P.x, 0., P.z)), vec3(.7, 0., -.5)))); }
    if (K > 3.5) { float r = length(m.xz); ao = mix(.62, 1., smoothstep(.55, .84, r)); }
    if (K < .5) { ao = mix(.55, 1., smoothstep(-.03, .2, Y)); float da = abs(atan(m.x, -m.z)); ao *= 1. - .2 * exp(-pow(da / .2, 2.)) * smoothstep(1., .85, Y) * smoothstep(.1, .25, Y); }
    vec3 lum = (fenetre + piece + sol) * ao; c *= lum;

    vec3 r = reflect(-v, nv); float f = .055 + .6 * pow(1. - max(0., dot(nv, v)), 5.);
    vec3 fc = normalize(vec3(-.6, .5, .62)), fx = normalize(cross(vec3(0,1,0), fc)), fy = cross(fc, fx);
    float w = box(r, fc, fx, fy, .17, .27, .035) * (1. - .85 * box(r, fc, fx, fy, .012, 1., .008)) * (1. - .7 * box(r, fc, fx, fy, 1., .012, .008));
    float voile = box(r, fc, fx, fy, .3, .42, .3);
    vec3 env = mix(vec3(.30, .27, .24), vec3(.62, .64, .68), smoothstep(-.2, .9, r.y + .25 * -r.x)) * (.8 + .4 * noise(r * 3.));
    env += vec3(1., 1., 1.05) * (9. * w + 1.1 * voile);
    env += vec3(1.1, .95, .75) * 9. * (lampe(r, vec3(.35, .85, .4), .0016) + lampe(r, vec3(.52, .8, .3), .0012) + .7 * lampe(r, vec3(.1, .9, .42), .0012));
    if (K > 1.5 && K < 2.5) env *= mix(.35, 1., smoothstep(.3, 1., Y));
    c = c * (1. - f) + f * env * mix(.55, 1., ao);
    c = c * 1.12 / (1. + .12 * c);
    c += (hash(vec3(gl_FragCoord.xy, 1.)) - .5) * .006;
    o = vec4(pow(clamp(c, 0., 1.), vec3(1. / 2.2)), 1.);
  }`;
  const VO = `#version 300 es
  in vec2 p; uniform mat4 cam; uniform mat3 rot; uniform mat3 pente; out vec2 q; void main(){ q = p; gl_Position = cam * vec4(pente * vec3(p.x, -.503, p.y), 1.); }`;
  const FO = `#version 300 es
  precision highp float; in vec2 q; uniform vec2 h; uniform float vue, bas, large; out vec4 o;
  float cap(vec2 p, vec2 b){ float t = clamp(dot(p, b) / dot(b, b), 0., 1.); return length(p - b * t); }
  void main(){ vec2 p = q - vec2(.02, .0), s = q - vec2(.24, -.16); float a = .62 * exp(-pow(length(p) / .385, 9.)) + .3 * exp(-pow(length(s * vec2(.9, 1.1)) / .5, 3.)) + .15 * exp(-pow(length(s) / .85, 2.2)) + .12 * exp(-pow(cap(s, h) / .2, 2.));
    a = min(a, .78);
    float x = gl_FragCoord.x / large; a *= vue * smoothstep(0., .16, gl_FragCoord.y / bas) * smoothstep(0., .16, x) * smoothstep(1., .84, x); o = vec4(vec3(.08, .1, .16) * a, a); }`;
  const make = (vs, fs) => {
    const p = gl.createProgram();
    [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(([t, s]) => { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); });
    gl.linkProgram(p);
    return { p, u: (n) => gl.getUniformLocation(p, n), a: (n) => gl.getAttribLocation(p, n) };
  };
  const tasse = make(VS, FS), ombre = make(VO, FO);
  const fill = (prog, name, data, size) => { const b = gl.createBuffer(), at = prog.a(name); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(data), gl.STATIC_DRAW); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, size, gl.FLOAT, false, 0, 0); };
  const vao1 = gl.createVertexArray(); gl.bindVertexArray(vao1);
  fill(tasse, 'p', pos, 3); fill(tasse, 'n', nor, 3); fill(tasse, 't', uv, 2); fill(tasse, 'k', part, 1);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(idx), gl.STATIC_DRAW);
  const vao2 = gl.createVertexArray(); gl.bindVertexArray(vao2); fill(ombre, 'p', [-1.8, -1.8, 1.8, -1.8, -1.8, 1.8, 1.8, 1.8], 2);

  const texture = (unit, src) => new Promise((done) => {
    const im = new Image();
    im.onload = () => {
      gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im); gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      const x = gl.getExtension('EXT_texture_filter_anisotropic'); if (x) gl.texParameterf(gl.TEXTURE_2D, x.TEXTURE_MAX_ANISOTROPY_EXT, 8);
      done();
    };
    im.src = src;
  });

  let angle = DEPART, tilt = .3, va = 0, auto = !calm, drag = null, last = 0, seen = true;
  const D = 5.2, F = 4.75;   // distance et focale de la vue
  function draw() {
    const dpr = Math.min(2, devicePixelRatio || 1), w = Math.round(canvas.clientWidth * dpr), h = Math.round(canvas.clientHeight * dpr);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    gl.viewport(0, 0, w, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    const asp = w / h, z = Math.min(1, asp / 1.25), n = 1, f = 12;
    const cam = [F * z / asp, 0, 0, 0, 0, F * z, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, .03 * D, (2 * f * n) / (n - f) + D * (f + n) / (f - n), D];
    const ca = Math.cos(angle), sa = Math.sin(angle), ct = Math.cos(tilt), st = Math.sin(tilt);
    const pente = [1, 0, 0, 0, ct, st, 0, -st, ct], rot = [ca, sa * st, -sa * ct, 0, ct, st, sa, -ca * st, ca * ct];
    if (tilt > 0) {
      gl.useProgram(ombre.p); gl.bindVertexArray(vao2); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.disable(gl.DEPTH_TEST);
      gl.uniformMatrix4fv(ombre.u('cam'), false, cam); gl.uniformMatrix3fv(ombre.u('pente'), false, pente);
      gl.uniform2f(ombre.u('h'), -sa * 1.0, -ca * 1.0); gl.uniform1f(ombre.u('vue'), Math.min(1, tilt / .12)); gl.uniform1f(ombre.u('bas'), h); gl.uniform1f(ombre.u('large'), w); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    gl.useProgram(tasse.p); gl.bindVertexArray(vao1); gl.disable(gl.BLEND); gl.enable(gl.DEPTH_TEST);
    gl.uniformMatrix4fv(tasse.u('cam'), false, cam); gl.uniformMatrix3fv(tasse.u('rot'), false, rot); gl.uniform3f(tasse.u('eye'), 0, 0, D);
    gl.uniform1i(tasse.u('body'), 0); gl.uniform1i(tasse.u('hand'), 1); gl.uniform1i(tasse.u('bodyH'), 2); gl.uniform1i(tasse.u('handH'), 3);
    gl.drawElements(gl.TRIANGLES, idx.length, gl.UNSIGNED_INT, 0);
  }
  let frame = 0;
  const wake = () => { if (!frame) { last = performance.now(); frame = requestAnimationFrame(tick); } };
  function tick(now) {
    const dt = Math.min(.05, (now - last) / 1000); last = now; frame = 0;
    if (!drag) { if (auto) angle -= VITESSE * dt; else { angle += va * dt; va *= Math.exp(-3 * dt); } }
    draw();
    if (seen && !drag && (auto || Math.abs(va) > .01)) frame = requestAnimationFrame(tick);
  }
  canvas.addEventListener('pointerdown', (e) => { if (e.button) return; auto = false; va = 0; drag = { x: e.clientX, y: e.clientY, t: e.timeStamp }; canvas.setPointerCapture(e.pointerId); canvas.classList.add('pris'); });
  canvas.addEventListener('pointermove', (e) => {
    if (!drag) return;
    const s = 4.2 / canvas.clientWidth, dx = (e.clientX - drag.x) * s, dt = Math.max(1, e.timeStamp - drag.t) / 1000;
    angle += dx; tilt = Math.max(-.05, Math.min(1.15, tilt + (e.clientY - drag.y) * s * .8)); va = .7 * va + .3 * dx / dt;
    drag = { x: e.clientX, y: e.clientY, t: e.timeStamp }; draw();
  });
  const drop = (e) => { if (!drag) return; if (calm || e.timeStamp - drag.t > 90) va = 0; va = Math.max(-6, Math.min(6, va)); drag = null; canvas.classList.remove('pris'); wake(); };
  canvas.addEventListener('pointerup', drop); canvas.addEventListener('pointercancel', drop);
  canvas.addEventListener('keydown', (e) => {
    const k = { ArrowLeft: [-.2, 0], ArrowRight: [.2, 0], ArrowUp: [0, -.12], ArrowDown: [0, .12] }[e.key]; if (!k) return;
    e.preventDefault(); auto = false; va = 0; angle += k[0]; tilt = Math.max(-.05, Math.min(1.15, tilt + k[1])); wake();
  });
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (seen) wake(); }).observe(canvas);
  new ResizeObserver(wake).observe(canvas);
  const image = (nom) => fixe.src.replace('mug-fixe', nom);
  Promise.all([texture(0, image('mug-tour')), texture(1, image('mug-anse')), texture(2, image('mug-tour-relief')), texture(3, image('mug-anse-relief'))]).then(() => { mug.classList.add('vit'); wake(); });
  };
  // La 3D ne se charge que lorsqu'on approche du mug
  const guet = new IntersectionObserver(([e]) => { if (e.isIntersecting) { guet.disconnect(); demarrer(); } }, { rootMargin: '700px' });
  guet.observe(mug);
});
