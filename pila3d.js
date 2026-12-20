const PROF=[[0.0, 0.2285], [0.0081, 0.2071], [0.0325, 0.1657], [0.0569, 0.1315], [0.0813, 0.1029], [0.1057, 0.08], [0.1301, 0.0629], [0.1545, 0.0457], [0.1789, 0.0286], [0.2033, 0.0229], [0.2276, 0.0057], [0.252, 0.0], [0.2764, 0.0], [0.3008, 0.0], [0.3252, 0.0], [0.3496, 0.0], [0.374, 0.0], [0.3984, 0.0], [0.4228, 0.0171], [0.4472, 0.0343], [0.4715, 0.0514], [0.4959, 0.0743], [0.5203, 0.1029], [0.5447, 0.1315], [0.5691, 0.1657], [0.5935, 0.2], [0.6179, 0.2343], [0.6423, 0.28], [0.6667, 0.32], [0.6911, 0.3657], [0.7154, 0.4172], [0.7398, 0.4628], [0.7642, 0.5143], [0.7886, 0.5714], [0.813, 0.6229], [0.8374, 0.6743], [0.8618, 0.7257], [0.8862, 0.7771], [0.9106, 0.8286], [0.935, 0.8857], [0.9593, 0.9429], [0.9837, 0.9786], [1.0, 1.0]];
// ---------------------------------------------------------------------------
// Real 3D band-saw blade (three.js). Tooth profile traced from Wood-Mizer's
// official blade drawing. The blade runs far past both screen edges.
// All view / shape settings live in CFG; a tuning panel (?ladit or the
// "Nastavit pilu" button) edits them live and remembers them.
// ---------------------------------------------------------------------------
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const host = document.getElementById('pila3d');

export const DEFAULTS = {     // the owner's chosen settings (fixed, same in every browser)
  pohled: 31,      // camera elevation above the blade, degrees (rotation about the horizontal axis)
  stocit: 7,       // turn the blade toward/away (about the vertical axis), degrees
  naklon: 6.5,     // roll of the blade, degrees
  zuby: 10.5,      // how many teeth fit across a wide screen (zoom)
  objektiv: 25,    // camera field of view (perspective strength), degrees
  sranek: 11,      // set angle, degrees
  spicka: 0.39,    // hardened steel tip, fraction of tooth height
  vyska: 29,       // canvas height, vw
  posun: -3.5,       // blade height on the page, vw (+ up, - down)
  text: 10,        // headline block moved down, vw
  napis: 1,        // text etched on the blade (index into NAPISY; 0 = Wood-Mizer)
};
const KEY = 'mobilnikatr-pila3d-v3';
export const CFG = Object.assign({}, DEFAULTS, JSON.parse(localStorage.getItem(KEY) || '{}'));

// ---- blade dimensions (pitch = 1) -------------------------------------------
const P = 1;
const H = 35 / 123 * 1.05;            // tooth height / pitch (drawing, +5 %)
const W = 186 / 123;                  // blade width (tip line -> back edge) / pitch
const THICK = 0.055;
const HOOK = Math.tan(10 * Math.PI / 180);
const FACE_R = PROF[0][1];
const LEAN = HOOK * (1 - FACE_R) * H;
const N = 90;
const X0 = -N / 2 * P;

const edge = [];
for (let k = 0; k < N; k++) {
  const xt = X0 + k * P;
  for (const [u, r] of PROF) edge.push([xt + u * P - LEAN * (1 - u), H * (1 - r)]);
}
function splitAt(YB) {
  const bodyEdge = [], tips = [];
  let cur = null;
  const cross = (p, q) => { const t = (YB - p[1]) / (q[1] - p[1]); return [p[0] + t * (q[0] - p[0]), YB]; };
  for (let i = 0; i < edge.length; i++) {
    const p = edge[i], q = edge[i + 1];
    if (p[1] >= YB) {
      bodyEdge.push(p);
      if (q && q[1] < YB) { const c = cross(p, q); bodyEdge.push(c); cur = [c]; }
    } else {
      if (!cur) { cur = [[p[0], YB]]; bodyEdge.push([p[0], YB]); }
      cur.push(p);
      if (!q || q[1] >= YB) {
        if (q) { const c = cross(p, q); cur.push(c); bodyEdge.push(c); }
        tips.push(cur); cur = null;
      }
    }
  }
  return { bodyEdge, tips };
}
function shapeOf(points, closeTop) {
  const s = new THREE.Shape();
  if (closeTop) {
    s.moveTo(points[0][0], W);
    for (const p of points) s.lineTo(p[0], p[1]);
    s.lineTo(points[points.length - 1][0], W);
  } else {
    s.moveTo(points[0][0], points[0][1]);
    for (const p of points.slice(1)) s.lineTo(p[0], p[1]);
  }
  s.closePath();
  return s;
}
const extrude = { depth: THICK, bevelEnabled: true, bevelThickness: 0.006, bevelSize: 0.006, bevelSegments: 2, curveSegments: 4 };

// ---- renderer / scene ------------------------------------------------------
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 0.9;
host.appendChild(renderer.domElement);

const scene = new THREE.Scene();
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;

const paint = new THREE.MeshStandardMaterial({ color: 0xc4561a, metalness: 0.12, roughness: 0.62 });
const steel = new THREE.MeshStandardMaterial({ color: 0xd9dde2, metalness: 1.0, roughness: 0.28 });

// rig: turn / roll the whole blade; inside it the blade lies flat (shape XY -> world XZ, thickness up)
const rig = new THREE.Group();
scene.add(rig);
let blade = null;
function buildBlade() {
  if (blade) { rig.remove(blade); blade.traverse(o => o.geometry && o.geometry.dispose()); }
  const YB = CFG.spicka * H, SET = THREE.MathUtils.degToRad(CFG.sranek);
  const { bodyEdge, tips } = splitAt(YB);
  blade = new THREE.Group();
  blade.rotation.x = -Math.PI / 2;
  blade.position.z = W / 2;            // centre the blade on the rig's origin
  const body = new THREE.Mesh(new THREE.ExtrudeGeometry(shapeOf(bodyEdge, true), extrude), paint);
  body.castShadow = body.receiveShadow = true;
  blade.add(body);
  tips.forEach((t, i) => {
    const pivot = new THREE.Group();
    pivot.position.set(0, YB, THICK / 2);
    pivot.rotation.x = (i % 2 ? -1 : 1) * SET;
    const m = new THREE.Mesh(new THREE.ExtrudeGeometry(shapeOf(t, false), extrude), steel);
    m.position.set(0, -YB, -THICK / 2);
    m.castShadow = m.receiveShadow = true;
    pivot.add(m); blade.add(pivot);
  });
  rig.add(blade);
}

// green fill under the teeth: lies just beneath the blade from the gullet line toward the viewer,
// so everything below the toothed edge is the same green as the bar under the photo
const ground = new THREE.Mesh(new THREE.PlaneGeometry(600, 400),
  new THREE.MeshBasicMaterial({ color: new THREE.Color('#1f2a1c'), toneMapped: false }));
ground.rotation.x = -Math.PI / 2;
ground.position.set(0, -0.09, W / 2 - H - 0.55 + 200);   // edge hidden under the blade body
rig.add(ground);

// etched marking, laid out like a blade maker's print: small line on top,
// big bold italic name (Title-case word + CAPS word), small description underneath
export const NAPISY = [
  { male: 'Wood-Mizer\u00ae',      velky: ['Double', 'HARD'],     popis: 'HIGH-ALLOY BANDSAW BLADES  \u00b7  10/30  \u00b7  1\u00bc\u2033 \u00d7 .042\u2033' },
  { male: 'United Chlum',        velky: ['Mobiln\u00ed', 'KATR.cz'], popis: 'Z\u00c1RUKA KVALITY  \u00b7  OD ROKU 1999' },
  { male: 'Zden\u011bk Novotn\u00fd', velky: ['Mobiln\u00ed', 'KATR'], popis: 'Z\u00c1RUKA KVALITY  \u00b7  OD ROKU 1999  \u00b7  SV\u011aTL\u00c1 NAD S\u00c1ZAVOU' },
  { male: 'Mobiln\u00ed katr',      velky: ['Kvalita', 'ZARU\u010cENA'], popis: 'NESPOKOJENOST = PO\u0158EZ ZDARMA  \u00b7  OD ROKU 1999' },
  { male: 'Zden\u011bk Novotn\u00fd', velky: ['Poctiv\u00fd', '\u0158EZ'],  popis: 'P\u0158ESN\u011a  \u00b7  NA M\u00cdRU  \u00b7  P\u0158\u00cdMO U V\u00c1S' },
  { male: 'Mobiln\u00ed katr',      velky: ['Novotn\u00fd', '1999'],    popis: 'PO\u0158EZ KULATINY  \u00b7  \u0160T\u011aPKA  \u00b7  ZPRACOV\u00c1N\u00cd D\u0158EVA' },
  { male: 'Zden\u011bk Novotn\u00fd', velky: ['P\u0159ijedeme', 'NA\u0158E\u017dEME'], popis: 'DOPRAVA STROJE ZDARMA  \u00b7  777 683 851' },
  { male: 'Mobiln\u00ed katr Novotn\u00fd', velky: ['\u0158e\u017eeme', 'S CITEM'], popis: 'Z\u00c1RUKA KVALITY  \u00b7  27 LET ZKU\u0160ENOST\u00cd' },
  { male: 'Zden\u011bk Novotn\u00fd', velky: ['Dobr\u00e9', 'D\u0158EVO'],  popis: 'Z VA\u0160\u00cd KULATINY  \u00b7  P\u0158ESN\u011a NA M\u00cdRU  \u00b7  OD ROKU 1999' },
];
function etchTexture(i) {
  const N = NAPISY[i] || NAPISY[1];
  const c = document.createElement('canvas');
  c.width = 2048; c.height = 420;
  const g = c.getContext('2d');
  const F = 'system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif';
  const burn = (t, x, y) => {            // engraved look: light lower-right edge, dark burnt fill
    g.fillStyle = 'rgba(255,190,140,0.55)'; g.fillText(t, x + 3, y + 3);
    g.fillStyle = 'rgba(40,14,2,0.92)';     g.fillText(t, x, y);
  };
  // big line first, auto-fitted to the canvas width
  let size = 230;
  const fit = () => {
    g.font = `italic 900 ${size}px ${F}`;
    return g.measureText(N.velky[0]).width + size * 0.06 + g.measureText(N.velky[1]).width;
  };
  while (fit() > 1990 && size > 120) size -= 6;
  const w0 = g.measureText(N.velky[0]).width;
  burn(N.velky[0], 20, 292);
  burn(N.velky[1], 20 + w0 + size * 0.06, 292);
  const bigW = fit();
  // small line on top, right-aligned over the big name (like the maker's name over the blade name)
  g.font = `italic 800 78px ${F}`;
  const sw = g.measureText(N.male).width;
  burn(N.male, Math.max(20, Math.min(20 + bigW - sw, 2028 - sw)), 92);
  // description underneath, shrunk if it is too long
  let ps = 56;
  do { g.font = `700 ${ps}px ${F}`; } while (g.measureText(N.popis).width > 2000 && (ps -= 2) > 30);
  burn(N.popis, 26, 382);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}
const etch = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 3.4 * 420 / 2048),
  new THREE.MeshStandardMaterial({ map: etchTexture(CFG.napis), transparent: true, roughness: 0.85, metalness: 0,
    polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, depthWrite: false }));
etch.rotation.x = -Math.PI / 2;
etch.receiveShadow = true;
rig.add(etch);

// lights
scene.add(new THREE.HemisphereLight(0xfff2e0, 0x1a2216, 0.55));
const key = new THREE.DirectionalLight(0xffffff, 2.0);
key.position.set(-3.5, 7, -7.5);
key.castShadow = true;
key.shadow.mapSize.set(2048, 2048);
Object.assign(key.shadow.camera, { left: -16, right: 16, top: 8, bottom: -8, near: 1, far: 40 });
key.shadow.bias = -0.0004; key.shadow.normalBias = 0.01;
scene.add(key);
const fill = new THREE.DirectionalLight(0xffe2c4, 0.6);
fill.position.set(5, 3, 6);
scene.add(fill);

const camera = new THREE.PerspectiveCamera(CFG.objektiv, 1, 0.1, 600);
const target = new THREE.Vector3(0, 0.05, 0);

function render() { renderer.render(scene, camera); }
export function layout() {
  const desk = innerWidth > 900;
  const hero = host.closest('.hero');
  // the canvas reaches EXTRA vw down over the green bar below the photo, so low teeth are never cut off
  // sub-pages can override height / position / overlap with data-vyska, data-posun, data-extra
  const VYSKA = host.dataset.vyska ? +host.dataset.vyska : CFG.vyska;
  const POSUN = host.dataset.posun ? +host.dataset.posun : CFG.posun;
  const EXTRA = host.dataset.extra ? +host.dataset.extra : (desk ? 10 : 6);
  host.style.height = desk ? (VYSKA + Math.max(0, POSUN) + EXTRA) + 'vw' : '';   // room above when lifted
  host.style.bottom = desk ? -EXTRA + 'vw' : '';
  if (hero) hero.style.setProperty('--text-posun', desk ? CFG.text + 'vw' : '0vw');
  const w = host.clientWidth, h = host.clientHeight;
  renderer.setSize(w, h, false);
  camera.fov = CFG.objektiv;
  camera.aspect = w / h;
  const ZUBY = host.dataset.zuby ? +host.dataset.zuby : CFG.zuby;   // sub-pages can show a smaller blade
  const teeth = w > 900 ? ZUBY : w > 600 ? ZUBY * 0.74 : ZUBY * 0.55;
  const fovH = 2 * Math.atan(Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2) * camera.aspect);
  const dist = (teeth * P / 2) / Math.tan(fovH / 2);
  const el = THREE.MathUtils.degToRad(CFG.pohled);
  camera.position.set(0, target.y + dist * Math.sin(el), target.z + dist * Math.cos(el));
  camera.up.set(0, 1, 0);
  camera.lookAt(target);
  // blade height: pan the camera along its own up-axis so the blade moves up/down on the page
  camera.updateMatrixWorld();
  const panVw = (desk ? (POSUN > 0 ? POSUN / 2 : POSUN) : POSUN * 0.5) + EXTRA / 2;  // canvas grew by half a lift and by EXTRA below
  const px = panVw * innerWidth / 100;          // vw -> px
  const unitsPerPx = 2 * camera.position.distanceTo(target) * Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2) / h;
  const up = new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld, 1);
  camera.position.addScaledVector(up, -px * unitsPerPx);
  camera.updateMatrixWorld();
  camera.updateProjectionMatrix();
  rig.rotation.set(0, THREE.MathUtils.degToRad(CFG.stocit), THREE.MathUtils.degToRad(CFG.naklon));
  // marking on the left part of the visible blade
  const s = Math.min(1, teeth / 7.5);
  etch.scale.setScalar(s);
  etch.position.set(-teeth / 2 + 0.35 + 1.7 * s, THICK + 0.007, W / 2 - (H + (W - H) * 0.5));
  render();
}
export function update(changes, rebuild) {
  Object.assign(CFG, changes);
  localStorage.setItem(KEY, JSON.stringify(CFG));
  if ('napis' in changes) { etch.material.map.dispose(); etch.material.map = etchTexture(CFG.napis); etch.material.needsUpdate = true; }
  if (rebuild) buildBlade();
  layout();
}
export function reset() {
  localStorage.removeItem(KEY);
  Object.assign(CFG, DEFAULTS);
  etch.material.map.dispose(); etch.material.map = etchTexture(CFG.napis); etch.material.needsUpdate = true;
  buildBlade(); layout();
}

buildBlade();
host.classList.add('ready');
addEventListener('resize', layout);
layout();
window.pila3d = { CFG, DEFAULTS, update, reset };
