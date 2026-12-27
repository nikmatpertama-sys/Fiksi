# VO rakitan v3

- Seluruh dialog Raka (segmen 0, 7, 9, 46, 64, 68, 73, 79) digenerate ulang Gemini gemini-3.8-flash-tts voice Fenrir, style bicara santai tempo normal terkendali tidak cepat. Generate grup pertama masih kecepetan di segmen akhir, jadi dipakai generate individual per dialog (file di raka/seg*-raka-indiv-a*.wav; seg64 a2, seg68 a3, sisanya a1).
- Tokoh lain: file rakitan v2 apa adanya.
- Jeda semua sambungan segmen (dialog dan narasi): ganti pembicara/role 0,55 detik, role sama berurutan 0,45 detik, transisi pindah tempat/waktu tetap 3-5 detik (sebelum segmen 13, 23, 37, 49, 59, 61, 76).
- Volume Raka dinormalisasi RMS bersuara -20 dBFS, peak dibatasi 0,89.
- Audit tempo/pitch Raka di qc-raka.json, timing di timing.json.
