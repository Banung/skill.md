# Humanize Skill (Bahasa Indonesia)

Skill untuk menghilangkan kebiasaan tulisan AI pada laporan, dokumentasi teknis, dan jawaban berbahasa Indonesia tanpa memaksa terjemahan Indonesia pada istilah teknis berbahasa Inggris.

## Berkas dalam skill ini

- [SKILL.md](SKILL.md): titik masuk skill, aturan dasar (termasuk preservasi istilah teknis Inggris), alur kerja dua mode (`Mode Tulis Langsung` dan `Mode Sunting`), dan ringkasan metrik kalkulasi tulisan.
- [references/pola-ai.md](references/pola-ai.md): katalog pola tulisan AI berbahasa Indonesia (istilah teknis Inggris vs kalke prosa, sintaksis, leksikal, kohesi, struktur wacana, kaidah EYD/KBBI, positif palsu, dan register yang dikecualikan).
- [scripts/metrik.py](scripts/metrik.py): skrip Python 3 (stdlib saja) untuk menghitung 9 metrik berambang dan diagnostik pola AI pada teks atau berkas Markdown.

## Karakteristik utama

- **Khusus bahasa Indonesia:** menargetkan ciri khas AI Indonesia (nominalisasi berlebih + verba ringan, konektor bertumpuk, ritme kalimat datar, kalke klausa Inggris, penyangkalan antisipatif, triplet, dan pembuka penanda arah), bukan terjemahan mentah aturan bahasa Inggris.
- **Istilah teknis Inggris tetap utuh:** istilah baku industri seperti `Edge AI`, `Store-and-Forward`, `Data Lakehouse`, `MQTT over TLS`, `BOLA`, `RBAC`, dan `Cyber-Physical Safety` tidak dipaksa diterjemahkan ke padanan Indonesia yang janggal.
- **Tiga preset register:** `teknis` (default), `akademik`, dan `semiformal`.
- **Kalkulasi Markdown-aware:** `scripts/metrik.py` otomatis mengabaikan frontmatter YAML, blok kode berpagar, tabel, heading, blockquote, inline code, URL tautan, dan daftar pustaka sebelum menghitung metrik prosa.

## Penggunaan cepat skrip metrik

```bash
python3 humanize/scripts/metrik.py laporan.md --preset teknis
python3 humanize/scripts/metrik.py makalah.md --preset akademik
python3 humanize/scripts/metrik.py - --preset semiformal < draf.txt
```
