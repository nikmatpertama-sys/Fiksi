# FIKSI — Style-Match Review (self-QC, UNVERIFIED)

Proof: `episode/proof-stylekit/` · Style Kit pin: `Nbill27/StyleRicksClipskit@4ddfb321838d66988846536e27f7b85e99df62a2` (MIT).
Video utama Ricks Clips: **NOT VIEWED** (environment tanpa browser/YouTube). Pembanding = dokumen + source code Style Kit + data studi di `reference/ricks-study/` (tidak disalin ke paket).

## Skor per kriteria (dinilai dari still proof vs RULEBOOK/Style Bible/Deep Study/Set Study)
| Kriteria | Status | Bukti / catatan |
|---|---|---|
| Bentuk karakter = bean-head 2D card `rick.js` (bukan chibi/low-poly/mascot) | PASS | Semua kartu digambar `rick.js` apa adanya: kepala bulat putih agak lebar, outline cokelat gelap tebal, badan pir, tungkai cokelat, alis selalu tampak. Lihat `character-sheets/`. |
| Linework/rasio/ekspresi/treatment karakter | PASS | 16 ekspresi kit (neutral…wink) dipakai; muka putih murni (kartu unlit, `fog:false`, tint `#ffffff`); tidak ada pipi merah/mata chibi. |
| Hanya karakter yang 2D; dunia/props/FX 3D ber-ink | PASS | Kartu = satu-satunya 2D. Semua set/properti/FX/partikel = mesh three.js + pass ink normal+depth kit. |
| Character sheet format kit | PARTIAL | Sheet memuat roster, palet, 6 ekspresi, pose stand/sit/walk/talk, prop, skala. Kit `rick.js` hanya punya tampak depan (billboard menghadap kamera), jadi tidak ada tampak samping/belakang terpisah — sesuai desain kartu kit, tetapi tidak memenuhi pembacaan harfiah "multi-arah" pada prompt. |
| Set mencapai quality bar `docs/08` | PARTIAL | Dua set dari SCRIPT dengan arsitektur/trim/mullion/tekstur/clutter/signage/kehidupan (jam, debu, tanaman, ayam, awan)/cahaya & haze ada. Belum setara kerapatan set referensi Blender: tidak ada Blender/EEVEE, tekstur prosedural kit, tidak ada hewan besar/kerumunan ramai, GO belum ada varian cuaca/waktu dalam proof. |
| Komposit 2D/3D bukan stiker tempelan | PARTIAL | Kartu punya bayangan kontak (blob), cast shadow, skala perspektif, tertutup objek 3D saat di belakang (diuji di shot Raka/Dontol), rotasi billboard ke kamera. Belum ada occlusion parsial oleh properti di depan kartu (tidak ada mask depth kartu vs 3D selain uji urutan). Kaki menapak di lantai/tanah (origin kaki), duduk di kursi. |
| Aksi literal naskah | PASS | Layar terbaca `Agen Sukamaju`, `AGN-SKM-02`, `September - November`, `380 paket`, `batas sewa 750 paket`; Raka menunjuk dengan pulpen; rekan tertawa; Dontol tersenyum lalu pudar, ambil pulpen, memutar; Bu Sari mengetuk meja; semua menoleh ke Bu Sari lalu Dontol; Dontol kecil menunjuk karung, berhenti, menggeleng; Pak Darma menepuk karung terakhir; anak-anak menonton dari balik pagar. |
| Reaksi/extra | PASS | 4 rekan kantor (tertawa → diam), 2 anak kampung. Tercapai di semua shot (≥3 karakter di layar di mayoritas frame). |
| Prop/FX | PARTIAL | Pulpen 3D di meja, laptop berhinge, gelas, kertas, ring ketukan meja, keringat, sparkle grafik, tanda tawa. Belum ada FX 3D penuh (debu/daun/percikan) — debu ada sebagai partikel 3D kecil. |
| Living environment | PARTIAL | Jam 3D berjalan, debu melayang, tanaman bergoyang, lampu bergoyang, awan bergerak, 4 ayam mematuk/berjalan. Belum ada hujan/angin kencang/api. |
| Parallax | PASS | Kamera meluncur melewati kursi depan, meja, poster, pagar, ayam; foreground wipe lemari saat transisi. |
| Kamera | PARTIAL | Satu penerbangan kontinu, roll berubah, handheld noise, 1 wipe transisi, tanpa hard cut, skala berganti (macro layar → wide → medium Dontol → medium Raka → macro layar → medium Bu Sari → reverse Dontol → detail karung → wide kampung). FOV wide kantor 76–82° cukup lebar untuk 9:16 (distorsi sedang). |
| Warna/brightness/grading | PARTIAL | 4+ keluarga warna per frame (biru/teal/merah/kuning/ungu/oranye), terang, gain netral. Belum diukur brightness/colorfulness numerik terhadap target 0.64/Hasler 72. |
| Captions | TIDAK ADA | VO terkunci tidak dipakai; caption bakar di luar scope proof video (dicatat). |
| Audio | TIDAK ADA | Di luar scope; tidak ada TTS/musik/SFX sintetis. |
| Motion QA (`qa_motion.py` kit resmi) | PASS (self-run) | `RESULT: PASS` 7/7: anything moving 99,60%; local moving 98,18%; dead 0,40%; longest dead 0,03 s; avg moving area 37,05%; composition change 2,06 s; hard cuts 2. Advisory: roll 56,48% ok; pull-back 29,35% ok. Output mentah: `qa/QA-RAW.txt`. Catatan: nilai 'hard cuts 2' adalah event histogram (wipe transisi + 1 gerak cepat), bukan hard cut sinematik; tidak ada cut di `story.js`. |

## Mismatch konkret (dengan screenshot proof + alasan teknis)
1. **Tampilan samping/belakang karakter tidak ada.** `rick.js` adalah renderer kartu depan untuk billboard; kit tidak menyediakan model multi-arah. Prompt meminta konsistensi 4 arah. Alasan: mengikuti implementasi kit, bukan membuat rig baru.
2. **Kerapatan set di bawah bar `docs/08`.** Set referensi adalah Blender/EEVEE dengan tekstur lebih kaya, 30 bangunan, hewan besar, kerumunan. Proof memakai jalur three.js kit di CPU: geometri sedang + clutter terbatas + 4 ayam. Alasan: tidak ada Blender/GPU di environment.
3. **Set kantor bukan kantor "padat" penuh.** Ada area dinding/plafon lapang di wide shot. Alasan: keterbatasan waktu render + kamera lebar 82° memperlihatkan banyak dinding.
4. **FOV kantor lebar (76–82°) menimbulkan distorsi perspektif** pada wide shot (meja tampak memanjang). Alasan: ruang 9×12 m pada 9:16 butuh FOV lebar agar semua aktor + layar masuk frame, meniru jarak wide kit pada set yang lebih besar.
5. **Karakter sangat kecil di wide shot** (kepala ≈ 4–5% lebar frame vs median Ricks 7%). Alasan: kompromi agar seluruh meja + layar + semua aktor masuk frame dalam satu ruang.
6. **Tidak ada occlusion parsial kartu oleh objek 3D di depan** (mis. meja menutupi badan bawah kartu duduk). Kartu duduk ditempatkan di atas kursi dengan tinggi seat 0,56 m; tepi bawah kartu berada di lantai sehingga meja tidak memotong kartu. Alasan: geometri kartu kit ber-origin kaki; untuk occlusion perlu depth-prepass kartu (belum diimplementasikan).
7. **Transisi kantor→kampung memakai wipe lemari, bukan moving dissolve 6–10 frame.** Alasan: dua set berada di koordinat berbeda dalam satu scene; wipe menyembunyikan lompatan kamera (1 foreground wipe adalah bagian toolkit kit).
8. **Video 540×960, bukan 1080×1920.** Alasan: SwiftShader ±3 dtk/frame di VM 2 core; stills tetap 1080×1920.
9. **Tanpa caption/audio.** VO terkunci tidak boleh diubah; proof fokus visual.
10. **Post glow muka (`screen 0.4`) tidak diterapkan** pada proof video (aturan post kit). Alasan: glow adalah langkah ffmpeg di pipeline PC; belum dijalankan di sini.
11. **Warna kulit/wajah karakter: kit memakai putih `#f8f6f2` untuk semua tokoh.** Sesuai Style Bible (muka putih murni), meskipun SCRIPT bernuansa Indonesia; tidak ada pengubahan warna kulit karena itu bagian dari "locked style".

## Kesimpulan
Proof **menunjukkan** adaptasi Style Kit ke Fiksi berjalan (renderer karakter kit dipakai langsung, dunia 3D ber-ink, kamera kontinu, aksi literal SCRIPT). Proof **belum** memenuhi seluruh bar `docs/08` dan prompt (multi-arah karakter, kepadatan set, occlusion kartu, audio/caption).

Motion QA kit (`qa_motion.py`) pada MP4 proof: **RESULT: PASS** (7/7 target; advisory roll 56,48%, pull-back 29,35%). Ini self-run implementer, bukan verifier independen.
Gate visual: **UNVERIFIED — SELF-QC, PARTIAL**. Bukan PASS independen.
