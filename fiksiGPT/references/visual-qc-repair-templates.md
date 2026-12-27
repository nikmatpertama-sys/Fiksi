# Template bukti regression QC visual

Semua contoh di bawah adalah struktur template, bukan data episode. Ganti semua placeholder dengan nilai dari project yang benar-benar dirender.

## `scene-lock.json`

Gunakan satu entry per scene, dengan `scene_id` sebagai key di bawah `scenes` agar helper dapat mengidentifikasi perubahan lokal per scene.

```json
{
  "episode_id": "<episode>",
  "script_sha256": "<sha256-script-terkunci>",
  "scene_sequence_sha256": "<sha256-scene-sequence>",
  "scenes": {
    "SCN001": {
      "sequence_index": 1,
      "camera": {
        "id": "CAM001",
        "position": [0, 0, 0],
        "rotation": [0, 0, 0],
        "lens": 35,
        "framing": "<framing-aktual>",
        "focus_target": "<target-aktual>",
        "move_frames": [0, 90]
      },
      "actors": {
        "<actor-id>": {
          "root_position": [0, 0, 0],
          "root_rotation": [0, 0, 0],
          "scale": [1, 1, 1]
        }
      },
      "props": {
        "<prop-id>": {
          "position": [0, 0, 0],
          "rotation": [0, 0, 0],
          "scale": [1, 1, 1],
          "initial_holder": "none",
          "end_holder": "none"
        }
      },
      "layer_order": ["background", "actors", "props", "foreground"],
      "text_safe_areas": {
        "<screen-id>": [0, 0, 1, 1]
      },
      "layout_notes": "<batas-layout-yang-dikunci>"
    }
  }
}
```

Nilai transform dan framing harus diambil dari scene/code yang menghasilkan baseline. Jangan mengisi angka contoh di atas sebagai nilai produksi.

## `allowed-scene-changes.json`

Bila satu nilai terkunci benar-benar merupakan akar penyebab, izinkan hanya path yang tepat dan sebutkan aksi terdampak. Path menggunakan JSON Pointer. Path yang disebut boleh mencakup anak turunannya.

```json
{
  "action_changes": [
    {
      "action_id": "A012",
      "fields": ["start_frame", "motion_frame", "contact_frame", "end_frame"],
      "reason": "<alasan-teknis-yang-didukung-bukti>"
    }
  ],
  "scene_changes": [
    {
      "scene_id": "SCN001",
      "paths": ["/scenes/SCN001/props/PROP01/position"],
      "action_ids": ["A012"],
      "reason": "<akar-penyebab-dan-bukti-frame>"
    }
  ]
}
```

Gunakan array kosong jika tidak ada perubahan yang diizinkan. Jangan menambahkan izin global seperti `/scenes` atau `/`.

## `failure-clusters.md`

Satu cluster per akar penyebab, bukan satu cluster per gejala:

| Field | Isi |
|---|---|
| Root cause ID | ID unik, misalnya `RC-PROP-01` |
| Kategori | `prop_contact`, `prop_parenting`, `prop_stack_state`, `hand_occlusion`, `screen_text_safe_area`, `scene_order`, `camera_framing`, atau `other` |
| Aksi terdampak | Daftar `Axxx`, sumber `Vxxx`, serta scene ID |
| Bukti | Frame/timestamp dan deskripsi gejala yang benar-benar terlihat |
| Akar penyebab | Penjelasan teknis yang dapat diuji, bukan dugaan umum |
| Owner | Satu modul/komponen yang bertanggung jawab |
| Batch fix | Perubahan terkecil yang memperbaiki penyebab bersama |
| Risiko regresi | Aksi PASS yang berbagi rig, prop, scene, kamera, layer, atau state |
| Pemeriksaan ulang | Aksi/scene yang wajib diperiksa setelah fix |

## `action-proof.csv`

Header kanonis:

```csv
action_id,source_visual_id,scene_id,sequence_index,actor,target,start_frame,motion_frame,contact_frame,release_frame,end_frame,verdict,failure_category,root_cause_id,evidence_start,evidence_motion,evidence_contact,evidence_end,notes
```

Ketentuan:
- Satu baris unik untuk setiap `Axxx`; `sequence_index` mengikuti urutan naskah.
- `verdict` hanya `PASS` atau `FAIL`.
- Bukti frame/timestamp harus menunjuk bukti dari animatic/file yang diperiksa, bukan frame ilustrasi yang dibuat terpisah.
- `contact_frame`/`release_frame` boleh kosong hanya untuk aksi yang memang tidak melibatkan kontak/pelepasan; tulis alasannya di `notes`.
- Setiap baris FAIL wajib mengisi `failure_category` dan `root_cause_id` setelah pengelompokan akar penyebab dibuat.
