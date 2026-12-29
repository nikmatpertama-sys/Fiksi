#!/usr/bin/env python3
"""Audit v18 (camera movement, transitions, walk/motor, facing, prop risk) from the data.
Compares the v17 camera policy (all 249 camDist actions) with the v18 policy (only
actions that carry visual information), lists location/time cuts with their dip, walk
actions with their view profile, and every turn/gaze action with its view mode.
"""
import json, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = json.loads((ROOT / "episode/animation/action-events.json").read_text())["actions"]
SS = json.loads((ROOT / "episode/animation/scene-sequence.json").read_text())
QCV17 = json.loads((ROOT / "episode/qc/collision-grip-audit-v17.json").read_text())


def info_cam(m):
    return (m.get("prim") in ("camera", "establishing") or bool(m.get("camAlt")) or bool(m.get("gripDots"))
            or any(m.get(k) for k in ("handToLProp", "handToRProp", "handToLTo", "handToRTo", "handToLFrom", "handToRFrom"))
            or bool(m.get("propTo")))


cam_all = [a for a in A if (a.get("motion") or {}).get("camDist")]
cam_v18 = [a for a in A if (a.get("motion") or {}).get("camDist") and info_cam(a["motion"])]
segs_all = sum(len(a["motion"].get("camAlt") or [1]) for a in cam_all)
segs_v18 = sum(len(a["motion"].get("camAlt") or [1]) for a in cam_v18)

# still changes and location groups (LOC from anim.ts, extracted)
import re
anim = (ROOT / "remotion-project/src/videos/dontol2/anim.ts").read_text()
m = re.search(r"export const LOC:Record<number,string>=\{(.*?)\};", anim)
LOC = {int(k): v for k, v in re.findall(r'"(\d+)": "([^"]+)"', m.group(1))}
still_scenes = {}
st = (ROOT / "remotion-project/src/videos/dontol2/story.ts").read_text()
for mm in re.finditer(r'\{ id: (\d+), scene: "([^"]+)"', st):
    still_scenes[int(mm.group(1))] = mm.group(2)

cuts = []
for sc in SS["scenes"]:
    segs = sc["still_segments"]
    for i in range(1, len(segs)):
        a, b = segs[i - 1], segs[i]
        ida, idb = a["still_id"], b["still_id"]
        loca, locb = LOC.get(ida, still_scenes.get(ida)), LOC.get(idb, still_scenes.get(idb))
        cuts.append({"scene": sc["id"], "frame": b["start_frame"], "from_still": ida, "to_still": idb,
                     "from_scene": still_scenes.get(ida), "to_scene": still_scenes.get(idb),
                     "from_loc": loca, "to_loc": locb,
                     "dip_v18": (loca != locb) or (still_scenes.get(ida) != still_scenes.get(idb))})
# scene-boundary still change (new scene starts with different still)
for i in range(1, len(SS["scenes"])):
    s0, s1 = SS["scenes"][i - 1], SS["scenes"][i]
    ida, idb = s0["still_segments"][-1]["still_id"], s1["still_segments"][0]["still_id"]
    if ida == idb:
        continue
    if any(c["frame"] == s1["start_frame"] for c in cuts):
        continue
    loca, locb = LOC.get(ida, still_scenes.get(ida)), LOC.get(idb, still_scenes.get(idb))
    cuts.append({"scene": s1["id"], "frame": s1["start_frame"], "from_still": ida, "to_still": idb,
                 "from_scene": still_scenes.get(ida), "to_scene": still_scenes.get(idb),
                 "from_loc": loca, "to_loc": locb,
                 "dip_v18": (loca != locb) or (still_scenes.get(ida) != still_scenes.get(idb))})
cuts.sort(key=lambda c: c["frame"])

walks = []
for a in A:
    w = a.get("walk")
    if not w:
        continue
    for wa in w["actors"]:
        dx = (wa["to"][0] - wa["from"][0])
        dz = (wa["to"][2] - wa["from"][2])
        walks.append({"id": a["id"], "scene": a["scene_id"], "who": wa["who"],
                      "frames": [a["start_frame"], a["end_frame"]], "ride": bool(wa.get("ride")),
                      "dx": round(dx, 2), "dz": round(dz, 2),
                      "view_v18": "ride-profile" if wa.get("ride") else ("march-profile" if abs(dx) > 0.55 else "front-stroll")})

turns = []
for a in A:
    mo = a.get("motion") or {}
    if mo.get("rotY") is None and not mo.get("gazeSeq"):
        continue
    turns.append({"id": a["id"], "scene": a["scene_id"], "who": a["actor_who"], "rotY": mo.get("rotY"),
                  "prim": mo.get("prim"), "frames": [a["start_frame"], a["contact_frame"], a["end_frame"]],
                  "view_v18": "profile-swap if standing (|yaw|>0.38); sit/crouch clamps yaw <=0.32 rad"})

resid = QCV17["residual_risk_details"]
out = {
    "schema": "v18-audit",
    "camera": {
        "actions_total": len(A),
        "v17_camdist_actions": len(cam_all), "v17_camera_segments": segs_all,
        "v18_camdist_actions": len(cam_v18), "v18_camera_segments": segs_v18,
        "reduction_pct": round(100 * (1 - segs_v18 / segs_all), 1),
        "v18_keyed_actions": [{"id": a["id"], "scene": a["scene_id"], "prim": a["motion"].get("prim"),
                               "dist": a["motion"].get("camDist"), "frames": [a["start_frame"], a["end_frame"]]} for a in cam_v18],
        "removed": "creep push-in 90f cycle, sinusoidal drift, per-action push-in, 24f glide straddling contact",
        "glide": "18f, completes at key start; returns to still framing 18f after key end",
    },
    "transitions": cuts,
    "walks": walks,
    "turns": turns,
    "residual_risk_v17": len(resid),
    "residual_risk_ids": [r["id"] for r in resid],
}
(ROOT / "episode/qc/v18-audit.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print("camera actions", len(cam_all), "->", len(cam_v18), "segments", segs_all, "->", segs_v18,
      "reduction", out["camera"]["reduction_pct"], "%")
print("cuts", len(cuts), "dip", sum(1 for c in cuts if c["dip_v18"]))
print("walks", len(walks), collections.Counter(w["view_v18"] for w in walks))
print("turns", len(turns))
