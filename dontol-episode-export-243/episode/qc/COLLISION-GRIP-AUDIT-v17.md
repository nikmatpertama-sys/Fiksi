# Audit collision & grip v17 (seluruh scene Dontol2)

- Scene: **52**; aksi diperiksa: **250** (wajib kontak: 160)
- Pelanggaran invariant data: **0**; ID duplikat: **0**
- Aksi berisiko sisa yang perlu cek visual manual: **38** (lihat daftar)

Invariant yang dicek untuk tiap aksi: contact di dalam window, deskripsi kontak ada,
contact ada di motion_keyframes, release setelah contact, primitive motion didukung world.ts,
target tangan di dalam kartu karakter, endpoint walk wajar, aksi grip punya target.

Batas: audit ini level data + sampel frame animatic; bukan bukti piksel per frame untuk
semua 20.014 frame.

## Pelanggaran invariant

- Tidak ada.

## Aksi berisiko sisa (perlu verifikasi frame)

- A001 (S001) duduk (state awal): contact_without_explicit_hand_prop_target
- A003 (S001) berdiri (state awal): contact_without_explicit_hand_prop_target
- A006 (S001) duduk (state awal): contact_without_explicit_hand_prop_target
- A008 (S001) duduk (state awal): contact_without_explicit_hand_prop_target
- A033 (S006) mulai berdiri: contact_without_explicit_hand_prop_target
- A038 (S007) berjejer (state awal): contact_without_explicit_hand_prop_target
- A039 (S007) berdiri (state awal): contact_without_explicit_hand_prop_target
- A040 (S007) berdiri (state awal): contact_without_explicit_hand_prop_target
- A041 (S007) duduk (state awal): contact_without_explicit_hand_prop_target
- A043 (S007) menonton (state awal): contact_without_explicit_hand_prop_target
- A055 (S010) berdiri: contact_without_explicit_hand_prop_target
- A077 (S014) duduk: contact_without_explicit_hand_prop_target
- A078 (S014) sudah duduk (state awal): contact_without_explicit_hand_prop_target
- A089 (S017) menyandarkan punggung: contact_without_explicit_hand_prop_target
- A118 (S024) mengetik: gripDots_manual_check
- A120 (S024) mendekat, dua baris terbaca jelas: gripDots_manual_check
- A131 (S027) mengangguk sambil tetap memegang buku kecil satu tangan: contact_without_explicit_hand_prop_target
- A136 (S028) mencondongkan badan ikut membaca: contact_without_explicit_hand_prop_target
- A141 (S030) mengangguk: contact_without_explicit_hand_prop_target
- A146 (S031) berdiri (state awal): contact_without_explicit_hand_prop_target
- A149 (S031) bertumpuk (state awal): contact_without_explicit_hand_prop_target
- A157 (S032) mengangguk: contact_without_explicit_hand_prop_target
- A161 (S033) menempel label: gripDots_manual_check
- A162 (S033) menggeser karung beras warga paling depan: gripDots_manual_check, handToProp_manual_check
- A163 (S033) menggeser buku catatan agen: gripDots_manual_check, handToProp_manual_check
- A169 (S035) menumpuk paket terakhir: gripDots_manual_check
- A176 (S037) duduk: contact_without_explicit_hand_prop_target
- A180 (S038) duduk (state awal): contact_without_explicit_hand_prop_target
- A181 (S038) duduk (state awal): contact_without_explicit_hand_prop_target
- A184 (S038) duduk (state awal): contact_without_explicit_hand_prop_target
- A192 (S039) melipat tangan: contact_without_explicit_hand_prop_target
- A195 (S040) kembali menatap tanpa duduk lagi: contact_without_explicit_hand_prop_target
- A196 (S041) menekan tombol: gripDots_manual_check
- A199 (S041) mencondongkan badan membaca: contact_without_explicit_hand_prop_target
- A214 (S046) meletakkan buku kecilnya: gripDots_manual_check
- A217 (S047) berdiri: contact_without_explicit_hand_prop_target
- A229 (S049) duduk (state awal): contact_without_explicit_hand_prop_target
- A231 (S049) duduk (state awal): contact_without_explicit_hand_prop_target
