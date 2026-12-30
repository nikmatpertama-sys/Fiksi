# Sumber dan lisensi aset audio — Gate 6 (v18e4)

Catatan ini memenuhi syarat Gate 6: tiap aset SFX dan ambience yang dipakai di mix dicatat sumber dan lisensinya. Tidak ada musik.

## 1. VO (referensi, bukan aset berlisensi pihak ketiga)

- File: `remotion-project/episodes/dontol2/assets/vo.mp3.b64` → `vo.mp3`
- SHA256 decoded: `5762df08ec44f4c81a28cb32f82c07cf349ea9aef3b4738ba774bffe62901455`
- Sumber: VO rakitan v3 episode Dontol2, hasil TTS yang digenerate untuk episode ini (lihat `episode/vo-final/SUMBER.md`); dialog Raka digenerate ulang Gemini gemini-3.8-flash-tts voice Fenrir, tokoh lain dari rakitan v2.
- Lisensi/kredit: aset produksi episode sendiri; tidak ada lisensi pihak ketiga/kredit yang diwajibkan.

## 2. SFX (satu stem full episode: `sfx.ogg`)

- File terkunci: `remotion-project/episodes/dontol2/assets/sfx.ogg.b64` → `sfx.ogg`
- SHA256 decoded: `b49a9a4dacdeac39ef3abcd005e7526567db74016dd1764add11939e937da5f5`
- Sumber: **sintesis numpy orisinal** yang dibuat di repo ini oleh `tools/sfx_gate6_rebuild.py` dari `episode/animation/action-events.json`. Semua bunyi (langkah, kertas, buku, pulpen, mesin motor, keramik, pintu, vibration, dan lain-lain) dibangkitkan secara sintetis dari kode; tidak memakai sampel/rekaman pihak ketiga, tidak memakai library suara berlisensi.
- Lisensi: karya orisinal proyek ini (dibuat sendiri di repo), tidak ada lisensi pihak ketiga, tidak wajib kredit, aman untuk monetisasi.
- Catatan: versi v17 (129 aksi berbunyi, 121 aksi senyap wajar; 275 event foley dijadwalkan di `contact_frame`) — terdokumentasi di `episode/qc/SFX-SYNC-AUDIT-v17.md`.

## 3. Ambience (satu stem full episode: `ambience.ogg`)

- File terkunci: `remotion-project/episodes/dontol2/assets/ambience.ogg.b64` → `ambience.ogg`
- SHA256 decoded: `ca1882b5d2c7c90b5ab62686303ff46a22bffdc150768c28121a4e46a5a589c0`
- Sumber: **sintesis numpy orisinal per lokasi/waktu** yang dibuat dari `scene-sequence.json` untuk episode ini (tercatat di `VALIDATION-LEDGER-FREEBUFF3.md`: "sintesis numpy orisinal per lokasi/waktu dari `scene-sequence.json`"). Tidak memakai rekaman/sampel atau library suara pihak ketiga.
- Lisensi: karya orisinal proyek ini, tidak ada lisensi pihak ketiga, tidak wajib kredit, aman untuk monetisasi.
- Cakupan: stem full episode 667,1 dtk (di-pad ke 667,133333 dtk di mix), ambience berpindah mengikuti lokasi/waktu adegan; tidak ada lubang; tanpa musik.

## 4. Musik

- Tidak ada musik/lagu/ambient musik, sesuai larangan Tahap 6. Tidak ada kredit musik.

## 5. Kesimpulan lisensi

Semua aset SFX dan ambience di mix adalah sintesis orisinal yang dibuat di repo ini; tidak ada aset dengan sumber/lisensi tidak jelas. Tidak ada kewajiban kredit pihak ketiga untuk SFX/ambience. VO adalah aset TTS episode sendiri. Karena itu tidak ada teks kredit pihak ketiga yang perlu direkonsiliasi ke caption Tahap 9c.
