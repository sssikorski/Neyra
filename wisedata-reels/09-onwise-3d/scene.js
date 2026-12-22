import * as THREE from 'three';
import { EffectComposer } from '../vendor/three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from '../vendor/three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from '../vendor/three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from '../vendor/three/addons/postprocessing/OutputPass.js';

// Reel 09 — OnWise, as a 3D film. House style of Reels 05/06, second generation:
//   the same ink and blue light, but real objects (glass, satin metal) under studio light, a wet floor that
//   mirrors them, and one camera that flies through eight stages without a cut. No screens, no interface.
// Motif: the three loops of the OnWise mark = your team, your clients, your AI departments.
// Deterministic: draw(t) is a pure function of t.
await Promise.all(['600 60px "Inter Tight"', '500 30px "IBM Plex Mono"'].map(f => document.fonts.load(f)));
const W = 1080, H = 1920, CX = 540, FG = '#EEF1FA', MUTED = '#939CB6', HI = '#8AA3FF';
const c = document.getElementById('c'), x = c.getContext('2d');
let C, DUR; const IMG = {};
const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), seg = (t, a, b) => cl((t - a) / (b - a)), lerp = (a, b, p) => a + (b - a) * p;
function bez(x1, y1, x2, y2) { const B = (t, a, b) => 3 * a * t * (1 - t) * (1 - t) + 3 * b * t * t * (1 - t) + t * t * t;
  return p => { if (p <= 0) return 0; if (p >= 1) return 1; let lo = 0, hi = 1, m = p; for (let i = 0; i < 22; i++) { m = (lo + hi) / 2; if (B(m, x1, x2) < p) lo = m; else hi = m; } return B(m, y1, y2); }; }
const EIN = bez(.22, 1, .36, 1), EOUT = bez(.7, 0, .84, 0), EMOVE = bez(.65, 0, .35, 1);
const enter = (t, a, d = .6) => EIN(seg(t, a, a + d)), leave = (t, b, d = .35) => 1 - EOUT(seg(t, b - d, b)), move = (t, a, d = .8) => EMOVE(seg(t, a, a + d));
const vis = (t, a, b, di = .6, dO = .35) => Math.min(enter(t, a, di), leave(t, b, dO));
const pulse = (t, a, k = 4) => t < a ? 0 : Math.exp(-(t - a) * k) * cl((t - a) / .05);
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const S = k => C[k].start;
function wf(cue, pre, n = 0) { const L = C[cue].words.filter(w => w[0].toLowerCase().replace(/[^a-z0-9'-]/g, '').startsWith(pre)); if (!L.length) throw new Error(cue + ':' + pre); return (L[n] || L[L.length - 1])[1]; }
const font = (s, w, f = 'Inter Tight') => `${w} ${s}px "${f}"`;

// ---------- layout claims ----------
let CLAIMS = [];
const claim = (x0, y0, w, h, tag, a, kind = 'text') => { if (a >= .35) CLAIMS.push({ tag, kind, x0, y0, x1: x0 + w, y1: y0 + h }); };
window.layoutIssues = async t => { await draw(t); const out = [];
  for (const A of CLAIMS) if (A.x0 < 30 || A.x1 > W - 30 || A.y0 < 60 || A.y1 > H - 200) out.push('cropped: ' + A.tag);
  for (let i = 0; i < CLAIMS.length; i++) for (let j = i + 1; j < CLAIMS.length; j++) { const A = CLAIMS[i], B = CLAIMS[j]; if (Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0) > 2 && Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0) > 2) out.push(`collision: "${A.tag}" x "${B.tag}"`); }
  return out; };

// =====================================================================================================
// renderer, studio environment, mirror floor
const GLC = document.createElement('canvas'); GLC.width = W; GLC.height = H;
const R = new THREE.WebGLRenderer({ canvas: GLC, antialias: false, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W, H, false); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
const scene = new THREE.Scene(), root = new THREE.Group(); scene.add(root);
const cam = new THREE.PerspectiveCamera(34, W / H, .1, 120); cam.setViewOffset(W, H, 0, 10, W, H);
const hdr = (r, g, b) => new THREE.Color().setRGB(r, g, b), V3 = (a, b, d) => new THREE.Vector3(a, b, d);
{ // studio: softboxes in a black room, baked into an environment map
  const e = new THREE.Scene(); const box = (w, h, col, p) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: col, side: THREE.DoubleSide })); m.position.set(...p); m.lookAt(0, 0, 0); e.add(m); };
  e.background = hdr(.006, .009, .022);
  box(7, 3, hdr(7, 8, 11), [0, 8, 2]); box(1.2, 9, hdr(3, 5, 16), [-8, 1, 2]); box(.8, 9, hdr(9, 10, 13), [8, 2, 1]); box(5, 1.2, hdr(1, 2, 9), [0, 1, -9]); box(3, .7, hdr(5, 6, 9), [-3, 4, 8]); box(14, 14, hdr(.02, .04, .16), [0, -8, 0]); box(9, 5, hdr(.3, .38, .7), [1, 2.5, 10]);
  const pm = new THREE.PMREMGenerator(R); scene.environment = pm.fromScene(e, .02).texture;
}
const key = new THREE.DirectionalLight(0xdfe7ff, 1.1); key.position.set(3, 6, 5); scene.add(key, key.target);
scene.fog = new THREE.FogExp2(0x03050c, .035);

// background: ink with a low horizon glow (uDawn raises it for the morning)
const bgM = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, fog: false, uniforms: { uDawn: { value: 0 }, uA: { value: 1 } },
  vertexShader: 'varying vec2 v; void main(){ v=position.xy; gl_Position=vec4(position.xy,1.,1.);} ',
  fragmentShader: `varying vec2 v; uniform float uDawn,uA; void main(){ vec3 c=mix(vec3(.0018,.0028,.0075),vec3(.004,.0065,.02),smoothstep(1.,-.6,v.y));
    vec2 p=vec2(v.x*.62,(v.y-.12)*1.0); float g=exp(-dot(p,p)*2.6); c+=vec3(.0055,.011,.046)*g*uA;
    float hz=exp(-pow((v.y+.33)*(9.-6.*uDawn),2.))*exp(-v.x*v.x*.7); c+=vec3(.03,.07,.30)*hz*(.13+uDawn*.75); c+=vec3(.55,.5,.5)*exp(-pow((v.y+.335)*34.,2.))*exp(-v.x*v.x*2.5)*uDawn*.5; gl_FragColor=vec4(c,1.);} ` });
const bg = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), bgM); bg.frustumCulled = false; bg.renderOrder = -100; scene.add(bg);

const FLOOR = -2.25;
const refl = new THREE.WebGLRenderTarget(W / 2, H / 2, { type: THREE.HalfFloatType });
const floorM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { tR: { value: refl.texture }, res: { value: new THREE.Vector2(W, H) }, uC: { value: V3(0, 0, 0) }, uA: { value: 1 } },
  vertexShader: 'varying vec3 w; void main(){ vec4 p=modelMatrix*vec4(position,1.); w=p.xyz; gl_Position=projectionMatrix*viewMatrix*p;} ',
  fragmentShader: `varying vec3 w; uniform sampler2D tR; uniform vec2 res; uniform vec3 uC; uniform float uA;
    float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
    void main(){ vec2 uv=gl_FragCoord.xy/res; vec3 s=vec3(0.); float tw=0.; float n=h(floor(gl_FragCoord.xy))*.6;
      for(int i=-3;i<=3;i++) for(int j=-1;j<=1;j++){ float k=exp(-float(i*i)*.16-float(j*j)*.4); s+=texture2D(tR,uv+vec2(float(j)*.0022,(float(i)+n)*.0036)).rgb*k; tw+=k; }
      s/=tw; float d=length(w.xz-uC.xz); vec3 V=normalize(uC-w); float f=.16+.55*pow(1.-max(V.y,0.),3.); float a=exp(-d*.045);
      gl_FragColor=vec4(min(s,vec3(3.))*f*a*uA, .0); }`, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor });
const floor = new THREE.Mesh(new THREE.PlaneGeometry(160, 700), floorM); floor.rotation.x = -Math.PI / 2; floor.position.set(0, FLOOR, -160); floor.renderOrder = 90; scene.add(floor);
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const composer = new EffectComposer(R, rt); composer.addPass(new RenderPass(scene, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .5, .6, 1.0); composer.addPass(bloom); composer.addPass(new OutputPass());

// ---------- materials ----------
const phys = o => new THREE.MeshPhysicalMaterial({ metalness: 0, roughness: .1, clearcoat: 1, clearcoatRoughness: .06, ...o });
const metal = (o = {}) => new THREE.MeshPhysicalMaterial({ color: 0xaab8e6, metalness: 1, roughness: .24, envMapIntensity: 1.25, ...o });
const dark = (o = {}) => new THREE.MeshPhysicalMaterial({ color: 0x141c38, metalness: .75, roughness: .3, clearcoat: .8, clearcoatRoughness: .15, envMapIntensity: 1.3, ...o });
const glow = (col, o = {}) => new THREE.MeshBasicMaterial({ color: col, fog: true, ...o });
const BLUE = k => hdr(.22 * k, .42 * k, 2.1 * k), ICE = k => hdr(1.0 * k, 1.15 * k, 1.6 * k), AMBER = k => hdr(2.0 * k, .95 * k, .16 * k), GREEN = k => hdr(.12 * k, 1.5 * k, .62 * k);
// fresnel shell: the bright rim that makes thin glass read as glass
const rimMat = (col, p = 2.6) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { uC: { value: col.clone() }, uA: { value: 1 }, uP: { value: p } },
  vertexShader: 'varying vec3 n,v; void main(){ vec4 p=modelViewMatrix*vec4(position,1.); n=normalize(normalMatrix*normal); v=normalize(-p.xyz); gl_Position=projectionMatrix*p; }',
  fragmentShader: 'varying vec3 n,v; uniform vec3 uC; uniform float uA,uP; void main(){ float f=pow(1.-abs(dot(normalize(n),normalize(v))),uP); gl_FragColor=vec4(uC*(f+.012)*uA,1.); }' });
function glassObj(geo, col = hdr(.35, .55, 1.6), op = .16, p = 2.4) { const g = new THREE.Group();
  const a = new THREE.Mesh(geo, phys({ color: 0x223a80, transparent: true, opacity: op, depthWrite: false, side: THREE.DoubleSide, envMapIntensity: 1.9, roughness: .04 })); const b = new THREE.Mesh(geo, rimMat(col, p)); a.renderOrder = 10; b.renderOrder = 11; g.add(a, b); g.userData = { body: a, rim: b }; return g; }
// a glass box: light gathers along the edges, faces stay clear with a soft diagonal sheen
const edgeGlass = (half, col) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { uC: { value: col }, uA: { value: 1 }, uH: { value: half } },
  vertexShader: 'varying vec3 q; uniform float uH; void main(){ q=position/uH; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'varying vec3 q; uniform vec3 uC; uniform float uA; void main(){ vec3 a=min(abs(q),vec3(1.)); float mx=max(a.x,max(a.y,a.z)), mn=min(a.x,min(a.y,a.z)), md=a.x+a.y+a.z-mx-mn; float e=pow(md,26.)*1.5+pow(md,5.)*.10; float s=smoothstep(.22,.0,abs(q.x*.6+q.y*.8-q.z*.5-.15))*.035; gl_FragColor=vec4(uC*(e+s+.006)*uA,1.); }' });
const haloT = (() => { const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g = cv.getContext('2d'), gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, 'rgba(255,255,255,.32)'); gr.addColorStop(.6, 'rgba(255,255,255,.05)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(cv); })();
function halo(size, col) { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloT, color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); m.scale.setScalar(size); m.renderOrder = 5; return m; }

// ---------- geometry ----------
function rshape(w, h, r) { const s = new THREE.Shape(), X = -w / 2, Y = -h / 2; r = Math.min(r, w / 2, h / 2); s.moveTo(X + r, Y); s.lineTo(X + w - r, Y); s.absarc(X + w - r, Y + r, r, -Math.PI / 2, 0); s.lineTo(X + w, Y + h - r); s.absarc(X + w - r, Y + h - r, r, 0, Math.PI / 2); s.lineTo(X + r, Y + h); s.absarc(X + r, Y + h - r, r, Math.PI / 2, Math.PI); s.lineTo(X, Y + r); s.absarc(X + r, Y + r, r, Math.PI, Math.PI * 1.5); return s; }
function extr(shape, d, b, cs = 10) { const g = new THREE.ExtrudeGeometry(shape, { depth: Math.max(.001, d - 2 * b), bevelEnabled: true, bevelThickness: b, bevelSize: b, bevelOffset: -b, bevelSegments: 4, curveSegments: cs }); g.translate(0, 0, -(d - 2 * b) / 2); return g; }
const rbox = (w, h, d, r = .08, b = .02) => extr(rshape(w, h, r), d, Math.min(b, d / 2.2));
class Fn extends THREE.Curve { constructor(f) { super(); this.f = f; } getPoint(u, o = new THREE.Vector3()) { return o.copy(this.f(u)); } }
const arcTube = (r, a0, a1, tr, n = 120) => new THREE.TubeGeometry(new Fn(u => { const a = lerp(a0, a1, u); return V3(Math.cos(a) * r, Math.sin(a) * r, 0); }), n, tr, 12, false);
const grow = (m, k) => { const n = m.geometry.index.count, st = m.geometry.parameters.tubularSegments, per = n / st; m.geometry.setDrawRange(0, Math.round(st * cl(k)) * per); m.visible = k > .003; };
const add = (o, p, pos) => { p.add(o); if (pos) o.position.set(...pos); return o; };
const mesh = (g, m, p, pos) => add(new THREE.Mesh(g, m), p, pos);
const pop = (o, k) => { o.visible = k > .004; o.scale.setScalar(Math.max(.001, k)); };
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), EU = new THREE.Euler(), P3 = V3(0, 0, 0), S3 = V3(1, 1, 1), COL = new THREE.Color();
function inst(geo, mat, n, p) { const m = new THREE.InstancedMesh(geo, mat, n); m.frustumCulled = false; p.add(m); return m; }
function setI(m, i, px, py, pz, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) { M.compose(P3.set(px, py, pz), Q.setFromEuler(EU.set(rx, ry, rz)), S3.set(sx, sy, sz)); m.setMatrixAt(i, M); }
const doneI = m => { m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; };

const bustG = new THREE.LatheGeometry([[0, .30], [.09, .295], [.19, .25], [.27, .16], [.31, .04], [.32, -.1], [.3, -.14], [0, -.15]].map(p => new THREE.Vector2(...p)), 48), headG = new THREE.SphereGeometry(.17, 40, 28);
function person(mat) { const g = new THREE.Group(); mesh(bustG, mat, g); mesh(headG, mat, g, [0, .52, 0]); return g; }
function agent(col = BLUE(1.6)) { const g = new THREE.Group(); const core = mesh(new THREE.SphereGeometry(.1, 32, 24), glow(col.clone()), g); const h = add(halo(1.1, col.clone().multiplyScalar(.28)), g);
  const sh = glassObj(new THREE.SphereGeometry(.27, 48, 32)); g.add(sh); const o1 = mesh(new THREE.TorusGeometry(.38, .008, 8, 90), metal(), g), o2 = mesh(new THREE.TorusGeometry(.44, .006, 8, 90), metal(), g);
  g.userData = { core, h, o1, o2, spin(t, i = 0) { o1.rotation.set(1.2 + Math.sin(t * .5 + i) * .2, t * .9 + i, 0); o2.rotation.set(-.7, -t * .7 + i * 2, .4); }, tint(cc, k) { core.material.color.copy(cc); h.material.color.copy(cc).multiplyScalar(.28 * k); } }; return g; }
// the OnWise mark: three tilted loops (traced from the logo)
const LO = [[152, -12, 127, 0, 360], [255, 90, 121, 0, 360], [427, 90, 121, 127, -122]];
function markObj() { const g = new THREE.Group(); g.userData.l = LO.map(([cx, dx, w, a0, a1], i) => { const cv = new Fn(u => { const a = lerp(a0 + (i < 2 ? 100 : 0), a1 + (i < 2 ? 100 : 0), u) * Math.PI / 180; return V3((cx - 300 + dx * Math.sin(a) + w * Math.cos(a)) / 250, 249 * Math.sin(a) / 250, i === 0 ? .1 * Math.cos(a) : i === 1 ? -.1 * Math.cos(a) : -.13); });
  const m = mesh(new THREE.TubeGeometry(cv, 200, .088, 20, i < 2), metal({ color: [0xe8edff, 0x86a2ff, 0x4a74ff][i], roughness: .2, emissive: [0x223, 0x0a1a66, 0x0a22aa][i], emissiveIntensity: .35 }), g); return m; }); return g; }

// ---------- text on 3D plates ----------
function plate(str, size, color = FG) { const cv = document.createElement('canvas'), g = cv.getContext('2d'); g.font = font(120, 600); const w = Math.ceil(g.measureText(str).width) + 20; cv.width = w; cv.height = 160; g.font = font(120, 600); g.fillStyle = color; g.textBaseline = 'middle'; g.fillText(str, 10, 84);
  const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; const m = new THREE.Mesh(new THREE.PlaneGeometry(size * w / 160, size), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false })); m.renderOrder = 20; m.userData.w = size * w / 160; return m; }

// 2D label pinned to a world point
const _p = V3(0, 0, 0);
let LABELS = [];
function label(obj, off, str, a, o = {}) { if (a > .004) LABELS.push([obj, off, str, a, o]); }
function drawLabels() {
  for (const [obj, off, str, a, o] of LABELS) { _p.set(...off); obj.localToWorld(_p); _p.project(cam); if (_p.z > 1) continue; const X = (_p.x + 1) / 2 * W, Y = (1 - _p.y) / 2 * H + (1 - a) * 14, sz = o.size || 38;
    x.save(); x.globalAlpha = a; x.font = font(sz, 600); x.letterSpacing = '-.4px'; x.textAlign = o.align || 'center'; x.textBaseline = 'middle'; x.fillStyle = o.color || FG; x.shadowColor = 'rgba(2,4,10,.9)'; x.shadowBlur = 18; x.fillText(str, X, Y); const w = x.measureText(str).width; x.restore();
    claim((o.align === 'left' ? X : o.align === 'right' ? X - w : X - w / 2), Y - sz * .5, w, sz, str, a); }
}

// =====================================================================================================
// STAGES — eight stages on one axis, 34 units apart; the camera flies from one to the next
const ORDER = ['intro', 'decisions', 'client', 'share', 'times', 'deal', 'ask', 'secure', 'result'], GAP = 34, G = {}, UPD = {};
ORDER.forEach((k, i) => { G[k] = add(new THREE.Group(), root, [Math.sin(i * 1.7) * 3, 0, -i * GAP]); });
const dust = (() => { const n = 2600, pos = new Float32Array(n * 3); for (let i = 0; i < n; i++) { pos[i * 3] = (hash(i) - .5) * 26; pos[i * 3 + 1] = hash(i + 77) * 11 + FLOOR; pos[i * 3 + 2] = 14 - hash(i + 33) * 330; } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); return add(new THREE.Points(g, new THREE.PointsMaterial({ size: .035, map: haloT, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: hdr(.5, .65, 1.3), opacity: .8 })), root); })();
// warp streaks, visible only while the camera is flying
const warp = inst(new THREE.BoxGeometry(.012, .012, 1), glow(BLUE(1.2)), 220, scene);

// ---------- 1. INTRO: three loops of light close into the mark; team, clients and AI departments gather round it ----------
{ const g = G.intro, mk = add(markObj(), g), L = mk.userData.l, sil = metal({ color: 0xdfe6ff, roughness: .3 }), blu = metal({ color: 0x7f9bff, roughness: .3 });
  const head = [0, 1, 2].map(() => add(halo(.7, ICE(.55)), mk));
  const team = [-1, 0, 1].map(i => add(person(sil), g)), cli = [-1, 0, 1].map(i => add(person(blu), g));
  const AG = ['Finance', 'Operations', 'Marketing', 'Sales'].map(n => add(agent(), g));
  const links = [[-1.12, 1.6], [1.12, 1.6], ...[-1.32, -.45, .45, 1.32].map(X => [X, -1.0])].map(([X, Y], i) => mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V3(0, .35, -.3), V3(X * .3, Y * .9, -.6), V3(X, Y, -.1)), 60, .009, 8, false), glow(BLUE(.7)), g));
  UPD.intro = t => { const tm = wf('intro', 'team'), tc = wf('intro', 'clients'), ta = wf('intro', 'ai');
    const k = move(t, tm - .55, .9); mk.position.set(0, lerp(.1, .42, k), 0); mk.scale.setScalar(lerp(1.18, .52, k)); mk.rotation.set(Math.sin(t * .6) * .06, lerp(-1.1, 0, enter(t, 0, 2.2)) + Math.sin(t * .7) * .22, 0);
    L.forEach((m, i) => { const q = EMOVE(seg(t, -1.0 + i * .2, 1.3 + i * .25)); grow(m, q); const hd = head[i], e = q > 0 && q < .999 ? 1 : 0; hd.visible = !!e; if (e) hd.position.copy(m.geometry.parameters.path.getPoint(q)); const fl = pulse(t, [tm, tc, ta][i], 2.2); m.material.emissiveIntensity = .35 + 2.6 * fl; });
    team.forEach((p, i) => { const a = enter(t, tm - .15 + i * .09, .8); pop(p, a * (i === 1 ? .82 : .66)); p.position.set(-1.12 + (i - 1) * .46, 1.42 + (1 - a) * .7 + Math.sin(t + i) * .02, i === 1 ? .15 : -.2); p.rotation.y = .35 - (1 - a) * 2; });
    cli.forEach((p, i) => { const a = enter(t, tc - .15 + i * .09, .8); pop(p, a * (i === 1 ? .82 : .66)); p.position.set(1.12 + (i - 1) * .46, 1.42 + (1 - a) * .7 + Math.sin(t + i + 2) * .02, i === 1 ? .15 : -.2); p.rotation.y = -.35 + (1 - a) * 2; });
    AG.forEach((p, i) => { const a = enter(t, ta - .1 + i * .13, .8), w = i === 0 ? wf('intro', 'finance') : i === 3 ? wf('intro', 'sales') : 99, f = pulse(t, w - .05, 2.4); pop(p, a * (1 + .25 * f) * .95); p.position.set([-1.32, -.45, .45, 1.32][i], -1.05 - (1 - a) * .8 + Math.sin(t * 1.1 + i) * .03, .1); p.userData.spin(t, i); p.userData.tint(BLUE(1.6 + 2 * f), 1 + f); label(p, [0, -.62, 0], ['Finance', 'Operations', 'Marketing', 'Sales'][i], a * leave(t, S('decisions') - .3), { size: 32, color: f > .15 ? '#FFFFFF' : '#C9D2EE' }); });
    links.forEach((m, i) => grow(m, enter(t, (i === 0 ? tm : i === 1 ? tc : ta + (i - 2) * .13) - .1, .9)));
    const o = leave(t, S('decisions') - .3); label(g, [-1.12, 2.16, 0], 'Your team', enter(t, tm) * o, { size: 38 }); label(g, [1.12, 2.16, 0], 'Your clients', enter(t, tc) * o, { size: 38 }); };
}
// ---------- 2. DECISIONS: a night of loose pages falls into three stacks, then one ordered column at dawn ----------
{ const g = G.decisions, N = 210, pg = inst(rbox(.62, .42, .022, .05, .008), new THREE.MeshPhysicalMaterial({ color: 0x8ea2e6, metalness: .7, roughness: .3, clearcoat: .5, envMapIntensity: .8 }), N, g);
  const col = Array.from({ length: 6 }, (_, i) => { const s = new THREE.Group(); g.add(s); const gl = mesh(rbox(2.75, .5, .16, .12, .03), dark({ color: i === 3 ? 0x5a4312 : i === 4 ? 0x5a2412 : 0x18234a }), s); const rim = mesh(rbox(2.79, .54, .12, .13, .03), rimMat(i === 3 ? AMBER(.5) : i === 4 ? hdr(1.4, .3, .1) : BLUE(.6), 1.6), s);
    let ic; if (i === 3) { ic = mesh(new THREE.CylinderGeometry(.17, .17, .06, 48), metal({ color: 0xffc04a, roughness: .3, emissive: 0xc07010, emissiveIntensity: .8 }), s, [-1.05, 0, .2]); ic.rotation.x = Math.PI / 2; } else if (i === 4) ic = mesh(new THREE.OctahedronGeometry(.19), metal({ color: 0xff6a3a, roughness: .25, emissive: 0x501000 }), s, [-1.05, 0, .2]); else ic = mesh(new THREE.SphereGeometry(.12, 32, 24), metal({ color: 0x8fa6ef }), s, [-1.05, 0, .18]);
    const tx = i === 3 ? 'Money' : i === 4 ? 'Risk' : null; let pl = null; if (tx) { pl = plate(tx, .4); s.add(pl); pl.position.set(-.72 + pl.userData.w / 2, 0, .1); } else { mesh(rbox([1.5, 1.2, 1.7, 0, 0, 1.35][i], .06, .02, .03, .006), dark({ color: 0x3a4a80 }), s, [-.72 + [1.5, 1.2, 1.7, 0, 0, 1.35][i] / 2, 0, .1]); }
    s.userData = { ic, pl, rim, tx }; return s; });
  UPD.decisions = t => { const w = [wf('decisions', 'meetings'), wf('decisions', 'promises'), wf('decisions', 'replies')], te = wf('decisions', 'everything'), tm = wf('decisions', 'money'), tr = wf('decisions', 'risk');
    bgM.uniforms.uDawn.value = move(t, 9.2, 4.5) * leave(t, S('client') + .1, .6);
    for (let i = 0; i < N; i++) { const b = i % 3, j = (i - b) / 3, h1 = hash(i), h2 = hash(i + 91), an = i * 2.399 + t * (.55 + h1 * .5), r = .35 + 1.5 * Math.sqrt(h2); const y = FLOOR + .5 + ((h1 + t * .05) % 1) * 3.6, q = EMOVE(seg(t, w[b] - .55 + j * .0075, w[b] + .25 + j * .0075));
      const vx = Math.cos(an) * r, vz = Math.sin(an) * r * .9, sx = (b - 1) * 1.12, sy = FLOOR + .03 + j * .032, o = EOUT(seg(t, te - .45 + (69 - j) * .003, te + .3)), a0 = enter(t, S('decisions') - .6 + h2 * .4, .7);
      setI(pg, i, lerp(vx, sx, q) + o * (h1 - .5) * 3, lerp(y, sy, q) + Math.sin(q * Math.PI) * .5 + o * 5 * h2, lerp(vz, (hash(i + 5) - .5) * .03, q) - o * 3, lerp(t * (.6 + h1) + i, -Math.PI / 2, q), lerp(t * .7 + h2 * 6, 0, q), lerp(h1 * 6, (hash(i + 7) - .5) * .12 * 1, q), a0 * (1 - o) * lerp(.72, 1.25, q)); }
    doneI(pg);
    ['Meetings', 'Promises', 'Replies'].forEach((s, b) => { const a = vis(t, w[b] + .1, te - .1, .5, .3); label(g, [(b - 1) * 1.12, FLOOR + 2.75, 0], s, a, { size: 36 }); });
    const base = [0, 1, 2, 3, 4, 5], m1 = move(t, tm - .3, .6), m2 = move(t, tr - .25, .6);
    col.forEach((s, i) => { let p0 = i, p1 = i === 3 ? 0 : i < 3 ? i + 1 : i, p2 = i === 3 ? 0 : i === 4 ? 1 : i < 3 ? i + 2 : i; const pos = lerp(lerp(p0, p1, m1), p2, m2), a = enter(t, te - .05 + i * .1, .9), lift = (i === 3 ? Math.sin(m1 * Math.PI) : i === 4 ? Math.sin(m2 * Math.PI) : 0), hot = i === 3 ? m1 : i === 4 ? m2 : 0;
      s.visible = a > .003; s.position.set((1 - a) * (i % 2 ? 2.5 : -2.5), 1.72 - pos * .68, -(1 - a) * 3 + lift * .9); s.rotation.set(-(1 - a) * .8, (1 - a) * (i % 2 ? -1.2 : 1.2) + Math.sin(t * .5) * .1 - .1, 0); s.scale.setScalar(Math.max(.001, a)); s.userData.rim.material.uniforms.uA.value = .5 + hot * 1.6 + (hot ? pulse(t, i === 3 ? tm : tr, 3) * 2 : 0); if (i > 2 && i < 5) { if (i === 4) s.userData.ic.rotation.y = t * 1.2; else s.userData.ic.rotation.set(Math.PI / 2, 0, Math.sin(t * 2.2) * .7); } }); };
}
// ---------- 3. CLIENT: a sealed sphere opens; three orbits show the deal, the debt and the late one; then your voice ----------
{ const g = G.client, c0 = add(new THREE.Group(), g, [0, .15, 0]), me = add(person(metal({ color: 0xe6ecff, roughness: .22 })), c0, [0, -.3, 0]); me.scale.setScalar(1.25);
  const top = glassObj(new THREE.SphereGeometry(1.0, 72, 36, 0, Math.PI * 2, 0, Math.PI / 2)), bot = glassObj(new THREE.SphereGeometry(1.0, 72, 36, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2)); c0.add(top, bot);
  const seam = mesh(new THREE.TorusGeometry(1.0, .012, 10, 140), glow(BLUE(1.6)), c0); seam.rotation.x = Math.PI / 2;
  const RG = [[.98, 2.0, .3, BLUE(1.5)], [1.26, .9, .55, ICE(.9)], [1.54, -.5, .78, AMBER(1.1)]].map(([r, a0, f, cc], i) => { const o = new THREE.Group(); c0.add(o); const tr = mesh(new THREE.TorusGeometry(r, .022, 12, 160), dark({ color: 0x24305c }), o), ar = mesh(arcTube(r, Math.PI * .5, Math.PI * .5 - Math.PI * 2 * [.72, .46, .3][i], .034), glow(cc.clone()), o), bd = mesh(new THREE.SphereGeometry(.085, 32, 24), metal({ color: [0x9ab0ff, 0xffffff, 0xffb84d][i], roughness: .15 }), o), hl = add(halo(.8, cc.clone().multiplyScalar(.4)), bd); return { o, tr, ar, bd, hl, r, cc, end: Math.PI * .5 - Math.PI * 2 * [.72, .46, .3][i] }; });
  const NB = 96, bars = inst(new THREE.CapsuleGeometry(.016, 1, 4, 10), glow(0xffffff), NB, c0); for (let i = 0; i < NB; i++) bars.setColorAt(i, BLUE(1));
  UPD.client = t => { const to = wf('client', 'open'), w = [wf('client', 'deal'), wf('client', 'owe'), wf('client', 'late')], tr = wf('client', 'reminder') - .25, tv = wf('client', 'voice');
    const a = enter(t, to - .5, .9), op = move(t, wf('client', 'onwise') - .2, .9); c0.scale.setScalar(Math.max(.001, a)); c0.rotation.y = 0; me.rotation.y = -.7 * (1 - a) + Math.sin(t * .6) * .28;
    top.position.y = op * 1.15; bot.position.y = -op * .95; top.rotation.x = -op * .35; const gone = 1 - seg(t, to + 1.3, to + 1.9); [top, bot].forEach(o => { o.visible = gone > 0; o.userData.rim.material.uniforms.uA.value = 1.3 * gone; o.userData.body.material.opacity = .16 * gone; }); seam.scale.setScalar(1 + op * .8); seam.material.color.copy(BLUE(1.6 * (1 - op))); seam.visible = op < .99;
    const away = move(t, tr - .1, .7);
    RG.forEach((q, i) => { const e = enter(t, w[i] - .35, .9), late = i === 2 ? .75 + .5 * Math.sin(t * 6) * seg(t, w[2], w[2] + .2) : 1; q.o.visible = e > .003 && away < .995; q.o.scale.setScalar(Math.max(.001, lerp(.5, 1, e) * (1 - away * .5))); q.o.rotation.set((i - 1) * .16 + Math.sin(t * .5 + i) * .06 + away * 1.4 + (1 - e) * 1.3, (i - 1) * -.2 + Math.sin(t * .4 + i * 2) * .08, 0); grow(q.ar, enter(t, w[i] - .15, 1.0) * (1 - away)); const ang = lerp(Math.PI * .5, q.end, enter(t, w[i] - .15, 1.0)); q.bd.position.set(Math.cos(ang) * q.r, Math.sin(ang) * q.r, 0); q.ar.material.color.copy(q.cc).multiplyScalar(late); q.hl.material.color.copy(q.cc).multiplyScalar(.4 * late);
      const la = vis(t, w[i] - .1, tr + .1, .5, .3); label(c0, [0, 0, 0], '', 0); label(g, [[-.95, 1.98], [1.0, 1.98], [0, -1.86]][i].concat(0), ['The deal', 'What you owe', 'Who is late'][i], la, { size: 40, color: i === 2 ? '#FFC36B' : i === 0 ? HI : FG }); });
    const v = enter(t, tr, .9); bars.visible = v > .003; if (v > .003) { for (let i = 0; i < NB; i++) { const an = i / NB * Math.PI * 2, sp = Math.abs(Math.sin(i * .9 + t * 5) * .5 + Math.sin(i * .37 - t * 7.3) * .35 + Math.sin(i * 2.1 + t * 11) * .25), am = (.1 + .5 * sp * (.45 + .55 * seg(t, wf('client', 'drafted'), tv))) * v, r = 1.12 + am / 2; setI(bars, i, Math.cos(an) * r, Math.sin(an) * r, 0, 0, 0, an - Math.PI / 2, 1, am, 1); COL.copy(BLUE(1.5)).lerp(ICE(1.3), cl(sp * 1.1)); bars.setColorAt(i, COL); } doneI(bars); }
    label(g, [0, -1.86, 0], 'In your voice', vis(t, wf('client', 'drafted') - .1, S('share') - .35, .5, .3), { size: 42 }); };
}
// ---------- 4. SHARE: a glass vault full of cubes; one leaves, by your choice; its path stays on record ----------
{ const g = G.share, v = add(new THREE.Group(), g, [-.3, -.72, 0]), K = 5, sp = .32, N = K * K * K, cu = inst(rbox(.235, .235, .235, .035, .02), new THREE.MeshPhysicalMaterial({ color: 0xa8baff, metalness: .8, roughness: .24, clearcoat: 1, envMapIntensity: 1.7 }), N, v);
  const wall = glassObj(rbox(1.98, 1.98, 1.98, .16, .05), BLUE(.55), .07, 1.5); v.add(wall); wall.userData.body.visible = false; wall.userData.rim.material = edgeGlass(.99, BLUE(1.5));
  const their = add(new THREE.Group(), g, [1.05, 1.62, -.6]), tw = glassObj(rbox(.86, .86, .86, .12, .04), ICE(.16), .07, 1.5); their.add(tw); tw.userData.body.visible = false; tw.userData.rim.material = edgeGlass(.43, ICE(.8));
  const one = mesh(rbox(.26, .26, .26, .04, .02), new THREE.MeshPhysicalMaterial({ color: 0xffffff, metalness: .2, roughness: .15, emissive: 0x4a72ff, emissiveIntensity: 1.6 }), g), oh = add(halo(1.3, BLUE(.5)), one);
  const PK = K * K * K - K * K + K * (K - 1) + K - 1, NB = 26, beads = inst(new THREE.SphereGeometry(.028, 16, 12), glow(0xffffff), NB, g); for (let i = 0; i < NB; i++) beads.setColorAt(i, BLUE(1)); const A = V3(0, 0, 0), path = new THREE.CubicBezierCurve3(V3(0, 0, 0), V3(-.6, 2.0, 1.1), V3(.3, 2.5, .6), V3(1.05, 1.62, -.6));
  UPD.share = t => { const ta = wf('share', 'asks'), tc = wf('share', 'choose'), tl = wf('share', 'leaves') - .55, ts = wf('share', 'rest'), tg = wf('share', 'logged');
    const a = enter(t, S('share') - .5, 1.0); v.scale.setScalar(Math.max(.001, a)); v.rotation.set(.18, -.62 + (t - 27) * .05 - (1 - a) * 1.5, 0); v.updateMatrixWorld(true);
    const b = enter(t, wf('share', 'their') - .1, .8); pop(their, b); their.rotation.set(.15, .5 - (t - 27) * .06, 0); const kn = pulse(t, ta, 2); tw.userData.rim.material.uniforms.uA.value = 1 + kn * 3;
    const safe = seg(t, ts - .1, ts + .8); wall.userData.rim.material.uniforms.uA.value = .75 + .75 * pulse(t, ts + .25, 1.6) + .2 * safe;
    for (let i = 0; i < N; i++) { const X = i % K, Y = Math.floor(i / K) % K, Z = Math.floor(i / K / K), d = Math.hypot(X - 2, Y - 2, Z - 2), e = enter(t, S('share') - .35 + d * .1, .7), px = (X - 2) * sp, py = (Y - 2) * sp, pz = (Z - 2) * sp, wv = Math.max(0, 1 - Math.abs(d - (t - ts) * 5.5) * 1.4); setI(cu, i, px, py, pz, 0, 0, 0, (i === PK && t > tc - .1 ? .001 : e * (1 + .1 * wv))); COL.setRGB(.44, .56, 1.0).multiplyScalar(.78 + .22 * wv - .22 * seg(t, tc, tc + .4) * (t < ts ? 1 : 0)); cu.setColorAt(i, COL); } doneI(cu);
    A.set(2 * sp, 2 * sp, 2 * sp); v.localToWorld(A); g.worldToLocal(A); path.v0.copy(A); path.v1.set(A.x + .1, A.y + 1.3, A.z + .7); path.v2.set(.55, 2.35, .7);
    const q = EMOVE(seg(t, tl - .15, tl + 1.0)), up = enter(t, tc - .1, .5); one.visible = t > tc - .1; one.position.copy(path.getPoint(q * .999)); if (q === 0) { one.position.y += up * .28; } else one.position.y += .28 * (1 - q); one.rotation.set(.18 + q * 3, v.rotation.y + q * 4, 0); one.scale.setScalar(1 + .35 * Math.sin(up * Math.PI)); oh.material.color.copy(BLUE(.35 + .5 * pulse(t, tc, 2)));
    for (let i = 0; i < NB; i++) { const u = (i + .5) / NB, on = q > u ? 1 : 0, lg = pulse(t, tg - .25 + u * .5, 3), pt = path.getPoint(u); pt.y += .28 * (1 - u); setI(beads, i, pt.x, pt.y, pt.z, 0, 0, 0, on * (1 + lg * .8)); COL.copy(BLUE(.9)).lerp(GREEN(.85), seg(t, tg - .25 + u * .5, tg - .1 + u * .5)); beads.setColorAt(i, COL); } doneI(beads);
    const o = leave(t, S('times') - .35); label(g, [-1.02, .72, 0], 'Your office', enter(t, S('share')) * o, { size: 38 }); label(g, [1.0, .92, -.6], 'Their office', enter(t, wf('share', 'office')) * o, { size: 34, color: '#C9D2EE' }); label(g, [-.55, 1.62, .6], 'Logged', enter(t, tg - .1) * o, { size: 40, color: '#5BE3A0' }); };
}
// ---------- 5. TIMES: a dial, three lights, one pick; the dial becomes two, yours and Rina's ----------
{ const g = G.times; const mkDial = () => { const d = new THREE.Group(); g.add(d); mesh(new THREE.TorusGeometry(1.42, .07, 24, 180), metal({ color: 0xc6d2fb, roughness: .2 }), d); mesh(new THREE.TorusGeometry(1.27, .012, 8, 180), glow(BLUE(.7)), d); const f = mesh(new THREE.CylinderGeometry(1.4, 1.4, .06, 120), dark({ color: 0x0b1230, roughness: .16, metalness: .5 }), d, [0, 0, -.07]); f.rotation.x = Math.PI / 2;
    const tk = inst(rbox(.018, .1, .02, .008, .004), metal(), 60, d); for (let i = 0; i < 60; i++) { const a = i / 60 * Math.PI * 2, b = i % 5 === 0; setI(tk, i, Math.sin(a) * 1.13, Math.cos(a) * 1.13, .0, 0, 0, -a, b ? 1.8 : 1, b ? 1.5 : .7, 1); } doneI(tk);
    const mk = [11, 2, 4].map(h => { const a = h / 12 * Math.PI * 2, m = mesh(new THREE.CapsuleGeometry(.07, .2, 8, 20), glow(BLUE(1.5)), d, [Math.sin(a) * .84, Math.cos(a) * .84, .06]); m.rotation.z = -a; m.userData.h = add(halo(1, BLUE(.5)), m); return m; });
    const hd = add(new THREE.Group(), d); mesh(rbox(.05, .74, .035, .025, .01), metal({ color: 0xffffff }), hd, [0, .3, .05]); mesh(new THREE.CylinderGeometry(.075, .075, .07, 32), metal({ color: 0xffffff }), d, [0, 0, .05]).rotation.x = Math.PI / 2; return { d, mk, hd }; };
  const D = [mkDial(), mkDial()], br = mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V3(-.86, 1.3, 0), V3(0, 2.3, .3), V3(.86, 1.3, 0)), 80, .014, 8, false), glow(BLUE(1.4)), g);
  UPD.times = t => { const w = [wf('times', 'three'), wf('times', 'free'), wf('times', 'times')], tp = wf('times', 'picks'), tl = wf('times', 'lands'), tb = wf('times', 'both'), sp = move(t, tl - .3, .8), a = enter(t, S('times') - .5, 1.0), ang = h => h / 12 * Math.PI * 2;
    D.forEach(({ d, mk, hd }, i) => { d.visible = i === 0 ? a > .003 : sp > .003; const s = lerp(.9, .54, sp) * (i ? 1 : a); d.scale.setScalar(Math.max(.001, s)); d.position.set((i ? .86 : -.86) * sp, .2 + .1 * sp, i ? -.3 * (1 - sp) : 0); d.rotation.set(-.12, Math.sin(t * .5) * .18 + (1 - a) * -1.8 + sp * (i ? -.22 : .22), 0);
      const h = lerp(lerp(8, 11, move(t, w[0] - .4, .5)), 14, 0) + 3 * move(t, w[1] - .3, .4) + 2 * move(t, w[2] - .3, .4) - 2 * move(t, tp - .25, .5); hd.rotation.z = -ang(h);
      mk.forEach((m, j) => { const on = enter(t, w[j] - .08, .4), ch = j === 1, k = ch ? 1 : 1 - move(t, tp - .1, .4), f = pulse(t, w[j], 3) + (ch ? pulse(t, tp, 2.5) * 1.4 + pulse(t, tb + i * .12, 2) * 2 : 0); m.visible = on * k > .01; m.scale.setScalar(Math.max(.001, on * k * (1 + f * .25 + (ch ? .25 * move(t, tp - .1, .4) : 0)))); m.material.color.copy(BLUE(1.5 + f)).lerp(GREEN(1.5), ch ? seg(t, tb, tb + .4) : 0); m.userData.h.material.color.copy(m.material.color).multiplyScalar(.32); });
      label(d, [0, -1.95, 0], i ? 'Rina' : 'You', enter(t, tl + .25) * leave(t, S('deal') - .35), { size: 44 }); });
    grow(br, enter(t, tl + .2, .8)); const o = 1 - move(t, tp - .1, .4); [['11:00', 11], ['14:00', 2], ['16:00', 4]].forEach(([s, h], j) => label(D[0].d, [Math.sin(ang(h)) * 1.75, Math.cos(ang(h)) * 1.72, 0], s, enter(t, w[j]) * (j === 1 ? leave(t, tl - .05, .3) : o), { size: 38 })); };
}
// ---------- 6. DEAL: two voices meet, three terms lock into one card; your agent moves only between your limits ----------
{ const g = G.deal; const bub = s => { const sh = rshape(1.35, .95, .3), h = extr(sh, .3, .07, 20); const o = glassObj(h, s < 0 ? BLUE(.9) : ICE(.8), .2, 1.8); const tl = glassObj(new THREE.ConeGeometry(.15, .34, 4), s < 0 ? BLUE(.9) : ICE(.8), .2, 1.8); tl.position.set(s * .42, -.6, 0); tl.rotation.z = Math.PI + s * -.5; const g0 = new THREE.Group(); g0.add(o); [-.28, 0, .28].forEach(X => mesh(new THREE.SphereGeometry(.07, 24, 18), glow(s < 0 ? BLUE(1.4) : ICE(1)), g0, [X, 0, 0])); g0.add(tl); return g0; };
  const B = [add(bub(-1), g), add(bub(1), g)], card = add(new THREE.Group(), g, [0, 1.12, 0]);
  const TT = ['Scope', 'Price', 'Timing'].map((s, i) => { const p = new THREE.Group(); card.add(p); mesh(rbox(2.5, .54, .2, .1, .03), dark({ color: 0x1b2856, roughness: .2 }), p); const r = mesh(rbox(2.53, .57, .16, .11, .03), rimMat(BLUE(.8), 1.5), p); const tx = plate(s, .4); p.add(tx); tx.position.set(-1.05 + tx.userData.w / 2, 0, .12); const tk = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(-.11, 0, 0), V3(-.03, -.09, 0), V3(-.03, -.09, 0), V3(.13, .1, 0)], false, 'catmullrom', 0), 40, .024, 10, false), glow(GREEN(1.3)), p, [.98, 0, .14]); p.userData = { r, tk }; return p; });
  const LM = [0, 1].map(i => { const o = new THREE.Group(); g.add(o); mesh(rbox(2.9, .05, .5, .025, .01), metal({ color: 0x9db2ff }), o); mesh(rbox(2.9, .016, .52, .008, .004), glow(BLUE(1.7)), o, [0, i ? .03 : -.03, 0]); return o; });
  const field = mesh(new THREE.PlaneGeometry(2.8, 1), new THREE.ShaderMaterial({ transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, uniforms: { uC: { value: BLUE(.3) } }, vertexShader: 'varying vec2 u; void main(){ u=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: 'varying vec2 u; uniform vec3 uC; void main(){ float e=abs(u.y-.5)*2.; float s=smoothstep(0.,.08,u.x)*smoothstep(1.,.92,u.x); gl_FragColor=vec4(uC*(pow(e,3.)*.9+.05)*s,1.); }' }), g), ag = add(agent(), g), NT = 40, trail = inst(new THREE.SphereGeometry(.02, 10, 8), glow(0xffffff), NT, g); for (let i = 0; i < NT; i++) trail.setColorAt(i, BLUE(1));
  UPD.deal = t => { const t0 = S('deal'), to = wf('deal', 'opens'), tt = wf('deal', 'terms'), tl = wf('deal', 'limits'), ts = wf('deal', 'settle');
    B.forEach((b, i) => { const s = i ? 1 : -1, a = enter(t, t0 - .45 + i * .15, .9), k = move(t, to - .1, .9), o = EOUT(seg(t, tt - .55, tt)); b.visible = a > .003 && o < .99; b.position.set(s * (lerp(2.6, .82, a) - k * .3), .55 + s * -.38 + Math.sin(t * 1.4 + i * 2) * .04, (1 - a) * -2 - o * 3); b.rotation.set(0, s * -.45 + (1 - a) * s * 1.2, 0); b.scale.setScalar((1 - o * .7)); });
    card.rotation.set(-.04, Math.sin(t * .55) * .2, 0);
    TT.forEach((p, i) => { const a = enter(t, tt - .35 + i * .22, .85), f = pulse(t, tt + .1 + i * .22, 3); p.visible = a > .003; p.position.set((1 - a) * [-3, 3, -2][i], .56 - i * .56 + (1 - a) * [1.5, 0, -1.5][i], (1 - a) * 2.5 + f * .1); p.rotation.set((1 - a) * [1.2, -1, 1.4][i], (1 - a) * [-1.5, 1.6, -1.4][i], 0); p.scale.setScalar(Math.max(.001, a)); p.userData.r.material.uniforms.uA.value = .7 + f * 3; grow(p.userData.tk, enter(t, wf('deal', 'card') - .1 + i * .12, .5)); });
    const L = enter(t, tl - .3, .9), up = lerp(-1.0, -.28, L), lo = lerp(-1.0, -1.82, L); LM.forEach((o, i) => { o.visible = L > .003; o.position.set(0, i ? lo : up, 0); o.scale.set(L, 1, L); o.rotation.y = Math.sin(t * .55) * .12; }); field.visible = L > .003; field.position.set(0, (up + lo) / 2, 0); field.scale.set(L, up - lo, 1); field.rotation.y = LM[0].rotation.y;
    const yy = tt => { const k = 1 - move(tt, ts - .5, .7); return -1.05 + Math.sin((tt - tl) * 5.2) * .42 * k; }, xx = tt => -1.15 + 1.15 * EMOVE(seg(tt, tl, ts + .1)); const a = enter(t, tl - .05, .6); pop(ag, a * .85); ag.position.set(xx(t), yy(t), .1); ag.userData.spin(t); const dn = seg(t, ts - .05, ts + .35), f = pulse(t, ts, 2.2); ag.userData.tint(COL.copy(BLUE(1.7)).lerp(GREEN(1.7), dn).clone(), 1 + f * 2); field.material.uniforms.uC.value.copy(BLUE(.3)).lerp(GREEN(.3), dn).multiplyScalar(1 + f * 2);
    for (let i = 0; i < NT; i++) { const u = t - (i + 1) * .035; setI(trail, i, xx(u), yy(u), .05, 0, 0, 0, u > tl ? (1 - i / NT) * a : .001); trail.setColorAt(i, COL.copy(BLUE(1.3 * (1 - i / NT)))); } doneI(trail);
    const o = leave(t, S('ask') - .35); label(g, [0, -2.12, .3], dn > .5 ? 'Settled inside your limits' : 'Your limits', enter(t, dn > .5 ? ts + .12 : tl) * o, { size: 38, color: dn > .5 ? '#5BE3A0' : FG }); };
}
// ---------- 7. ASK: your question ripples through a calm field; two points rise for you; one OK clears both ----------
{ const g = G.ask, K = 31, N = K * K, f = inst(new THREE.SphereGeometry(.062, 20, 14), new THREE.MeshPhysicalMaterial({ color: 0xffffff, metalness: .55, roughness: .2, clearcoat: 1, envMapIntensity: 1.1 }), N, g), PT = [[-.72, .3], [.78, -.35]];
  const am = PT.map(() => { const o = new THREE.Group(); g.add(o); o.userData.s = mesh(new THREE.SphereGeometry(.24, 48, 32), new THREE.MeshPhysicalMaterial({ color: 0xffb640, metalness: .3, roughness: .18, clearcoat: 1, emissive: 0xff8a10, emissiveIntensity: .9 }), o); o.userData.h = add(halo(1.9, AMBER(.32)), o); return o; });
  const ag = add(agent(), g), bm = PT.map(() => mesh(new THREE.CylinderGeometry(.012, .012, 1, 8), glow(BLUE(1.6)), g)), ring = mesh(new THREE.TorusGeometry(1, .02, 8, 160), glow(GREEN(1.6)), g); ring.rotation.x = Math.PI / 2;
  UPD.ask = t => { const t0 = S('ask'), tn = [wf('ask', 'needs'), wf('ask', 'today')], tc = wf('ask', 'clears'), tk = wf('ask', 'ok') - .05, a = enter(t, t0 - .55, .9), YB = -1.55;
    const talk = seg(t, t0, t0 + .3) * (1 - seg(t, 49.8, 50.6)), dn = seg(t, tk, tk + .4), sh = (t - tk) * 7;
    for (let i = 0; i < N; i++) { const X = (i % K - (K - 1) / 2) * .235, Z = (Math.floor(i / K) - (K - 1) / 2) * .235, d = Math.hypot(X, Z), w = Math.sin(d * 4.2 - t * 7.5) * Math.exp(-d * .33) * .2 * talk * (.6 + .4 * Math.sin(t * 9)) + Math.sin(d * 2 - t * 1.2) * .025, s2 = t > tk ? Math.max(0, 1 - Math.abs(d - sh) * 1.6) : 0; setI(f, i, X, YB + w + s2 * .32, Z, 0, 0, 0, a * (1 + s2 * .5)); const e = cl(w * 4 + .1); COL.setRGB(.13, .19, .5).lerp(hdr(.6, .9, 3.2), e).lerp(hdr(.3, 2.6, 1.2), s2); f.setColorAt(i, COL); } doneI(f);
    pop(ag, enter(t, tc - .35, .8) * leave(t, tk + .45, .4) * 1.1); ag.position.set(0, 1.45 + (1 - enter(t, tc - .35, .8)) * 1.2, 0); ag.userData.spin(t); const fr = ag.position;
    am.forEach((o, i) => { const u = enter(t, tn[i] - .3, .8), dr = move(t, tk + .12, .5); o.visible = u > .003; const y = lerp(YB, i ? .1 : .3, u) * (1 - dr) + dr * (YB + .1) + Math.sin(t * 1.6 + i) * .04 * u; o.position.set(PT[i][0], y, PT[i][1]); o.scale.setScalar(Math.max(.001, u * lerp(1, .5, dr))); o.userData.s.material.emissive.setRGB(lerp(1, .05, dn), lerp(.25, .8, dn), lerp(.01, .3, dn)); o.userData.s.material.color.setRGB(lerp(1, .2, dn), lerp(.5, .9, dn), lerp(.1, .5, dn)); o.userData.h.material.color.copy(AMBER(.32)).lerp(GREEN(.32), dn);
      const k = enter(t, tc + .1 + i * .15, .5) * (1 - seg(t, tk + .1, tk + .35)), b = bm[i]; b.visible = k > .003; if (b.visible) { const to = o.position.clone(), dir = to.clone().sub(fr), len = dir.length() * k; b.position.copy(fr).addScaledVector(dir.normalize(), len / 2); b.scale.set(1, len, 1); b.quaternion.setFromUnitVectors(V3(0, 1, 0), dir); }
      label(o, [i ? .42 : -.42, .5, 0], dn > .3 ? 'Done' : 'Needs you', u * leave(t, S('secure') - .3, .2), { size: 36, color: dn > .3 ? '#5BE3A0' : '#FFC36B' }); });
    ring.visible = t > tk && sh < 6; ring.position.y = YB + .2; ring.scale.setScalar(Math.max(.01, sh)); ring.material.color.copy(GREEN(1.6 * (1 - cl(sh / 6)))); };
}
// ---------- 8. SECURE: four things you do, each sealed; then a shared file inside a curve and a lattice ----------
{ const g = G.secure, sil = () => metal({ color: 0xdfe6ff, roughness: .2 }), O = [[-.88, 1.38], [.88, 1.38], [-.88, -.42], [.88, -.42]].map(p => add(new THREE.Group(), g, [p[0], p[1], 0]));
  { const s = rshape(.62, .46, .16); mesh(extr(s, .14, .04, 16), sil(), O[0], [0, .04, 0]); const c0 = mesh(new THREE.ConeGeometry(.09, .2, 4), sil(), O[0], [-.14, -.24, 0]); c0.rotation.z = Math.PI + .4; [-.15, 0, .15].forEach(X => mesh(new THREE.SphereGeometry(.036, 20, 14), glow(BLUE(1.6)), O[0], [X, .04, .09])); }
  const cb = Array.from({ length: 9 }, (_, i) => mesh(new THREE.CapsuleGeometry(.028, 1, 6, 14), sil(), O[1], [(i - 4) * .08, 0, 0]));
  { const a = mesh(new THREE.TorusGeometry(.2, .05, 20, 80), sil(), O[2], [-.13, 0, 0]), b = mesh(new THREE.TorusGeometry(.2, .05, 20, 80), metal({ color: 0x6f8cff }), O[2], [.13, 0, 0]); a.rotation.y = .5; b.rotation.y = -.6; b.rotation.x = .5; }
  const sheet = (p, s = 1) => { const o = new THREE.Group(); p.add(o); mesh(rbox(.46, .62, .04, .05, .012), sil(), o); [.16, .06, -.04, -.14].forEach((y, i) => mesh(rbox([.3, .3, .3, .18][i], .028, .012, .01, .003), glow(BLUE(1.1)), o, [i === 3 ? -.06 : 0, y, .026])); o.scale.setScalar(s); return o; };
  const s1 = sheet(O[3]), s2 = sheet(O[3]); s2.position.set(.1, .07, -.12); s1.position.set(-.05, -.03, 0);
  const SH = O.map(o => { const s = new THREE.Group(); o.add(s); const geo = new THREE.IcosahedronGeometry(.62, 1), gl = glassObj(new THREE.SphereGeometry(.6, 48, 32), BLUE(.8), .1, 2.8); const wire = new THREE.LineSegments(new THREE.EdgesGeometry(geo, 1), new THREE.LineBasicMaterial({ color: BLUE(1.3) })); s.add(gl, wire); s.userData = { gl, wire }; return s; });
  const file = add(new THREE.Group(), g, [0, .5, 0]), big = sheet(file, 1.35), curve = mesh(new THREE.TubeGeometry(new Fn(u => { const a = u * Math.PI * 2; return V3(Math.cos(a) * 1.02, Math.sin(a) * 1.02, .34 * Math.sin(a * 3)); }), 300, .03, 14, true), metal({ color: 0xf0f4ff, roughness: .12, emissive: 0x5070ff, emissiveIntensity: .5 }), file), ch = add(halo(.8, ICE(.8)), file);
  const LK = 5, ls = .62, pts = []; for (let a = 0; a < LK; a++) for (let b = 0; b < LK; b++) for (let d = 0; d < LK; d++) pts.push([(a - 2) * ls, (b - 2) * ls, (d - 2) * ls]); const lat = add(new THREE.Group(), file), nd = inst(new THREE.SphereGeometry(.042, 18, 12), glow(BLUE(1.7)), pts.length, lat); const eds = []; pts.forEach((p, i) => [[ls, 0, 0], [0, ls, 0], [0, 0, ls]].forEach((d, ax) => { const q = p.map((v, k) => v + d[k]); if (Math.max(...q) < 2.01 * ls) eds.push([p, d, ax]); })); const ed = inst(new THREE.BoxGeometry(.009, .009, 1), glow(BLUE(.75)), eds.length, lat);
  UPD.secure = t => { const w = ['messages', 'calls', 'deals', 'documents'].map(k => wf('secure', k)), te = wf('secure', 'encrypted'), tf = wf('secure', 'files'), tp = wf('secure', 'protected'), th = wf('secure', 'hybrid'), aw = EOUT(seg(t, tf - .75, tf - .1)), out = leave(t, S('result') - .1, .5);
    O.forEach((o, i) => { const a = enter(t, w[i] - .3, .8); o.visible = a > .003 && aw < .995; o.scale.setScalar(Math.max(.001, a * (1 - aw) * 1.12)); o.position.z = -(1 - a) * 3 - aw * 6; o.rotation.set(Math.sin(t * .8 + i) * .08, (1 - a) * -2 + Math.sin(t * .7 + i * 1.3) * .35, 0); const ck = enter(t, te - .15 + i * .1, .6), f = pulse(t, te + .1 + i * .1, 3); SH[i].visible = ck > .003; SH[i].scale.setScalar(lerp(1.9, 1, ck)); SH[i].rotation.y = -t * .4 + i; SH[i].userData.gl.userData.rim.material.uniforms.uA.value = ck * (.6 + f * .7); SH[i].userData.gl.userData.body.material.opacity = .12 * ck; SH[i].userData.wire.material.color.copy(BLUE(ck * (.55 + f * 1.2)));
      label(g, [[-.88, 1.38], [.88, 1.38], [-.88, -.42], [.88, -.42]][i].map((v, k) => k ? v - .86 : v).concat(0), ['Messages', 'Calls', 'Deals', 'Documents'][i], a * (1 - seg(t, tf - .8, tf - .5)), { size: 38 }); });
    cb.forEach((m, i) => m.scale.set(1, .12 + .26 * Math.abs(Math.sin(i * 1.3 + t * 6) * Math.cos(i * .7 - t * 3.1)) + .1 * (1 - Math.abs(i - 4) / 4), 1));
    const a = enter(t, tf - .2, .9); file.visible = a > .003 && out > .003; file.scale.setScalar(Math.max(.001, a * (1 + (1 - out) * .6))); big.rotation.y = Math.sin(t * .8) * .3 + (1 - a) * 3; const ca = EMOVE(seg(t, tp - .2, tp + .9)); grow(curve, ca); curve.rotation.set(.25, t * .5, .1); ch.visible = ca > 0 && ca < 1; if (ch.visible) { ch.position.copy(curve.geometry.parameters.path.getPoint(ca)).applyEuler(curve.rotation); }
    lat.scale.setScalar(.86); lat.rotation.set(.32, .5 + t * .16, 0); const lg = seg(t, th - .1, th + 1.3) * 4.4; pts.forEach((p, i) => { const d = Math.hypot(...p) / ls, k = EIN(cl(lg - d + .6)), inn = d < 1.5 ? 0 : 1; setI(nd, i, ...p, 0, 0, 0, k * inn); }); doneI(nd); eds.forEach(([p, d, ax], i) => { const m = p.map((v, k) => v + d[k] / 2), dd = Math.hypot(...m) / ls, k = EIN(cl(lg - dd + .4)) * (dd < 1.7 ? 0 : 1); setI(ed, i, ...m, ax === 1 ? Math.PI / 2 : 0, ax === 0 ? Math.PI / 2 : 0, 0, k, k, ls * k); }); doneI(ed);
    const o = leave(t, S('result') - .2); label(g, [0, -1.62, 0], 'X25519', enter(t, tp) * o * (1 - seg(t, th - .1, th + .1)), { size: 40 }); label(g, [0, -1.62, 0], 'X25519 + ML-KEM-768', enter(t, th + .1) * leave(t, S('result') - .6, .3), { size: 40 }); };
}
// ---------- 9. RESULT: the three loops again, one per line ----------
{ const g = G.result, mk = add(markObj(), g), L = mk.userData.l, NR = 12, rg = Array.from({ length: NR }, (_, i) => mesh(new THREE.TorusGeometry(2.7, .012, 8, 180), glow(BLUE(.5)), g));
  UPD.result = t => { const w = [wf('result', 'you'), wf('result', 'your'), wf('result', 'work')], b = S('brand'), k = move(t, b - .35, .8); mk.position.set(0, lerp(1.62, 1.5, k), 0); mk.scale.setScalar(lerp(.72, .8, k)); mk.rotation.set(0, Math.sin(t * .7) * .3 + (1 - enter(t, S('result') - .4, 1.4)) * -2 + k * Math.PI * 2, 0);
    L.forEach((m, i) => { grow(m, EMOVE(seg(t, w[i] - .35, w[i] + .5))); m.material.emissiveIntensity = .35 + 2.2 * pulse(t, w[i] + .1, 2); });
    rg.forEach((m, i) => { const z = 4 - ((i * 2.4 - (t - 62) * 1.2) % (NR * 2.4) + NR * 2.4) % (NR * 2.4); m.position.z = z; m.visible = z < -.2 && z > -25; m.material.color.copy(BLUE(.5 * seg(-z, 26, 8) * (z < 0 ? 1 : 0) * enter(t, S('result') - .2, 1))); }); };
}

// ---------- the one camera ----------
const POSE = { intro: [0, .55, 10.9, .3, .35], decisions: [0, .9, 11.2, 0, .1], client: [0, .5, 10.6, .1, .15], share: [0, 1.3, 11.0, .1, .1], times: [0, .5, 10.4, .2, .2], deal: [0, .4, 11.0, 0, .1], ask: [0, 4.3, 10.2, -.1, -.15], secure: [0, .5, 10.6, .3, .25], result: [0, .1, 10.4, .1, .1] };   // x y z, target y start/end
const t0of = k => k === 'intro' ? -1 : S(k) - .62;
let WARP = 0;
function camera(t) {
  const loc = (k, tt, P = V3(0, 0, 0), T = V3(0, 0, 0)) => { const i = ORDER.indexOf(k), p = POSE[k], a = Math.max(0, t0of(k)), b = i < ORDER.length - 1 ? t0of(ORDER[i + 1]) : DUR, u = seg(tt, a, b), dir = i % 2 ? 1 : -1, o = G[k].position, an = dir * lerp(-.17, .17, u), r = p[2] * 1.13 * lerp(1.05, .97, u); P.set(o.x + Math.sin(an) * r, p[1] + .12 * Math.sin(tt * .4), o.z + Math.cos(an) * r); T.set(o.x, lerp(p[3], p[4], u), o.z); return [P, T]; };
  let i = 0; while (i < ORDER.length - 1 && t >= t0of(ORDER[i + 1])) i++; let [P, T] = loc(ORDER[i], t); WARP = 0;
  if (i > 0) { const a = t0of(ORDER[i]), u = seg(t, a, a + .95); if (u < 1) { const e = EMOVE(u), [P0, T0] = loc(ORDER[i - 1], t); WARP = Math.sin(u * Math.PI) ** 1.5; P.lerpVectors(P0, P, e); P.y += WARP * .5; T.lerpVectors(T0, T, EMOVE(cl(u * 1.15))); if (T.z > P.z - 4) T.z = P.z - 4; } }
  if (t < 2) P.z += (1 - enter(t, -.8, 2.8)) * 3;
  cam.position.copy(P); cam.up.set(Math.sin(WARP * Math.PI) * 0 + WARP * .06 * (i % 2 ? 1 : -1), 1, 0); cam.fov = 34 + WARP * 14; cam.updateProjectionMatrix(); cam.lookAt(T); cam.updateMatrixWorld(); return i;
}
function world(t) {
  LABELS = []; const i = camera(t); bgM.uniforms.uDawn.value = 0;
  ORDER.forEach((k, j) => { const on = j === i || (j === i - 1 && t < t0of(ORDER[i]) + .6) || (j === i + 1 && t > t0of(k) - .05); G[k].visible = on; if (on) { UPD[k](t); if (k === 'decisions' && j !== i && false) 0; } });
  key.position.copy(cam.position).add(V3(3, 6, -4)); key.target.position.copy(cam.position).add(V3(0, -.3, -11)); key.target.updateMatrixWorld();
  warp.visible = WARP > .02; if (warp.visible) { for (let k = 0; k < 220; k++) { const a = hash(k) * 6.28, r = 1.6 + hash(k + 9) * 5, z = -((hash(k + 3) * 40 + t * 30) % 40); setI(warp, k, cam.position.x + Math.cos(a) * r, cam.position.y + Math.sin(a) * r, cam.position.z + z, 0, 0, 0, 1, 1, .5 + WARP * 5); } doneI(warp); warp.material.color.copy(BLUE(WARP * 1.1)); }
  dust.material.opacity = .75; dust.position.y = Math.sin(t * .1) * .2; bloom.strength = .5 + WARP * .25;
  floorM.uniforms.uC.value.copy(cam.position);
  // mirror pass: the same world, flipped at the floor, seen by the same camera
  floor.visible = false; root.scale.y = -1; root.position.y = 2 * FLOOR; root.updateMatrixWorld(true); const tm = R.toneMapping; R.toneMapping = THREE.NoToneMapping; bg.visible = false; warp.visible = false; const fg = scene.fog; R.setRenderTarget(refl); R.setClearColor(0x000000, 1); R.clear(); R.render(scene, cam); R.setRenderTarget(null);
  root.scale.y = 1; root.position.y = 0; root.updateMatrixWorld(true); bg.visible = floor.visible = true; warp.visible = WARP > .02; R.toneMapping = tm;
  composer.render();
}

// =====================================================================================================
// 2D: headline, captions, end type
function text(s, X, Y, o = {}) { const a = o.alpha ?? 1; if (a <= .003) return; x.save(); x.globalAlpha = a; x.font = font(o.size, o.w || 600, o.f); x.letterSpacing = (o.ls || 0) + 'px'; x.fillStyle = o.color || FG; x.textAlign = o.align || 'center'; x.textBaseline = 'middle'; if (o.glow) { x.shadowColor = o.glow; x.shadowBlur = o.gr || 30; } x.fillText(s, X, Y); const w = x.measureText(s).width; x.restore(); const X0 = o.align === 'left' ? X : X - w / 2; claim(X0, Y - o.size * .5, w, o.size, s, a); }
const HEADS = () => [['intro', .5, S('decisions') - .55, 'ONWISE', 'One messenger'], ['decisions', S('decisions') - .1, S('client') - .55, 'BY MORNING', 'Your day, sorted'], ['client', S('client') - .1, S('share') - .55, 'EVERY CLIENT', 'Where things stand'], ['share', S('share') - .1, S('times') - .55, 'YOUR NUMBERS', 'You choose what leaves'], ['times', S('times') - .1, S('deal') - .55, 'A CALL WITH RINA', 'One pick, both calendars'], ['deal', S('deal') - .1, S('ask') - .55, 'A NEW DEAL', 'One card, your limits'], ['ask', S('ask') - .1, S('secure') - .55, 'JUST ASK', 'What needs you today?'], ['secure', S('secure') - .1, wf('secure', 'files') - .35, 'ON ONWISE', 'Encrypted'], ['pq', wf('secure', 'files') - .05, S('result') - .5, 'SHARED FILES', 'Hybrid post-quantum']];
function heads(t) { for (const [k, a0, a1, over, name] of HEADS()) { const a = vis(t, a0, a1, .55, .25); if (a <= .003) continue; const dy = (1 - enter(t, a0, .7)) * 26;
  text(over, CX + 3, 226 + dy, { size: 27, f: 'IBM Plex Mono', w: 500, ls: 6, color: HI, alpha: a }); text(name, CX, 292 + dy * 1.3, { size: 70, ls: -2, alpha: a }); } }
const KEY = /^(OnWise|messenger|team|clients|AI|departments|agents|list|money|risk|deal|owe|late|voice|choose|leaves|logged|three|both|terms|limits|settle|OK|encrypted|hybrid|postquantum|wisedatasg)$/i;
let CH = null; const cf = s => { x.font = font(s, 600); x.letterSpacing = '-1px'; }, ww = ws => x.measureText(ws.map(w => w[0]).join(' ')).width;
function lay(ws) { for (let s = 56; s >= 46; s -= 2) { cf(s); if (ww(ws) <= 920) return { size: s, rows: [ws] }; }
  for (let s = 56; s >= 48; s -= 2) { cf(s); let b = null; for (let i = 1; i < ws.length; i++) { const A = ww(ws.slice(0, i)), B = ww(ws.slice(i)), mx = Math.max(A, B), mn = Math.min(A, B); if (mx > 920 || mn / mx < .43) continue; const q = mx - (/[,:;.]$/.test(ws[i - 1][0]) ? 60 : 0); if (!b || q < b.q) b = { q, i }; } if (b) return { size: s, rows: [ws.slice(0, b.i), ws.slice(b.i)] }; } return null; }
function split(ws) { let b = -1, bd = 1e9; ws.forEach((w, i) => { if (/[,:;]$/.test(w[0]) && i >= 2 && ws.length - i - 1 >= 3) { const d = Math.abs(i + 1 - ws.length / 2); if (d < bd) { bd = d; b = i; } } }); if (b < 0) b = Math.ceil(ws.length / 2) - 1; return [ws.slice(0, b + 1), ws.slice(b + 1)]; }
function build() { CH = []; x.save(); for (const k of ORDER.slice(0, 8).concat('brand')) for (const sg of C[k].sentences) { const ws = C[k].words.filter(w => w[1] >= sg.start - .001 && w[1] <= sg.end); const put = (p, last) => { const L = p.length > 11 ? null : lay(p); if (L) { CH.push({ k, words: p, ...L, end: last ? sg.end : null }); return; } const [a, b] = split(p); put(a, false); put(b, last); }; put(ws, true); } x.restore();
  CH.forEach((ch, i) => { const nx = CH[i + 1]; ch.t0 = i ? ch.words[0][1] - .2 : .1; ch.t1 = nx ? Math.min(nx.words[0][1] - .2, (ch.end || nx.words[0][1]) + .5) : ch.end + .8; }); }
function captions(t) { if (!CH) build(); for (const ch of CH) { const a = Math.min(enter(t, ch.t0, .25), leave(t, ch.t1, .16)); if (a <= 0) continue; const lh = ch.size * 1.2; x.save(); cf(ch.size); const sp = x.measureText(' ').width, y0 = 1612 - (ch.rows.length - 1) * lh / 2;
  ch.rows.forEach((row, ri) => { const wd = row.map(w => x.measureText(w[0]).width), tw = wd.reduce((p, q) => p + q, 0) + sp * (row.length - 1); let X = CX - tw / 2; const Y = y0 + ri * lh; claim(X, Y - ch.size * .5, tw, ch.size, 'cap: ' + row.map(w => w[0]).join(' '), a);
    row.forEach(([w, wt], j) => { const on = enter(t, wt - .06, .22), kw = KEY.test(w.replace(/[^A-Za-z]/g, '')); x.globalAlpha = a * (.3 + .7 * on); x.shadowColor = kw ? `rgba(44,85,240,${.8 * on})` : 'rgba(2,4,10,.9)'; x.shadowBlur = kw ? 26 : 16; x.fillStyle = kw && on > .4 ? HI : FG; x.textAlign = 'left'; x.textBaseline = 'middle'; x.fillText(w, X, Y); X += wd[j] + sp; }); }); x.restore(); } }
function endType(t) { const b = S('brand'), w = [wf('result', 'you'), wf('result', 'your'), wf('result', 'work')], o = leave(t, b - .1, .35);
  ['You talk.', 'Your agents talk.', 'Work moves.'].forEach((s, i) => { const p = enter(t, w[i] - .12, .55); text(s, CX, 860 + i * 142 + (1 - p) * 34, { size: 118, ls: -4, alpha: p * o, color: i === 2 ? HI : FG, glow: i === 2 ? 'rgba(44,85,240,.9)' : null, gr: 44 }); });
  const a = enter(t, b + .15, .7); if (a > 0) { text('OnWise', CX, 920 + (1 - a) * 20, { size: 112, ls: -4, alpha: a }); text('by', CX, 1022, { size: 32, w: 500, color: MUTED, alpha: a }); x.save(); x.globalAlpha = a; const LW = 520, LH = LW * 162 / 607; x.drawImage(IMG.logo, CX - LW / 2, 1060, LW, LH); x.restore(); claim(CX - LW / 2, 1060, LW, LH, 'wordmark', a); }
  const c2 = enter(t, wf('brand', 'see') - .1); text('wisedata.sg', CX, 1300 + (1 - c2) * 14, { size: 44, f: 'IBM Plex Mono', w: 500, ls: 3, color: HI, alpha: c2, glow: 'rgba(44,85,240,.8)', gr: 22 }); }
let grain = null;
function post(t) { if (!grain) { const g = document.createElement('canvas'); g.width = g.height = 512; const gx = g.getContext('2d'), d = gx.createImageData(512, 512); let s = 12345; for (let i = 0; i < d.data.length; i += 4) { s = (s * 1103515245 + 12345) & 0x7fffffff; d.data[i] = d.data[i + 1] = d.data[i + 2] = (s >> 8) % 256; d.data[i + 3] = 10; } gx.putImageData(d, 0, 0); grain = g; }
  const v = x.createRadialGradient(CX, 900, 620, CX, 900, 1260); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.6)'); x.fillStyle = v; x.fillRect(0, 0, W, H); x.save(); x.globalCompositeOperation = 'overlay'; const o = Math.floor(t * 30) % 7; x.translate(-o * 61, -o * 37); x.fillStyle = x.createPattern(grain, 'repeat'); x.fillRect(0, 0, W + 512, H + 512); x.restore(); }
async function draw(t) { CLAIMS = []; world(t); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.drawImage(GLC, 0, 0); post(t);
  const g = x.createLinearGradient(0, 1440, 0, 1640); g.addColorStop(0, 'rgba(2,4,10,0)'); g.addColorStop(.6, 'rgba(2,4,10,.78)'); g.addColorStop(1, 'rgba(2,4,10,.82)'); if (t < S('result') - .3) { x.fillStyle = g; x.fillRect(0, 1440, W, 480); }
  drawLabels(); heads(t); captions(t); endType(t); const f = seg(t, DUR - .5, DUR); if (f > 0) { x.fillStyle = `rgba(0,0,0,${f})`; x.fillRect(0, 0, W, H); } }
window.draw = draw;
window.ready = (async () => { const T = await (await fetch('timeline.json')).json(); C = T.cues; DUR = T.dur; await new Promise((ok, no) => { const im = IMG.logo = new Image(); im.onload = ok; im.onerror = no; im.src = '../brand/logos/logo.png'; }); return DUR; })();
if (!navigator.webdriver) window.ready.then(() => { const s0 = performance.now(); (function loop() { draw(((performance.now() - s0) / 1000) % DUR); requestAnimationFrame(loop); })(); });
