# QC animatic v16 Dontol2 (self-QC; BUKAN verifier independen)

Status: **self-QC PASS untuk item yang diperiksa; Gate 5 / 6 / 7 tetap
UNVERIFIED karena verifier terpisah belum tersedia.** Tidak ada klaim verifikasi
independen.

## File yang diperiksa

- Animatic: `episode/qc/qc-anim-v16/animatic-full.mp4` (di-ignore git; 23.914.504 byte)
- Release asset PUBLIK (tag validasi, bukan final):
  https://github.com/nikmatpertama-sys/Fiksi/releases/download/dontol2-animatic-rcfix2c-run9/dontol2-animatic.mp4
- GitHub Actions run 9 `52303651094`, commit source `9488bdf2` (trigger 4), 89/89 chunk + merge sukses, `verify-chunks.sh` lolos.
- SHA256 `7c5570be8b6356555a8e6d7c9b47102c100fa7320f90050d93f785a6c9f7f9a6`
- ffprobe: h264, 640x360, `30/1` fps, **20.014 frame**, 667,133333 dtk, `yuvj420p`, tanpa audio (animatic internal silent).

Run sebelumnya: run 7 `52295279729` (trigger 2; job 56 tertahan lama di checkout, akhirnya sukses; layout POV lama), run 8 `52299809864` (trigger 3 chunk 450; sukses; QC frame menemukan teks kedua tertutup kolom balasan → diperbaiki di `9488bdf2` lalu run 9).

## Metode

Frame diekstrak dari animatic hasil render (`evidence/`, 34 JPEG 640x360) dan
diperiksa visual. Diff 320x180 grayscale per frame terhadap animatic run 6
(`diff-v6-v16.json`, `scene-diff-v6-v16.json`, 20.014 frame). Tidak ada uji
dengar audio.

## Hasil pemeriksaan visual

| Item | Frame bukti | Temuan |
|---|---|---|
| POV HP Raka V029 (wajib) | 10330, 10460, 10540, 10620, 10668 | Layar penuh hanya chat "Grup Kantor" / Raka; pesan persis naskah: "Tim, agen kampung siap-siap ditutup Jumat ini, ya." + "Dontol, data terakhir wilayahmu tolong dibereskan."; bubble masuk, kalimat kedua disorot, jempol berhenti di atas kolom balasan tanpa mengetik; teks terbaca di 640x360. |
| V028 sumber informasi | 10140, 10240 | Tetap shot 3D singkat: Dontol mengeluarkan ponsel dari saku, buku tetap di tangan lain, Nadia di sebelah. |
| Potong balik reaksi (A140–V030) | 10675, 10720 | Kembali ke 3D tepat setelah POV: Dontol kaget lalu tegang (mulut gelisah, keringat), Nadia menunggu; ponsel masih di tangan sebelum disimpan. |
| A027 papan (hold) | 1938, 1962, 1986 | Papan "Agen Sukamaju/AGN-SKM-02/380 paket/batas sewa 750 paket" terus membesar halus (push-in berlanjut), teks terbaca; bukan freeze. |
| A161 label paket | 11658, 11710, 11739 | Label "SUKAMAJU AGN-SKM-02/Terdaftar" tajam pada paket; DOF mengikuti fokus kamera; Dimas dan pemilik paket kontak. |
| S052 tanaman + keluar | 18450, 18750, 19000, 19500, 20000 | Tanaman foreground kanan tidak menutupi Dontol/Nadia/Raka; jalan keluar ber-step, latar presentasi utuh. |
| Motor | 5020, 5060, 5100 | Helm 3D (kubah, rim, visor, band) terbaca di kepala; Dontol duduk di jok, tangan ke stang; roda berputar (rotasi roda = jarak tempuh). |
| Jalan | 10830, 13250, 13320, 16200, 16260, 18800, 19500 | Ada langkah/ayun kaki, bob dan lean badan; kartu yang menoleh tidak memipih (lebar dikompensasi maks 1,32x). |
| Kedip | tersebar (tiap ~3,4 dtk/aktor) | Tidak semua frame diperiksa; tidak ada mata tertutup permanen di frame bukti. |

Diff run 6 → run 9: median per frame 3,68 (noise render/encode + edit kecil);
perubahan besar nyata: S029 maks 97,9 (362 frame >4, POV), S048 19,1, S016 16,3,
S047 15,0, S044 14,8, S052 13,6. S028 maks 80,7 hanya di frame batas 10309 milik S029.

## Yang belum beres / keterbatasan jujur

1. **Verifier fresh tidak ada.** QC di atas dikerjakan sesi yang sama dengan
   implementasi, jadi Gate 5 bukan PASS independen. Full-quality 1280x720 tidak
   dirender karena menunggu Gate 5 independen.
2. **Karakter masih kartu billboard 2D.** Belum ada rig 2.5D berlayer
   (kepala/torso/lengan/kaki terpisah) dengan view front/3-4/side nyata; hadap
   masih lewat fitur wajah `facing/look` + rotY terbatas, bukan transisi putar
   penuh 360°.
3. **Tabel/kursi:** tidak ada tembus badan yang terlihat di frame bukti, tetapi
   audit collision seluruh 52 scene belum tuntas.
4. **Ekspresi wajah:** masih preset + kedip; belum ada morph halus atau
   perubahan alis/mulut per beat.
5. **Motor:** roda berputar dan suspensi kecil, tetapi penunggang + motor masih
   satu grup kaku (belum ada animasi badan/kaki naik-turun terpisah).
6. **SFX:** sinkron per aksi lemah (lihat `episode/qc/AUDIO-GATE6-AUDIT.md`);
   Gate 6 UNVERIFIED. Tidak ada uji dengar.
7. **Final:** `merge_mode=final` belum dijalankan; penjaga fail-closed sudah
   diuji menolak manifest hilang / Gate 5 UNVERIFIED, dan menerima manifest uji
   valid sampai tahap chunk.
