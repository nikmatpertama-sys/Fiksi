# Audit audio Gate 6/7 v16 (Dontol2, lokal, tanpa uji dengar)

Status jujur: **Gate 6 = UNVERIFIED, Gate 7 = UNVERIFIED (self-check PASS; verifier
terpisah belum ada), Gate 8 = BLOCKED.** Tidak ada klaim uji dengar.

## Word alignment + subtitle (self-check PASS)

Sumber: `episode/vo-final/alignment-report-v16.json`,
`episode/vo-final/word-alignment.json`, `tools/voice_align_v16.py`.
Metode: faster-whisper small int8 CPU (`word_timestamps=True`, VAD, beam 5) pada
audio VO final 16 kHz + pencocokan karakter teks terkunci SCRIPT.md
(SequenceMatcher), lalu frasa subtitle 239 baris (teks identik script, 1430 kata
ternormalisasi) diberi waktu dari kata; batas yang meleset >0,12 dtk ditempel ke
onset/offset energi RMS 10 ms; drift diukur ulang.

- Kata: 1.413 total; **1.408 langsung (99,6%)**, **5 gap-fill (0,35%)** (sebelumnya
  71 gap-fill / 5%). 5 kata gap-fill memakai transisi energi nyata (bukan
  interpolasi buta) dan ditandai `uncertain: true`: "tiga" (seg 9, 41, 66),
  "tempat." (seg 9), "tidak" (seg 64).
- Subtitle: 239 frasa, **0 overlap**, durasi frasa 0,30–4,95 dtk, 121 batas
  ditempel ke energi.
- Drift batas frasa terhadap transisi energi (464 batas): median **0,043 dtk**,
  maks **0,20 dtk**, **0 batas >0,2 dtk**. 13 batas lain berada di tengah ucapan
  kontinu (energi suara masih aktif di batas, tanpa jeda); waktunya dari alignment
  kata, bukan transisi energi (tercatat `continuous_speech_boundaries: 13`).
- Keterbatasan: bukan forced aligner akustik; kata cepat bisa bergeser; perlu
  verifier terpisah / uji dengar manusia. Karena itu status gate tetap
  UNVERIFIED, bukan PASS.

## SFX (kandidat, belum PASS)

Sumber: `episode/qc/audio-gate6-audit.json`, `tools/audio_gate6_audit.py`.
Hasil ffmpeg ebur128: SFX `-34,2 LUFS` integral, peak `-10,2 dBFS`, durasi
667,1 dtk. Deteksi RMS 10 ms: **132 event**; hanya **36/250 aksi (14,4%)** punya
event SFX dalam ±0,20 dtk dari `contact_frame`; median jarak ke contact terdekat
2,618 dtk; **45/132 event (34,1%)** dekat batas aksi (start/contact ≤0,25 dtk).
Artinya sinkronisasi SFX per aksi **belum terbukti**; Gate 6 tidak bisa PASS.

## Ambience (kandidat, belum PASS)

`-35,2 LUFS` integral (batas ≤ VO−12 = −33,3 LUFS terpenuhi), level per scene
−44,5 s.d. −36,6 dB RMS, durasi 667,1 dtk. Kesesuaian lokasi/waktu dan uji dengar
belum diverifikasi. Tidak ada musik (sesuai larangan).

## Bukti hash

SHA256 decoded (base64 → file) dan kemasan `.b64` tercatat di
`episode/qc/qc-gates.json`; `tools/write-qc-gates.py` menghitung ulang dari file
nyata. VO hasil decode = `episode/vo-final/vo-dontol-rakitan-v3.mp3`
(`5762df08…901455`).
