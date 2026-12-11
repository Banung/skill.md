# Katalog Pola AI dan Kaidah Bahasa Indonesia

Referensi untuk skill `humanize`. Berfokus pada pola tulisan AI dalam bahasa Indonesia, pemisahan istilah teknis Inggris dari kalke prosa, format Markdown, positif palsu, dan register yang dikecualikan.

**Kekuatan sinyal:**
- **`[kuat]`** — langsung sunting walau muncul sekali.
- **`[lemah sendiri]`** — wajar jika muncul sesekali; sunting bila bergerombol atau bergabung dengan pola lain.

---

## 0. Istilah Teknis Inggris vs Kalke Prosa

Prinsip utamanya: **pertahankan istilah teknis Inggris yang baku di lapangan, tetapi tulis ulang struktur kalimat dan idiom terjemahan mentah.**

### Tetap dalam bahasa Inggris (jangan diterjemahkan paksa)

Istilah arsitektur, rekayasa perangkat lunak, jaringan, keamanan siber, AI/data, dan standar industri yang lazim dipakai praktisi Indonesia dalam bahasa Inggris tetap ditulis dalam bahasa Inggris apa adanya:

- **Contoh yang dibiarkan dalam bahasa Inggris:** `Edge AI`, `Store-and-Forward`, `Data Lakehouse`, `MQTT over TLS`, `BOLA`, `RBAC`, `Cyber-Physical Safety`, `Zero Trust`, `API Gateway`, `Rate Limiting`, `Cold Start`, `Throughput`, `Latency`, `Failover`, `Observability`, `Event-Driven`, `Prompt Injection`, `Fine-Tuning`, `CI/CD`, serta istilah komputasi sehari-hari (`file`, `browser`, `device`, `server`, `cache`, `database`, `email`, `cloud`, `bug`, `error`, `slide`).
- **Aturan penulisan:**
  - Tulis apa adanya dengan kapitalisasi standarnya. Jangan memaksakan padanan buatan atau purisme kamus yang janggal seperti *Simpan-dan-Teruskan*, *Danau Gudang Data*, *Otorisasi Tingkat Objek Rusak*, *Keselamatan Siber-Fisik*, *peramban*, *berkas* (untuk file digital), *peladen*, atau *tembolok*.
  - Jangan memiringkan setiap istilah teknis Inggris secara berlebihan di laporan teknis bila dokumen asalnya menulisnya tegak. Ikuti konvensi dokumen; bila dokumen akademik mewajibkan miring untuk istilah asing, cukup miringkan tanpa mengganti istilahnya ke padanan yang janggal.
  - Untuk akronim yang mungkin belum dikenal pembaca, perjelas kepanjangan Inggrisnya pada kemunculan pertama, misalnya `BOLA (Broken Object Level Authorization)` atau `RBAC (Role-Based Access Control)`.
  - Kode, perintah terminal, path file, nama fungsi, dan kunci konfigurasi ditulis dengan monospace (`` `...` ``) dan tidak pernah diterjemahkan.
  - Nama produk, protokol, merek, dan organisasi ditulis tegak sesuai kapitalisasi aslinya (contoh: OpenFOAM, PostgreSQL, Kubernetes, GitHub).
  - Istilah serapan yang memang sudah mapan dalam bahasa Indonesia (*enkripsi*, *algoritma*, *konveksi*, *analisis*, *risiko*) tetap dipakai secara konsisten; jangan mengganti istilah di tengah dokumen jika sumber sudah memilih satu bentuk.

### Uji ketepatan konteks domain `[kuat pada konteks teknis]`

Salah satu kesalahan paling sering saat model "mengindonesiakan" teks adalah memakai kata Indonesia yang sebenarnya **sah di satu domain, tetapi janggal atau meleset maknanya di domain yang sedang dibahas**. Sebelum memakai padanan Indonesia, uji selalu: *apakah kata ini memang biasa dipakai di konteks ini, atau hanya padanan kamus dari konteks lain?*

| Kata Indonesia | Konteks yang tepat | Konteks yang meleset (jangan dipaksakan) | Pakai di konteks teknis |
|---|---|---|---|
| *berkas* | Dokumen fisik, administrasi (*berkas lamaran*, *berkas perkara*) | File digital di disk/memori komputer | `file` |
| *peramban* | Hampir tidak hidup di praktik teknis | Pengganti `browser`, apalagi keliru dipakai untuk `device` | `browser` atau `device` (sesuai objeknya) |
| *gawai* | Tulisan populer/media umum | Laporan rekayasa, IoT, atau sistem tertanam | `device` / `perangkat` |
| *daring* / *luring* | Kegiatan, rapat, kuliah, layanan publik | Status konektivitas jaringan, node, atau sinkronisasi sistem | `online` / `offline` |
| *galat* | Statistik, metode numerik, fisika (*galat baku*) | Log aplikasi, HTTP status, exception, atau troubleshooting | `error` |
| *wadah* / *gerbang* / *pelabuhan* | Benda atau lokasi fisik | Infrastruktur cloud, jaringan, atau arsitektur software | `container` / `gateway` / `port` |
| *peladen*, *tembolok*, *pangkalan data*, *surel* | Padanan kamus/puris | Dokumentasi, laporan teknis, dan komunikasi profesional | `server`, `cache`, `database`, `email` |
| *kutu* / *pengawakutuan*, *larik* / *dawai* | Padanan kamus/puris | Pemrograman dan rekayasa perangkat lunak | `bug` / `debugging`, `array` / `string` |
| *peranti lunak* / *keras*, *salindia*, *tetikus*, *papan tik*, *kuki* | Padanan kamus/puris | Laporan teknis, presentasi, dan dokumentasi IT | `software` / `hardware`, `slide`, `mouse`, `keyboard`, `cookie` |
| *rantai blok*, *komputasi awan*, *masuk log* | Padanan kamus/puris | Arsitektur sistem dan keamanan | `blockchain`, `cloud`, `login` |

**Prinsip praktis:** jika teks sumber sudah memakai istilah teknis yang tepat untuk konteksnya, jangan menerjemahkannya demi terlihat "lebih baku". Sebaliknya, jika konteksnya memang non-komputer (misalnya *berkas akreditasi cetak* atau *kuliah daring*), pertahankan kata Indonesianya dan jangan dipaksa ke bahasa Inggris.

### Kalke prosa yang wajib ditulis ulang `[kuat]`

Kalke terjadi ketika struktur kalimat, kolokasi, atau idiom bahasa Inggris dialihbahasakan kata demi kata ke dalam prosa Indonesia. Uji tiap paragraf dengan pertanyaan: *apakah kalimat Inggris di baliknya bisa direkonstruksi klausa demi klausa?* Jika ya, tulis ulang gagasannya secara idiomatis Indonesia.

| Pola kalke | Contoh kaku | Perbaikan alami |
|---|---|---|
| Kolokasi tidak lazim | menghormati batas planet (*respecting planetary boundaries*) | selaras dengan batas daya dukung bumi |
| Verba Inggris diberi awalan *me-* | meredistribusi, meremanufaktur, men-deploy | redistribusi, remanufaktur, menerapkan/mendeploy (sesuai register) |
| Kata bentukan tidak hidup | teknologi pemungkin (*enabling*), nilai tertanam (*embedded*) | teknologi pendukung utama; nilai yang sudah melekat pada produk |
| Urutan klausa Inggris dipertahankan | mengedarkan produk pada nilai tertingginya | menjaga produk tetap beredar pada nilai tertingginya |
| Verba umum diterjemahkan mentah | menghapus limbah (*eliminate*), meregenerasi alam (*regenerate*) | menghilangkan limbah; memulihkan alam |
| Keterangan Inggris selipan non-teknis | secara on-demand, secara seamless | sesuai kebutuhan; tanpa hambatan |
| Klausa partisip di awal kalimat | Berjalan di atas arsitektur Edge AI, sistem ini memproses... (*Running on...*) | Sistem ini berjalan pada arsitektur Edge AI dan memproses... |
| Idiom Inggris harfiah | tidak datang tanpa harga (*does not come without a price*), pertama-tama berangkat dari | di balik keunggulan itu ada kendala; alasan utamanya adalah |
| Dokumen dijadikan pelaku | Tulisan ini membahas (*This paper discusses*) | Laporan ini membahas (teknis/semiformal); Pada tulisan ini dibahas (akademik) |
| Kiasan halus berpola Inggris | paling kokoh (*most robust*), selisihnya menyempit (*the gap narrows*), bekerja paling baik (*performs best*) | paling andal/utama; selisihnya mengecil; bekerja paling optimal |

Rambu agar perbaikan kalke tidak merusak:
- Jangan menukar kalke dengan bahasa birokratis (*sasaran kehilangan instrumen operasionalnya*). Sebut objek atau tindakan konkretnya.
- Periksa agar maknanya tidak bergeser dan klaimnya tidak dilebih-lebihkan (*merekam riwayat agar dapat ditelusuri* berbeda dari *menjamin ketertelusuran*).

---

## A. Sintaksis

### A1. Nominalisasi berlebih dan verba ringan

Verba diubah menjadi nomina lalu digantung pada verba pengosong (*melakukan*, *memberikan*, *mengalami*, *melaksanakan*, *menjalankan*, *mengadakan*).

| Kaku | Alami |
|---|---|
| melakukan pengukuran terhadap | mengukur |
| melakukan analisis terhadap | menganalisis |
| memberikan pengaruh terhadap | memengaruhi |
| mengalami peningkatan sebesar | naik / meningkat sebesar |
| melaksanakan pengujian | menguji |
| melakukan perbandingan antara | membandingkan |
| memberikan kontribusi terhadap | menyumbang / berperan dalam |

**Subjek nominalisasi abstrak:** Hindari membuka kalimat berulang kali dengan nomina abstrak sebagai pelaku (*Kapasitas penyimpanan sebesar itu belum memungkinkan...*, *Penerapan mekanisme tersebut mendukung...*). Ganti dengan pelaku konkret atau verba langsung (*Kapasitas sebesar itu belum cukup untuk...*, *Mekanisme tersebut mendukung...*).

### A2. Pasif refleks menumpuk `[lemah sendiri]`

Pasif sah pada bagian metode dan hasil (lihat F2). Yang terasa AI adalah deretan pasif (*dilakukan*, *dilaksanakan*, *diperoleh*, *ditunjukkan*) berturut-turut saat pelakunya jelas dan kalimat aktif jauh lebih ringkas.

- **Sebelum:** Pengiriman data dilakukan dengan menggunakan MQTT over TLS. Data disimpan di buffer lokal terlebih dahulu. Setelah jaringan pulih, sinkronisasi dilakukan ke Data Lakehouse.
- **Sesudah:** Perangkat mengirim data lewat MQTT over TLS. Saat koneksi putus, mekanisme Store-and-Forward menyimpan data di buffer lokal lalu menyinkronkannya ke Data Lakehouse begitu jaringan pulih.

### A3. *yang mana* dan *di mana* / *dimana* sebagai pronomina relatif `[kuat]`

Keduanya kalke dari *which* dan *where*. *yang mana* hanya untuk kalimat tanya pilihan; *di mana* (ditulis terpisah) hanya untuk keterangan tempat yang sesungguhnya.

- **Sebelum:** Arsitektur ini memakai Store-and-Forward, yang mana hal ini menjaga keutuhan data saat koneksi putus.
- **Sesudah:** Arsitektur ini memakai Store-and-Forward sehingga data tetap utuh saat koneksi putus.
- **Sebelum:** Skenario pengujian dijalankan pada beban puncak, dimana latency mulai naik.
- **Sesudah:** Pengujian dijalankan pada beban puncak, saat latency mulai naik.

### A4. Ritme kalimat seragam dan fragmentasi

Dua ekstrem pola AI:
1. **Terlalu seragam:** deretan kalimat 20–28 kata berstruktur identik (simpangan baku < 6 kata). Variasikan dengan kalimat pendek, sedang, dan panjang.
2. **Terfragmentasi:** rangkaian kalimat pendek satu klausa berderet tanpa penghubung (rerata < 15 kata, banyak kalimat <= 7 kata di tengah paragraf). Gabungkan dua atau tiga kalimat terkait memakai konjungsi subordinatif (*karena*, *sehingga*, *sedangkan*, *meskipun*, *apabila*), bukan deret koma dan *dan*.

- **Sebelum:** Gateway menerima telemetri dari sensor. Data tidak langsung dikirim ke cloud. Gateway menyaring anomali dulu di edge.
- **Sesudah:** Gateway menerima telemetri dari sensor, tetapi tidak langsung meneruskannya ke cloud karena proses penyaringan anomali berjalan dulu di sisi edge.

### A5. *merupakan* sebagai kopula bawaan `[lemah sendiri]`

Sah untuk definisi sejati. Menjadi pola AI bila dipakai di setiap pembuka paragraf atau menggantikan verba yang sebenarnya sudah ada.

- **Sebelum:** Kerentanan BOLA merupakan penyebab terjadinya kebocoran data antar-pengguna.
- **Sesudah:** Kerentanan BOLA menyebabkan kebocoran data antar-pengguna.

### A6. Preposisi yang menghilangkan subjek `[kuat]`

Kalimat dibuka *Dalam*, *Pada*, *Di dalam*, atau *Bagi*, lalu langsung disusul verba aktif tanpa subjek.

- **Sebelum:** Dalam laporan ini menunjukkan bahwa RBAC belum diterapkan pada endpoint internal.
- **Sesudah:** Laporan ini menunjukkan bahwa RBAC belum diterapkan pada endpoint internal. (Atau pasif: *Dalam laporan ini ditunjukkan bahwa...*)

### A7. Konjungsi berpasangan `[kuat]`

Jangan memasangkan konjungsi anak kalimat dan induk kalimat sekaligus (*Meskipun..., tetapi...*, *Walaupun..., namun...*, *Karena..., maka...*). Pilih satu saja. (*Jika..., maka...* sah pada pernyataan logika/matematika.)

### A8. *Sedangkan* di awal kalimat `[kuat]`

*Sedangkan* adalah konjungsi intrakalimat. Gabungkan dengan kalimat sebelumnya memakai koma, atau ganti dengan penghubung antarkalimat seperti *Sebaliknya* atau *Sementara itu*.

---

## B. Leksikal dan Nada

### B1. Pleonasme `[kuat]`

Hapus unsur ganda: *adalah merupakan*, *agar supaya*, *demi untuk*, *sangat ... sekali*, *banyak faktor-faktor*, *saling bertukar satu sama lain*, *naik ke atas*, *turun ke bawah*, *sejak dari*, *disebabkan karena*.

### B2. Intensifier dan frasa kosong

Buang frasa yang tidak menambah fakta: *sangat penting*, *tidak dapat dipungkiri*, *memegang peranan penting*, *menjadi kunci utama*, *menjadi faktor kunci*, *berperan vital*, *aspek vital*, *tak lepas dari*, *semakin krusial*, *patut diperhatikan*, *menjadi sorotan*, *di tengah derasnya*. Uji sederhana: jika frasa dihapus dan maknanya tetap utuh, buang.

Pada register akademik dan teknis formal, ganti *mengupas* / *mengupas tuntas* dengan *membahas* atau *menguraikan*.

### B3. Kosakata bergengsi tanpa fungsi `[lemah sendiri]`

*mengoptimalkan* (padahal tidak ada optimasi terukur), *mengimplementasikan* (ketika *memakai* atau *menerapkan* lebih lugas), *merealisasikan*, *mengakomodasi*, *holistik*, *komprehensif*, *lanskap*, *krusial*, *esensial*, *fundamental*, *masif*, dan *signifikan* di luar konteks statistik.

### B4. Modalitas bertumpuk dan derajat kepastian `[lemah sendiri]`

Satu klausa cukup memuat satu penanda ketidakpastian (*mungkin dapat berpotensi menurunkan* menjadi *berpotensi menurunkan* atau *dapat menurunkan*).

Jaga jenjang kepastian sesuai bukti:
- Fakta terukur: *menunjukkan*, *menghasilkan*
- Inferensi: *mengindikasikan*, *berkorelasi dengan*
- Hipotesis/potensi: *diduga*, *diproyeksikan*, *berpotensi*

Jangan menaikkan *mengindikasikan* menjadi *membuktikan*, atau menurunkan hasil terukur menjadi *diduga*.

### B5. Otoritas tanpa rujukan dan klaim mutlak

Hindari *Banyak peneliti sepakat bahwa...*, *Para ahli menyatakan...*, *Berbagai studi menunjukkan...* tanpa rujukan nyata, serta klaim mutlak (*pasti*, *selalu*, *tidak pernah*, *tanpa cacat*) tanpa data. Jangan mengarang sitasi; ubah menjadi klaim yang memang ditopang naskah atau catat sebagai poin konfirmasi.

### B6. Personifikasi benda mati dan register kolokial yang meleset

Pada teks teknis dan akademik, model, algoritma, protokol, dan data tidak punya watak atau emosi (*model yang malas*, *sistem yang cerewet*, *algoritma berani mengambil risiko*, *persamaan tahu*, *dashboard memahami kebutuhan tim*). Ganti dengan perilaku teknis yang terukur (*model acuan naif*, *detektor terlalu sensitif sehingga alarm palsu naik*, *fungsi biaya membobot asimetri galat*, *dashboard menampilkan tiga metrik utama*).

Metafora teknis yang sudah baku di literatur tetap sah (*gradien lenyap*, *deadlock*, *bottleneck*, *kurva mendatar*).

Untuk register `teknis` dan `akademik`, ganti ungkapan kolokial (*mengganggu tidur teknisi*, *bergantung pada nasib*, *tukar gulingnya*, *berayun dari 60 sampai 78*) dengan ungkapan lugas (*memicu inspeksi lapangan yang tidak perlu*, *rentan terhadap variasi acak*, *trade-off operasional*, *berfluktuasi antara 60 hingga 78*), tanpa menjadikannya birokratis.

### B7. Putar-putar sinonim (*Synonym cycling*)

Model sering menghindari pengulangan satu kata dengan menggantinya secara artifisial (*gateway* -> *gerbang perantara* -> *simpul penghubung*). Pada laporan dan jawaban teknis, mengulang istilah yang tepat jauh lebih jernih dan terasa seperti tulisan manusia daripada memutar-mutar sinonim.

- **Sebelum:** Gateway menerima telemetri sensor. Gerbang perantara itu memvalidasi paket, lalu simpul penghubung tersebut meneruskannya ke broker.
- **Sesudah:** Gateway menerima telemetri sensor, memvalidasi paketnya, lalu meneruskannya ke broker.

### B8. Pengisian celah spekulatif dan disclaimer batas pengetahuan `[kuat]`

Ketika sumber tidak memuat fakta tertentu, model cenderung menulis disclaimer lalu menambalnya dengan tebakan yang terdengar masuk akal (*Meskipun detail spesifiknya tidak terdokumentasi secara luas, kemungkinan besar sistem ini dirancang pada...*, *Berdasarkan informasi yang tersedia hingga saat ini...*). Nyatakan singkat apa yang tidak ada di sumber, atau hapus kalimatnya sama sekali.

- **Sebelum:** Meskipun detail arsitektur awalnya tidak terdokumentasi secara luas, sistem ini kemungkinan besar mulai memakai Data Lakehouse pada awal 2023.
- **Sesudah:** Dokumen sumber tidak mencantumkan waktu migrasi ke Data Lakehouse. (Atau hapus kalimatnya.)

### B9. Klausa ekor penegas dangkal `[kuat]`

Padanan Indonesia dari *shallow `-ing` phrases*: ekor kalimat *..., sekaligus mencerminkan / menegaskan / menggarisbawahi / memperkuat / memastikan / menyoroti pentingnya...* yang ditempel pada fakta sederhana agar terdengar lebih dalam. Pertahankan hanya bila sumber memang membuktikan klaim ekor tersebut; jika tidak, potong dan biarkan faktanya berdiri sendiri.

- **Sebelum:** Sensor mengirim telemetri tiap 5 detik lewat MQTT over TLS, sekaligus mencerminkan komitmen pabrik terhadap transparansi operasional dan menegaskan pentingnya Cyber-Physical Safety.
- **Sesudah:** Sensor mengirim telemetri tiap 5 detik lewat MQTT over TLS.

---

## C. Kohesi dan Alur

### C1. Konektor bertumpuk `[lemah sendiri]`

Teks AI sering membuka hampir tiap kalimat atau paragraf dengan *Selain itu*, *Namun demikian*, *Di sisi lain*, *Oleh karena itu*, *Dengan demikian*, *Lebih lanjut*, *Akan tetapi*.

Gunakan **pengulangan kata kunci** dan **klitik `-nya`** untuk menyambung kalimat secara alami. Tetap gunakan penghubung logis (*Karena itu*, *Namun*, *Selain itu*, *Akibatnya*) ketika hubungan logis memang perlu ditegaskan, tetapi jangan menumpuknya di setiap transisi dan jangan membuka dua kalimat berturut-turut dengan konektor yang sama.

- **Sebelum:** Node edge memproses inferensi secara lokal. Selain itu, latency responsnya turun di bawah 50 ms. Di sisi lain, konsumsi bandwidth ke cloud juga berkurang. Oleh karena itu, arsitektur ini cocok untuk lingkungan pabrik.
- **Sesudah:** Node edge menjalankan inferensi secara lokal sehingga latency responsnya turun di bawah 50 ms. Pemrosesan lokal itu juga menekan konsumsi bandwidth ke cloud, yang membuat arsitektur ini cocok untuk lingkungan pabrik.

### C2. Informasi lama di depan, informasi baru di belakang

Buka kalimat dengan topik yang sudah dikenal dari kalimat sebelumnya agar alur tidak terasa melompat.

- **Sebelum:** Sistem mengaktifkan MQTT over TLS pada seluruh sensor lapangan. Pencegahan penyadapan paket di jaringan pabrik menjadi tujuan dari konfigurasi tersebut.
- **Sesudah:** Sistem mengaktifkan MQTT over TLS pada seluruh sensor lapangan. Konfigurasi tersebut mencegah penyadapan paket di jaringan pabrik.

---

## D. Struktur Wacana dan Format

### D1. Formula pembuka `[kuat]`

Buang pembuka klise: *Seiring dengan perkembangan teknologi yang semakin pesat*, *Di era digital saat ini*, *Dalam dunia yang serba cepat*, *Tidak dapat dipungkiri bahwa*, *Sebagaimana kita ketahui bersama*. Masuk langsung ke inti persoalan atau fakta spesifik.

### D2. Formula penutup, inflasi signifikansi, dan drama staccato `[kuat]`

- **Penutup klise & optimis kosong:** buang *Dengan demikian, dapat disimpulkan bahwa*, *Sebagai penutup*, *Pada akhirnya... sangat penting*, *Masa depan terlihat cerah...*, *langkah besar menuju masa depan yang lebih baik*.
- **Inflasi signifikansi:** buang *menandai titik balik penting dalam evolusi...*, *membuka era baru...*, serta subbab template *Tantangan dan Prospek Masa Depan* yang isinya cuma optimisme umum.
- **Punchline, theatrical takeaways & staccato drama:** buang *Di situlah tantangan sebenarnya*, *Pesan utamanya jelas:*, *Perbedaan ini penting.*, *Intinya sederhana:*, dan deret fragmen dramatis (*Tanpa celah. Tanpa kompromi. Tanpa toleransi.*).
- **Penutup pengulang:** kalimat penutup paragraf yang sekadar mengulang kalimat sebelumnya tetap terasa AI meskipun faktual. Akhiri paragraf pada fakta terakhir, konsekuensi nyata, atau pengakuan batas yang membawa informasi baru.

### D3. Triplet dan deret sejajar

Model sering memaksakan daftar tepat tiga butir (*efektif, efisien, dan berkelanjutan*; *cepat, tepat, dan akurat*) atau deret empat butir berawalan seragam (*meningkatnya..., berubahnya..., naiknya..., dan memburuknya...*).

Penanganan untuk triplet:
1. **Buang butir kosong** jika tidak menambah informasi baru.
2. **Nyatakan hierarki** bila salah satu butir sebenarnya bagian dari butir lain.
3. **Pisahkan butir yang hubungannya berbeda** ke kalimat sendiri.
4. **Pecah atau ubah menjadi klausa berpasangan** untuk deret 4+ butir berawalan nominalisasi seragam.

Satu triplet sesekali yang ketiga butirnya benar-benar berbeda tidak masalah (`[lemah sendiri]`); yang perlu dihilangkan adalah gerombolan triplet atau triplet di dalam kurung yang seragam.

### D4. Enumerasi bersandar *seperti*

Bedakan dua fungsi:
- **Enumerasi menumpuk** (*protokol keamanan seperti A, B, dan C*): jika hanya ilustrasi, pilih satu contoh terkuat; jika semua anggota penting, jadikan objek langsung tanpa *seperti* atau pecah menjadi daftar terstruktur.
- **Rujukan atau perbandingan** (*seperti yang ditunjukkan pada Tabel 2*): **biarkan**, ini konstruksi baku.

### D5. Pembuka penanda arah dan paragraf terlalu terpola `[kuat]`

Hindari kalimat pembuka yang hanya mengumumkan topik tanpa membawa fakta (*Kemudian ada tantangan infrastruktur.*, *Pertanyaannya sederhana.*, *Gagasannya sederhana.*, *Mari kita lihat.*, *Prosedurnya begini.*, *Konsekuensinya,*, *Jujur saja,*). Uji dengan menghapusnya: bila tidak ada informasi yang hilang, satukan langsung dengan fakta pertama paragraf itu.

Hindari juga pola paragraf mekanis yang selalu mengikuti urutan identik (kalimat tesis eksplisit -> tiga kalimat pendukung -> kalimat simpul) atau daftar fakta kronologis yang datar tanpa diikat ke argumen lewat *karena*, *sehingga*, atau perbandingan angka.

### D6. Format Markdown dan tipografi dekoratif `[kuat bila berulang]`

- **Inline-header list mekanis:** hindari bullet yang semuanya dibuka label cetak tebal dan titik dua yang hanya mengulang kalimatnya (`- **Keamanan:** Keamanan ditingkatkan...`). Ubah menjadi prosa ringkas atau hapus label redundannya.
- **Judul diulang di kalimat pertama:** jangan menaruh satu baris pendek yang mengulang heading sebelum isi sesungguhnya (`## Performa` -> `Kecepatan sangat menentukan.` -> baru paragraf isi). Hapus baris pengulang itu.
- **Title Case pada daftar & garis `---` di tiap subbab:** gunakan *sentence case* biasa untuk butir daftar (kecuali nama diri dan akronim), dan jangan menyisipkan garis horizontal `---` di setiap pergantian subbab.
- **Tanda kutip berlebihan (*scare quotes*):** jangan membungkus kata biasa dengan tanda kutip untuk memberi penekanan atau jarak (*"solusi" ini "mempercepat" "alur kerja"*). Pakai tanda kutip hanya untuk kutipan nyata, judul, atau satu istilah ironis yang memang disengaja.
- **Penekanan HURUF KAPITAL:** jangan menulis klausa atau deret kata dengan huruf kapital semua di tengah paragraf (*sistem HARUS SEGERA DIPERBAIKI*); bangun penekanan lewat susunan kalimat.
- **Emoji & judul clickbait:** pada laporan resmi dan teknis, hapus emoji dekoratif (`🚀`, `💡`, `✅`) dan judul bergaya artikel populer (*Mengapa RBAC Penting? Jawabannya Mengejutkan*).

### D7. Penyangkalan antisipatif, debat musuh imajiner, dan aforisme kosong `[kuat]`

Tiga pola *staging* yang paling kuat menandakan keluaran model:

1. **Penyangkalan antisipatif:** *Ini bukan berarti...*, *Hal ini bukan berarti...*, *bukan sekadar X, melainkan Y*, *bukan X, melainkan Y* di akhir kalimat/paragraf. Nyatakan isinya secara positif. (*tidak berarti* dalam makna statistik bukan pelanggaran.)
   - **Sebelum:** Enkripsi pada MQTT over TLS sangat kuat. Ini bukan berarti sistem otomatis aman dari penyalahgunaan akses.
   - **Sesudah:** Enkripsi pada MQTT over TLS melindungi jalur komunikasi, tetapi sistem tetap membutuhkan RBAC untuk membatasi hak akses tiap klien.
2. **Berdebat dengan musuh imajiner (*Arguing with no one*):** *Saya tidak mengatakan bahwa...*, *Ini bukan semata-mata soal...*, *Pendekatan yang menggoda adalah..., namun...*, *Mungkin ada yang beranggapan...* untuk menyangkal keberatan yang tidak pernah muncul. Hapus pembelaannya dan langsung nyatakan klaim sebenarnya.
   - **Sebelum:** Pendekatan yang menggoda adalah mematikan validasi token demi kecepatan, namun itu berbahaya. Sistem memvalidasi token di cache lokal.
   - **Sesudah:** Sistem memvalidasi token di cache lokal agar pemeriksaan akses tetap cepat.
3. **Aforisme sok mendalam:** *Pada intinya, pertanyaan sebenarnya adalah...*, *Yang paling menentukan pada dasarnya adalah...*, *X adalah bahasa dari Y*, *X menjadi jebakan ketika...*. Ganti dengan pernyataan konkret.

### D8. Sitasi formulaik dan rujukan spasial semu

- **Sitasi formulaik:** Hindari deret *Menurut A (2022)... Senada dengan itu, B (2023)...*. Fokuskan kalimat pada temuannya lalu letakkan rujukan di dalam kurung *(A, 2022; B, 2023)*, kecuali jurnal memang meminta gaya naratif konsisten.
- **Rujukan spasial semu:** Ganti *tabel di bawah ini* atau *gambar di atas* dengan nomor rujukan (*Tabel 2.1*, *Gambar 3*). Jika naskah belum bernomor, jangan mengarang nomor; masukkan ke poin konfirmasi.

### D9. Residu percakapan dan tanda pisah `[kuat]`

Hapus seluruh residu chatbot (*Tentu, berikut...*, *Semoga membantu*, *Jangan ragu untuk bertanya*). Hapus em dash (`—`), en dash (`–`) non-rentang, dan ` -- ` di badan prosa; ganti dengan koma, titik dua, tanda kurung, atau titik.

### D10. Menulis tentang dokumennya, bukan topiknya `[kuat]`

Hindari kalimat yang menjelaskan struktur halaman yang sudah jelas terlihat pembaca atau proses penyusunannya (*Bagian ini disusun berdasarkan...*, *Tabel di bawah ini membandingkan...*, *Pendekatan ini ditambahkan untuk menggantikan metode sebelumnya...* di luar changelog/catatan migrasi). Bahas langsung subjeknya.

- **Sebelum:** Fungsi ini ditambahkan untuk menggantikan metode lama yang melakukan iterasi linear sehingga lambat.
- **Sesudah:** Fungsi ini memakai hash map untuk pencarian O(1), menghindari biaya O(n) dari iterasi linear.

### D11. Menulis untuk pembaca yang salah (khusus jawaban/tanggapan) `[kuat]`

Dalam balasan percakapan, review, atau jawaban teknis, pembaca sudah mengetahui konteks awalnya. Jangan mengulang masalah yang baru ditulis penanya, menjabarkan ulang diagnosis panjang, lalu menaruh keputusan di baris terakhir. Mulai langsung dari inti jawaban atau keputusan, lalu sertakan hanya fakta baru atau alasan yang menentukan.

- **Sebelum:** Seperti yang sudah disebutkan, endpoint `/orders` saat ini belum memeriksa kepemilikan objek sehingga rentan BOLA. Setelah menelusuri kode middleware dan melihat log akses, kita perlu menambahkan cek ownership. Jadi, sebaiknya kita pasang guard di controller dulu.
- **Sesudah:** Pasang guard kepemilikan objek di controller `/orders` dulu untuk menutup celah BOLA. Pemeriksaan di lapisan middleware bersama bisa menyusul di PR terpisah karena menyentuh seluruh endpoint lain.

---

## E. Kaidah EYD dan KBBI yang Sering Terlewat

- **Tanda hubung (`-`) wajib dipertahankan** pada kata ulang (*rata-rata*, *masing-masing*, *terus-menerus*, *alih-alih*, *berturut-turut*) dan istilah teknis majemuk (*Store-and-Forward*, *Cyber-Physical Safety*, *end-to-end*, *real-time*).
- **Peluluhan KTSP:** *k, t, s, p* luluh setelah *me-*/*pe-* (*memengaruhi*, *menyintesis*, *menaati*, *menerjemahkan*, *mengubah* dari *ubah*). Gugus konsonan tidak luluh (*menstabilkan*, *mentransmisikan*, *mempraktikkan*).
- **Bentuk terikat ditulis serangkai:** *pascabencana*, *antarmodul*, *multidisiplin*, *nonlogam*, *subbab*, *praproses*. Gunakan tanda hubung sebelum huruf kapital atau angka (*non-ASN*, *pasca-2025*).
- **Partikel *pun*:** terpisah setelah kata tanya/nomina (*apa pun*, *siapa pun*, *data ini pun*), serangkai pada konjungsi baku (*meskipun*, *walaupun*, *maupun*, *adapun*, *bagaimanapun*).
- **Bentuk baku yang sering keliru:** *analisis* (bukan *analisa*), *praktik* (bukan *praktek*), *risiko* (bukan *resiko*), *standardisasi* (bukan *standarisasi*), *efektivitas* / *aktivitas* (bukan *efektifitas*, *aktifitas*), *objek*, *subjek*, *izin*, *tampak*, *linear*, *tolok ukur* (bukan *tolak ukur*).
- **Kata ganti dan konjungsi syarat pada register `akademik`:** hindari *saya* di luar kutipan (gunakan pasif, *penulis*, *peneliti*, atau *kami*), dan utamakan *jika* / *apabila* dibanding *bila*. Pada register `teknis` dan `semiformal`, pilihan kata ganti dan *bila* lebih fleksibel mengikuti konteks.

---

## F. Positif Palsu (Jangan Disunting)

Cari **gerombolan** pola untuk sinyal lemah, bukan satu kemunculan terpisah. Jangan mengubah hal berikut:

- **F1. Istilah teknis bahasa Inggris dan serapan baku:** `Edge AI`, `Store-and-Forward`, `Data Lakehouse`, `MQTT over TLS`, `BOLA`, `RBAC`, `Cyber-Physical Safety`, serta serapan baku seperti *konveksi*, *algoritma*, *enkripsi*.
- **F2. Pasif pada Metode dan Hasil:** konvensi normal teks ilmiah dan laporan pengujian.
- **F3. *seperti yang* sebagai rujukan:** *seperti yang ditunjukkan pada Gambar 2*.
- **F4. *merupakan* pada definisi sejati** dan *signifikan* dengan angka statistik.
- **F5. Register formal dan ejaan rapi:** kerapian bahasa bukan bukti AI.
- **F6. Metafora teknis baku:** *gradien lenyap*, *bottleneck*, *deadlock*, *race condition*, *kurva mendatar*.
- **F7. Kesejajaran gramatikal daftar:** butir dalam satu daftar memang harus sejajar jenis katanya.
- **F8. Pengulangan istilah yang tepat:** mengulang nama komponen atau istilah teknis yang jelas jauh lebih baik daripada mengganti-ganti sinonim.
- **F9. Penanda suara manusia:** detail spesifik (angka tak bulat, tanggal persis, nama perangkat), satu kalimat pendek tegas, satu tanda kutip yang memang bermakna, serta pengakuan keterbatasan yang jujur harus dipertahankan.

---

## G. Register yang Dikecualikan

Jangan menjalankan penyuntingan gaya pada:

- **G1. Paten dan dokumen HKI:** frasa baku (*yang dicirikan dengan*, *dimana*) dan enumerasi lengkap menentukan cakupan hukum.
- **G2. Kontrak, peraturan, dan dokumen hukum:** pengulangan istilah mencegah ambiguitas tafsir.
- **G3. Kutipan langsung, judul asli, dan nama diri:** harus utuh.
- **G4. Instrumen penelitian tervalidasi:** kuesioner, skala Likert, dan butir soal tervalidasi tidak boleh diubah redaksinya.
