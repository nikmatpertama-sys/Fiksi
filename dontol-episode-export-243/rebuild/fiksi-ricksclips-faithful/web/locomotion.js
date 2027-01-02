// locomotion.js — planted-foot gait + heading helpers for 2D cut-out characters in 3D space (motion foundation).
// Deterministic and frame-addressable: buildWalker() precomputes every frame at module load.
// Feet are planted at fixed world positions; while a foot is in stance its world position never changes
// (relF / relS are recomputed from the fixed plant and the current body + heading), so it cannot slide.
import { clamp } from './motion.js';

export const wrapDeg = (a) => { a = ((a + 180) % 360 + 360) % 360 - 180; return a; };
export const rad = (d) => d * Math.PI / 180;
const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const basisOf = (headingDeg) => { const th = rad(headingDeg); return { dir: [Math.sin(th), Math.cos(th)], side: [Math.cos(th), -Math.sin(th)] }; };

// bodyAt(f) -> { x, z, heading (deg: 0 = +z toward camera, 90 = +x screen right, 180 = away), camX, camZ }
export function buildWalker({ frames, bodyAt, s = 1, K = 0.002835, stepLen = 0.36, turnStepDeg = 26, liftH = 0.075, lat = 0.075, bobAmp = 0.022 }) {
  const U = K * s;                 // metres per rick unit for this actor
  const S = stepLen;               // metres per step
  const legRelS = [-lat, lat];     // character-space lateral offset of leg A / leg B (metres)
  const restF = [0.035, -0.035];
  const body = [];
  for (let f = 0; f < frames; f++) body.push(bodyAt(f));
  const legs = [0, 1].map(() => ({ plant: null, swing: null, swingPose: null }));
  {
    const b = body[0], { dir, side } = basisOf(b.heading);
    legs[0].plant = [b.x + side[0] * legRelS[0] + dir[0] * restF[0], b.z + side[1] * legRelS[0] + dir[1] * restF[0]];
    legs[1].plant = [b.x + side[0] * legRelS[1] + dir[0] * restF[1], b.z + side[1] * legRelS[1] + dir[1] * restF[1]];
  }
  const deltaAt = (b) => wrapDeg(b.heading - Math.atan2(b.camX - b.x, b.camZ - b.z) * 180 / Math.PI);
  let phase = 0;
  const stats = { slideMax: 0, slideEvents: 0, stanceFrames: 0, swingFrames: 0, steps: 0, frames };
  const prevStance = [true, true];
  const prevPlant = [legs[0].plant.slice(), legs[1].plant.slice()];
  const out = new Array(frames);
  for (let f = 0; f < frames; f++) {
    const b = body[f], bPrev = body[Math.max(0, f - 1)];
    const ds = f > 0 ? Math.hypot(b.x - bPrev.x, b.z - bPrev.z) : 0;
    const dhRaw = f > 0 ? wrapDeg(b.heading - bPrev.heading) : 0;
    const driveWalk = ds / (2 * S), driveTurn = Math.abs(rad(dhRaw)) / (2 * rad(turnStepDeg));
    let drive = driveWalk + driveTurn;
    const wWalk = drive > 1e-9 ? driveWalk / drive : 0;
    phase += drive;
    if (drive < 1e-5) {
      // body stopped: let a swinging foot land, but never start a new step (no marching on the spot)
      let rem = Infinity;
      for (let i = 0; i < 2; i++) { const fp = ((phase + i * 0.5) % 1 + 1) % 1; if (fp > 0.5001) rem = Math.min(rem, 1 - fp); }
      if (rem < Infinity) phase += Math.min(rem, 0.11);
    }
    const est = body[Math.min(frames - 1, f + 1)], eb = basisOf(est.heading);
    for (let i = 0; i < 2; i++) {
      const L = legs[i];
      const fp = ((phase + i * 0.5) % 1 + 1) % 1;
      const inSwing = fp > 0.5001;
      const walkTarget = [est.x + eb.dir[0] * (S * 0.5) + eb.side[0] * legRelS[i], est.z + eb.dir[1] * (S * 0.5) + eb.side[1] * legRelS[i]];
      const turnTarget = [est.x + eb.dir[0] * restF[i] + eb.side[0] * legRelS[i], est.z + eb.dir[1] * restF[i] + eb.side[1] * legRelS[i]];
      const target = [walkTarget[0] * wWalk + turnTarget[0] * (1 - wWalk), walkTarget[1] * wWalk + turnTarget[1] * (1 - wWalk)];
      if (inSwing && !L.swing) L.swing = { from: L.plant.slice(), to: target };
      else if (inSwing) L.swing.to = target;
      else if (L.swing) { L.plant = L.swing.to; L.swing = null; stats.steps++; }
      if (inSwing) {
        const u = (fp - 0.5) / 0.5, st = smooth(u), sw = L.swing;
        L.swingPose = [sw.from[0] + (sw.to[0] - sw.from[0]) * st, sw.from[1] + (sw.to[1] - sw.from[1]) * st, liftH * Math.sin(Math.PI * u)];
        stats.swingFrames++;
      } else {
        L.swingPose = null;
        stats.stanceFrames++;
        if (f > 0 && prevStance[i]) {
          const d = Math.hypot(L.plant[0] - prevPlant[i][0], L.plant[1] - prevPlant[i][1]);
          if (d > 1e-6) { stats.slideEvents++; stats.slideMax = Math.max(stats.slideMax, d); }
        }
        prevPlant[i] = L.plant.slice();
      }
      prevStance[i] = !inSwing;
    }
    const dlt = deltaAt(b), sgn = dlt < 0 ? -1 : 1;
    const sinA = Math.sin(rad(dlt)), cosA = Math.cos(rad(dlt));
    const { dir, side } = basisOf(b.heading);
    const localFoot = (i) => {
      const L = legs[i];
      const wx = L.swingPose ? L.swingPose[0] : L.plant[0], wz = L.swingPose ? L.swingPose[1] : L.plant[1], lift = L.swingPose ? L.swingPose[2] : 0;
      const rx = wx - b.x, rz = wz - b.z;
      const relF = rx * dir[0] + rz * dir[1], relS = rx * side[0] + rz * side[1];
      return { dx: (relF * sinA + relS * cosA) / U, lift: lift / U };
    };
    const bobU = bobAmp * (0.5 - 0.5 * Math.cos(4 * Math.PI * phase)) / U;
    out[f] = {
      L: localFoot(0), R: localFoot(1), phase: ((phase % 1) + 1) % 1,
      bob: bobU * clamp(drive * 30, 0, 1),
      swing: [-26 * Math.cos(2 * Math.PI * phase), 26 * Math.cos(2 * Math.PI * phase)],
      delta: dlt, sgn, drive, moving: ds > 1e-4 || Math.abs(dhRaw) > 0.05,
    };
  }
  return { frames: out, stats };
}

export const deltaToCam = (x, z, heading, camX, camZ) => wrapDeg(heading - Math.atan2(camX - x, camZ - z) * 180 / Math.PI);
