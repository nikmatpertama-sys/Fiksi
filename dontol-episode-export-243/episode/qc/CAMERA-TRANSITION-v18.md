# Laporan camera movement & transisi v18

Data: `episode/qc/v18-audit.json` (dihitung dari `action-events.json` +
`scene-sequence.json` + `anim.ts` LOC) dan bukti frame di `qc-anim-v18/evidence/`.

## Kamera

| Metrik | v17 (run 10) | v18 | Perubahan |
|---|---|---|---|
| Aksi dengan kamera director (`camDist`) | 249 / 250 | 45 / 250 | −82% aksi |
| Segmen kamera (termasuk `camAlt`) | 266 | 62 | −76,7% |
| Creep zoom 90-frame + goyang sinus | aktif | dihapus | 0 |
| Push-in 3,5% per aksi | aktif | dihapus | 0 |
| Glide ke kunci | 24 frame, selesai 12 frame sesudah kunci mulai (belum sampai di contact_frame) | 18 frame, selesai tepat di awal kunci | kontak terbaca |

Kebijakan v18: kamera **statis** di framing still (1,14× lebih lebar dari still Gate 3)
adalah default. Kamera director hanya aktif untuk aksi yang membawa informasi visual:
`prim=camera` (close-up layar/laptop/ponsel), `prim=establishing` (wide lokasi),
`camAlt` (rangkaian close kontak), `gripDots`, `handTo*`, `propTo` (kontak tangan-prop).
Daftar lengkap 45 aksi ada di `v18-audit.json` → `camera.v18_keyed_actions`.

Bukti frame statis: `static-150`, `static-1200`, `static-2000`, `static-6000`,
`static-10000`, `static-14000`, `static-17000`; pasangan close-up informasi:
`A120-9085/9101`, `A118-9060/9082/9100`, `A161-11688..11735`, `static-2000`
(close-up Raka menunjuk layar "AGN-SKM-02 total 810 paket"; dibandingkan dengan run 10
di `diff-v17-vs-v18.json`).

## Transisi lokasi/waktu

Cut yang dipetakan (`v18-audit.json` → `transitions`), semua memakai dip-hitam 8 frame
(puncak 0,9 di frame cut) ditambah establishing wide untuk lokasi baru:

| Scene | Frame cut | Dari | Ke | Dip v18 |
|---|---|---|---|---|
| S007 | 3061 | rapat-senin (kantor) | halaman-flashback (kampung) | ya + fade naskah A037 |
| S013 | 4985 | halaman-flashback | perjalanan-motor | ya + fade naskah A070 |
| S014 | 5335 | perjalanan-motor | meja-makan (rumah) | ya |
| S022 | 8150 | meja-makan (rumah) | masuk-kantor | ya |
| S022 | 8366 | masuk-kantor | meja-nadia | ya (nama scene beda) |
| S031 | 10875 | meja-nadia | agen-sore | ya + establishing A145 |
| S036 | 12950 | agen-sore | teh-antar (teras malam) | ya + establishing A172 |
| S038 | 13609 | teras malam | rapat-rabu (kantor) | ya + establishing A179 |
| S049 | 16636 | rapat-rabu | presentasi-sebulan | ya + establishing A228 |

Bukti frame: `cut-<frame>-05` (sebelum), `cut-<frame>+00` (cut, gelap), `cut-<frame>+04`,
`cut-<frame>+10` (sesudah, establishing/adegan baru terbaca). Status visual: lihat
`VERIFIER-ANIMATIC-v18.md` (self-QC) — verifikasi independen tetap Gate 5.

## Catatan hasil render run 12 (yang terlihat di frame; dicatat apa adanya)

- Dip cut terverifikasi di frame cut: kecerahan rata-rata frame 5328–5343 turun dari
  ~97 ke 23 tepat di frame 5335 lalu pulih di 5339 (dip + fade naskah).
- Kamera statis default terlihat di banyak frame (`static-*`), dan framing masih
  (1,14× still Gate 3) memang lebih lebar dari kebanyakan kamera director v17;
  karakter jadi lebih kecil di 640×360. Ini konsekuensi kebijakan "statis dulu".
- Close-up informasi utama berfungsi: `static-2000` (A027, Raka menunjuk layar), A102
  (buku, dicek 7750–7850), A120/A196 (laptop + teks), A145/A172/A179/A228
  (establishing). Catatan: teks POV HP V029 tidak termasuk 254 frame bukti yang
  diekstrak run 12; POV hanya dicek di v17, bukan di run 12.
- **Penyimpangan kecil yang belum jelas penyebabnya**: pada A118/A120, key A118
  (9042–9077) baru tampak sebagai dua-shot medium di frame 9078–9083, dan close-up
  A120 penuh baru mulai frame 9084 (2 frame sesudah contact 9082), lalu bertahan
  sampai 9126. A120 contact 9101 tetap tercakup close-up. Kode `world.ts` versi
  commit 776a42e7/37446a57 menghitung kunci [9042–9077] dan [9077–9125]; timing
  render tidak persis sama dengan perhitungan data, jadi tidak diklaim "glide
  selesai tepat di awal kunci" untuk kasus ini. A118 dicatat PARTIAL.
- Efek samping positif: ukuran file animatic turun dari 24,1 MB (v17) ke 12,7 MB
  (v18, run 12) karena kamera jauh lebih jarang bergerak.
