#!/usr/bin/env python3
"""v15 patch: root-cause fixes for A125, A161, A162, A163, A165, A169, A214.
Run from episode root: python3 patch-v15.py
Writes episode/animation/action-events.json and copies to the remotion runtime copy.
"""
import json, shutil, pathlib, sys

root = pathlib.Path(__file__).resolve().parent
src = root / "episode/animation/action-events.json"
dst = root / "remotion-project/src/videos/dontol2/animation/action-events.json"
base = root / "v14-baseline/action-events.json"
data = json.loads(base.read_text(encoding="utf-8"))
acts = {a["id"]: a for a in data["actions"]}

def setm(aid, **kw):
    a = acts[aid]
    m = a.setdefault("motion", {})
    m.update(kw)
    return m

# ---------- A125 (S026): Dontol stares at 2 laptop lines ------------------
# Two-shot averages Dontol + laptop from still 4, rotY -0.5, keep left hand
# holding the small book (dir L like A119/A128), push-in 2nd half.
setm("A125",
     prim="gaze", persist=True, abs=True, dir=[-124, 420], hand="L",
     facing=-1, look=-1.6, head=10, expr="shock", rotY=-0.5,
     camDist=2.5, camWho="Dontol", camPropName="laptop-nadia",
     camY=1.07, camOff=[0.1, 0.05, 0], persistUntil=10875,
     resetActors=[{"who": "Nadia", "hands": True, "body": True}],
     camAlt=[
         {"from": 9674, "to": 9706, "dist": 2.5, "who": "Dontol", "prop": "laptop-nadia", "y": 1.07, "off": [0.1, 0.05, 0]},
         {"from": 9707, "to": 9736, "dist": 0.8, "prop": "laptop-nadia", "y": 0.98, "off": [-0.02, 0, 0]},
         {"from": 9737, "to": 9754, "dist": 2.5, "who": "Dontol", "prop": "laptop-nadia", "y": 1.07, "off": [0.1, 0.05, 0]},
     ])
for k in ("camWho2",):
    acts["A125"]["motion"].pop(k, None)

# ---------- A161 (S033): label stuck on clothes package ------------------
# A160: warga beras (extra:21) menyingkir ke kanan-depan supaya tidak
# menghalangi Dimas di A161/A162/A163 (kamera S033 di sekitar meja agen).
setm("A160", stageMove=[{"who": "extra:21", "from": [0, 0, 0], "to": [-2.28, 0, -0.66], "span": [0.05, 0.45]}])

setm("A161",
     prim="attach", persist=True, expr="neutral", head=8, facing=1, look=1.4, rotY=0,
     prop="label", propFrom=[0, 0, 0], propTo=[2.64, -0.16, 0.90],
     propRotX=1.5708, propRotXSpan=[0.25, 0.55], showAfter=True, showAt=0.0,
     attachHand="L", attachFrom=0, attachUntil=0.55, attachOff=[-0.15, 0.06, 0.16], attachScale=1.35,
     bodyFrom=[-1.9, 0, 0.55], body=[0.0, 0, 0.59],
     camDist=2.05, camWho="Dimas", camPropName="label",
     camY=1.15, camOff=[-0.2, 0.06, 0], persistUntil=13609,
     handToLFrom=[-2.85, 1.06, -0.9], handToLTo=[-0.20, 0.94, -0.18],
     handToRFrom=[-2.55, 1.02, -0.9], handToRTo=[0.02, 0.90, -0.18],
     handToSpan=[0.15, 0.55],
     stageHands=[{"who": "extra:22", "left": [45, 400], "right": [245, 400]}],
     gripDots=[
         {"who": "Dimas", "prop": "label", "off": [-0.15, 0.02, 0.04], "r": 0.032, "from": 0.45},
         {"who": "Dimas", "prop": "label", "off": [0.15, 0.02, 0.04], "r": 0.032, "from": 0.45},
     ],
     camAlt=[
         {"from": 11658, "to": 11684, "dist": 2.7, "who": "Dimas", "prop": "label", "y": 1.15, "off": [0.15, 0.06, 0]},
         {"from": 11685, "to": 11698, "dist": 2.05, "who": "Dimas", "prop": "label", "y": 1.08, "off": [0.15, 0.06, 0]},
         {"from": 11699, "to": 11720, "dist": 2.05, "who": "Dimas", "prop": "label", "y": 1.15, "off": [-0.2, 0.06, 0]},
     ])
for k in ("gripDotsOld",):
    acts["A161"]["motion"].pop(k, None)

# ---------- A162 (S033): slide sack toward rack side ---------------------
setm("A162",
     prim="slide", persist=True, prop="karung-beras-warga",
     propFrom=[0.55, 0.42, -0.7], propTo=[-0.25, 0.285, -1.156],
     expr="neutral", facing=-1, look=-1.2, head=6, rotY=0,
     bodyFrom=[0.0, 0, 0.59], body=[-1.30, 0, 0.18],
     handToLProp="karung-beras-warga", handToLOff=[-0.27, 0.50, 0.18],
     handToRProp="karung-beras-warga", handToROff=[0.27, 0.52, 0.18],
     handToLFrom=[-0.20, 0.94, -0.18], handToRFrom=[0.02, 0.90, -0.18],
     handToSpan=[0, 0.25],
     camDist=1.95, camWho="Dimas", camPropName="karung-beras-warga",
     camY=1.12, camOff=[0.1, 0, 0], persistUntil=13609,
     gripDots=[
         {"who": "Dimas", "prop": "karung-beras-warga", "off": [-0.27, 0.52, 0.2], "r": 0.032},
         {"who": "Dimas", "prop": "karung-beras-warga", "off": [0.27, 0.54, 0.2], "r": 0.032},
     ])

# ---------- A163 (S033): slide agency book to table center ---------------
setm("A163",
     prim="slide", persist=True, prop="buku-catatan-agen-tertutup",
     propFrom=[0, 0, 0], propTo=[1.10, 0.06, 0],
     expr="neutral", facing=1, look=1.2, head=8, rotY=0,
     bodyFrom=[-1.30, 0, 0.18], body=[1.1, 0, 0.12],
     handToLProp="buku-catatan-agen-tertutup", handToLOff=[0.15, 0.10, -0.05],
     handToRProp="buku-catatan-agen-tertutup", handToROff=[0.42, 0.10, -0.05],
     handToLFrom=[-2.12, 1.40, -1.15], handToRFrom=[-1.58, 1.40, -1.15],
     handToSpan=[0, 0.18],
     stageMove=[{"who": "extra:22", "from": [0, 0, 0], "to": [-0.68, 0, -0.08], "span": [0.0, 0.25]}],
     camDist=1.9, camWho="Dimas", camPropName="buku-catatan-agen-tertutup",
     camY=1.1, camOff=[-0.55, 0.02, 0], persistUntil=13609,
     gripDots=[
         {"who": "Dimas", "prop": "buku-catatan-agen-tertutup", "off": [0.13, 0.14, -0.05], "r": 0.032},
         {"who": "Dimas", "prop": "buku-catatan-agen-tertutup", "off": [0.44, 0.14, -0.05], "r": 0.032},
     ],
     camAlt=[
         {"from": 11819, "to": 11848, "dist": 2.2, "who": "Dimas", "who2": "Dontol", "prop": "buku-catatan-agen-tertutup", "y": 1.15, "off": [-0.2, 0.02, 0]},
         {"from": 11849, "to": 11939, "dist": 2.3, "who": "Dontol", "who2": "Dimas", "prop": "buku-catatan-agen-tertutup", "y": 1.05, "off": [-0.55, 0.02, 0]},
     ])

# ---------- A164 (S034): Nadia moves right, hand at page corner -----------
setm("A164",
     body=[0.45, 0, -0.05],
     handToLFrom=[1.62, 1.15, -0.75], handToLTo=[1.33, 0.98, -1.0], handToSpan=[0, 0.4],
     stageMove=[{"who": "Dontol", "from": [0, 0, 0], "to": [-0.40, 0, 0.08], "span": [0.0, 0.20]}],
     propMoves=[{"name": "buku-kecil-cokelat", "from": [0, 0, 0], "to": [-0.40, 0, 0.08], "span": [0.0, 0.20]}],
     hideProps=["laptop-nadia", "label"], hideAt=0)
for k in ("dirL", "abs", "hand", "dir"):
    acts["A164"]["motion"].pop(k, None)
# pageflip cycle sign: keep hand at corner (prim handled abs-less now; ensure hand override)

# ---------- A165 (S034): alternating book= laptop text --------------------
setm("A165",
     camDist=1.6, camPropName="buku-catatan-agen-h01", camY=1.05,
     stageMove=[{"who": "Nadia", "from": [0.45, 0, -0.05], "to": [1.35, 0, -0.10], "span": [0, 0.18]}],
     resetActors=[
         {"who": "Nadia", "hands": True, "from": 12241, "to": 12280},
         {"who": "Nadia", "hands": True, "from": 12311, "to": 12332},
         {"who": "Nadia", "hands": True, "from": 12373, "to": 12410},
         {"who": "Nadia", "hands": True, "from": 12431, "to": 12449},
     ],
     camAlt=[
         {"from": 12094, "to": 12120, "dist": 2.35, "who": "Nadia", "who2": "Dontol", "prop": "buku-catatan-agen-h01", "y": 1.05, "off": [-0.25, 0, 0]},
         {"from": 12121, "to": 12190, "dist": 1.5, "who": "Dontol", "prop": "buku-kecil-terbuka", "y": 1.10},
         {"from": 12191, "to": 12240, "dist": 1.35, "who": "Dontol", "prop": "buku-kecil-terbuka", "y": 1.02},
         {"from": 12241, "to": 12280, "dist": 0.9, "prop": "laptop-agen-h01", "y": 1.0, "off": [-0.3, 0.0, 0]},
         {"from": 12281, "to": 12310, "dist": 1.6, "prop": "buku-catatan-agen-h01", "y": 1.05, "off": [0.15, 0.02, 0]},
         {"from": 12311, "to": 12332, "dist": 0.9, "prop": "laptop-agen-h01", "y": 1.0, "off": [-0.3, 0.0, 0]},
         {"from": 12333, "to": 12372, "dist": 1.6, "prop": "buku-catatan-agen-h02", "y": 1.05, "off": [0.15, 0.02, 0]},
         {"from": 12373, "to": 12410, "dist": 0.9, "prop": "laptop-agen-h02", "y": 1.0, "off": [-0.3, 0.0, 0]},
         {"from": 12411, "to": 12430, "dist": 1.5, "prop": "buku-catatan-agen-catatan", "y": 1.05, "off": [0.15, 0.02, 0]},
         {"from": 12431, "to": 12441, "dist": 0.9, "prop": "laptop-agen-catatan", "y": 1.0, "off": [-0.3, 0.0, 0]},
         {"from": 12442, "to": 12449, "dist": 1.35, "who": "Dontol", "prop": "buku-kecil-terbuka", "y": 1.02},
     ])

# ---------- A166: camera owned by A165 camAlt ------------------------------
for k in ("camDist", "camY", "camPropName", "camProp2"):
    acts["A166"]["motion"].pop(k, None)
setm("A166", bodyFrom=[-0.40, 0, 0.08], body=[-0.40, 0, 0.08])

# ---------- A167: bodyFrom continue + extra:21 returns near Dimas --------
setm("167", **{}) if False else None
setm("A167", bodyFrom=[1.1, 0, 0.12], camWho2="extra:22",
     facing=1, look=1.6, rotY=0.45, dir=[120, 470], dir2=[-60, 500],
     stageMove=[{"who": "extra:22", "from": [-0.68, 0, -0.08], "to": [0, 0, 0], "span": [0, 0.35]}])

# ---------- A169 (S035): carry last package to the package shelf ----------
setm("A169",
     prim="attach", persist=True, abs=True, expr="neutral", facing=1, look=1.2, head=6, rotY=0,
     prop="paket-terakhir", propFrom=[0, 0, 0], propTo=[-1.40, 0.45, -2.18],
     bodyFrom=[-0.9, 0, 0.45], body=[-2.65, 0, -1.01],
     handToLFrom=[-2.52, 1.12, -1.0], handToLTo=[-3.90, 1.50, -3.08],
     handToRFrom=[-2.18, 1.12, -1.0], handToRTo=[-3.60, 1.50, -3.08],
     handToSpan=[0.2, 0.78],
     attachHand="both", attachFrom=0.28, attachUntil=0.8, attachOff=[0, 0.02, 0.16],
     gripDots=[
         {"who": "Dimas", "prop": "paket-terakhir", "off": [-0.20, 0.20, 0.20], "r": 0.032, "from": 0.28, "until": 0.9},
         {"who": "Dimas", "prop": "paket-terakhir", "off": [0.20, 0.20, 0.20], "r": 0.032, "from": 0.28, "until": 0.9},
     ],
     camDist=2.2, camWho="Dimas", camPropName="paket-terakhir", camY=1.25,
     camOff=[-0.35, 0, -0.25], persistUntil=13609,
     camAlt=[
         {"from": 12760, "to": 12792, "dist": 2.5, "who": "Dimas", "prop": "paket-terakhir", "y": 1.15, "off": [-0.35, 0, -0.1]},
         {"from": 12793, "to": 12850, "dist": 1.9, "who": "Dimas", "prop": "paket-terakhir", "y": 1.35, "off": [-0.35, 0, -0.25]},
     ])
for k in ("dirL", "dirR", "dir", "hand"):
    acts["A169"]["motion"].pop(k, None)

# ---------- A214 (S046): put the small book on the table, hands visible ----
setm("A214",
     hand="both", handToLFrom=[1.35, 1.12, -1.0], handToLTo=[1.41, 0.86, -1.02],
     handToRFrom=[1.65, 1.12, -1.0], handToRTo=[1.70, 0.86, -1.02],
     handToSpan=[0, 0.62],
     camDist=1.8, camY=0.98)
for k in ("dir", "dir2", "dirL", "dirR", "abs"):
    acts["A214"]["motion"].pop(k, None)

src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
shutil.copyfile(src, dst)
print("patched", len(data["actions"]), "actions")
