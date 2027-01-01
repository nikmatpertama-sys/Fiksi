# STYLE MATCH REVIEW — Environment Upgrade v2 (Portrait Proof, SELF-QC)

- Branch: `rebuild/fiksi-ricksclips-environment-upgrade` dari `01da764d609b70c3b9f3b83b0591bcc28d1b2979`
- Proof: `proof/stills/*.png` (1080×1920), `proof/scene-proof/fiksi-env-proof-16s-1080x1920.mp4` (16,5 dtk, 30 fps, 495 frame)
- Status review: **SELF-QC / VISUAL GATE UNVERIFIED** — belum ada verifier independen; approval user belum ada.
- Renderer: three.js Style Kit (bukan Blender/EEVEE — UNAVAILABLE).

## A. Identitas Style Kit (dijaga, locked)
| Kriteria | Bukti | Status |
|---|---|---|
| Karakter tetap kartu 2D `rick.js` unlit, wajah putih, garis tebal | Semua still & frame; `rick.js` tidak berubah (diff kosong) | PASS |
| Tidak ada konversi ke 3D/chibi/low-poly | `project/web/rick.js`, `cast.js` identik dengan handoff | PASS |
| Prop/set tiga dimensi toon, outline gelap, kayu/tekstur | `stills/office-wide.png`, `kampung-detail-sacks.png` | PASS |
| Palet hangat, kontras terang, bayangan matahari terarah | `stills/office-medium-raka.png`, `kampung-wide.png` | PASS |
| Bahasa & tanda di layar (Agen Sukamaju, AGN-SKM-02, 380 paket, batas sewa 750, RUMAH PAK DARMA, PADI SUKAMAJU) | `office-wide`, `office-macro-chart`, `kampung-detail-sacks` | PASS |

## B. Kriteria environment (docs/08 — versi yang dapat dicapai tanpa Blender)
| Kriteria | Bukti | Status |
|---|---|---|
| Kantor terasa 3D & berlapis (plafon, dinding, jendela, luar, furnitur, properti meja) | `office-wide.png` | PASS (self-QC) |
| Plafon & pencahayaan tidak gelap | `office-wide.png`, `office-detail-scale.png` | PASS |
| Jendela memperlihatkan dunia luar (jalan, rumah, lampu, pohon, jemuran) | `office-wide.png`, `office-medium-raka.png` | PASS |
| Kampung berlapis: rumah, teras, pagar, sawah, pohon, kabel, langit | `kampung-wide.png`, `kampung-character.png` | PASS |
| Kerapatan set setara referensi Blender (30 bangunan, hewan, kerumunan) | perbandingan kualitatif | **PARTIAL** — meningkat, belum setara |
| Material tidak flat semua (kayu, beton, goni, kaca, logam) | still detail | PASS (toon, bukan PBR) |

## C. Integrasi 2D/3D
| Kriteria | Bukti | Status |
|---|---|---|
| Kontak lantai/kursi benar (tidak berdiri di atas kursi) | `office-wide.png`, `office-medium-group.png` (pose sit) | PASS |
| Bayangan kontak + cast shadow kartu | `office-wide.png`, `kampung-character.png` | PASS |
| Occlusion objek 3D di depan kartu 2D | troli paket: `office-medium-dontol.png`; pagar & keranjang: `kampung-character.png`, `kampung-wide.png` | PASS (self-QC) |
| Skala karakter vs furnitur masuk akal | `office-medium-dontol.png`, `office-detail-scale.png` | PASS |
| DOF tidak mengaburkan latar | `office-medium-busari.png`, `office-medium-dontol.png` | PASS |
| Tampilan samping/belakang karakter | kartu depan saja (`rick.js` locked) | N/A (batas diketahui) |

## D. Framing / komposisi Portrait 9:16
| Kriteria | Bukti | Status |
|---|---|---|
| Wide kantor: semua karakter utama terlihat, layar & teks terbaca | `office-wide.png` | PASS |
| Macro chart: seluruh grafik + angka dalam frame | `office-macro-chart.png` | PASS |
| Medium Dontol (laugh): wajah besar, ekspresi gugup, buku/pulpen, latar konteks | `office-medium-dontol.png` | PASS |
| Medium Raka (point): papan PROSEDUR + layar + Raka | `office-medium-raka.png` | PASS |
| Medium Bu Sari (knock): meja, cangkir, rak, Sari | `office-medium-busari.png` | PASS |
| Reverse Dontol: stern, buku, pulpen, jam, papan, fotokopi | `office-reverse-dontol.png` | PASS |
| Detail prop: timbangan + kardus berlabel di meja | `office-detail-scale.png` | PASS |
| Kampung detail: sign + teras + karung PADI SUKAMAJU | `kampung-detail-sacks.png` | PASS |
| Kampung karakter: Dontol kecil + rumah + jemuran + occlusion | `kampung-character.png` | PASS |
| Kampung wide: rumah, sawah, aktor, langit, pohon | `kampung-wide.png` | PASS |
| Tidak ada cut/lompatan kamera liar di transisi | frame tiap 5: `proof/scene-proof/sequential-frames/` | PASS (sampling) |

## E. Keterbatasan & yang belum diverifikasi
- Blender/EEVEE **tidak dipakai** (UNAVAILABLE).
- Plafon mengisi puncak frame wide (konsekuensi 9:16).
- Sebagian material masih sangat toon (kardus = tekstur kayu; karung kotak; keranjang low-poly).
- Audio/VO/subtitle tidak ada di proof.
- **Independent visual verification: belum ada. User approval: belum ada.**
- Pemutaran penuh MP4 oleh manusia: **belum** (agent hanya decode penuh + sampling frame).

## F. Rekomendasi langkah berikut
1. User memutar MP4 penuh + membuka still, lalu beri approve/revisi.
2. Bila lingkungan dengan Blender + GPU tersedia, port set ke Blender/EEVEE dan bandingkan ulang terhadap `docs/08` & referensi Style Kit.
3. Bila setuju, lanjut ke episode penuh (audio terkunci) setelah gate user.
