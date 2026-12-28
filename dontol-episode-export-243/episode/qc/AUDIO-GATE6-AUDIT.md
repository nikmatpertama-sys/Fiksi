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

## v17 — SFX dibangun ulang dari contact_frame (update)

- Alat: `tools/sfx_gate6_rebuild.py` (sintesis numpy orisinal, ffmpeg Vorbis),
  audit sinyal `tools/sfx_audit_v17.py`.
- 250 aksi diperiksa: **129 berbunyi** dijadwalkan, **121 senyap wajar**
  (state awal, ekspresi, menoleh, kamera, establishing, transisi).
- **275 event foley** dijadwalkan; **129/129 aksi berbunyi punya event tepat di
  `contact_frame`** (satu event per aksi minimum di contact; langkah kaki
  mengisi seluruh window jalan dengan salah satu langkah di contact).
- Event audio nyata (OGG decode → RMS 5 ms): **129/129 lolos** deteksi onset
  dalam ±1 frame; lag median **3,3 ms**, maks **31,7 ms**. Duplikat kategori
  sama pada frame sama: 6 (A081/A082/A083 makan serentak di meja yang sama).
- Loudness `-32,3 LUFS`, true peak `-6,3 dBFS` (di bawah VO −21,3 LUFS);
  ambience tetap file lama (tidak diubah), tanpa musik.
- SHA256 `sfx.ogg` v17 = `b49a9a4dacdeac39ef3abcd005e7526567db74016dd1764add11939e937da5f5`.
- **Uji dengar manusia belum dilakukan** (tidak ada pemutaran audio di
  lingkungan ini) dan verifier independen belum ada → **Gate 6 tetap
  UNVERIFIED**, walau sinkronisasi sinyal sekarang terukur 129/129.
