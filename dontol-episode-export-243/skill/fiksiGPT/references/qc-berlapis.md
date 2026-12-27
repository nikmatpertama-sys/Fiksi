# QC Berlapis — Struktural, Semantik, Perseptual, Audio

QC Fiksi memisahkan **kebenaran teknis/struktural** dari **kualitas yang
dilihat dan didengar penonton**. Keduanya sama-sama wajib; yang satu tidak
menggantikan yang lain.

## Lapisan A — Validasi struktural dan teknis

- File dan metadata wajib ada.
- Kontrak scene/aksi valid (`validate-animation-contract.py`,
  `compare-visual-qc.py`).
- Semua aksi naskah terpetakan ke scene/visual/aksi.
- Timing, referensi aset, dimensi, frame rate, dan output media memenuhi
  spesifikasi proyek (1280×720, 30 fps, H.264 yuv420p, AAC stereo 48 kHz).
- Tahap workflow dan dependensinya tersambung benar.
- Aset subtitle dan narasi ada dan selaras menurut kontrak yang berlaku.
- Uji teknis `short_qa.py` (black/white/frozen/pop/loudness/spesifikasi)
  dijalankan dan hasilnya tercatat.

Status lapisan ini adalah `PASS`/`FAIL` versi mesin. Ini **bukan** bukti
kualitas perseptual.

## Lapisan B — Cakupan semantik dan naratif

- Beat cerita penting terwakili.
- Tidak ada aksi karakter atau peristiwa plot wajib yang hilang diam-diam.
- Visual sesuai narasi dan naskah, bukan sekadar mengisi waktu.
- Identitas, motivasi, dan kesinambungan karakter tetap koheren.
- Benda/kalimat jangkar yang ditanam di awal kembali dengan payoff di akhir.

Status lapisan ini dicatat per beat/aksi dengan rujukan baris naskah dan
scene/aksi terkait.

## Lapisan C — Inspeksi visual perseptual

- Gerakan hasil render terbaca dan wajar.
- Aksi karakter kritis dan interaksi dengan objek benar-benar terlihat bekerja.
- Framing dan gerak kamera mendukung adegan.
- Lingkungan, bayangan, skala, cahaya, dan komposisi terasa koheren.
- Tidak ada clipping, tembus badan/prop, teleport, kaki meluncur, atau lompatan
  pose yang mengganggu.
- Subtitle terbaca dan tidak menutupi konten penting.

Untuk status `PASS` visual, inspeksi harus dilakukan pada rekaman hasil render
di timestamp yang relevan. Untuk klaim gerak, inspeksi harus mencakup frame
berurutan atau pemutaran yang cukup untuk menilai gerakan. Bila hanya still
yang diperiksa, tulis batas itu. Bila seluruh video tidak ditinjau, jangan
klaim audit perseptual full-video.

## Lapisan D — Inspeksi audio

- Narasi ada dan terdengar jelas.
- Tidak ada keheningan tak disengaja, clipping, kerusakan, atau selisih
  timing yang baru muncul.
- Perilaku ambience/SFX diverifikasi hanya sejauh benar-benar diperiksa.
- Aturan tanpa musik tetap berlaku.

## Aksi kritis vs aksi pendukung

**Aksi kritis** wajib diinspeksi langsung pada interval rekaman yang relevan,
bukan hanya dari hasil validator atau still terpisah. Contoh:

- Tokoh mengambil, meletakkan, membuka, mendorong, atau membawa prop penting.
- Tokoh masuk, keluar, jatuh, berkendara, atau pindah posisi yang memajukan
  cerita.
- Interaksi fisik yang menetapkan sebab-akibat.
- Gestur kunci yang emosional atau membuka plot.
- Aksi yang kegagalannya membuat narasi terlihat salah atau membingungkan.

**Aksi pendukung** boleh memakai strategi sampling yang beralasan, asal
kesinambungan dan cakupan scene tetap cukup diperiksa. Contoh: gerak idle
kecil atau aktivitas latar yang tidak penting.

Semua aksi wajib naskah tetap harus terwakili; sampling adalah strategi
inspeksi, bukan izin menghilangkan aksi.

## Jangan mencampur bukti otomatis dengan bukti visual

Validator boleh membuktikan record aksi ada, scene dibuat, durasi valid, atau
kontrak animasi terpenuhi. Validator tidak bisa sendiri membuktikan penonton
melihat jalan yang meyakinkan, kontak tangan-ke-objek yang benar, gerak kamera
yang natural, atau performa emosional yang efektif.

- Laporkan cakupan struktural dan kualitas perseptual **terpisah**.
- Dilarang menyebut hasil seperti `250/250` bukti validator sebagai
  `250/250 lulus visual` kecuali tiap aksi visual terkait benar-benar sudah
  diinspeksi.
- Target cakupan struktural tetap dipertahankan (termasuk pemetaan lengkap
  semua aksi), tetapi verdict-nya dicatat di lapisannya sendiri.

## Tabel inspeksi aksi kritis (template)

```text
| Aksi ID | Scene | Timecode/frame | Aksi yang diharapkan (dari SCRIPT.md) | Hasil terlihat | Bukti (klip/frame berurutan) | Status | Catatan |
|---------|-------|----------------|---------------------------------------|----------------|------------------------------|--------|---------|
| A012    | SCN004| 00:12.4–00:14.8| <aksi kritis>                         | <yang terlihat>| <file/ranges>                | PASS/FAIL/UNVERIFIED | ... |
```

Aturan:

- Satu baris per aksi kritis.
- `UNVERIFIED` dipakai bila bukti belum cukup; jangan diisi `PASS`.
- Bukti still saja dicatat "still" dan tidak dipakai untuk klaim gerak.

## Log cacat dan perbaikan (template)

```text
| Defect ID | Scene/Aksi | Timecode/rentang | Gejala yang terlihat | Perilaku yang diharapkan | Tingkat (kritis/kosmetik) | Batch | Perbaikan | Cek ulang | Status |
|-----------|------------|------------------|----------------------|--------------------------|---------------------------|-------|-----------|-----------|--------|
```

Aturan:

- Cacat diidentifikasi dengan bukti: ID scene/aksi, timestamp, klip/frame,
  gejala, harapan, tingkat keparahan.
- Cacat kritis diprioritaskan di atas kosmetik.
- Maksimal **dua batch perbaikan terfokus** untuk satu siklus QC sebelum
  menilai ulang.
- Sesudah tiap batch, jalankan ulang cek terkait dan inspeksi ulang rekaman
  terdampak.
- Bila kegagalan kritis masih ada sesudah dua batch, tandai `BLOCKED` atau
  `FAIL` dan jelaskan kebutuhan berikutnya. Jangan menutupi atau terus
  melakukan edit spekulatif.

## Ringkasan status akhir (template)

```text
| Lapisan | Cakupan diperiksa | Hasil | Status | Bukti |
|---------|-------------------|-------|--------|-------|
| A. Struktural/teknis | ... | ... | PASS/FAIL/BLOCKED/UNVERIFIED | ... |
| B. Semantik/naratif   | ... | ... | ... | ... |
| C. Perseptual visual  | ... | ... | ... | ... |
| D. Audio              | ... | ... | ... | ... |
```

## Alat yang tersedia

Pakai alat yang sudah ada sebelum membuat validator baru:

- `references/validate-animation-contract.py` — kontrak struktural animasi.
- `references/compare-visual-qc.py` — regresi aksi/scene-lock antar baseline.
- `references/visual-qc-repair-templates.md` — format `scene-lock.json`,
  `allowed-scene-changes.json`, `failure-clusters.md`, `action-proof.csv`.
- `short_qa.py` (proyek CAS/episode) — QA teknis frame final.

Semua alat otomatis hanya membuktikan lapisan A. Lapisan B–D tetap wajib
verifier fresh yang memeriksa bukti nyata.
