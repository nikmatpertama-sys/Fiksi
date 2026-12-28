// Our cast as lit flat sprites in the 3D world. Each frame every character asks for a drawing (a key + a draw call);
// the pool keeps one canvas per distinct drawing, so soldiers marching in step share canvases (7 head shapes x 4
// outfits). Characters are yaw-only billboards shaded by cardShade() (scene tint, bright floor, side gradient toward
// the sun, painted crescent in the drawing); standing ones get a soft multiply contact blob. Effects are unlit cards.
// Cards, effects and blobs live on the NOINK layer so the world ink pass never outlines their quads.
import * as THREE from "three";
import {
  Pen, bodyFront, bodySide, fxShadow, fxContact, layerPivots,
  Outfit, Expr, FrontOpts, SideOpts, DONTOL2_CAST, EXTRA2, EXTRA2_KID,
} from "./toon";
import { FPS, clamp01 } from "./story";
import { NOINK } from "./ink";
import { cardShade, blobMaterial, CARD_K } from "./cardshade";

// ---------------- canvas pool ----------------
type Entry = { cv: HTMLCanvasElement; tex: THREE.CanvasTexture; w: number; h: number };
export type Req = { key: string; w: number; h: number; k: number; draw: (p: Pen) => void; tex?: THREE.CanvasTexture };
const makeEntry = (w: number, h: number): Entry => {
  const cv = document.createElement("canvas");
  cv.width = w; cv.height = h;
  const tex = new THREE.CanvasTexture(cv);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  return { cv, tex, w, h };
};
export class Pool {
  private live = new Map<string, Entry>();
  private free: Entry[] = [];
  private reqs: Req[] = [];
  req(key: string, w: number, h: number, k: number, draw: (p: Pen) => void) {
    const r: Req = { key: `${w}x${h}|${key}`, w, h, k, draw };
    this.reqs.push(r);
    return r;
  }
  flush() {
    const want = new Map<string, Req[]>();
    for (const r of this.reqs) { const l = want.get(r.key); if (l) l.push(r); else want.set(r.key, [r]); }
    for (const [key, e] of this.live) if (!want.has(key)) { this.live.delete(key); this.free.push(e); }
    for (const [key, rs] of want) {
      let e = this.live.get(key);
      if (!e) {
        const r = rs[0], i = this.free.findIndex((x) => x.w === r.w && x.h === r.h);
        e = i >= 0 ? this.free.splice(i, 1)[0] : makeEntry(r.w, r.h);
        const g = e.cv.getContext("2d")!;
        g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, e.w, e.h); g.setTransform(r.k, 0, 0, r.k, 0, 0);
        r.draw(new Pen(g));
        e.tex.needsUpdate = true;
        this.live.set(key, e);
      }
      for (const r of rs) r.tex = e.tex;
    }
    this.reqs = [];
  }
}

// ---------------- sprite meshes ----------------
const blank = (() => { const c = document.createElement("canvas"); c.width = c.height = 2; return new THREE.CanvasTexture(c); })();
export const SU = 0.00216; // metres per design unit: 1000 units = 2.16 m
export const SU_SWING = 2.3 / 1830; // swing canvas: rope of 1830 units = 2.3 m
const BODY = (() => { const g = new THREE.PlaneGeometry(600 * SU, 1000 * SU); g.translate(0, (975 - 500) * SU, 0); return g; })();
const CARD = new THREE.PlaneGeometry(1, 1);
/** world roots that hold actors (to find the scene's sun when world.ts does not pass it) */
const ROOTS = new Set<THREE.Object3D>();

/** lit flat character: cardShade() material, receives shadows (dims to the bright floor only), casts its silhouette
 *  when world.ts says so (golden). Drawn after the contact blobs (renderOrder 1). */
type LayerName = "legs" | "arms" | "head" | "hair" | "face";
type LayerMesh = { name: LayerName; mesh: THREE.Mesh; mat: THREE.MeshLambertMaterial; dmat: THREE.MeshDepthMaterial };
export type LayerBundle = { base: THREE.CanvasTexture; layers: Partial<Record<"legs" | "arms" | "head" | "hair" | "face", THREE.CanvasTexture>> };
/** v17 layered 2.5D character: the torso is the host card (positioned by world.ts); legs, arms, head,
 *  hair and face are separate planes with their own textures and pivots (chin / shoulder / hip) so
 *  parts can move with parallax and small rotations instead of one flat card. Still billboard
 *  cutouts, NOT a 3D skeleton rig. */
export class Actor {
  mesh: THREE.Mesh; mat: THREE.MeshLambertMaterial; dmat: THREE.MeshDepthMaterial; r: Req | null = null;
  layers: LayerMesh[] = [];
  constructor(parent: THREE.Object3D, geo: THREE.BufferGeometry = BODY) {
    this.mat = cardShade(new THREE.MeshLambertMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide }));
    this.mat.alphaToCoverage = false; // A2C + MSAA left 1 px sky-depth seams on blurred far cards (POST)
    this.dmat = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.customDepthMaterial = this.dmat;
    // rim width is in output pixels: tell the card shader the render height (1920 = 1080 x 1920 frame)
    this.mesh.onBeforeRender = (r) => { const rt = r.getRenderTarget(); CARD_K.uPx.value = (rt ? rt.height : r.domElement.height) / 1920; };
    this.mesh.castShadow = false; this.mesh.receiveShadow = true; this.mesh.visible = false;
    this.mesh.rotation.order = "YXZ"; this.mesh.renderOrder = 1; this.mesh.layers.set(NOINK);
    parent.add(this.mesh);
    ROOTS.add(parent);
  }
  bind() { const t = this.r?.tex; if (t) { this.mat.map = t; this.dmat.map = t; } }
  /** build the five child layer planes once (front-view characters only) */
  initLayers(o: Outfit, mode: FrontOpts["mode"], seed: number) {
    const piv = layerPivots(o, mode, seed);
    const DEFS: { name: LayerName; pivot: [number, number]; z: number }[] = [
      { name: "legs", pivot: piv.legs, z: -0.004 },
      { name: "arms", pivot: piv.torso, z: 0.002 },
      { name: "head", pivot: piv.head, z: 0.004 },
      { name: "hair", pivot: piv.hair, z: 0.005 },
      { name: "face", pivot: piv.face, z: 0.006 },
    ];
    for (const d of DEFS) {
      const px = (d.pivot[0] - 300) * SU, py = (975 - d.pivot[1]) * SU;
      const geo = BODY.clone().translate(-px, -py, 0);
      const mat = cardShade(new THREE.MeshLambertMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide }));
      mat.alphaToCoverage = false;
      const dmat = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
      const m = new THREE.Mesh(geo, mat);
      m.customDepthMaterial = dmat;
      m.onBeforeRender = (r) => { const rt = r.getRenderTarget(); CARD_K.uPx.value = (rt ? rt.height : r.domElement.height) / 1920; };
      m.castShadow = false; m.receiveShadow = true; m.visible = false;
      m.renderOrder = 1; m.layers.set(NOINK);
      m.position.set(px, py, d.z); m.userData.layerName = d.name;
      this.mesh.add(m);
      this.layers.push({ name: d.name, mesh: m, mat, dmat });
    }
  }
  /** bind a texture bundle (layered) or a single texture (side view / fallback) */
  applyTex(t: THREE.Texture | LayerBundle) {
    const b = t as LayerBundle;
    if (b && (b as LayerBundle).base) {
      this.mat.map = b.base; this.dmat.map = b.base;
      for (const L of this.layers) {
        const lt = b.layers[L.name];
        L.mesh.visible = !!lt;
        if (lt) { L.mat.map = lt; L.dmat.map = lt; }
      }
    } else {
      this.mat.map = t as THREE.Texture; this.dmat.map = t as THREE.Texture;
      for (const L of this.layers) L.mesh.visible = false;
    }
    this.mat.needsUpdate = true; this.dmat.needsUpdate = true;
  }
  /** small per-frame layered motion: parallax breathing, walk sway, head bob. Geometry pivots do the rest. */
  layerPose(p: { t: number; phase: number; walk: boolean; energy: number; speaking: boolean; ph: number; react: number }) {
    if (!this.layers.length) return;
    const step = p.phase * Math.PI * 2;
    for (const L of this.layers) {
      let rz = 0;
      if (L.name === "legs") rz = p.walk ? -Math.sin(step) * 0.045 : 0;
      else if (L.name === "arms") rz = (p.walk ? Math.sin(step) * 0.075 : 0) + Math.sin(p.t * 1.6 + p.ph) * 0.012 * (1 + p.energy);
      else if (L.name === "head") rz = Math.sin(p.t * 1.4 + p.ph) * 0.012 + (p.speaking ? Math.sin(p.t * 5.2 + p.ph) * 0.015 * p.energy : p.react * 0.02);
      else if (L.name === "hair" || L.name === "face") rz = Math.sin(p.t * 1.4 + p.ph) * 0.012 + (p.speaking ? Math.sin(p.t * 5.2 + p.ph) * 0.015 * p.energy : p.react * 0.02);
      L.mesh.rotation.z = rz;
    }
  }
}
/** unlit effect card: hard cut-out (ink drawings), soft see-through (dust, mist) or a multiply ground blob */
export class Fx {
  mesh: THREE.Mesh; mat: THREE.MeshBasicMaterial; soft: THREE.MeshBasicMaterial; blob: THREE.MeshBasicMaterial; r: Req | null = null;
  constructor(parent: THREE.Object3D) {
    this.mat = new THREE.MeshBasicMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.mat.alphaToCoverage = false; // A2C + MSAA left 1 px sky-depth seams on blurred far cards (POST)
    this.soft = new THREE.MeshBasicMaterial({ map: blank, transparent: true, depthWrite: false, side: THREE.DoubleSide });
    this.blob = blobMaterial(blank);
    this.mesh = new THREE.Mesh(CARD, this.mat);
    this.mesh.visible = false; this.mesh.layers.set(NOINK);
    parent.add(this.mesh);
  }
  use(soft: boolean) { this.mesh.material = soft ? this.soft : this.mat; }
  bind() {
    const t = this.r?.tex;
    if (!t) return;
    if (this.r!.key.includes("|blob|")) {
      // no mipmaps: at grazing views the mip chain averages the blob with its white surround and it fades out
      if (t.generateMipmaps) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.needsUpdate = true; }
      this.blob.map = t; this.mesh.material = this.blob; this.mesh.renderOrder = 0.5;
    }
    else { this.mat.map = t; this.soft.map = t; this.mesh.renderOrder = 0; }
  }
}

// ---------------- placements ----------------
export type Place = {
  key: string; draw: (p: Pen) => void; x: number; y: number; z: number;
  scale?: number; mirror?: boolean; yaw?: number; geo?: "body" | "swing"; roll?: number; size?: [number, number, number];
};
export type FxPlace = { key: string; cw: number; ch: number; draw: (p: Pen) => void; x: number; y: number; z: number; w: number; h: number; flat?: boolean; rot?: number; soft?: boolean; who?: string };
/** sun = world direction TOWARD the sun (optional: when absent the scene's shadow-casting light is used) */
export type CamInfo = { pos: THREE.Vector3; right: THREE.Vector3; sun?: THREE.Vector3 };

const hh = (i: number, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
const q = (v: number, n = 120) => Math.round(v * n) / n;
/** head-shape seed: 7 shapes, so marching soldiers in step still share canvases */
const seedOf = (i: number) => ((i * 5 + 3) % 7) + 1;
/** drawing resolution by distance: [canvas w, h, scale from the 600 x 1000 design]; sized for the 1440 x 2560 final */
const tier = (d: number): [number, number, number] =>
  d < 3.2 ? [1800, 3000, 3.0] : d < 6.5 ? [1080, 1800, 1.8] : d < 16 ? [480, 800, 0.8] : [240, 400, 0.4];

// ---------------- light ----------------
const SUN = new THREE.Vector3(0.5, 0.75, -0.4).normalize();
const tmp = new THREE.Vector3();
let LNAME: "day" | "golden" = "day";
const sunOf = (root: THREE.Object3D) => {
  let s: THREE.DirectionalLight | null = null;
  root.traverse((o) => { if (!s && o instanceof THREE.DirectionalLight && o.castShadow) s = o; });
  return s as THREE.DirectionalLight | null;
};
/** the sun of the world that is calling: the attached root whose sun target sits on this camera's view axis */
const findSun = (cam: CamInfo, out: THREE.Vector3) => {
  if (cam.sun) return out.copy(cam.sun).normalize();
  let best: THREE.DirectionalLight | null = null, err = Infinity;
  for (const r of ROOTS) {
    if (!r.parent) continue;
    const s = sunOf(r);
    if (!s) continue;
    const d = tmp.copy(s.target.position).sub(cam.pos), e = Math.abs(d.dot(cam.right)) / (d.length() || 1);
    if (e < err) { err = e; best = s; }
  }
  return best ? out.copy(best.position).sub(best.target.position).normalize() : out;
};
/** canvas angle the sun comes FROM on an upright card facing the camera, in 45-degree steps (small texture cache) */
const light2D = (cam: CamInfo, mirror: boolean) => {
  const sx = SUN.dot(cam.right) * (mirror ? -1 : 1), sy = -SUN.y;
  return Math.round(Math.atan2(sy, sx) / (Math.PI / 4)) * (Math.PI / 4);
};

/** front / side view and mirroring for someone at (x, z) walking along (dx, dz); fs = foreshortening of the walk */
const viewOf = (cam: CamInfo, x: number, z: number, dx: number, dz: number) => {
  const tx = cam.pos.x - x, tz = cam.pos.z - z, tl = Math.hypot(tx, tz) || 1;
  const c = (tx * dx + tz * dz) / tl;
  return { side: c < 0.57, mirror: dx * cam.right.x + dz * cam.right.z < 0, fs: Math.round(Math.sqrt(Math.max(0, 1 - c * c)) * 20) / 20 };
};

// ---------------- life: blinks and reaction timing ----------------
/** reference expression and action changes land 0-3 f before the word onset */
const LEAD = 2 / FPS;
/** eyelid 0 open .. 1 shut. Reference: gaps 0.5-2.3 s, 4-frame blink half / shut / shut / half, plus a blink across
 *  every expression swap (the shut frames hide the swap) */
const LID = [0.5, 1, 1, 0.5];
const lidAt = (t: number, i: number, swaps: number[] = []) => {
  const f = Math.round(t * FPS);
  for (const ts of swaps) { const k = f - Math.round((ts - LEAD) * FPS) + 1; if (k >= 0 && k < 4) return LID[k]; }
  let s = Math.round(-60 * hh(i, 9));
  for (let n = 0; s <= f && n < 400; n++) {
    const k = f - s;
    if (k >= 0 && k < 4) return LID[k];
    s += Math.round(15 + 54 * hh(i * 31 + n, 13)); // next blink 0.5-2.3 s later
  }
  return 0;
};
const fkey = (o: object) => JSON.stringify(o, (_k, v) => (typeof v === "number" ? q(v) : v));

type Who = { i: number; o: Outfit; okey: string; seed?: number };
/** one character drawing in the 600 x 1000 design space, sized by distance, lit from the scene's sun */
const person = (cam: CamInfo, who: Who, x: number, y: number, z: number, view: { side: boolean; mirror: boolean }, fo: FrontOpts, so: SideOpts, scale = 1): Place & { tierKey: string } => {
  const d = cam.pos.distanceTo(tmp.set(x, y + 1.2, z)) / scale;
  const [w, h, k] = tier(d);
  const mirror = view.side && view.mirror, light = light2D(cam, mirror), seed = who.seed ?? seedOf(who.i);
  const f2: FrontOpts = { ...fo, light, seed }, s2: SideOpts = { ...so, light, seed };
  const key = view.side ? `S|${who.okey}|${fkey(s2)}` : `F|${who.okey}|${fkey(f2)}`;
  return {
    key, x, y, z, scale, mirror, tierKey: `${w}`,
    draw: (p) => (view.side ? bodySide(p, who.o, s2) : bodyFront(p, who.o, f2)),
    size: [w, h, k],
  };
};

/** ground shadow under a standing / sitting card (review rounds 2-4), multiply, blue-violet: a TIGHT contact pool right under
 *  the feet (~.5 on screen at the core) so nobody floats, plus by day (cards cast no real shadow) a lighter soft tail
 *  stretched AWAY from the sun, length ~1.6 m / tan(sun elevation), capped. Golden: world.ts casts real card shadows. */
export type Stage = { places: Place[]; fx: FxPlace[] };
const CONTACT: Record<"day" | "golden", [number, number, number]> = { day: [0.2, 0.21, 0.33], golden: [0.24, 0.2, 0.33] };
const TAIL: [number, number, number] = [0.42, 0.44, 0.62];
const toSrgb = (v: number) => { const c = clamp01(v); return c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055; };
const hexOf = (c: [number, number, number], k: number) => "#" + c.map((v) => Math.round(255 * toSrgb(1 - (1 - v) * k)).toString(16).padStart(2, "0")).join("");
const blob = (out: Stage, x: number, y: number, z: number, sc = 1, k = 1, who = "") => {
  const hl = Math.hypot(SUN.x, SUN.z) || 1, ox = -SUN.x / hl, oz = -SUN.z / hl, rot = Math.atan2(-ox, -oz);
  {
    const el = Math.asin(Math.min(0.99, Math.max(0.1, SUN.y)));
    const len = Math.min(LNAME === "day" ? 2.4 : 1.5, Math.max(0.5, 1.6 / Math.tan(el))) * sc, h = len + 0.55 * sc, c = 0.3 * h; // feet at v = .2 of the card
    const tc = hexOf(TAIL, k);
    out.fx.push({ key: `blob|shadow|${tc}`, cw: 128, ch: 256, draw: (p) => fxShadow(p, tc), x: x + ox * c, y: y + 0.018, z: z + oz * c,
      w: 0.5 * sc, h: h * 0.5, flat: true, rot, who } as FxPlace);
  }
  const cc = hexOf(CONTACT[LNAME], k);
  out.fx.push({ key: `blob|contact|${cc}`, cw: 128, ch: 128, draw: (p) => fxContact(p, cc), x: x + ox * 0.03 * sc, y: y + 0.022, z: z + oz * 0.03 * sc,
    w: 0.48 * sc, h: 0.36 * sc, flat: true, rot, who } as FxPlace);
};

// ---------------- Dontol2 placement (Tahap 2-3 stills + Tahap 5 nanti) ----------------
// Skala per karakter dikalibrasi lawan pintu 2,1 m di toon.ts DONTOL2_CAST (Gate3 v2).
export type CharSpec = {
  who: string;            // nama DONTOL2_CAST, atau "extra:<v>" / "extraKid:<v>"
  x: number; y?: number; z: number;
  expr?: Expr; facing?: -1 | 0 | 1; look?: number; headTilt?: number; tilt?: number;
  mode?: FrontOpts["mode"]; pose?: FrontOpts["pose"]; phase?: number;
  side?: boolean; mirror?: boolean; sideMode?: SideOpts["mode"]; sidePose?: number;
  hand?: [number, number]; blob?: boolean;
  /** target tangan ink-dot [dx, tinggi di atas sole] satuan desain (toon handR/handL) */
  handR?: [number, number]; handL?: [number, number];
  hideArmR?: boolean; hideArmL?: boolean;
};
const resolve = (who: string): { o: Outfit; seed: number; scale: number; key: string } => {
  if (who.startsWith("extraKid:")) { const v = +who.slice(9); return { o: EXTRA2_KID(v), seed: 101 + v * 7, scale: 0.72, key: who }; }
  if (who.startsWith("extra:")) { const v = +who.slice(6); return { o: EXTRA2(v), seed: 103 + v * 7, scale: 1, key: who }; }
  const c = DONTOL2_CAST.find((e) => e.name === who);
  if (!c) throw new Error("cast tidak dikenal: " + who);
  return { o: c.o, seed: c.seed, scale: c.scale, key: c.name };
};
/** pasang karakter kartu billboard menghadap kamera + blob kontak; kembalikan aktornya */
export const placeChars = (root: THREE.Object3D, specs: CharSpec[], camPos: THREE.Vector3, lightName: "day" | "golden" = "day"): Actor[] => {
  LNAME = lightName;
  const pool = new Pool();
  const actors: Actor[] = [];
  const fxStage: Stage = { places: [], fx: [] };
  for (const sp of specs) {
    const c = resolve(sp.who);
    const y = sp.y ?? 0;
    const a = new Actor(root);
    const fo: FrontOpts = { mode: sp.mode ?? "stand", phase: sp.phase ?? 0, expr: sp.expr ?? "neutral", facing: sp.facing ?? 0,
      look: sp.look ?? 0, pose: sp.pose, tilt: sp.tilt ?? 0, headTilt: sp.headTilt ?? 0, seed: c.seed,
      handR: sp.handR, handL: sp.handL, hideArmR: sp.hideArmR, hideArmL: sp.hideArmL };
    const so: SideOpts = { mode: sp.sideMode ?? (sp.mode === "stroll" || sp.mode === "march" ? "march" : "stand"),
      phase: sp.phase ?? 0, expr: sp.expr ?? "neutral", pose: sp.sidePose ?? 0, hand: sp.hand, seed: c.seed };
    // v17 layered 2.5D: front-view actors get separate leg/arm/head/hair/face planes.
    const layered = !sp.side;
    if (layered) a.initLayers(c.o, sp.mode ?? "stand", c.seed);
    const LP_K = 0.7, LP_W = 420, LP_H = 700; // layer atlas resolution (design 600x1000)
    type Bundle = { base: THREE.CanvasTexture; layers: Partial<Record<LayerName, THREE.CanvasTexture>> };
    const disposeBundle = (b: Bundle) => { b.base.dispose(); for (const k of Object.keys(b.layers) as LayerName[]) b.layers[k]?.dispose(); };
    const bundleFor = (cache: Record<string, unknown>, key: string, foX: FrontOpts): Bundle => {
      if (!cache[key]) {
        const keys = Object.keys(cache);
        if (keys.length >= 20) { // bound GPU memory per actor (chunk workers render 225 frames)
          for (const old of keys.slice(0, 6)) { disposeBundle(cache[old] as Bundle); delete cache[old]; }
        }
        const parts: Record<string, FrontOpts["parts"]> = {
          torso: { legs: false, torso: true, arms: false, head: false, hair: false, face: false },
          legs: { legs: true, torso: false, arms: false, head: false, hair: false, face: false },
          arms: { legs: false, torso: false, arms: true, head: false, hair: false, face: false },
          head: { legs: false, torso: false, arms: false, head: true, hair: false, face: false },
          hair: { legs: false, torso: false, arms: false, head: false, hair: true, face: false },
          face: { legs: false, torso: false, arms: false, head: false, hair: false, face: true },
        };
        const mk = (part: string): THREE.CanvasTexture => {
          const cv = document.createElement("canvas"); cv.width = LP_W; cv.height = LP_H;
          const g = cv.getContext("2d")!; g.setTransform(LP_K, 0, 0, LP_K, 0, 0);
          bodyFront(new Pen(g), c.o, { ...foX, parts: parts[part] });
          const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
          return tex;
        };
        const b: Bundle = { base: mk("torso"), layers: {} };
        for (const part of ["legs", "arms", "head", "hair", "face"] as const) b.layers[part] = mk(part);
        cache[key] = b;
      }
      return cache[key] as Bundle;
    };
    a.mesh.userData.applyTex = (t: THREE.Texture | LayerBundle) => a.applyTex(t);
    a.mesh.userData.layerPose = (p: { t: number; phase: number; walk: boolean; energy: number; speaking: boolean; ph: number; react: number }) => a.layerPose(p);
    a.r = pool.req(`${c.key}|${sp.side ? "S" : "F"}|${JSON.stringify(sp.side ? so : fo)}`, 720, 1200, 1.2,
      (pen: Pen) => (sp.side ? bodySide(pen, c.o, so) : bodyFront(pen, c.o, fo)));
    // Tahap 5: identitas + varian mulut terbuka untuk sinkron kata
    a.mesh.userData.who = sp.who;
    a.mesh.userData.mouthTex = (open: boolean) => {
      const cache = (a.mesh.userData._mt ??= {}) as Record<string, THREE.CanvasTexture>;
      const k = open ? "open" : "closed";
      if (layered) return bundleFor(cache as Record<string, unknown>, k, { ...fo, mouthOpen: open });
      if (!cache[k]) {
        const cv = document.createElement("canvas"); cv.width = 720; cv.height = 1200;
        const g = cv.getContext("2d")!; g.setTransform(1.2, 0, 0, 1.2, 0, 0);
        const pen = new Pen(g);
        if (sp.side) bodySide(pen, c.o, { ...so, mouthOpen: open }); else bodyFront(pen, c.o, { ...fo, mouthOpen: open });
        const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
        cache[k] = tex;
      }
      return cache[k];
    };
    // v18: profil samping (bodySide) untuk aktor front-view yang menoleh
    // atau berjalan menyamping. Kartu tidak lagi diputar miring sampai
    // memipih; gambar profil sungguhan yang ditukar (mirror via scale.x).
    const sideCache = (a.mesh.userData._sc ??= {}) as Record<string, THREE.CanvasTexture>;
    const sideTex = (mode: SideOpts["mode"], phase: number, expr: string, open: boolean, pose: number, hand?: [number, number], blinkV = 0): THREE.CanvasTexture => {
      const qp = ((Math.round(phase * 16) % 16) + 16) % 16 / 16;
      const k = `${mode}|${qp}|${expr}|${open ? 1 : 0}|${pose}|${hand ? hand.join(",") : ""}|${blinkV}`;
      if (!sideCache[k]) {
        if (Object.keys(sideCache).length >= 36) {
          for (const key of Object.keys(sideCache)) { sideCache[key].dispose(); delete sideCache[key]; }
        }
        const cv = document.createElement("canvas"); cv.width = 420; cv.height = 700;
        const g = cv.getContext("2d")!; g.setTransform(0.7, 0, 0, 0.7, 0, 0);
        bodySide(new Pen(g), c.o, { mode, phase: qp, expr: expr as Expr, mouthOpen: open, pose, hand, seed: c.seed, blink: blinkV });
        const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
        sideCache[k] = tex;
      }
      return sideCache[k];
    };
    a.mesh.userData.profileTex = (mode: SideOpts["mode"], phase: number, expr: string, open: boolean, pose: number, blinkV = 0) =>
      sideTex(mode, phase, expr, open, pose, undefined, blinkV);
    // Tahap 5 anim-v3: varian tekstur walk cycle per phase (kuantisasi 1/16
    // siklus, cache per tokoh): front stroll / side march rig CAS yang ada,
    // ekspresi + tangan pegangan dipertahankan sesuai hand mode, mulut sinkron.
    a.mesh.userData.walkTex = (phase: number, dir: number, open: boolean, hand: string, sideMode?: string) => {
      const cache = (a.mesh.userData._wt ??= {}) as Record<string, THREE.CanvasTexture>;
      const q = ((Math.round(phase * 16) % 16) + 16) % 16;
      const k = `${q}|${dir}|${open ? 1 : 0}|${hand}|${sideMode ?? ""}`;
      if (layered) {
        // v18: jalan menyamping / naik motor memakai profil march/ride
        if (sideMode) return sideTex(sideMode as SideOpts["mode"], q / 16, fo.expr ?? "neutral", open, sideMode === "ride" ? 0.7 : 0.5);
        const fo2: FrontOpts = { ...fo, mode: "stroll", phase: q / 16, facing: (dir < 0 ? -1 : 1) as -1 | 1,
          pose: hand === "down" ? undefined : fo.pose, mouthOpen: open };
        if (hand === "down") { delete fo2.handL; delete fo2.handR; }
        if (hand === "pocket") { fo2.handR = [58, 448]; delete fo2.handL; }
        if (hand === "keepL") delete fo2.handR;
        if (hand === "keepR") delete fo2.handL;
        return bundleFor(cache as Record<string, unknown>, k, fo2);
      }
      if (!cache[k]) {
        const cv = document.createElement("canvas"); cv.width = 720; cv.height = 1200;
        const g = cv.getContext("2d")!; g.setTransform(1.2, 0, 0, 1.2, 0, 0);
        const pen = new Pen(g);
        if (sp.side) {
          // v8: ride hanya saat walk ride; jalan kaki aktor side = march
          // (sebelumnya Dontol tetap pose duduk motor saat masuk rumah).
          bodySide(pen, c.o, { ...so, mode: hand === "ride" ? "ride" : "march", phase: q / 16, mouthOpen: open });
        } else {
          const fo2: FrontOpts = { ...fo, mode: "stroll", phase: q / 16, facing: (dir < 0 ? -1 : 1) as -1 | 1,
            pose: hand === "down" ? undefined : fo.pose, mouthOpen: open };
          if (hand === "down") { delete fo2.handL; delete fo2.handR; }
          if (hand === "pocket") { fo2.handR = [58, 448]; delete fo2.handL; } // v9: tangan kanan menekan buku masuk saku dada sambil jalan
          if (hand === "keepL") delete fo2.handR;
          if (hand === "keepR") delete fo2.handL;
          bodyFront(pen, c.o, fo2);
        }
        const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
        cache[k] = tex;
      }
      return cache[k];
    };
    // Animatic v5: tekstur pose dinamis per frame dari motion primitive
    // action-events.json (tangan/ekspresi/facing/headTilt/mode duduk-berdiri).
    // Override digabung ke FrontOpts base builder; cache per kombinasi
    // terkuantisasi supaya render chunk deterministik dan tidak meledak.
    a.mesh.userData.baseSpec = { x: sp.x, y, z: sp.z, mode: sp.mode ?? "stand",
      expr: sp.expr ?? "neutral", facing: sp.facing ?? 0, headTilt: sp.headTilt ?? 0,
      handL: sp.handL, handR: sp.handR };
    a.mesh.userData.poseTex = (ov: Partial<FrontOpts>) => {
      const cache = (a.mesh.userData._pt ??= {}) as Record<string, THREE.CanvasTexture>;
      const k = JSON.stringify(ov);
      if (layered) return bundleFor(cache as Record<string, unknown>, k, { ...fo, ...ov } as FrontOpts);
      if (!cache[k]) {
        if (Object.keys(cache).length > 240) { // batasi memori tekstur per aktor
          for (const key of Object.keys(cache)) { cache[key].dispose(); delete cache[key]; }
        }
        const cv = document.createElement("canvas"); cv.width = 720; cv.height = 1200;
        const g = cv.getContext("2d")!; g.setTransform(1.2, 0, 0, 1.2, 0, 0);
        const pen = new Pen(g);
        if (sp.side) bodySide(pen, c.o, { ...so, expr: ov.expr ?? so.expr, mouthOpen: ov.mouthOpen,
          mode: ((ov.mode as string) === "stand" || (ov.mode as string) === "march" || (ov.mode as string) === "ride" ? ov.mode : so.mode) as SideOpts["mode"] });
        else bodyFront(pen, c.o, { ...fo, ...ov });
        const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
        cache[k] = tex;
      }
      return cache[k];
    };
    a.mesh.userData.charScale = c.scale;
    a.mesh.userData.isSide = !!sp.side;
    a.mesh.position.set(sp.x, y, sp.z);
    a.mesh.scale.set(sp.mirror ? -c.scale : c.scale, c.scale, c.scale);
    a.mesh.rotation.y = Math.atan2(camPos.x - sp.x, camPos.z - sp.z);
    a.mesh.visible = true;
    actors.push(a);
    if (sp.blob !== false) blob(fxStage, sp.x, Math.max(0, y), sp.z, c.scale, 0.6, sp.who);
  }
  pool.flush();
  actors.forEach((a) => a.bind());
  for (const f of fxStage.fx) {
    const fx = new Fx(root);
    fx.r = pool.req(f.key, f.cw, f.ch, 1, f.draw);
    if (f.who) fx.mesh.userData.blobFor = f.who;
    fx.mesh.position.set(f.x, f.y, f.z);
    fx.mesh.scale.set(f.w, f.h, 1);
    if (f.flat) { fx.mesh.rotation.x = -Math.PI / 2; fx.mesh.rotation.z = f.rot ?? 0; }
    fx.mesh.visible = true;
    pool.flush(); fx.bind();
  }
  return actors;
};
export { FPS };

/** kamera still aktif: titik tangan harus mengikuti yaw billboard kartu
 *  (Gate3-v4: handWorld sumbu-x dunia membuat item melayang di samping tangan
 *  pada kamera miring). World.update memasangnya sebelum builder jalan. */
let HAND_CAM: [number, number, number] = [0, 1.6, 4];
export const setHandCam = (cam: [number, number, number]) => { HAND_CAM = cam; };
export const handCamPos = (): [number, number, number] => HAND_CAM;
export const handYaw = (x: number, z: number) => Math.atan2(HAND_CAM[0] - x, HAND_CAM[2] - z);
/** posisi dunia titik tangan ink-dot: dx/tinggi satuan desain -> meter (SU x scale karakter),
 *  diputar yaw billboard yang sama dengan kartu + 5 cm ke arah kamera (di depan kartu).
 *  Item ambil/pakai dipasang di sini supaya kontak tangan terbaca, bukan melayang. */
export const handWorld = (who: string, x: number, y: number, z: number, hd: [number, number]): [number, number, number] => {
  const c = resolve(who);
  const yaw = handYaw(x, z), dxm = hd[0] * SU * c.scale;
  return [
    x + dxm * Math.cos(yaw) + Math.sin(yaw) * 0.05,
    y + hd[1] * SU * c.scale,
    z - dxm * Math.sin(yaw) + Math.cos(yaw) * 0.05,
  ];
};
export const scaleOf = (who: string) => resolve(who).scale;
