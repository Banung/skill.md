#!/usr/bin/env python3
"""
metrik.py - Pengukur metrik gaya, wacana, dan format AI untuk teks bahasa Indonesia.

Menghitung 9 metrik berambang (panjang kalimat, simpangan baku, kalimat panjang,
koordinasi klausa, konektor klise, verba ringan, enumerasi 'seperti', frekuensi
'merupakan', dan tanda pisah em/en dash) serta diagnostik wacana, format Markdown,
dan kaidah EYD.

Penggunaan:
    python3 metrik.py file.md --preset teknis
    python3 metrik.py file.md --preset akademik
    python3 metrik.py - --preset semiformal < teks.txt
"""

import argparse
import re
import statistics
import sys

KONEKTOR = [
    "Selain itu", "Namun demikian", "Di sisi lain", "Oleh karena itu",
    "Dengan demikian", "Lebih lanjut", "Sementara itu", "Akan tetapi",
    "Oleh sebab itu", "Walaupun demikian", "Sayangnya", "Di samping itu",
    "Lebih jauh lagi", "Sehubungan dengan itu",
]

VERBA_PENGOSONG = r"melakukan|memberikan|mengalami|melaksanakan|menjalankan|mengadakan"
NOMINA_TURUNAN = r"(?:pe|ke)(?!pada\b|tika\b|mbali\b|mudian\b|luar\b|dua\b|tiga\b)[a-z]{3,}"
POLA_VERBA_RINGAN = re.compile(r"\b(?:" + VERBA_PENGOSONG + r")\s+" + NOMINA_TURUNAN + r"\b", re.I)

PEMADAT = re.compile(
    r"\b(?:akan|telah|sudah|dapat|bisa|suatu|untuk|yang|melalui|hal|merupakan|"
    r"adalah|dilakukan|terhadap|tersebut|ini|itu)\b",
    re.I,
)

POLA_KOORDINASI = re.compile(
    r",\s*(?:dan|serta|lalu|kemudian|sehingga|sedangkan|tetapi)\b",
    re.I,
)

FRASA_KOSONG = [
    "sangat penting", "tidak dapat dipungkiri", "tak dapat dipungkiri",
    "memegang peranan penting", "menjadi kunci utama", "menjadi faktor kunci",
    "berperan vital", "aspek vital", "tak lepas dari", "semakin krusial",
    "patut diperhatikan", "menjadi sorotan", "di tengah derasnya",
    "di era digital", "di era modern", "seiring dengan perkembangan",
    "dapat disimpulkan bahwa", "sebagai penutup",
]

POLA_SANGKAL = re.compile(
    r"\bbukan\s+berarti\b"
    r"|\bbukan\s+sekadar\b[^.!?]{0,80}?\bmelainkan\b"
    r"|\bbukan\s+[^.,!?]{1,60},\s*melainkan\b",
    re.I,
)

POLA_PEMBUKA_MONOTON = re.compile(
    r"^(?:Pertanyaannya sederhana|Gagasannya sederhana|Idenya (?:sederhana|sesederhana)|"
    r"Intinya sederhana|Hasilnya tegas|Prosedurnya begini|Cara membacanya begini|"
    r"Mari kita (?:lihat|mulai|bahas)|Konsekuensinya,|Perhatikan bahwa|Jujur saja,|"
    r"Pesan utamanya jelas|Perbedaan ini penting|"
    r"Di situlah\b[^.!?]{0,60}\byang sebenarnya)\b",
    re.I,
)

POLA_EKOR_PENEGAS = re.compile(
    r",\s*(?:(?:sekaligus|seraya|yang sekaligus|sehingga turut)\s+"
    r"(?:mencerminkan|menegaskan|menggarisbawahi|memperkuat|memastikan|menunjukkan komitmen|menyoroti)"
    r"|(?:mencerminkan|menggarisbawahi|menegaskan pentingnya|menyoroti pentingnya))\b",
    re.I,
)

POLA_MUSUH_IMAJINER = re.compile(
    r"\b(?:saya tidak mengatakan bahwa|ini bukan (?:semata-mata|hanya) soal|"
    r"pendekatan yang menggoda adalah|mungkin ada yang beranggapan|"
    r"pada intinya,?\s+pertanyaan sebenarnya|pertanyaan sebenarnya adalah|"
    r"yang paling menentukan pada dasarnya|menjadi jebakan ketika|"
    r"menandai titik balik|membuka era baru|masa depan terlihat cerah)\b",
    re.I,
)

POLA_CELAH_SPEKULATIF = re.compile(
    r"\b(?:meskipun detail spesifik(?:nya)? tidak|tidak terdokumentasi secara luas|"
    r"berdasarkan informasi yang tersedia hingga|hingga batas pengetahuan|"
    r"kemungkinan besar (?:didirikan|dirancang|dibangun|berasal|mulai))\b",
    re.I,
)

POLA_META_DOKUMEN = re.compile(
    r"\b(?:bagian ini (?:disusun|diorganisasi|membahas cara)|"
    r"tabel di bawah ini membandingkan|"
    r"ditambahkan untuk menggantikan (?:pendekatan|metode|cara) sebelumnya)\b",
    re.I,
)

POLA_KAPITAL_PENEKANAN = re.compile(
    r"\b(?=[A-Z\s]*[A-Z]{4,})[A-Z]{2,}(?:\s+[A-Z]{2,}){2,}\b"
)

POLA_KUTIP_PENDEK = re.compile(
    r'["\u201c]([^"\u201d\n]{2,35})["\u201d]'
)

VERBA_LAPOR = (
    r"menunjukkan|menjelaskan|membahas|memperlihatkan|membuktikan|menyimpulkan|"
    r"menyatakan|mengungkapkan|menguraikan|memaparkan|menghasilkan|diperoleh"
)
POLA_SUBJEK_HILANG = re.compile(
    r"^(?:Dalam|Pada|Di dalam|Bagi|Menurut)\s+[^,]{3,60}?\s+(?:ini\s+|tersebut\s+)?(?:"
    + VERBA_LAPOR
    + r")\b",
    re.I,
)

POLA_KONJ_GANDA = re.compile(
    r"\b(?:meskipun|walaupun|walau|kendatipun|biarpun|sekalipun)\b[^.!?]{3,160}?,\s*"
    r"(?:tetapi|namun|akan tetapi)\b"
    r"|\b(?:karena|oleh karena|sebab)\b[^.!?]{3,160}?,\s*maka\b",
    re.I,
)

POLA_SEDANGKAN_AWAL = re.compile(r"^Sedangkan\b")

POLA_RUJUKAN_SPASIAL = re.compile(
    r"\b(?:tabel|gambar|grafik|diagram|persamaan|bagan|kurva)\s+"
    r"(?:di|pada bagian|yang ada di)\s+(?:atas|bawah)\b"
    r"|\b(?:di atas|di bawah) ini\b(?=[^.!?]{0,40}\b(?:tabel|gambar|grafik)\b)",
    re.I,
)

BENTUK_TIDAK_BAKU = {
    "mempengaruhi": "memengaruhi", "merubah": "mengubah",
    "dirubah": "diubah", "mensintesis": "menyintesis",
    "mensukseskan": "menyukseskan", "mentaati": "menaati",
    "menterjemahkan": "menerjemahkan", "analisa": "analisis",
    "menganalisa": "menganalisis", "dianalisa": "dianalisis",
    "praktek": "praktik", "mempraktekkan": "mempraktikkan",
    "dipraktekkan": "dipraktikkan", "resiko": "risiko",
    "standarisasi": "standardisasi", "menstandarisasi": "menstandardisasi",
    "distandarisasi": "distandardisasi", "efektifitas": "efektivitas",
    "aktifitas": "aktivitas", "produktifitas": "produktivitas",
    "kreatifitas": "kreativitas", "sensitifitas": "sensitivitas",
    "selektifitas": "selektivitas", "sistim": "sistem", "linier": "linear",
    "nonlinier": "taklinear atau nonlinear", "apapun": "apa pun",
    "siapapun": "siapa pun", "manapun": "mana pun",
    "kapanpun": "kapan pun", "dimanapun": "di mana pun",
    "ijin": "izin", "obyek": "objek", "subyek": "subjek",
    "kwalitas": "kualitas", "nampak": "tampak", "himbauan": "imbauan",
}

PADANAN_PURIS = {
    "peramban": "browser (atau device sesuai konteks)",
    "berkas": "file (jika file digital; biarkan jika berkas fisik/administrasi)",
    "gawai": "device / perangkat",
    "peladen": "server",
    "tembolok": "cache",
    "surel": "email",
    "pengawakutuan": "debugging",
    "salindia": "slide",
    "tetikus": "mouse",
    "kuki": "cookie",
    "daring": "online (pada konteks sistem/jaringan)",
    "luring": "offline (pada konteks sistem/jaringan)",
}

PADANAN_PURIS_FRASA = [
    (re.compile(r"\bpangkalan\s+data\b", re.I), "pangkalan data -> database"),
    (re.compile(r"\bperanti\s+lunak\b", re.I), "peranti lunak -> software"),
    (re.compile(r"\bperanti\s+keras\b", re.I), "peranti keras -> hardware"),
    (re.compile(r"\bpapan\s+(?:tik|ketik)\b", re.I), "papan tik/ketik -> keyboard"),
    (re.compile(r"\brantai\s+blok\b", re.I), "rantai blok -> blockchain"),
    (re.compile(r"\bkomputasi\s+awan\b", re.I), "komputasi awan -> cloud"),
    (re.compile(r"\bmasuk\s+log\b", re.I), "masuk log -> login"),
]

POLA_TERIKAT = re.compile(
    r"\b(?:pasca|antar|multi|non|pra|sub|semi|swa|tuna|purna|nir)\s+"
    r"(?!jemput\b|dan\b|atau\b|yang\b)[a-z]{3,}",
    re.I,
)
POLA_TOLAK_UKUR = re.compile(r"\btolak\s+ukur\b", re.I)

POLA_MODAL_GANDA = re.compile(
    r"\b(?:mungkin|barangkali|kemungkinan besar)\s+(?:dapat|bisa|berpotensi|akan dapat|diduga)\b"
    r"|\bberpotensi\s+(?:dapat|bisa|mungkin)\b"
    r"|\b(?:dapat|bisa)\s+berpotensi\b"
    r"|\bdiduga\s+(?:mungkin|dapat)\b",
    re.I,
)

POLA_OTORITAS = re.compile(
    r"\b(?:banyak|sebagian besar|para|berbagai)\s+"
    r"(?:peneliti|ahli|pakar|studi|penelitian|kajian|literatur)\b"
    r"(?:\s+\w+){0,4}\s+(?:sepakat|menyatakan|menunjukkan|meyakini|berpendapat|telah membuktikan)",
    re.I,
)

POLA_SITASI_FORMULA = re.compile(
    r"\b(?:senada dengan (?:itu|hal tersebut|pendapat)|"
    r"sejalan dengan (?:itu|hal tersebut|pendapat)|"
    r"hal (?:serupa|senada|yang sama) (?:juga )?(?:diungkapkan|dikemukakan|disampaikan|dinyatakan))\b",
    re.I,
)
POLA_MENURUT_PENULIS = re.compile(
    r"^Menurut\s+[A-Z][\w\-]+(?:\s+(?:dkk\.?|et al\.?|dan\s+[A-Z][\w\-]+))?\s*\(\d{4}"
)

POLA_RESIDU_BOT = re.compile(
    r"\b(?:tentu,? berikut|berikut (?:adalah )?(?:draf|versi|revisi|hasil suntingan|penjelasan)|"
    r"semoga membantu|semoga penjelasan ini membantu|jangan ragu untuk|"
    r"apakah ada yang ingin (?:anda )?(?:tanyakan|tambahkan))\b",
    re.I,
)

POLA_RENTANG_SEMU = re.compile(
    r"\bmulai dari\s+[^.,!?]{2,50}?\s+(?:hingga|sampai)\b",
    re.I,
)

PEMBUKA_KONEKTOR = (
    "namun", "selain itu", "akan tetapi", "tetapi", "sedangkan",
    "meski", "walaupun", "oleh karena", "dengan demikian",
    "sementara", "kemudian", "selanjutnya", "jadi", "sehingga",
    "karena itu", "sebaliknya", "akibatnya",
)
PEMBUKA_KETERANGAN = (
    "pada", "dalam", "di ", "untuk", "setelah", "sebelum",
    "ketika", "saat", "karena", "begitu", "dengan",
    "berdasarkan", "dari", "sejak", "menurut", "selama",
    "tanpa", "jika", "bila", "melalui", "terhadap",
)

PRESET = {
    "teknis": {
        "rerata": (14.0, 21.0),
        "sd": (6.0, None),
        "konektor": (None, 0.45),
        "verba_ringan": (None, 0.40),
        "enum_seperti": (None, 1.00),
        "merupakan_per_1000": (None, 4.00),
        "dash": (None, 0),
        "panjang_pct": (None, 20.0),
        "koordinasi": (None, 1.50),
    },
    "akademik": {
        "rerata": (14.0, 21.0),
        "sd": (6.4, None),
        "konektor": (None, 0.40),
        "verba_ringan": (None, 0.40),
        "enum_seperti": (None, 1.00),
        "merupakan_per_1000": (None, 4.00),
        "dash": (None, 0),
        "panjang_pct": (None, 20.0),
        "koordinasi": (None, 1.50),
    },
    "semiformal": {
        "rerata": (12.0, 18.0),
        "sd": (6.0, None),
        "konektor": (None, 0.40),
        "verba_ringan": (None, 0.40),
        "enum_seperti": (None, 1.00),
        "merupakan_per_1000": (None, 1.50),
        "dash": (None, 0),
        "panjang_pct": (None, 15.0),
        "koordinasi": (None, 1.50),
    },
}

AMBANG_PANJANG = 28

LEWATI = re.compile(
    r"^\s*(\||!\[|#{1,6}\s|[-*_]{3,}\s*$|\[\d+\]|\d+\.\t|Gambar\s+\d|Tabel\s+\d|Pers\.\s|"
    r"https?://|Jl\.|e?ISSN|doi:|Vol\.|\u00a9|>\s?|E-?mail|Received|Accepted|Published)",
    re.I,
)

POLA_BULLET = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
POLA_INLINE_HEADER = re.compile(r"^\s*[-*+]\s+(?:\*\*[^*]{2,45}:\*\*|\*\*[^*]{2,45}\*\*:)\s+")
POLA_GARIS_HR = re.compile(r"^\s*(?:[-*_]\s*){3,}$")


def bersihkan_dokumen(teks):
    """Hapus frontmatter YAML, blok kode berpagar, dan bagian daftar pustaka."""
    teks = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", teks, flags=re.S)
    teks = re.sub(r"(?m)^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?\n[ \t]*\1[ \t]*$", "", teks, flags=re.S)
    teks = re.split(
        r"(?im)^#{0,6}\s*(daftar pustaka|referensi|references|ucapan terima kasih)\s*$",
        teks,
    )[0]
    return teks


def _bersihkan_inline(teks):
    """Normalkan tautan Markdown, inline code, rumus, dan penekanan tanpa merusak kata."""
    teks = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", teks)
    teks = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", teks)
    teks = re.sub(r"`[^`]+`", "KODE", teks)
    teks = re.sub(r"\$[^$]+\$", "RUMUS", teks)
    teks = re.sub(r"(?<!\w)[*_]{1,3}|[*_]{1,3}(?!\w)", "", teks)
    return re.sub(r"\s+", " ", teks).strip()


def ambil_prosa(teks):
    teks = bersihkan_dokumen(teks)
    baris_hasil = []
    for b in teks.split("\n"):
        if not b.strip() or LEWATI.match(b):
            continue
        if POLA_BULLET.match(b):
            isi = POLA_BULLET.sub("", b).strip()
            if isi and isi[-1] not in ".!?":
                isi += "."
            baris_hasil.append(isi)
        else:
            baris_hasil.append(b.strip())
    return _bersihkan_inline(" ".join(baris_hasil))


def pecah_kalimat(body):
    body = re.sub(
        r"\b(dkk|dll|dsb|hlm|No|Gambar|Tabel|Pers|vs|dr|Dr|Prof|Ir|PT|e\.g|i\.e)\.",
        r"\1<DOT>",
        body,
    )
    body = re.sub(r"(\d)[.,](\d)", r"\1<DEC>\2", body)
    hasil = []
    for k in re.split(r"(?<=[.!?])\s+", body):
        k = k.replace("<DOT>", ".").replace("<DEC>", ",").strip()
        if len(k.split()) > 3:
            hasil.append(k)
    return hasil


def jenis_pembuka(kalimat):
    l = kalimat.lower()
    if l.startswith(PEMBUKA_KONEKTOR):
        return "K"
    if l.startswith(PEMBUKA_KETERANGAN):
        return "T"
    return "S"


def deret_pembuka(teks):
    teks = bersihkan_dokumen(teks)
    hasil = []
    for p in teks.split("\n\n"):
        p_strip = p.lstrip()
        if not p_strip or p_strip.startswith(("#", "|", "[", ">", "-", "*", "+")):
            continue
        kal = pecah_kalimat(ambil_prosa(p))
        if len(kal) < 3:
            continue
        pola = "".join(jenis_pembuka(k) for k in kal)
        hasil.append((pola, max(len(x) for x in re.findall(r"S+|T+|K+", pola))))
    return hasil


BUKAN_BUTIR = PEMBUKA_KONEKTOR + PEMBUKA_KETERANGAN + (
    "secara", "yang", "masing-masing", "dan", "atau", "serta", "bahwa", "agar", "supaya",
    "bagi", "termasuk", "yaitu", "yakni", "berbeda", "dibandingkan", "maka", "artinya",
    "terutama", "khususnya", "hampir",
)


def _bukan_butir(seg):
    return (seg.strip().lower() + " ").startswith(BUKAN_BUTIR)


POLA_VERBA = re.compile(r"^(?:me|ber|ter|di)[a-z]{3,}$", re.I)
PENGHUBUNG_DAFTAR = ("dan ", "serta ", "atau ")


def _kata1(seg):
    w = seg.strip().split()
    return w[0].lower() if w else ""


def cari_triplet(kal):
    """Deteksi daftar tepat tiga butir 'A, B, dan C' (juga atau/serta)."""
    hasil = []
    for k in kal:
        kk = re.sub(r"\([^)]*\)", "", re.sub(r"(\d),(\d)", r"\1<D>\2", k))
        for m in re.finditer(r",?\s+(?:dan|atau|serta)\s+", kk):
            r = list(reversed(kk[:m.start()].split(",")))
            if len(r) < 2:
                continue
            nb, na = len(r[0].split()), len(r[1].split())
            batas_b = 10 if POLA_VERBA.match(_kata1(r[0])) else 6
            if not 1 <= nb <= batas_b or _bukan_butir(r[0]) or na == 0:
                continue
            a_dibuka_penghubung = (
                r[1].strip().lower().startswith(PENGHUBUNG_DAFTAR) and na >= 3
            )
            if not a_dibuka_penghubung:
                if na <= 8 and _bukan_butir(r[1]):
                    continue
                if len(r) == 2 and na <= 3 and nb >= 4:
                    continue
                if (
                    na <= 6
                    and len(r) > 2
                    and r[2].strip()
                    and (len(r) > 3 or not _bukan_butir(r[2]) or len(r[2].split()) > 3)
                ):
                    continue
            hasil.append(k)
            break
    return hasil


def _templat(kata):
    """Bentuk kata pertama butir: nominalisasi -nya, verba me-/ber-/di-, atau pe-an/ke-an."""
    if len(kata) > 5 and kata.endswith("nya"):
        return "-nya"
    for awalan in ("me", "ber", "di"):
        if POLA_VERBA.match(kata) and kata.startswith(awalan):
            return awalan + "-"
    if kata.startswith("pe") and kata.endswith("an"):
        return "pe-an"
    if kata.startswith("ke") and kata.endswith("an"):
        return "ke-an"
    return None


def deret_sejajar(kal):
    """Deteksi daftar 4+ butir dengan bentuk kata pertama seragam."""
    hasil = []
    for k in kal:
        kk = re.sub(r"\([^)]*\)", "", re.sub(r"(\d),(\d)", r"\1<D>\2", k))
        for m in re.finditer(r",?\s+(?:dan|atau|serta)\s+", kk):
            c = re.split(r"[,.;]", kk[m.end():])[0]
            butir = [c]
            for seg in reversed(kk[:m.start()].split(",")):
                if ":" in seg:
                    butir.append(seg.split(":")[-1])
                    break
                if len(seg.split()) > 6 or _bukan_butir(seg):
                    break
                butir.append(seg)
            templat = {_templat(_kata1(b)) for b in butir}
            if len(butir) >= 4 and len(templat) == 1 and None not in templat:
                hasil.append(k)
                break
    return hasil


def pendek_lepas(teks):
    """Kalimat <= 7 kata di awal/tengah paragraf tanpa penghubung."""
    teks = bersihkan_dokumen(teks)
    hasil = []
    for p in teks.split("\n\n"):
        p_strip = p.lstrip()
        if not p_strip or p_strip.startswith(("#", "|", "[", ">", "-", "*", "+")):
            continue
        kal = pecah_kalimat(ambil_prosa(p))
        for k in kal[:-1]:
            if len(k.split()) <= 7 and not k.lower().startswith(PEMBUKA_KONEKTOR):
                hasil.append(k)
    return hasil


def periksa_format_markdown(teks):
    """Deteksi kebiasaan format Markdown AI pada dokumen asli (tanpa frontmatter/kode)."""
    doc = bersihkan_dokumen(teks)
    baris = doc.split("\n")

    # 1. Inline-header list berulang (2+ butir berturut-turut dengan **Label:**)
    inline_hits = []
    run = []
    for b in baris:
        if POLA_INLINE_HEADER.match(b):
            run.append(b.strip()[:75])
        else:
            if len(run) >= 2:
                inline_hits.append(f"{len(run)} butir berurutan ({run[0]})")
            run = []
    if len(run) >= 2:
        inline_hits.append(f"{len(run)} butir berurutan ({run[0]})")

    # 2. Heading diikuti satu paragraf baris pendek (<= 6 kata) sebelum isi utama
    blok = [b.strip() for b in re.split(r"\n\s*\n", doc) if b.strip()]
    judul_ulang = []
    for i in range(len(blok) - 2):
        if re.match(r"^#{1,6}\s+", blok[i]):
            nxt = blok[i + 1]
            if (
                "\n" not in nxt
                and not nxt.startswith(("#", "|", "-", "*", "+", ">", "!["))
                and not POLA_GARIS_HR.match(nxt)
                and 1 <= len(nxt.split()) <= 6
                and not nxt.endswith(":")
            ):
                judul_ulang.append(f"{blok[i][:35]} -> {nxt}")

    # 3. Garis pemisah horizontal (--- / ***) berlebih
    n_hr = sum(1 for b in baris if POLA_GARIS_HR.match(b))
    garis_berlebih = [f"{n_hr} garis pemisah horizontal"] if n_hr >= 3 else []

    return {
        "inline_header": inline_hits,
        "judul_berulang": judul_ulang,
        "garis_berlebih": garis_berlebih,
    }


def periksa_kaidah(kal, body, teks, kata):
    """Diagnostik wacana, format Markdown, dan kaidah EYD/KBBI tanpa ambang keras."""
    h = {}
    h["ekor_penegas"] = [m.group(0).lstrip(", ") for m in POLA_EKOR_PENEGAS.finditer(body)]
    h["musuh_imajiner"] = [m.group(0) for m in POLA_MUSUH_IMAJINER.finditer(body)]
    h["celah_spekulatif"] = [m.group(0) for m in POLA_CELAH_SPEKULATIF.finditer(body)]
    h["meta_dokumen"] = [m.group(0) for m in POLA_META_DOKUMEN.finditer(body)]
    h["pembuka_monoton"] = [k[:75] for k in kal if POLA_PEMBUKA_MONOTON.match(k)]

    fmt = periksa_format_markdown(teks)
    h["inline_header"] = fmt["inline_header"]
    h["judul_berulang"] = fmt["judul_berulang"]
    h["garis_berlebih"] = fmt["garis_berlebih"]

    kutip_pendek = [
        m.group(0)
        for m in POLA_KUTIP_PENDEK.finditer(body)
        if 1 <= len(m.group(1).split()) <= 3
    ]
    h["kutip_berlebih"] = (
        kutip_pendek if len(kutip_pendek) >= 4 and (len(kutip_pendek) / kata * 1000) >= 6.0 else []
    )
    h["kapital_penekanan"] = [m.group(0) for m in POLA_KAPITAL_PENEKANAN.finditer(body)]

    h["subjek_hilang"] = [k for k in kal if POLA_SUBJEK_HILANG.match(k)]
    h["konjungsi_ganda"] = [m.group(0) for m in POLA_KONJ_GANDA.finditer(body)]
    h["sedangkan_awal"] = [k[:75] for k in kal if POLA_SEDANGKAN_AWAL.match(k)]
    h["rujukan_spasial"] = [m.group(0) for m in POLA_RUJUKAN_SPASIAL.finditer(body)]
    tb = []
    puris = []
    for w in re.findall(r"\b[a-z]+\b", body.lower()):
        if w in BENTUK_TIDAK_BAKU:
            tb.append(f"{w} -> {BENTUK_TIDAK_BAKU[w]}")
        if w in PADANAN_PURIS:
            puris.append(f"{w} -> {PADANAN_PURIS[w]}")
    for pola, saran_frasa in PADANAN_PURIS_FRASA:
        for _ in pola.finditer(body):
            puris.append(saran_frasa)
    tb += [f"{m.group(0)} -> serangkai" for m in POLA_TERIKAT.finditer(body)]
    tb += ["tolak ukur -> tolok ukur" for _ in POLA_TOLAK_UKUR.finditer(body)]
    h["padanan_puris"] = puris
    h["tidak_baku"] = tb
    h["modal_ganda"] = [m.group(0) for m in POLA_MODAL_GANDA.finditer(body)]
    h["otoritas"] = [
        m.group(0)
        for m in POLA_OTORITAS.finditer(body)
        if "(" not in body[m.end():m.end() + 120].split(".")[0]
    ]
    formula = [m.group(0) for m in POLA_SITASI_FORMULA.finditer(body)]
    menurut = [k[:65] for k in kal if POLA_MENURUT_PENULIS.match(k)]
    h["sitasi_formula"] = formula + (menurut if len(menurut) >= 3 else [])
    h["residu_bot"] = [m.group(0) for m in POLA_RESIDU_BOT.finditer(body)]
    h["rentang_semu"] = [m.group(0) for m in POLA_RENTANG_SEMU.finditer(body)]
    tanpa_kutipan = re.sub(r'["\u201c][^"\u201d]*["\u201d]', " ", body)
    h["saya"] = [
        k[:75]
        for k in pecah_kalimat(tanpa_kutipan)
        if re.search(r"\b(?:saya|aku|ku)\b", k, re.I)
    ]
    return h


LABEL_KAIDAH = [
    ("ekor_penegas", "Klausa ekor penegas dangkal (sekaligus mencerminkan/menegaskan)"),
    ("musuh_imajiner", "Debat musuh imajiner, aforisme kosong, atau inflasi signifikansi"),
    ("celah_spekulatif", "Pengisian celah spekulatif atau disclaimer batas pengetahuan"),
    ("meta_dokumen", "Menulis tentang dokumennya sendiri, bukan topiknya"),
    ("pembuka_monoton", "Pembuka kalimat monoton atau theatrical takeaway"),
    ("inline_header", "Inline-header list berulang (- **Label:** ...)"),
    ("judul_berulang", "Heading diikuti satu baris pendek pengulang"),
    ("garis_berlebih", "Garis pemisah horizontal (---) berlebih di dokumen"),
    ("kutip_berlebih", "Tanda kutip berlebihan pada kata/frasa pendek"),
    ("kapital_penekanan", "Penekanan HURUF KAPITAL berderet di tengah prosa"),
    ("subjek_hilang", "Preposisi menghilangkan subjek (Dalam laporan ini menunjukkan)"),
    ("konjungsi_ganda", "Konjungsi berpasangan (Meskipun..., tetapi; Karena..., maka)"),
    ("sedangkan_awal", "Kata 'Sedangkan' di awal kalimat"),
    ("rujukan_spasial", "Rujukan spasial semu (tabel di bawah ini, grafik di atas)"),
    ("padanan_puris", "Padanan puris TI yang kaku (peramban, berkas digital, peladen, dll.)"),
    ("tidak_baku", "Bentuk tidak baku KBBI atau bentuk terikat terpisah"),
    ("modal_ganda", "Modalitas bertumpuk (mungkin dapat, berpotensi dapat)"),
    ("otoritas", "Otoritas tanpa rujukan (banyak ahli sepakat)"),
    ("sitasi_formula", "Sitasi formulaik (Senada dengan itu, Menurut X berderet)"),
    ("residu_bot", "Residu percakapan chatbot (Tentu, berikut; Semoga membantu)"),
    ("rentang_semu", "Rentang semu (mulai dari X hingga Y)"),
    ("saya", "Kata ganti 'saya' di luar kutipan (khusus preset akademik)"),
]


def ukur(teks):
    body = ambil_prosa(teks)
    kal = pecah_kalimat(body)
    if not kal:
        return None
    panjang = [len(k.split()) for k in kal]
    kata = sum(panjang)
    low = body.lower()
    lpj = [k for k in kal if len(k.split()) >= AMBANG_PANJANG]
    koord = [len(POLA_KOORDINASI.findall(k)) for k in lpj]
    seperti = re.findall(r"\b(?:seperti|antara lain|misalnya|di antaranya)\b[^.!?]{0,150}", low)
    enum = [s for s in seperti if re.search(r",\s*(?:dan|serta)\b", s)]
    rujukan = [
        s for s in seperti
        if re.match(r"seperti (?:yang|pada|terlihat|ditunjukkan|dijelaskan)", s)
    ]
    frasa_hits = [f for f in FRASA_KOSONG if f in low]
    di_mana_hits = [
        k[:75] for k in kal
        if re.search(r"\bdi mana\b", k, re.I) and not k.rstrip().endswith("?")
    ]
    dash_count = (
        body.count("\u2014")
        + len(re.findall(r"(?<!\d)\u2013|\u2013(?!\d)", body))
        + len(re.findall(r"\s--\s", body))
    )
    return {
        "kalimat": len(kal),
        "kata": kata,
        "rerata": statistics.mean(panjang),
        "sd": statistics.pstdev(panjang),
        "terpendek": min(panjang),
        "terpanjang": max(panjang),
        "pendek_pct": sum(1 for p in panjang if p <= 10) / len(panjang) * 100,
        "panjang_pct": len(lpj) / len(kal) * 100,
        "koordinasi": statistics.mean(koord) if koord else 0.0,
        "n_panjang": len(lpj),
        "konektor": sum(len(re.findall(r"\b" + k.lower() + r"\b", low)) for k in KONEKTOR) / kata * 100,
        "buka_konektor_pct": (
            sum(1 for k in kal if any(k.lower().startswith(c.lower()) for c in KONEKTOR))
            / len(kal)
            * 100
        ),
        "verba_ringan": len(POLA_VERBA_RINGAN.findall(body)) / kata * 100,
        "contoh_ringan": [x.group(0) for x in POLA_VERBA_RINGAN.finditer(body)][:5],
        "merupakan": len(re.findall(r"\bmerupakan\b", low)),
        "adalah": len(re.findall(r"\badalah\b", low)),
        "merupakan_per_1000": len(re.findall(r"\bmerupakan\b", low)) / kata * 1000,
        "enum_seperti": len(enum) / kata * 1000,
        "n_enum": len(enum),
        "n_rujukan": len(rujukan),
        "dimana": len(re.findall(r"\bdimana\b", low)),
        "di_mana": di_mana_hits,
        "yang_mana": len(re.findall(r"\byang mana\b", low)),
        "frasa_kosong": sum(low.count(f) for f in FRASA_KOSONG),
        "contoh_frasa": frasa_hits[:5],
        "sangkal": len(POLA_SANGKAL.findall(body)),
        "contoh_sangkal": [x.group(0) for x in POLA_SANGKAL.finditer(body)][:5],
        "dash": dash_count,
        "en_rentang": len(re.findall(r"\d\s?\u2013\s?\d", body)),
        "pemadat": len(PEMADAT.findall(body)) / kata * 1000,
        "contoh_enum": enum[:4],
        "deret": deret_pembuka(teks),
        "triplet": cari_triplet(kal),
        "pendek_lepas": pendek_lepas(teks),
        "sejajar": deret_sejajar(kal),
        "kaidah": periksa_kaidah(kal, body, teks, kata),
    }


def status(nilai, rentang):
    lo, hi = rentang
    if lo is not None and nilai < lo:
        return "PERIKSA (terlalu rendah)"
    if hi is not None and nilai > hi:
        return "PERIKSA (terlalu tinggi)"
    return "LULUS"


def cetak(m, nama_preset):
    p = PRESET[nama_preset]
    print(f"Preset: {nama_preset}   kalimat: {m['kalimat']}   kata: {m['kata']}")
    print("=" * 76)
    baris = [
        ("Rerata panjang kalimat", "rerata", "%.1f"),
        ("Simpangan baku", "sd", "%.1f"),
        ("Kalimat >= 28 kata (persen)", "panjang_pct", "%.1f"),
        ("Koordinasi kalimat panjang", "koordinasi", "%.2f"),
        ("Konektor klise per 100 kata", "konektor", "%.2f"),
        ("Verba ringan per 100 kata", "verba_ringan", "%.2f"),
        ("Enumerasi per 1.000 kata", "enum_seperti", "%.2f"),
        ("merupakan per 1.000 kata", "merupakan_per_1000", "%.2f"),
        ("Em dash / en dash prosa", "dash", "%d"),
    ]
    for label, kunci, fmt in baris:
        lo, hi = p[kunci]
        if lo is not None and hi is not None:
            target = f"{lo:g}-{hi:g}"
        elif lo is None:
            target = f"maks {hi:g}"
        else:
            target = f"min {lo:g}"
        print(f"  {label:<32s} {fmt % m[kunci]:>7s}  target {target:<12s} {status(m[kunci], p[kunci])}")
    print("-" * 76)
    print("Diagnostik tambahan:")
    print(f"  Panjang kalimat: min {m['terpendek']} kata, maks {m['terpanjang']} kata")
    print(f"  Kalimat <= 10 kata: {m['pendek_pct']:.1f}%   |   Kalimat >= 28 kata: {m['n_panjang']} buah")
    print(f"  Kalimat dibuka konektor klise: {m['buka_konektor_pct']:.1f}%")
    print(f"  merupakan: {m['merupakan']}   |   adalah: {m['adalah']}")
    print(f"  Enumerasi 'seperti': {m['n_enum']}   |   Rujukan 'seperti yang': {m['n_rujukan']} (biarkan)")
    print(
        f"  dimana: {m['dimana']}   |   yang mana: {m['yang_mana']}   |   "
        f"di mana (cek apakah tempat): {len(m['di_mana'])}"
    )
    for c in m["di_mana"][:3]:
        print("    > " + c)
    print(f"  Frasa kosong terdeteksi: {m['frasa_kosong']}")
    if m["contoh_frasa"]:
        print("    > " + ", ".join(m["contoh_frasa"]))
    print(f"  Penyangkalan antisipatif (sasaran 0): {m['sangkal']}")
    for c in m["contoh_sangkal"]:
        print("    > " + c)
    print(
        f"  Triplet (daftar tepat 3 butir): {len(m['triplet'])} "
        f"({len(m['triplet']) / m['kata'] * 1000:.2f} per 1.000 kata)"
    )
    for c in m["triplet"][:5]:
        print("    > " + c[:84])
    print(f"  Deret sejajar (4+ butir berawalan seragam): {len(m['sejajar'])}")
    for c in m["sejajar"][:4]:
        print("    > " + c[:84])
    print(f"  Kalimat pendek lepas (<= 7 kata, non-penutup, tanpa penghubung): {len(m['pendek_lepas'])}")
    for c in m["pendek_lepas"][:4]:
        print("    > " + c[:84])
    print(f"  En dash rentang angka: {m['en_rentang']} (sah, bukan pelanggaran)")
    print(f"  Kepadatan kata fungsi/pemadat: {m['pemadat']:.1f} per 1.000 kata (rentang wajar ~70-140)")
    if m["deret"]:
        print("  Pola pembuka paragraf (S subjek, T keterangan, K konektor): " + ", ".join(s for s, _ in m["deret"]))
        print(f"  Deret pembuka sejenis terpanjang: {max(d for _, d in m['deret'])}")
    if m["contoh_ringan"]:
        print("  Verba ringan terdeteksi: " + ", ".join(m["contoh_ringan"]))
    if m["contoh_enum"]:
        print("  Enumerasi yang perlu ditinjau:")
        for c in m["contoh_enum"]:
            print("    > " + c[:84])

    temuan_kaidah = []
    for kunci, label in LABEL_KAIDAH:
        if kunci == "saya" and nama_preset != "akademik":
            continue
        isi = m["kaidah"][kunci]
        if isi:
            temuan_kaidah.append((label, isi))
    if temuan_kaidah:
        print("  Temuan wacana, format, & kaidah (tinjau sebelum menyunting):")
        for label, isi in temuan_kaidah:
            print(f"    - {label}: {len(isi)}")
            contoh = list(dict.fromkeys(isi))[:8] if len(isi) > 3 else isi
            for c in contoh:
                print("      > " + c[:80])
    else:
        print("  Temuan wacana, format, & kaidah: 0")

    saran(m, p)


def saran(m, p):
    catatan = []
    if m["sd"] < p["sd"][0]:
        if m["terpanjang"] < 30 and m["pendek_pct"] >= 20:
            catatan.append(
                "Simpangan baku rendah karena ujung kalimat panjang sempit. "
                "Panjangkan 2-3 kalimat penjelas lewat klausa relatif atau keterangan sisipan, "
                "bukan deret koma dan 'dan'."
            )
        elif m["pendek_pct"] < 15:
            catatan.append(
                "Simpangan baku rendah karena kalimat pendek terlalu sedikit. "
                "Akhiri beberapa paragraf dengan kalimat pendek faktual yang membawa informasi baru."
            )
        else:
            catatan.append(
                "Simpangan baku rendah meski rentang ujung terisi; periksa apakah terlalu banyak "
                "kalimat menumpuk di panjang menengah."
            )
    if m["koordinasi"] > p["koordinasi"][1]:
        catatan.append(
            "Koordinasi pada kalimat panjang melebihi batas (maks 1,50). "
            "Ubah sebagian rangkaian koma + 'dan' menjadi anak kalimat subordinatif."
        )
    if m["panjang_pct"] > p["panjang_pct"][1]:
        catatan.append(
            "Proporsi kalimat panjang terlalu tinggi. Pecah sebagian kalimat terpanjang, "
            "sisakan beberapa agar simpangan baku tetap terjaga."
        )
    if m["pemadat"] < 70:
        catatan.append(
            "Kepadatan kata fungsi/pemadat di bawah 70 per 1.000 kata (prosa terlalu mampat). "
            "Kembalikan penanda wajar seperti 'itu', 'tersebut', 'akan', 'dapat', atau 'untuk'."
        )
    if m["sangkal"] > 0:
        catatan.append(
            "Ditemukan penyangkalan antisipatif ('bukan berarti' / 'bukan X, melainkan Y'). "
            "Nyatakan maksud kalimat secara langsung dan positif."
        )
    if catatan:
        print("-" * 76)
        for c in catatan:
            print("  Saran: " + c)


def main():
    ap = argparse.ArgumentParser(
        description="Ukur metrik gaya, wacana, dan format AI pada teks bahasa Indonesia."
    )
    ap.add_argument("file", help="Path file teks/Markdown, atau '-' untuk stdin")
    ap.add_argument(
        "--preset",
        default="teknis",
        choices=sorted(PRESET),
        help="Preset register target (default: teknis)",
    )
    a = ap.parse_args()
    if a.file == "-":
        teks = sys.stdin.read()
    else:
        with open(a.file, encoding="utf-8") as f:
            teks = f.read()
    m = ukur(teks)
    if m is None:
        print("Tidak ada prosa yang bisa diukur.")
        sys.exit(1)
    cetak(m, a.preset)


if __name__ == "__main__":
    main()
