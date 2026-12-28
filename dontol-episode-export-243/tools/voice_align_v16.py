#!/usr/bin/env python3
"""v16: word alignment + subtitle rebuild dari audio VO final (lokal, gratis).

Input:
  --timing episode/vo-final/timing.json      (teks terkunci SCRIPT.md per segmen)
  --ass remotion-project/episodes/dontol2/subtitles.ass (frasa; teks harus sama)
  --wav /tmp/vo16k.wav                        (16 kHz mono PCM VO final)
  --whisper /tmp/whisper_v16.json             (faster-whisper small word_timestamps)
Output:
  --out-align episode/vo-final/word-alignment.json
  --out-ass remotion-project/episodes/dontol2/subtitles.ass
  --out-report episode/vo-final/alignment-report-v16.json

Metode: cocokkan karakter teks script ke kata whisper (SequenceMatcher) sehingga
kata yang digabung/dipecah whisper tetap dapat timestamp (interpolasi linear di
dalam kata whisper). Kata yang tidak dikenali whisper TIDAK diinterpolasi buta:
batasnya diambil dari transisi energi suara nyata di waveform, ditandai
source="energy-estimate" + uncertain=True. Frasa subtitle diturunkan dari
alignment kata, lalu batas yang meleset >0,12 dtk ditempel ke onset/offset
energi terdekat. Drift akhir diukur ulang terhadap transisi energi audio.
"""
import argparse, difflib, json, re, wave
import numpy as np

def norm_word(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())

def parse_ts(s: str) -> float:
    h, m, rest = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest)

def fmt_ts(t: float) -> str:
    t = max(0.0, t)
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def load_energy(wav_path: str):
    w = wave.open(wav_path, "rb")
    sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    hop = int(sr * 0.01); win = int(sr * 0.025)
    n = (len(x) - win) // hop + 1
    idx = np.arange(win)[None, :] + hop * np.arange(n)[:, None]
    frames = x[idx]
    rms = np.sqrt(np.mean(frames * frames, axis=1) + 1e-12)
    db = 20 * np.log10(rms + 1e-9)
    return sr, db, 0.01

def speech_transitions(db: np.ndarray, hop_s: float, t0: float, t1: float):
    """onset/offset (dtk) transisi bicara di sekitar [t0,t1]."""
    i0 = max(0, int((t0 - 0.6) / hop_s)); i1 = min(len(db), int((t1 + 0.6) / hop_s) + 1)
    seg = db[i0:i1]
    if len(seg) < 8:
        return [], []
    hi = float(np.percentile(seg, 90)); lo = float(np.percentile(seg, 10))
    thr = max(-46.0, min(hi - 14.0, lo + 10.0))
    if hi - lo < 6.0:  # hampir tanpa jeda: pakai ambang absolut
        thr = hi - 12.0
    act = seg > thr
    onsets = []; offsets = []
    for k in range(1, len(act)):
        if act[k] and not act[k - 1]:
            onsets.append((i0 + k) * hop_s)
        if not act[k] and act[k - 1]:
            offsets.append((i0 + k) * hop_s)
    return onsets, offsets

def nearest(ts: list, t: float):
    if not ts:
        return None, None
    best = min(ts, key=lambda v: abs(v - t))
    return best, abs(best - t)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--timing", default="episode/vo-final/timing.json")
    ap.add_argument("--ass", default="remotion-project/episodes/dontol2/subtitles.ass")
    ap.add_argument("--wav", default="/tmp/vo16k.wav")
    ap.add_argument("--whisper", default="/tmp/whisper_v16.json")
    ap.add_argument("--out-align", default="episode/vo-final/word-alignment.json")
    ap.add_argument("--out-ass", default="remotion-project/episodes/dontol2/subtitles.ass")
    ap.add_argument("--out-report", default="episode/vo-final/alignment-report-v16.json")
    a = ap.parse_args()

    timing = json.load(open(a.timing, encoding="utf-8"))
    segs = timing["segments"]
    sr, db, hop_s = load_energy(a.wav)
    wh = json.load(open(a.whisper, encoding="utf-8"))
    wwords = []
    for s in wh["segments"]:
        for w in s["words"]:
            nw = norm_word(w["word"])
            if nw:
                wwords.append((nw, float(w["start"]), float(w["end"])))
    # urutkan kata whisper
    wwords.sort(key=lambda t: t[1])

    out_segs = []
    total_words = 0; direct = 0; energy_fill = 0
    drift_before = {"start": [], "end": []}
    drift_after = {"start": [], "end": []}
    for seg in segs:
        seg_start, seg_end = float(seg["start"]), float(seg["end"])
        tokens = seg["text"].split()
        norm_tokens = [norm_word(tk) for tk in tokens]
        # kata whisper di jendela segmen (+-0.25 dtk)
        ww = [(nw, s, e) for (nw, s, e) in wwords if e > seg_start - 0.25 and s < seg_end + 0.25]
        # karakter script -> indeks kata
        s_chars = "".join(norm_tokens)
        s_map = []
        for wi, nw in enumerate(norm_tokens):
            s_map.extend([wi] * len(nw))
        w_chars = "".join(x[0] for x in ww)
        w_map = []
        for wi, (nw, st, en) in enumerate(ww):
            L = len(nw)
            for k in range(L):
                # waktu karakter linear di dalam kata whisper
                t0 = st + (en - st) * (k / max(1, L))
                t1 = st + (en - st) * ((k + 1) / max(1, L))
                w_map.append((t0, t1, wi))
        sm = difflib.SequenceMatcher(None, s_chars, w_chars, autojunk=False)
        word_times = [[None, None, 0, 0] for _ in tokens]  # start,end,matched_chars,total_chars
        for wi, nw in enumerate(norm_tokens):
            word_times[wi][3] = len(nw)
        for blk in sm.get_matching_blocks():
            for k in range(blk.size):
                si = blk.a + k; wj = blk.b + k
                wi = s_map[si]
                t0, t1, _ = w_map[wj]
                wt = word_times[wi]
                wt[2] += 1
                if wt[0] is None or t0 < wt[0]:
                    wt[0] = t0
                if wt[1] is None or t1 > wt[1]:
                    wt[1] = t1
        # kata yatim: estimasi dari energi suara di antara anchor tetangga
        i = 0
        while i < len(tokens):
            wt = word_times[i]
            if wt[0] is not None and wt[2] / max(1, wt[3]) >= 0.5:
                i += 1; continue
            # kumpulan kata yatim berurutan
            j = i
            while j < len(tokens) and not (word_times[j][0] is not None and word_times[j][2] / max(1, word_times[j][3]) >= 0.5):
                j += 1
            left = word_times[i - 1][1] if i > 0 and word_times[i - 1][1] is not None else seg_start
            right = word_times[j][0] if j < len(tokens) and word_times[j][0] is not None else seg_end
            left = max(left, seg_start - 0.05); right = min(max(right, left + 0.04), seg_end + 0.05)
            onsets, offsets = speech_transitions(db, hop_s, left, right)
            # segmen bicara di dalam [left,right]
            stamps = sorted(set([left] + [t for t in onsets + offsets if left < t < right] + [right]))
            speech_spans = []
            for k in range(len(stamps) - 1):
                mid = 0.5 * (stamps[k] + stamps[k + 1])
                fi = min(len(db) - 1, max(0, int(mid / hop_s)))
                if db[fi] > -44:
                    if speech_spans and abs(speech_spans[-1][1] - stamps[k]) < 0.03:
                        speech_spans[-1][1] = stamps[k + 1]
                    else:
                        speech_spans.append([stamps[k], stamps[k + 1]])
            span_total = sum(sp[1] - sp[0] for sp in speech_spans)
            if span_total < 0.06:
                speech_spans = [[left, right]]; span_total = right - left
            weights = [max(1, len(norm_tokens[q])) for q in range(i, j)]
            wsum = sum(weights)
            # distribusikan waktu sebanding bobot suku kata ke span bicara nyata
            tcur_span = 0; acc = 0.0
            for q in range(i, j):
                acc += weights[q - i]
                t_end_target = acc / wsum * span_total
                # cari posisi t_end_target dalam speech_spans
                rem0 = tcur_span; rem1 = t_end_target
                def pos_of(rem):
                    for sp in speech_spans:
                        L = sp[1] - sp[0]
                        if rem <= L + 1e-9:
                            return sp[0] + rem
                        rem -= L
                    return speech_spans[-1][1]
                st_t = pos_of(rem0); en_t = pos_of(rem1)
                word_times[q] = [st_t, en_t, 0, weights[q - i]]
                tcur_span = t_end_target
                energy_fill += 1
            i = j
        # rapikan: monoton, clamp ke [seg_start-0.05, seg_end+0.05]
        prev_end = seg_start - 0.02
        words_out = []
        for wi, tk in enumerate(tokens):
            st, en = word_times[wi][0], word_times[wi][1]
            if st is None or en is None:
                st, en = prev_end, prev_end + 0.12
            st = max(prev_end, min(st, seg_end + 0.05)); en = max(st + 0.05, min(en, seg_end + 0.10))
            src = "whisper-char-align" if (word_times[wi][0] is not None and word_times[wi][2] / max(1, word_times[wi][3]) >= 0.5) else "energy-estimate"
            if src == "whisper-char-align":
                direct += 1
            prev_end = en
            words_out.append({"word": tk, "start": round(st, 3), "end": round(en, 3), "source": src,
                              "uncertain": src != "whisper-char-align"})
        total_words += len(words_out)
        out_segs.append({"idx": seg["idx"], "role": seg.get("role"), "start": seg_start, "end": seg_end,
                         "text": seg["text"], "words": words_out})

    # ---------------- frasa subtitle ----------------
    ass_lines = open(a.ass, encoding="utf-8").read().splitlines()
    header = [l for l in ass_lines if not l.startswith("Dialogue:")]
    dialogues = [l for l in ass_lines if l.startswith("Dialogue:")]
    phrases = []
    for l in dialogues:
        parts = l.split(",", 9)
        text = parts[9].strip()
        phrases.append({"text": text, "n": len(text.replace("\\N", " ").split())})
    # kata global (sesuai urutan script)
    gw = [w for s in out_segs for w in s["words"]]
    pos = 0
    for ph in phrases:
        ph["w0"] = pos; ph["w1"] = pos + ph["n"] - 1; pos += ph["n"]
    assert pos == len(gw), f"kata frasa {pos} != kata script {len(gw)}"

    # batas awal dari alignment kata (+lead/tail kecil)
    for k, ph in enumerate(phrases):
        w0 = gw[ph["w0"]]; w1 = gw[ph["w1"]]
        st = w0["start"] - 0.03; en = w1["end"] + 0.05
        # jangan melewati jeda antar segmen: cari segmen kata pertama/terakhir
        seg_of = []
        idx = 0
        for si, s in enumerate(out_segs):
            for _ in s["words"]:
                seg_of.append(si)
        s_first = out_segs[seg_of[ph["w0"]]]; s_last = out_segs[seg_of[ph["w1"]]]
        st = max(st, s_first["start"] - 0.04)
        en = min(en, s_last["end"] + 0.08)
        ph["start"] = st; ph["end"] = max(st + 0.30, en)
    # urut & tanpa overlap
    for k in range(1, len(phrases)):
        if phrases[k]["start"] < phrases[k - 1]["end"] + 0.02:
            # kecilkan ekor frasa sebelumnya ke sebelum awal frasa ini
            phrases[k - 1]["end"] = max(phrases[k - 1]["start"] + 0.25, phrases[k]["start"] - 0.02)

    # ukur drift awal terhadap transisi energi, lalu tempel bila >0.12 dtk
    def measure(ph):
        onsets, offsets = speech_transitions(db, hop_s, ph["start"] - 0.5, ph["start"] + 0.5)
        os_, ds = nearest(onsets, ph["start"])
        onsets2, offsets2 = speech_transitions(db, hop_s, ph["end"] - 0.5, ph["end"] + 0.5)
        oe, de = nearest(offsets2, ph["end"])
        return os_, ds, oe, de
    snapped = 0
    for k, ph in enumerate(phrases):
        os_, ds, oe, de = measure(ph)
        drift_before["start"].append(ds if ds is not None else 0.0)
        drift_before["end"].append(de if de is not None else 0.0)
        if ds is not None and ds > 0.12:
            cand = os_ + 0.02
            lo = phrases[k - 1]["end"] + 0.03 if k > 0 else 0.0
            hi = ph["end"] - 0.20
            if lo <= cand <= hi:
                ph["start"] = cand; snapped += 1
        if de is not None and de > 0.12:
            cand = oe + 0.02
            lo = ph["start"] + 0.25
            hi = phrases[k + 1]["start"] - 0.03 if k + 1 < len(phrases) else 1e9
            if lo <= cand <= hi:
                ph["end"] = cand; snapped += 1
    # pass akhir: tanpa overlap & ukur ulang drift
    for k in range(1, len(phrases)):
        if phrases[k]["start"] < phrases[k - 1]["end"] + 0.01:
            phrases[k - 1]["end"] = phrases[k]["start"] - 0.01
    over = 0; drift_max = 0.0; drift_med = []
    energy_drifts = []; continuous_boundaries = 0; energy_over = 0
    def db_at(t):
        i = min(len(db) - 1, max(0, int(t / hop_s)))
        return float(db[i])
    for ph in phrases:
        os_, ds, oe, de = measure(ph)
        drift_after["start"].append(ds if ds is not None else 0.0)
        drift_after["end"].append(de if de is not None else 0.0)
        for t_bound, d in ((ph["start"], ds), (ph["end"], de)):
            if d is None: continue
            if d > 0.2: over += 1
            drift_max = max(drift_max, d); drift_med.append(d)
            # batas dianggap terukur energi bila suara sedang jeda (senyap di
            # batas) atau transisi energi ada dalam 0,2 dtk. Batas di tengah
            # ucapan kontinu (suara masih aktif, transisi jauh) diverifikasi
            # dari alignment kata, bukan dari transisi energi.
            active = db_at(t_bound) > -40.0
            if active and d > 0.2:
                continuous_boundaries += 1
            else:
                energy_drifts.append(d)
                if d > 0.2: energy_over += 1
    # overlap check
    ov = sum(1 for k in range(1, len(phrases)) if phrases[k]["start"] < phrases[k - 1]["end"] - 1e-6)
    min_dur = min(p["end"] - p["start"] for p in phrases)
    max_dur = max(p["end"] - p["start"] for p in phrases)

    # tulis ASS
    new_lines = []; di = 0
    for l in ass_lines:
        if l.startswith("Dialogue:"):
            ph = phrases[di]; di += 1
            new_lines.append(f"Dialogue: 0,{fmt_ts(ph['start'])},{fmt_ts(ph['end'])},Default,,0,0,0,,{ph['text']}")
        else:
            new_lines.append(l)
    open(a.out_ass, "w", encoding="utf-8").write("\n".join(new_lines) + "\n")

    # tulis alignment
    out_align = {
        "audio": "dontol-episode-export-243/episode/vo-final/vo-dontol-rakitan-v3.mp3",
        "duration": timing.get("duration"),
        "method": "faster-whisper small int8 CPU word_timestamps=True (vad, beam 5) + char-level match ke teks SCRIPT terkunci (SequenceMatcher) + gap kata dari transisi energi waveform 16 kHz (bukan interpolasi buta)",
        "words_total": total_words,
        "words_direct": direct,
        "words_gap_fill": total_words - direct,
        "gap_fill_method": "energy-estimate (onset/offset RMS 10 ms di antara anchor tetangga); ditandai uncertain=true",
        "segments": out_segs,
    }
    json.dump(out_align, open(a.out_align, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    report = {
        "schema": "voice-align-v16",
        "phrases": len(phrases),
        "words_total": total_words,
        "words_direct": direct,
        "words_gap_fill": total_words - direct,
        "phrases_snapped_to_energy": snapped,
        "overlap_pairs": ov,
        "phrase_duration_min_s": round(min_dur, 3),
        "phrase_duration_max_s": round(max_dur, 3),
        "drift_before": {"median": round(float(np.median(drift_before["start"] + drift_before["end"])), 3), "max": round(float(max(drift_before["start"] + drift_before["end"])), 3)},
        "drift_after": {"median": round(float(np.median(drift_med)), 3), "p95": round(float(np.percentile(drift_med, 95)), 3) if drift_med else None,
                        "max": round(drift_max, 3), "boundaries_over_0_2s": over, "boundaries_measured": len(drift_med),
                        "energy_transition_boundaries": len(energy_drifts), "energy_drift_max": round(max(energy_drifts), 3) if energy_drifts else None,
                        "energy_drift_median": round(float(np.median(energy_drifts)), 3) if energy_drifts else None,
                        "energy_boundaries_over_0_2s": energy_over,
                        "continuous_speech_boundaries": continuous_boundaries,
                        "continuous_note": "batas di tengah ucapan kontinu (energi suara masih aktif di batas, tanpa jeda); waktunya berasal dari alignment kata whisper+karakter, bukan transisi energi"},
        "drift_method": "selisih |batas frasa - onset(paling dekat untuk start)/offset(paling dekat untuk end) energi RMS 10 ms| dalam +-0.5 dtk; ambang bicara = max(-46 dB, min(p90-14 dB, p10+10 dB)); batas dengan suara aktif dan transisi >0,2 dtk diklasifikasikan ucapan kontinu (diverifikasi dari kata)",
        "limitations": [
            "Tidak ada forced aligner akustik (wav2vec2/MFA) di lingkungan ini; whisper word_timestamps dapat bergeser pada kata cepat.",
            "Kata gap-fill diberi timestamp dari energi suara nyata, tetapi bukan pengenalan kata; ditandai uncertain=true dan perlu uji dengar manusia.",
            "Ambience/SFX belum diuji dengar (Gate 6 tetap UNVERIFIED)."
        ],
    }
    json.dump(report, open(a.out_report, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(report, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
