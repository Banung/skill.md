# Humanize Skill (Bahasa Indonesia)

Skill untuk menghilangkan kebiasaan tulisan AI pada laporan, dokumentasi teknis, dan jawaban berbahasa Indonesia tanpa memaksa terjemahan Indonesia pada istilah teknis berbahasa Inggris.

## File dalam skill ini

- [SKILL.md](SKILL.md): titik masuk skill, aturan dasar (termasuk preservasi istilah teknis dan komputasi Inggris), alur kerja dua mode (`Mode Tulis Langsung` dan `Mode Sunting`), dan ringkasan metrik kalkulasi tulisan.
- [references/pola-ai.md](references/pola-ai.md): katalog pola tulisan AI berbahasa Indonesia (istilah teknis Inggris & daftar padanan puris yang dihindari vs kalke prosa, sintaksis, leksikal, kohesi, struktur wacana, kaidah EYD/KBBI, positif palsu, dan register yang dikecualikan).
- [scripts/metrik.py](scripts/metrik.py): skrip Python 3 (stdlib saja) untuk menghitung 9 metrik berambang dan diagnostik pola AI pada teks atau file Markdown.

## Karakteristik utama

- **Khusus bahasa Indonesia + pola struktural lintas bahasa:** menargetkan ciri khas AI Indonesia (nominalisasi berlebih + verba ringan, konektor bertumpuk, ritme kalimat datar, kalke klausa Inggris) sekaligus kebiasaan struktural & format AI (penyangkalan antisipatif, debat musuh imajiner, ekor penegas dangkal, pengisian celah spekulatif, mengulang konteks pada jawaban, *inline-header list*, judul berulang, dan tanda kutip berlebihan).
- **Prioritas sinyal & kalibrasi suara ringan:** membedakan sinyal kuat (langsung disunting) dari sinyal lemah yang hanya disentuh bila bergerombol, serta otomatis mengikuti sampel tulisan pengguna bila dilampirkan.
- **Istilah teknis dan komputasi Inggris tetap utuh:** istilah baku industri (`Edge AI`, `Store-and-Forward`, `Data Lakehouse`, `MQTT over TLS`, `BOLA`, `RBAC`, `Cyber-Physical Safety`) maupun istilah komputasi sehari-hari (`file`, `browser`, `device`, `server`, `cache`, `database`, `email`) tidak dipuriskan ke padanan kamus yang kaku (*berkas*, *peramban*, *peladen*, *tembolok*, *gawai*, *surel*).
- **Tiga preset register:** `teknis` (default), `akademik`, dan `semiformal`.
- **Kalkulasi Markdown-aware:** `scripts/metrik.py` otomatis mengabaikan frontmatter YAML, blok kode berpagar, tabel, heading, blockquote, inline code, URL tautan, dan daftar pustaka sebelum menghitung metrik prosa.

## Penggunaan cepat skrip metrik

```bash
python3 humanize/scripts/metrik.py laporan.md --preset teknis
python3 humanize/scripts/metrik.py makalah.md --preset akademik
python3 humanize/scripts/metrik.py - --preset semiformal < draf.txt
```
