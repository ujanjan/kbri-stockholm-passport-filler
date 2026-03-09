"""
Passport form filler for formulir-paspor.pdf
Edit FORM_DATA below, then run: python3 fill_passport.py
"""
import os
import pymupdf

PDF_IN    = "formulir-paspor.pdf"
PDF_OUT   = "output/formulir-paspor-filled.pdf"
PHOTO_IN  = "photo.jpg"               # path to passport photo JPEG, or "" to skip
PHOTO_BOX = pymupdf.Rect(248, 271, 354, 401)  # PAS PHOTO 3x4 box on page 3

# ─── FILL IN YOUR DATA HERE ──────────────────────────────────────────────────
FORM_DATA = {
    # Section 1 – Permohonan
    "tgl_permohonan":         "",   # DDMMYY e.g. "090326"
    "permohonan_a":           "",   # A. BARU: 1=Paspor Baru 48Hal, 2=Paspor 24Hal, 3=SPLP
    "permohonan_b":           "",   # B. PENGGANTIAN: 1=Habis Berlaku, 2=Halaman Penuh, 3=Hilang, 4=Rusak, 5=Lain-lain
    "permohonan_c":           "",   # C. PERUBAHAN: 1=Nama, 2=Alamat Tempat Tinggal, 3=Lain-lain

    # Section 2 – Data pribadi
    "nama_lengkap":           "",
    "jenis_kelamin":          "",   # "L" or "P"
    "nama_alias":             "",
    "tinggi_badan":           "",   # cm, e.g. "165"
    "tempat_lahir":           "",
    "tgl_lahir":              "",   # DDMMYY
    "nomor_identitas":        "",   # 16-digit KTP
    "tgl_dikeluarkan_id":     "",   # DDMMYY
    "tempat_dikeluarkan":     "",
    "berlaku_sd":             "",   # DDMMYY, or "" if permanent
    "pekerjaan":              "",
    "alamat_kantor":          "",
    "telp_kantor":            "",
    "alamat_indonesia":       "",
    "telp_indonesia":         "",
    "alamat_luar_negeri":     "",
    "telp_luar_negeri":       "",
    "email":                  "",
    "status_sipil":           "",   # "1"=Kawin "2"=Tidak Kawin "3"=Cerai Mati "4"=Cerai Hidup

    # Data keluarga (page 2)
    "nama_ibu":               "",
    "tempat_lahir_ibu":       "",
    "kewarganegaraan_ibu":    "",
    "tgl_lahir_ibu":          "",   # DDMMYY
    "nama_ayah":              "",
    "tempat_lahir_ayah":      "",
    "kewarganegaraan_ayah":   "",
    "tgl_lahir_ayah":         "",   # DDMMYY
    "alamat_ortu":            "",
    "telp_ortu":              "",
    "nama_pasangan":          "",
    "jenis_pasangan":         "",   # "SUAMI" or "ISTRI"
    "tempat_lahir_pasangan":  "",
    "kewarganegaraan_pasangan": "",
    "tgl_lahir_pasangan":     "",   # DDMMYY
    "alamat_pasangan":        "",
    "telp_pasangan":          "",

    # Emergency contact – section 4 (page 2): abroad contact info
    "darurat_nama":           "",
    "darurat_alamat":         "",
    "darurat_telp":           "",
    "darurat_hp":             "",

    # Emergency contact – section 4 continued (page 3): Indonesia contact info
    "darurat_nama_indonesia":   "",
    "darurat_alamat_indonesia": "",
    "darurat_telp_indonesia":   "",
    "darurat_hp_indonesia":     "",
}
# ─────────────────────────────────────────────────────────────────────────────

FONT     = "helv"
FS       = 8.5     # font size
BLACK    = (0, 0, 0)

# ── Precise cell geometry (measured from PDF drawing paths) ──────────────────
# Row type            | cells | x_start | cell_w  | step
# 24-cell page-1 left |  24   |  72.50  | 15.000  | 15.480
# 30-cell full rows   |  30   |  72.50  | 15.240  | 15.720
# right-side 6-cell   |   6   | 453.94  | 14.880  | 15.360
# TGL PERMOHONAN      |   6   | 452.50  | 14.200  | 14.680
# split-left (13)     |  13   |  72.50  | 13.440  | 13.920
# split-telp p1 (13)  |  13   | 365.11  | 13.440  | 13.920
# split-telp p2/3(13) |  13   | 360.55  | 13.440  | 13.920
# triple-tempat(13)   |  13   |  72.50  | 13.440  | 13.920
# triple-kewarga(13)  |  13   | 264.77  | 13.200  | 13.680
# triple-tgl   (6)    |   6   | 453.94  | 14.880  | 15.360


def write_chars(page, text: str, x0: float, y_bot: float,
                cell_w: float, step: float, max_n: int = 99):
    """Place characters centred in their cells. y_bot = y of bottom border."""
    text = str(text or "").upper()[:max_n]
    y = y_bot - 2.5
    for i, ch in enumerate(text):
        x = x0 + i * step + cell_w / 2.0 - 3.0
        page.insert_text((x, y), ch, fontname=FONT, fontsize=FS, color=BLACK)


def mark_x(page, x0, y0, x1, y1):
    """Draw an X inside a checkbox rectangle."""
    r = pymupdf.Rect(x0 + 1, y0 + 1, x1 - 1, y1 - 1)
    page.draw_line(r.tl, r.br, color=BLACK, width=1)
    page.draw_line(r.tr, r.bl, color=BLACK, width=1)


def write_in_box(page, text: str, x0, y0, x1, y1):
    """Write short text (1–2 chars) centred in a small box."""
    page.insert_text((x0 + 2, y1 - 2.5), str(text),
                     fontname=FONT, fontsize=FS, color=BLACK)


# ── Shorthands for each row type ─────────────────────────────────────────────
def w24(page, text, y_bot, max_n=24):
    write_chars(page, text, 72.50, y_bot, 15.000, 15.480, max_n)

def w30(page, text, y_bot, max_n=30):
    write_chars(page, text, 72.50, y_bot, 15.240, 15.720, max_n)

def w30p3(page, text, y_bot, max_n=30):
    write_chars(page, text, 72.50, y_bot, 15.120, 15.600, max_n)

def w6r(page, text, y_bot, max_n=6):   # right-side 6-cell date
    write_chars(page, text, 453.94, y_bot, 14.880, 15.360, max_n)

def w6tgl(page, text, y_bot):           # TGL PERMOHONAN 6-cell
    write_chars(page, text, 452.50, y_bot, 14.200, 14.680, 6)

def w_split_left(page, text, y_bot, max_n=13):   # left part of TELP split row
    write_chars(page, text, 72.50, y_bot, 13.440, 13.920, max_n)

def w_telp_p1(page, text, y_bot, max_n=13):     # TELP section page 1
    write_chars(page, text, 365.11, y_bot, 13.440, 13.920, max_n)

def w_telp_p23(page, text, y_bot, max_n=13):    # TELP section page 2 & 3
    write_chars(page, text, 360.55, y_bot, 13.440, 13.920, max_n)

def w_tri_tempat(page, text, y_bot, max_n=13):  # TEMPAT LAHIR in triple-split
    write_chars(page, text, 72.50,  y_bot, 13.440, 13.920, max_n)

def w_tri_kewarga(page, text, y_bot, max_n=13): # KEWARGANEGARAAN in triple-split
    write_chars(page, text, 264.77, y_bot, 13.200, 13.680, max_n)

def w_tri_tgl(page, text, y_bot, max_n=6):     # TGL LAHIR in triple-split
    write_chars(page, text, 453.94, y_bot, 14.880, 15.360, max_n)


def insert_photo(page, photo_path: str, box: pymupdf.Rect):
    """Center-crop photo to match box aspect ratio, then insert without stretching."""
    photo_doc  = pymupdf.open(photo_path)
    photo_page = photo_doc[0]
    img_w = photo_page.rect.width
    img_h = photo_page.rect.height
    box_aspect = box.width / box.height   # target w/h ratio
    img_aspect = img_w / img_h

    if img_aspect > box_aspect:
        # Image wider than box → trim sides, keep full height
        crop_w = img_h * box_aspect
        x0 = (img_w - crop_w) / 2
        clip = pymupdf.Rect(x0, 0, x0 + crop_w, img_h)
    else:
        # Image taller than box → trim top/bottom, favor top (face stays in frame)
        crop_h = img_w / box_aspect
        y0 = (img_h - crop_h) / 4       # slight upward bias for face
        clip = pymupdf.Rect(0, y0, img_w, y0 + crop_h)

    # Scale so rendered pixmap is ~3× the box width (good print quality, bounded size)
    scale  = (box.width * 3) / clip.width
    mat    = pymupdf.Matrix(scale, scale)
    cropped_pix = photo_page.get_pixmap(matrix=mat, clip=clip)
    # Inset 1pt so the box border stays visible on all sides
    inner = box + (1, 1, -1, -1)
    page.insert_image(inner, pixmap=cropped_pix)


def split30(text: str):
    """Word-aware split: fit complete words up to 30 chars on line 1, rest on line 2."""
    t = str(text or "").upper().strip()
    if len(t) <= 30:
        return t, ""
    cut = t.rfind(" ", 0, 30)   # last space within first 30 chars
    if cut == -1:
        return t[:30], t[30:43] # single token > 30 chars: hard cut
    return t[:cut], t[cut + 1:cut + 14]


# ─────────────────────────────────────────────────────────────────────────────
def fill_form(data: dict):
    os.makedirs(os.path.dirname(PDF_OUT), exist_ok=True)
    doc = pymupdf.open(PDF_IN)
    p0, p1, p2 = doc[0], doc[1], doc[2]

    # ── PAGE 1 ────────────────────────────────────────────────────────────────

    # TGL PERMOHONAN
    w6tgl(p0, data["tgl_permohonan"], 268.3)

    # PERMOHONAN type (write sub-choice number in the checkbox)
    if data.get("permohonan_a"):
        write_in_box(p0, data["permohonan_a"], 168.5, 256.6, 179.2, 266.1)
    if data.get("permohonan_b"):
        write_in_box(p0, data["permohonan_b"], 168.5, 273.6, 179.2, 283.2)
    if data.get("permohonan_c"):
        write_in_box(p0, data["permohonan_c"], 168.5, 288.7, 179.2, 298.2)

    # NAMA LENGKAP (2 × 24-cell rows)
    nama = (data["nama_lengkap"] or "").upper()
    w24(p0, nama[:24],  335.0)
    w24(p0, nama[24:48], 354.0)

    # JENIS KELAMIN – mark X in the checkbox before L or P
    jk = (data["jenis_kelamin"] or "").upper().strip()
    if jk == "L":
        mark_x(p0, 453.9, 341.4, 471.4, 352.1)
    elif jk == "P":
        mark_x(p0, 507.9, 341.4, 525.4, 352.1)

    # NAMA ALIAS + TINGGI BADAN
    w24(p0, data["nama_alias"], 389.0)
    write_chars(p0, data["tinggi_badan"], 453.90, 387.4, 20.60, 21.08, 3)

    # TEMPAT LAHIR + TGL LAHIR
    w24(p0, data["tempat_lahir"],    425.2)
    w6r(p0,  data["tgl_lahir"],      425.2)

    # NOMOR IDENTITAS + TGL DIKELUARKAN
    w24(p0, data["nomor_identitas"], 460.0)
    w6r(p0,  data["tgl_dikeluarkan_id"], 460.0)

    # TEMPAT DIKELUARKAN + BERLAKU S.D.
    w24(p0, data["tempat_dikeluarkan"], 495.0)
    w6r(p0,  data["berlaku_sd"],        495.0)

    # PEKERJAAN (30-cell full row)
    w30(p0, data["pekerjaan"], 530.0)

    # ALAMAT KANTOR
    al1, al2 = split30(data["alamat_kantor"])
    w30(p0, al1, 566.0)
    w_split_left(p0, al2,              587.0)
    w_telp_p1(p0, data["telp_kantor"], 587.0)

    # ALAMAT INDONESIA
    al1, al2 = split30(data["alamat_indonesia"])
    w30(p0, al1, 623.0)
    w_split_left(p0, al2,                  644.0)
    w_telp_p1(p0, data["telp_indonesia"],  644.0)

    # ALAMAT LUAR NEGERI
    al1, al2 = split30(data["alamat_luar_negeri"])
    w30(p0, al1, 680.0)
    w_split_left(p0, al2,                  701.0)
    w_telp_p1(p0, data["telp_luar_negeri"], 701.0)

    # EMAIL
    w30(p0, data["email"], 737.0)

    # STATUS SIPIL
    ss = (data["status_sipil"] or "").strip()
    if ss in ("1", "2", "3", "4"):
        write_in_box(p0, ss, 163.1, 741.8, 183.9, 752.5)

    # ── PAGE 2 ────────────────────────────────────────────────────────────────

    # NAMA IBU
    w30(p1, data["nama_ibu"], 118.0)
    w_tri_tempat( p1, data["tempat_lahir_ibu"],      154.0)
    w_tri_kewarga(p1, data["kewarganegaraan_ibu"],   154.0)
    w_tri_tgl(    p1, data["tgl_lahir_ibu"],         154.0)

    # NAMA AYAH
    w30(p1, data["nama_ayah"], 203.0)
    w_tri_tempat( p1, data["tempat_lahir_ayah"],     238.0)
    w_tri_kewarga(p1, data["kewarganegaraan_ayah"],  238.0)
    w_tri_tgl(    p1, data["tgl_lahir_ayah"],        238.0)

    # ALAMAT ORANG TUA
    al1, al2 = split30(data["alamat_ortu"])
    w30(p1, al1, 288.0)
    w_split_left(p1, al2,              309.0)
    w_telp_p1(p1, data["telp_ortu"],   309.0)

    # NAMA SUAMI/ISTRI + checkbox
    w30(p1, data["nama_pasangan"], 366.0)
    jp = (data["jenis_pasangan"] or "").upper().strip()
    if jp == "SUAMI":
        mark_x(p1, 326.5, 332.2, 345.0, 342.9)
    elif jp == "ISTRI":
        mark_x(p1, 444.7, 332.2, 465.5, 342.9)

    # PASANGAN TEMPAT/KEWARGA/TGL
    w_tri_tempat( p1, data["tempat_lahir_pasangan"],      401.0)
    w_tri_kewarga(p1, data["kewarganegaraan_pasangan"],   401.0)
    w_tri_tgl(    p1, data["tgl_lahir_pasangan"],         401.0)

    # ALAMAT PASANGAN
    al1, al2 = split30(data["alamat_pasangan"])
    w30(p1, al1, 437.0)
    w_split_left(p1, al2,                   458.0)
    w_telp_p1(p1, data["telp_pasangan"],    458.0)

    # DARURAT – 3 rows (nama + 2 full address rows) + TELP split
    w30(p1, data["darurat_nama"], 642.0)
    da_l1, da_rest = split30((data["darurat_alamat"] or ""))
    da_l2, _ = split30(da_rest)
    w30(p1, da_l1, 685.0)
    w30(p1, da_l2, 706.0)
    w_split_left(p1, data["darurat_telp"], 749.0)
    w_telp_p23(  p1, data["darurat_hp"],   749.0)

    # ── PAGE 3 – Emergency contact continued ─────────────────────────────────
    # Same contact person as page 2 section 4, but their Indonesia address/phone

    w30p3(p2, data["darurat_nama_indonesia"], 103.0)

    al1, al2 = split30(data["darurat_alamat_indonesia"])
    w30p3(p2, al1, 146.0)
    w30p3(p2, al2, 168.0)

    w_split_left(p2, data["darurat_telp_indonesia"], 214.0)
    w_telp_p23(  p2, data["darurat_hp_indonesia"],   214.0)

    # PAS PHOTO 3x4 on page 3
    if PHOTO_IN:
        insert_photo(p2, PHOTO_IN, PHOTO_BOX)

    doc.save(PDF_OUT)
    print(f"Saved → {PDF_OUT}")


if __name__ == "__main__":
    fill_form(FORM_DATA)
