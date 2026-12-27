# QC anim-v3 Dontol Tahap 5

- File: anim-v3.mp4 750.779.439 byte, sha256 c763cd7585e492ad5cbe07f6c43186c4971f9d555b53ec4d6255f916cc7f830d
- Preview: anim-v3-preview.mp4 111.466.524 byte (crf28, tanpa audio), sha256 21b8ef8230b53321a90eb2d8e8204b431f42180f33ec8d7d36f38d0318a3d1f1
- Format: 1280x720, 30 fps, 20014 frame, 667,13 dtk, 1 stream video h264 saja (tanpa VO/SFX/subtitle/watermark).
- Render GitHub cerita-fiksi-render run 51825701094: chunk selesai 89 dari total 89, merge animation success. Commit kode a6559ba1677116bdb052596670778b5f2b429adf.
- Gate 5 stills pra-render GitHub: r1 run 51824510246 16/16 (temuan: delta item salah arah, Dontol A109 di luar frame), r2 run 51825072834 16/16, r3 run 51825451728 2/2 verifikasi fix jalur masuk. Stills di gate5-stills*/.
- Audit 0,1 dtk file full (qc-0.1s.json): 6671 bin, 0 black, 0 frozen, diff median 6,44, p99 46,55, pop>25 542 bin (cut pindah lokasi + glide antar framing satu lokasi; v2 597). Tidak ada freeze frame penuh.
- Frame tengah 22 aksi jalan di walk-frames/ (A031..A250): tokoh berpindah posisi menyeberang frame, kaki kontak lantai bergantian phase anti-selip, bayangan kontak di bawah kaki, item pegangan ikut (buku A062/A109/A143/A154, helm A076, motor+helm A071/A072, laptop A155/A250, nampan+teh A174, pulpen Raka), tokoh keluar tidak muncul lagi (HIDE warga agen, rekan rapat), posisi akhir nyambung still frasa berikutnya/hold.
- Kamera: creep 0,15%/frame maks 60 frame lalu glide balik 30 frame; antar framing satu lokasi glide smootherstep 24 frame; cut hanya pindah lokasi (LOC).
- Aksi non-jalan tetap pose/frasa PHRASES v2, tanpa filler baru; stillness naskah dipertahankan.
- Catatan jujur: verifier agent segar tidak tersedia di subagent ini, skor rubrik Gate 5 tidak dikarang; QC visual dilakukan sendiri frame tengah 22 walk + stills Gate 5 + audit 0,1 dtk full. Jendela peta A223/A224 sempit (60 frame) sehingga gerak cepat; A143/A153 tokoh keluar frame di tengah jendela sesuai aksi keluar.
