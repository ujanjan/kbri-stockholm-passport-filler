# kbri-stockholm-passport-filler

A tool to help fill the Indonesian Embassy (Stockholm) passport application form (`formulir-paspor.pdf`) programmatically. You provide your data in the script, and it places the characters into the form's individual boxes — no manual typing into the PDF needed.

> **Disclaimer:** This project is not affiliated with or endorsed by KBRI Stockholm or the Indonesian government. It is an independent tool made to simplify filling out the form. Always verify the output before submitting.

The blank form template (`formulir-paspor.pdf`) is the official form from the Indonesian Embassy in Stockholm:

- Form direct link: https://kemlu.go.id/files/childmenu/additional_file/1754983663689aecef6f0f7_Form_Paspor_Baru___Rev__1_.pdf
- Source page: https://kemlu.go.id/stockholm/pelayanan-perwakilan/pelayanan-konsuler/paspor-republik-indonesia

## Requirements

```
pip install pymupdf
```

## Files

| File | Purpose |
|------|---------|
| `formulir-paspor.pdf` | Blank 3-page form (read-only, do not modify) |
| `fill_passport.py` | Fill in your data here and run |

## Usage

1. Edit `FORM_DATA` in `fill_passport.py`
2. Set `PHOTO_IN` to your passport photo path (or `""` to skip)
3. Run:

```bash
python3 fill_passport.py
```

Output is saved to `output/formulir-paspor-filled.pdf`.

## FORM_DATA fields

### Page 1

| Field | Format | Notes |
|-------|--------|-------|
| `tgl_permohonan` | `DDMMYY` | Date of application |
| `permohonan_a` | `1`–`3` or `""` | A. BARU: 1=Paspor 48Hal, 2=Paspor 24Hal, 3=SPLP |
| `permohonan_b` | `1`–`5` or `""` | B. PENGGANTIAN: 1=Habis Berlaku, 2=Halaman Penuh, 3=Hilang, 4=Rusak, 5=Lain-lain |
| `permohonan_c` | `1`–`3` or `""` | C. PERUBAHAN: 1=Nama, 2=Alamat, 3=Lain-lain |
| `nama_lengkap` | string | Up to 48 characters across two rows |
| `jenis_kelamin` | `"L"` or `"P"` | Marks an X in the checkbox |
| `nama_alias` | string | |
| `tinggi_badan` | string | Height in cm, e.g. `"165"` |
| `tempat_lahir` | string | |
| `tgl_lahir` | `DDMMYY` | |
| `nomor_identitas` | string | 16-digit KTP number |
| `tgl_dikeluarkan_id` | `DDMMYY` | KTP issue date |
| `tempat_dikeluarkan` | string | |
| `berlaku_sd` | `DDMMYY` or `""` | KTP expiry, leave blank if permanent |
| `pekerjaan` | string | |
| `alamat_kantor` | string | Word-wraps across two rows |
| `telp_kantor` | string | |
| `alamat_indonesia` | string | Word-wraps across two rows |
| `telp_indonesia` | string | |
| `alamat_luar_negeri` | string | Word-wraps across two rows |
| `telp_luar_negeri` | string | |
| `email` | string | |
| `status_sipil` | `"1"`–`"4"` | 1=Kawin, 2=Tidak Kawin, 3=Cerai Mati, 4=Cerai Hidup |

### Page 2

| Field | Format | Notes |
|-------|--------|-------|
| `nama_ibu` | string | |
| `tempat_lahir_ibu` | string | |
| `kewarganegaraan_ibu` | string | |
| `tgl_lahir_ibu` | `DDMMYY` | |
| `nama_ayah` | string | |
| `tempat_lahir_ayah` | string | |
| `kewarganegaraan_ayah` | string | |
| `tgl_lahir_ayah` | `DDMMYY` | |
| `alamat_ortu` | string | Word-wraps |
| `telp_ortu` | string | |
| `nama_pasangan` | string | Spouse name |
| `jenis_pasangan` | `"SUAMI"` or `"ISTRI"` | Marks an X in the checkbox |
| `tempat_lahir_pasangan` | string | |
| `kewarganegaraan_pasangan` | string | |
| `tgl_lahir_pasangan` | `DDMMYY` | |
| `alamat_pasangan` | string | Word-wraps |
| `telp_pasangan` | string | |
| `darurat_nama` | string | Emergency contact abroad |
| `darurat_alamat` | string | Word-wraps across two rows |
| `darurat_telp` | string | |
| `darurat_hp` | string | |

### Page 3

| Field | Format | Notes |
|-------|--------|-------|
| `darurat_nama_indonesia` | string | Emergency contact in Indonesia (can differ from abroad contact) |
| `darurat_alamat_indonesia` | string | Word-wraps across two rows |
| `darurat_telp_indonesia` | string | |
| `darurat_hp_indonesia` | string | |

## Passport photo

Set `PHOTO_IN` to a JPEG path. The image is center-cropped to the 3×4 box aspect ratio without stretching. High-DPI source images are handled automatically — output size is bounded regardless of source resolution.

Leave `PHOTO_IN = ""` to skip photo insertion.
