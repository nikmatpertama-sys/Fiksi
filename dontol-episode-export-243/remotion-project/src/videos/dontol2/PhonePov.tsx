// Tahap 5 v16: POV informasi HP Raka (S029 / V029, frame 10309-10669).
// Layar penuh: hanya antarmuka chat + pesan Raka persis naskah, tanpa
// karakter/meja/latar kantor. Bubble masuk, sorot kalimat perintah ke
// Dontol, lalu jempol berhenti di atas kolom balasan tanpa mengetik.
import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export const POV_START = 10309; // V029 mulai
export const POV_END = 10669;   // A140 (Nadia menatap menunggu) kembali ke 3D

const SENT1 = "Tim, agen kampung siap-siap ditutup Jumat ini, ya.";
const SENT2 = "Dontol, data terakhir wilayahmu tolong dibereskan.";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const PhonePov: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (f < POV_START || f > POV_END) return null;
  const l = f - POV_START; // frame lokal 0..360

  const bubbleIn = spring({ frame: l - 6, fps, config: { damping: 15, stiffness: 110, mass: 0.7 }, durationInFrames: 26 });
  const bubbleY = interpolate(bubbleIn, [0, 1], [60, 0]);
  const bubbleScale = interpolate(bubbleIn, [0, 1], [0.92, 1]);
  const bubbleOp = interpolate(l, [6, 18], [0, 1], clamp);

  // kalimat kedua muncul (bubble melebar) & disorot: fokus informasi
  const s2Op = interpolate(l, [42, 58], [0, 1], clamp);
  const s2H = s2Op * 156;
  const hi = interpolate(l, [56, 86], [0, 1], clamp);

  // jempol: A139 mulai frame 10525 (l=216), berhenti di atas kolom balasan
  const thumbK = spring({ frame: l - 220, fps, config: { damping: 18, stiffness: 90, mass: 0.8 }, durationInFrames: 54 });
  const thumbOp = interpolate(l, [210, 226], [0, 1], clamp);
  const thumbX = interpolate(thumbK, [0, 1], [1130, 1004]);
  const thumbY = interpolate(thumbK, [0, 1], [730, 484]) + (l > 285 ? Math.sin((l - 285) * 0.08) * 3 : 0);

  // napas kamera pelan selama menatap layar (tidak beku)
  const zoom = 1 + 0.018 * interpolate(l, [0, 360], [0, 1], clamp);
  const driftX = Math.sin(l * 0.012) * 5;

  return (
    <AbsoluteFill style={{ zIndex: 20, backgroundColor: "#0e1a2b", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom}) translateX(${driftX}px)`, transformOrigin: "50% 42%" }}>
        {/* latar layar ponsel: bidang gelap penuh, tanpa elemen cerita lain */}
        <div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse at 50% 38%, #1d3352 0%, #122238 55%, #0a1524 100%)" }} />
        {/* header chat */}
        <div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 92, background: "rgba(9,18,32,0.96)", borderBottom: "2px solid rgba(255,255,255,0.14)", display: "flex", alignItems: "center", padding: "0 44px", boxSizing: "border-box" }}>
          <div style={{ color: "#8fd6c8", fontSize: 50, lineHeight: "50px", marginRight: 26, fontWeight: 700 }}>{"\u2039"}</div>
          <div>
            <div style={{ color: "#f4f7fb", fontSize: 38, fontWeight: 800, letterSpacing: 0.3, fontFamily: "Arial, Helvetica, sans-serif", lineHeight: "42px" }}>Grup Kantor</div>
            <div style={{ color: "#9fb3cc", fontSize: 22, fontWeight: 600, fontFamily: "Arial, Helvetica, sans-serif", lineHeight: "26px" }}>Raka</div>
          </div>
        </div>
        {/* area pesan */}
        <div style={{ position: "absolute", left: 64, right: 64, top: 114, display: "flex", flexDirection: "column", alignItems: "flex-start" }}>
          <div style={{ opacity: bubbleOp, transform: `translateY(${bubbleY}px) scale(${bubbleScale})`, transformOrigin: "0% 100%", maxWidth: 1152 }}>
            <div style={{ color: "#8fd6c8", fontSize: 27, fontWeight: 800, marginBottom: 8, marginLeft: 10, fontFamily: "Arial, Helvetica, sans-serif", lineHeight: "30px" }}>Raka</div>
            <div style={{ position: "relative", background: "#f4f7fb", color: "#122238", borderRadius: 30, borderBottomLeftRadius: 8, padding: "32px 44px 34px 44px", boxShadow: "0 18px 40px rgba(0,0,0,0.45)", fontFamily: "Arial, Helvetica, sans-serif", fontSize: 50, lineHeight: 1.30, fontWeight: 700 }}>
              <div>{SENT1}</div>
              <div style={{ position: "relative", marginTop: 10, opacity: s2Op, maxHeight: s2H, overflow: "hidden" }}>
                <span style={{ position: "relative", zIndex: 1 }}>{SENT2}</span>
                <span style={{ position: "absolute", left: -6, top: 8, bottom: 6, width: `${hi * 100}%`, background: "linear-gradient(90deg, rgba(255,196,64,0.0) 0%, rgba(255,196,64,0.62) 8%, rgba(255,196,64,0.62) 100%)", borderRadius: 8, zIndex: 0 }} />
              </div>
            </div>
          </div>
        </div>
        {/* kolom balasan (script: jempol berhenti di atas kolom balasan tanpa mengetik) */}
        <div style={{ position: "absolute", left: 54, right: 54, bottom: 22, height: 92, borderRadius: 46, background: "rgba(9,18,32,0.94)", border: "2px solid rgba(255,255,255,0.22)", display: "flex", alignItems: "center", padding: "0 30px 0 42px", boxSizing: "border-box" }}>
          <div style={{ flex: 1, color: "#8ea2ba", fontSize: 32, fontWeight: 600, fontFamily: "Arial, Helvetica, sans-serif" }}>Balas pesan...</div>
          <div style={{ width: 60, height: 60, borderRadius: 30, background: "rgba(143,214,200,0.20)", display: "flex", alignItems: "center", justifyContent: "center" }}>
            <div style={{ width: 0, height: 0, borderTop: "14px solid transparent", borderBottom: "14px solid transparent", borderLeft: "23px solid #8fd6c8", marginLeft: 7 }} />
          </div>
        </div>
        {/* jempol ink-dot: mendekat lalu berhenti di atas kolom balasan, tidak mengetik */}
        {thumbOp > 0 ? (
          <div style={{ position: "absolute", left: thumbX, top: thumbY, width: 100, height: 116, borderRadius: "48px 48px 36px 36px", background: "#d99a62", border: "8px solid #241726", opacity: thumbOp, boxSizing: "border-box", boxShadow: "0 12px 22px rgba(0,0,0,0.45)" }}>
            <div style={{ position: "absolute", left: 16, right: 16, top: 26, height: 46, borderRadius: 23, background: "#f2c79a", opacity: 0.85 }} />
          </div>
        ) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
