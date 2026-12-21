"""
Builds clean gdocs mutate batch files to merge the VERIGREEN Masterpiece into tab
'Revisi Technical Meeting 1' (t.5gmcek6kz9bi), preserving:
- Official ESCAPE UI 2026 header, center watermark, and footer
- Cover logo (kix.mm1g4aw9vtoq) and all 3 real team NIMs (Table #1)
- Strict A4, Times New Roman 12 pt, 1.5 spacing, Justified, <= 1,500 main-body words
"""
import json
import pathlib
import re

SCRATCH = pathlib.Path(r"C:\Users\ASUS\.gemini\antigravity\brain\5791af7c-e08b-4b80-8558-9063e82aa4c2\scratch")
FIG_DIR = pathlib.Path(r"C:\Users\ASUS\.gemini\antigravity\scratch\verigreen-showcase\figures_tm1")
TM1_JSON = SCRATCH / "tm1_body.json"
OUT_DIR = SCRATCH / "tm1_batches"
OUT_DIR.mkdir(exist_ok=True)

TAB_ID = "t.5gmcek6kz9bi"

NEW_TITLE = (
    "VERIGREEN: DIAGNOSIS DUA SAKSI ALIRAN UNTUK PEMELIHARAAN TAMAN HUJAN "
    "BERBASIS BUKTI DAN PANEN AIR NON-MINUM PADA KOTA TROPIS TANGGUH IKLIM"
)

MAIN_BLOCKS = [
    ("H1", "PENDAHULUAN", False),
    ("P",
     "Dua taman hujan tampak sama-sama hijau dan kering seusai hujan reda. Pada taman pertama, "
     "air meresap tuntas melalui media berpori; pada taman kedua, air tidak pernah memasuki "
     "cekungan karena saluran masuknya (*inlet*) tersumbat sedimen. Bila keberhasilan hanya "
     "dinilai dari ketiadaan genangan, taman yang gagal berfungsi dinilai setara dengan taman "
     "yang bekerja baik. Pada 2025, Badan Pusat Statistik (BPS, 2026) mencatat 2.009 banjir "
     "nasional. Di Kota Malang, curah hujan 2025 mencapai 2.506,5 mm dengan kontras 125 kali "
     "antara November (476,9 mm) dan Juli (3,8 mm) (BPS Kota Malang, 2026), lalu hujan 14 Maret "
     "2026 memicu banjir di 21 lokasi (Pradana, 2026). Walau banjir sungai melampaui kapasitas "
     "taman hujan, data itu menegaskan urgensi pengendalian limpasan sejak sumbernya pada ruang "
     "terbuka hijau (RTH) pasif kampus dan permukiman padat.", 28.35),
    ("P",
     "Perluasan permukaan kedap menaikkan risiko banjir dan panas mikro (Dodman *et al.*, 2022). "
     "Taman hujan merupakan pilar solusi berbasis alam (*Nature-Based Solutions*/NBS) kota spons "
     "(Chan *et al.*, 2018). Di tengah keterbatasan lahan menuju mandat 30% RTH (Undang-Undang Nomor "
     "26 Tahun 2007) dan Indeks Hijau Biru Indonesia (IHBI) lewat Peraturan Menteri Agraria dan "
     "Tata Ruang/Kepala Badan Pertanahan Nasional (ATR/BPN) Nomor 14 Tahun 2022, audit fungsi tiap "
     "aset masih minim. Sedimen menyumbat saluran masuk atau memadatkan media, sementara kelembapan "
     "awal mengubah respons hidrologis (United States Environmental Protection Agency [U.S. EPA], "
     "2023; Xu *et al.*, 2022).", 28.35),
    ("P",
     "Esai ini menggagas VERIGREEN (*Verified Green Infrastructure Audit*), kerangka penyesuaian "
     "taman eksisting, diagnosis dua saksi aliran, dan panen air non-minum komunal. Pertanyaan "
     "utamanya ialah apakah bukti aliran hulu–hilir saluran masuk serta kelembapan awal menekan "
     "kesalahan diagnosis dibanding tinggi air tunggal, bagaimana saturasi biner diatasi, dan "
     "pada batas biaya apa sistem ini layak bagi kota tropis tangguh iklim berbasis generasi muda.", 28.35),

    ("H1", "ISI", False),
    ("H2", "1. Akar persoalan, kebaruan, dan transformasi taman pasif", False),
    ("P",
     "Kegagalan taman hujan berakar pada tiga persoalan struktural (Lampiran A): (1) penyumbatan "
     "saluran masuk dan pemadatan media yang tersamar visual; (2) ketiadaan pembeda limpasan lolos "
     "(*bypass*) terhadap tanah jenuh; serta (3) fragmentasi kewenangan drainase dan pertamanan "
     "tanpa insentif warga. VERIGREEN mengutamakan penyesuaian fisik (*retrofit*) taman eksisting "
     "yang lolos audit elevasi, utilitas, tanah dasar, aksesibilitas, dan luapan. Bukaan kanstin "
     "mengarahkan limpasan melalui perangkap sedimen (*forebay*) dan pengalih aliran awal "
     "(*first-flush*) ke cekungan bervegetasi bermedia biofiltrasi guna menahan limpasan serta "
     "meredam panas mikro (Dodman *et al.*, 2022; Técher & Berthier, 2023). Keluaran penguras bawah "
     "yang lolos uji mutu dipanen sebagai air non-minum permukiman (Campisano *et al.*, 2017).", 28.35),
    ("P",
     "U.S. EPA (2023) merinci inspeksi taman hujan, Kerkez *et al.* (2016) memelopori drainase "
     "cerdas sensor–katup, O’Brien *et al.* (2024) membangun pemantauan komunitas, dan Belgacem "
     "dan Chihi (2025) mengkaji diagnosis sensor. Kebaruan VERIGREEN ialah integrasi dua saksi "
     "aliran, kontrol kelembapan awal, verifikasi bertingkat pemutus saturasi, opsi *abstain*, "
     "gerbang ekologis, serta distribusi non-minum *fail-safe* (Tabel 1).", 28.35),

    ("TABLE_TITLE", "**Tabel 1.** Posisi dan nilai tambah VERIGREEN terhadap rujukan.", False),
    ("TABLE", [
        ["Pendekatan Rujukan", "Bukti Utama", "Celah Operasional", "Nilai Tambah VERIGREEN"],
        ["Inspeksi terjadwal (U.S. EPA, 2023)", "Visual berkala", "Boros di aset sehat; luput *bypass* saat kering", "Audit dipicu bukti hujan secara selektif"],
        ["Drainase cerdas (Kerkez *et al.*, 2016)", "Tinggi air / debit", "Belum memisahkan *bypass*, media jenuh, & ekologi", "Dua saksi, kelembapan, indeks Ψh, & *fail-safe*"],
        ["Komunitas & sensor (O’Brien *et al.*, 2024; Belgacem & Chihi, 2025)", "Laporan & sinyal", "Laporan perlu verifikasi; terpisah dari APBD", "Paspor QR warga, audit bertingkat, & tiket dinas"],
    ], [98, 72, 114, 111], 9.5),

    ("H2", "2. Arsitektur dua lapis, diagnosis bertingkat, dan modul *Bio-Harvest*", False),
    ("P",
     "VERIGREEN memakai arsitektur hibrida dua lapis agar hemat biaya dan minim limbah elektronik. "
     "Seluruh aset dipantau via skala sedimen *forebay* dan kode QR warga (Lapis 1), sementara "
     "elektronika dipasang selektif: satu node *sentinel* koridor kritis dan satu node portabel "
     "rotasi 2–4 minggu (Lapis 2). Desain modular terpisah (*split-head*) menempatkan dua saksi "
     "hulu–hilir saluran masuk, pelampung tinggi air, dan probe kelembapan di zona basah via konduit "
     "tertanam, sedangkan kotak ESP32 IP67, baterai mode tidur, dan antena berkunci berada di atas "
     "luapan (*freeboard* ≥30 cm) berkonektor cepat agar aman dari genangan dan bersinyal stabil.", 28.35),
    ("P",
     "Kedua saksi mendeteksi keberadaan aliran, bukan debit terkalibrasi. Bila aliran pendekat "
     "terdeteksi namun respons sesudah bukaan menyimpang, sistem menandai indikasi gangguan masuk; "
     "bila pengosongan melambat, kelembapan awal dan tinggi air harus sebanding sebelum menandai "
     "gangguan media. Saat debit besar menjenuhkan kedua saksi biner, sistem mengaktifkan verifikasi "
     "bertingkat lewat indeks tangkapan genangan dan—pada tahap pengembangan—rasio durasi aktif. "
     "Data tak sahih memicu *abstain*, sedangkan tiket inspeksi dipicu konfirmasi dua dari tiga "
     "hujan atau eskalasi QR warga. Pada permukiman, penguras bawah bersensor kekeruhan dan katup "
     "*fail-safe* hanya mengisi tandon komunal berkode ungu (tanpa sambungan silang PDAM, mengacu "
     "Peraturan Menteri Kesehatan RI Nomor 2 Tahun 2023) saat gerbang hidroekologis lulus; bila "
     "gagal atau daya padam, aliran dibuang aman ke drainase (Lampiran A–C).", 28.35),

    ("H2", "3. Neraca air, respons frekuensi, audit per kelas, dan keandalan", False),
    ("P",
     "Sebagai ilustrasi, taman 10 m² bercekungan 0,15 m menerima hujan seragam 34 mm satu jam dari "
     "area kedap 100 m² (koefisien 0,90), menghasilkan masukan 3.400 L. Pada kapasitas 1.500 L dan "
     "laju media 600 L/jam, luapan 1.300 L naik ke 1.700 L saat laju turun ke 200 L/jam. Jika hanya "
     "30% limpasan pendekat masuk, 2.142 L lolos (*bypass*) tanpa meluap sehingga timbul defisit "
     "+842 L (skenario asumsi). Linearisasi lokal *Small-Signal Bode Plot* memisahkan tanda tangan: "
     "*bypass* menurunkan *gain* DC −9,54 dB tanpa mengubah fase, sedangkan *clogging* menggeser "
     "frekuensi potong ke kiri dan mempercepat *phase lag* (Gambar 1; Lampiran B).", 28.35),

    ("IMG_SLOT", "[[IMG_GAMBAR_1]]", False, "fig1_runoff_bode.png", 390),
    ("CAPTION", "**Gambar 1.** Limpasan kumulatif domain waktu dan pemisahan tanda tangan *Bode*. Sumber: simulasi penulis.", False),

    ("P",
     "Evaluasi dijalankan pada model nonlinear dua simpanan (2.000 kalibrasi terpisah dari 10.000 "
     "evaluasi dan 50.000 skenario lima benih) membandingkan tinggi air (M1), kelembapan awal (M2), "
     "dua saksi biner (M3), indeks tangkapan tanpa sensor baru (M4a), serta usulan rasio durasi "
     "(M4b). Pada 7.512 gangguan, salah wajar turun dari 43,78% (M1) dan 39,36% (M2) menjadi 20,11% "
     "(M3), tetapi alarm keliru M3 naik dari 9,69% ke 18,33% (cakupan 95,63%; akurasi bersyarat "
     "79,43%; uji stres 32,11%).", 28.35),
    ("P",
     "Audit per kelas mengungkap kelemahan penting: 47,31% gangguan masuk tunggal (1.171/2.475) "
     "masih luput oleh M3 karena 1.145 kasus (97,8%) mengalami saturasi biner pada debit besar. "
     "Menambahkan indeks tangkapan dari sensor eksisting (M4a) menurunkan salah wajar agregat ke "
     "16,73% (masuk tunggal 30,87%) dan alarm keliru ke 11,17% (akurasi 83,95%); sementara usulan "
     "rasio durasi M4b menurunkannya hingga 5,38% (masuk tunggal 5,78%, Gambar 2). Pada ilustrasi "
     "1.000 kejadian berprevalensi 10%, M3 baru unggul atas M1 jika kerugian gangguan terlewat "
     "≥3,29 kali biaya alarm keliru, sedangkan M4a impas sejak 0,49 kali. Konfirmasi dua dari tiga "
     "hujan independen menaikkan sensitivitas M4a ke 88,32% dan menekan alarm keliru ke 3,46% "
     "(presisi 73,96%), dengan penyaringan visual wajib saat galat berkorelasi (Lampiran B).", 28.35),

    ("IMG_SLOT", "[[IMG_GAMBAR_2]]", False, "fig2_diagnosis_perclass.png", 390),
    ("CAPTION", "**Gambar 2.** Kinerja aturan diagnosis M1–M4b dan audit salah wajar per kelas (10.000 skenario). Sumber: simulasi penulis.", False),

    ("H2", "4. Paspor hijau, kelayakan siklus hidup, tata kelola, dan SDGs", False),
    ("P",
     "Tiap aset memiliki paspor digital pemisah status hidrologi, ekologi, mutu air panen, dan "
     "riwayat rawat. Regenerasi *Youth Green Auditors* (15–20 mahasiswa/semester) dilembagakan "
     "dalam praktikum atau UKM ber-SOP terbuka sebagai verifikator independen penyusun berkas "
     "bukti, sedangkan kewenangan kontraktual dan penutupan temuan tetap pada Pejabat Pembuat "
     "Komitmen (PPK). Penutupan memakai gerbang tiga status (*Lulus*, *Gagal*, *Belum Diketahui*) "
     "yang mensyaratkan bukti hidrologi, data sahih, dan enam dimensi ekologi (vegetasi hidup ≥70%, "
     "erosi, sedimen, habitat, suhu permukaan, akses publik).", 28.35),
    ("P",
     "Pagu dua unit lab dan *kit* uji diperkirakan Rp2,60 juta. Pada klaster 10 aset lima tahun, "
     "dua node modular (modal Rp5,95 juta; operasi Rp14,00 juta) berbiaya nominal Rp19,95 juta "
     "(diskonto 6% sebesar Rp17,74 juta), hemat 41,3%–44,6% dibanding reaktif (Rp34,00 juta) atau "
     "jadwal buta (Rp36,00 juta), impas jika mencegah tiga rehabilitasi media; bila rehabilitasi "
     "daerah Rp4,00 juta/aset, rotasi diperluas ke 15 aset/2 node atau audit visual saat sedimen "
     "rendah. Modul *Bio-Harvest* permukiman (modal ~Rp4,30 juta/klaster RT; operasi Rp300 ribu/tahun) "
     "memanen ~40,5 m³/tahun pada batas bawah hujan Malang 1.800 mm/tahun (lolos 25%)—menutup biaya "
     "operasi untuk siram, cuci area umum, dan bilas toilet umum, bukan air minum (Lampiran C). "
     "Tiket Dinas Pekerjaan Umum dan Penataan Ruang (PUPR) dan Dinas Lingkungan Hidup (DLH) "
     "diselaraskan lewat pagu swakelola atau kontrak payung APBD.", 28.35),
    ("P",
     "Penerapan bertahap meliputi uji lab dan gerbang pra-*pilot* menuju *pilot* kampus–permukiman "
     "serta replikasi lintas musim. Kerangka ini mendukung tiga pilar Tujuan Pembangunan "
     "Berkelanjutan (SDGs): ketangguhan limpasan dan kelompok rentan (Target 11.5, 13.1), efisiensi "
     "air non-minum dan ekosistem (Target 6.4, 6.6, 15.9), serta kelembagaan auditor muda "
     "lintas-dinas (Target 4.7, 17.17) (United Nations, 2025), selaras standar International Union "
     "for Conservation of Nature (IUCN, 2026). Indikator proyek bukan ukuran resmi SDGs.", 28.35),

    ("H1", "PENUTUPAN", False),
    ("P",
     "Dua taman hujan yang sama-sama kering tidak selalu menceritakan keberhasilan yang sama. "
     "VERIGREEN memadukan bukti dua saksi aliran, kelembapan awal media, verifikasi bertingkat "
     "pemutus saturasi, gerbang ekologis tiga status, dan katup *fail-safe* panen air non-minum "
     "agar ruang hijau berfungsi nyata. Simulasi menegaskan penurunan tajam gangguan terlewat "
     "sekaligus menetapkan batas biaya dan validasi fisik secara jujur. Gagasan ini melengkapi—"
     "bukan menggantikan—drainase utama, pengendalian banjir sungai, maupun pasokan air minum. "
     "Langkah awalnya ialah kalibrasi lab, uji derau dan durasi saksi, serta validasi mutu keluaran "
     "sebelum izin *pilot* terbatas. Ketangguhan kota cerdas tropis ditentukan oleh kemampuannya "
     "membuktikan ruang hijau benar-benar bekerja saat hujan datang.", 28.35),
]

REFS = [
    "Badan Pusat Statistik. (2026). *Jumlah bencana alam menurut provinsi dan jenis bencana alam (kejadian), 2025*. https://www.bps.go.id/id/statistics-table/3/TUZaMGVteFVjSEJ4T1RCMlIyRjRTazVvVDJocVFUMDkjMw%3D%3D/jumlah-kejadian-bencana-alam-menurut-provinsi.html",
    "Badan Pusat Statistik Kota Malang. (2026). *Jumlah curah hujan di Kota Malang menurut bulan, 2025* [Data BMKG Stasiun Klimatologi Karangploso]. https://malangkota.bps.go.id/",
    "Belgacem, H., & Chihi, I. (2025). Toward reliable and intelligent sensor systems: A comprehensive study of fault diagnosis and mitigation. *IEEE Sensors Reviews*, 2, 511–536. https://doi.org/10.1109/SR.2025.3601092",
    "Campisano, A., Butler, D., Ward, S., Burns, M. J., Friedler, E., DeBusk, K., Fisher-Jeffes, L. N., Ghisi, E., Rahman, A., Furumai, H., & Han, M. (2017). Urban rainwater harvesting systems: Research, implementation and future perspectives. *Water Research*, 115, 195–209. https://doi.org/10.1016/j.watres.2017.02.056",
    "Chan, F. K. S., Griffiths, J. A., Higgitt, D., Xu, S., Zhu, F., Tang, Y.-T., Xu, Y., & Thorne, C. R. (2018). “Sponge City” in China—A breakthrough of planning and flood risk management in the urban context. *Land Use Policy*, 76, 772–778. https://doi.org/10.1016/j.landusepol.2018.03.005",
    "Dodman, D., Hayward, B., Pelling, M., Castán Broto, V., Chow, W., Chu, E., Dawson, R., Khirfan, L., McPhearson, T., Prakash, A., Zheng, Y., & Ziervogel, G. (2022). Cities, settlements and key infrastructure. In H.-O. Pörtner, D. C. Roberts, M. Tignor, E. S. Poloczanska, K. Mintenbeck, A. Alegría, M. Craig, S. Langsdorf, S. Löschke, V. Möller, A. Okem, & B. Rama (Eds.), *Climate change 2022: Impacts, adaptation and vulnerability* (pp. 907–1040). Cambridge University Press. https://doi.org/10.1017/9781009325844.008",
    "International Union for Conservation of Nature. (2026). *IUCN global standard for nature-based solutions* (2nd ed.). https://iucn.org/resources/publication/iucn-global-standard-nature-based-solutions-second-edition",
    "Kerkez, B., Gruden, C., Lewis, M., Montestruque, L., Quigley, M., Wong, B., Bedig, A., Kertesz, R., Braun, T., Cadwalader, O., Poresky, A., & Pak, C. (2016). Smarter stormwater systems. *Environmental Science & Technology*, 50(14), 7267–7273. https://doi.org/10.1021/acs.est.5b05870",
    "O’Brien, C. M., Mossman, M., Chamberlain, L., Jenkins, J., Watson, J., Wilson, R., Williams-Clark, D., Singer, A., Riggio, K., Gallet, D., Miller, W. M., & Packman, A. I. (2024). Community-centered instrumentation and monitoring of nature-based solutions for urban stormwater control. *Frontiers in Water*, 6, Article 1370501. https://doi.org/10.3389/frwa.2024.1370501",
    "Peraturan Menteri Agraria dan Tata Ruang/Kepala Badan Pertanahan Nasional Nomor 14 Tahun 2022 tentang Penyediaan dan Pemanfaatan Ruang Terbuka Hijau. (2022). https://peraturan.bpk.go.id/Details/255207/permen-agrariakepala-bpn-no-14-tahun-2022",
    "Peraturan Menteri Kesehatan Republik Indonesia Nomor 2 Tahun 2023 tentang Peraturan Pelaksanaan Peraturan Pemerintah Nomor 66 Tahun 2014 tentang Kesehatan Lingkungan. (2023). Berita Negara Republik Indonesia Tahun 2023 Nomor 55.",
    "Pradana, A. (2026, 14 Maret). BPBD Kota Malang ungkap penyebab banjir di 21 lokasi. *ANTARA Jawa Timur*. https://jatim.antaranews.com/berita/1046654/bpbd-kota-malang-ungkap-penyebab-banjir-di-21-lokasi",
    "STMicroelectronics. (2020). *VL53L1X: A new generation, long distance ranging Time-of-Flight sensor based on ST’s FlightSense technology* [Datasheet]. https://www.st.com/resource/en/datasheet/vl53l1x.pdf",
    "Técher, D., & Berthier, E. (2023). Supporting evidences for vegetation-enhanced stormwater infiltration in bioretention systems: A comprehensive review. *Environmental Science and Pollution Research*, 30, 19705–19724. https://doi.org/10.1007/s11356-023-25333-w",
    "Undang-Undang Republik Indonesia Nomor 26 Tahun 2007 tentang Penataan Ruang. (2007). Lembaran Negara Republik Indonesia Tahun 2007 Nomor 68.",
    "United Nations. (2025). *The sustainable development goals report 2025*. https://unstats.un.org/sdgs/report/2025",
    "United States Environmental Protection Agency. (2023). *Bioretention design handbook: Designing holistic bioretention for performance and longevity* (EPA 841-B-23-002). https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1018SVQ.TXT",
    "Xu, H., Shi, L., Xu, J.-Y., Zhang, Z., Yang, X.-L., & Song, H.-L. (2022). Laboratory assessment of media clogging in bioretention systems: Effects of sawdust addition, plant species and dry-wet alternation. *Journal of Water Process Engineering*, 47, Article 102764. https://doi.org/10.1016/j.jwpe.2022.102764",
]

APPENDIX_BLOCKS = [
    ("H1", "DAFTAR PUSTAKA", True),
    *[("REF", r) for r in REFS],

    ("H1", "LAMPIRAN", True),
    ("H2", "Lampiran A. Diagram alir operasional ISO 5807, analisis akar masalah, dan kerangka penelitian", False),
    ("IMG_SLOT", "[[IMG_GAMBAR_A1]]", False, "figA4_flowchart_iso5807_bw.png", 385),
    ("CAPTION", "**Gambar A1.** Diagram alir operasional terpadu VERIGREEN (standar notasi ISO 5807, latar hitam-putih) yang menyatukan arsitektur hibrida dua lapis, mitigasi saturasi biner M4a/M4b, aturan konfirmasi 2-dari-3 hujan, pemisahan wewenang PPK versus *Youth Green Auditors*, gerbang tiga status G = H × E × Q, dan katup *fail-safe* modul distribusi air non-minum. Sumber: rancangan penulis.", False),

    ("TABLE_TITLE", "**Tabel A1.** Matriks analisis akar masalah (*Root Cause Analysis*) kegagalan taman hujan perkotaan.", True),
    ("TABLE", [
        ["Cabang Akar Masalah", "Mekanisme Kegagalan", "Bukti Minimum Diperlukan", "Intervensi Arsitektur VERIGREEN"],
        ["1. Fisik aset & sedimen", "Saluran masuk tersumbat (*bypass*) atau media memadat; tampak hijau/kering secara visual", "Aliran hulu–hilir saluran masuk & rasio pengosongan relatif", "*Retrofit* perangkap sedimen (*forebay*) + audit dua saksi + cincin uji infiltrasi"],
        ["2. Sensor tunggal & saturasi", "Sensor tinggi air gagal membedakan *bypass* vs infiltrasi cepat; saksi biner jenuh pada debit tinggi", "Tinggi air + kelembapan awal + dua saksi + indeks tangkapan Ψh / durasi Ψd", "Aturan terkondisi kelembapan + verifikasi bertingkat M4a/M4b + *abstain* + 2-dari-3 hujan"],
        ["3. Tata kelola & insentif", "Pemeliharaan tanpa prioritas risiko; silo kewenangan drainase vs pertamanan; rendahnya partisipasi", "Riwayat gangguan, gerbang 3-status, & peta kelayakan biaya", "Paspor Hijau + tiket PUPR vs DLH (swakelola APBD) + *Youth Green Auditors* + panen air non-minum"],
    ], [82, 108, 96, 109], 9.5),

    ("P",
     "Kerangka penelitian (*Research Framework*) VERIGREEN berjalan dalam enam tahap berurutan: "
     "(1) perumusan pertanyaan dan batas masalah berbasis data banjir serta iklim lokal aktual; "
     "(2) penetapan rentang parameter sintetis dan batasan klaim; (3) perancangan model neraca air "
     "dua simpanan, linearisasi respons frekuensi lokal (*Bode plot*), dan lima aturan diagnosis M1–M4b; "
     "(4) validasi terpisah menggunakan benih kalibrasi dan lima benih evaluasi (50.000 skenario), audit "
     "per kelas gangguan, uji stres, serta evaluasi analitik pemungutan suara 2-dari-3 hujan; (5) analisis "
     "biaya kesalahan keputusan, biaya siklus hidup diskonto (LCC), dan peta daerah kelayakan 2D; serta "
     "(6) tata kelola pemeliharaan, penutupan temuan berbasis gerbang tiga status, dan kendali katup "
     "distribusi air non-minum *fail-safe*.", 0.0),

    ("H2", "Lampiran B. Formulasi matematis, analisis *Bode plot*, dan evaluasi komputasional", True),
    ("P", "**B.1 Neraca Air Dua Simpanan, Linearisasi Frekuensi, dan Perluasan Panen Air**", 0.0),
    ("EQ", "Vr,k = Pk · C · Ac;   Vi,k = η · Vr,k + Pk · Ag;   Bk = (1 − η) · Vr,k", "(1)"),
    ("EQ", "Ak = Sk−1 + Vi,k;   Fk = min[Ak;  K · Ag · (1 − 0,8 · Wk−1/Wmaks) · (1 + 0,5 · min(Ak/Smaks; 1)) · Δt;  Wmaks − Wk−1]", "(2)"),
    ("EQ", "Ok = maks(0;  Ak − Fk − Smaks);   Sk = Ak − Fk − Ok", "(3)"),
    ("EQ", "Dk = min[Wk−1 + Fk;  18 · Ag · ((Wk−1 + Fk)/Wmaks)1,4 · Δt];   Wk = Wk−1 + Fk − Dk", "(4)"),
    ("EQ", "L = Σ(Bk + Ok);   Rh = raktual / rreferensi;   G = H · E · Q", "(5)"),
    ("EQ", "ε = |Σ(Vr,k + Pk · Ag) − Σ(Bk + Ok + Dk) − (Sakhir − Sawal) − (Wakhir − Wawal)|", "(6)"),
    ("EQ", "H(jω) = Qkeluar(jω) / Qmasuk(jω) = η / [(1 + jω · τs) · (1 + jω · τw)]", "(7)"),
    ("EQ", "Dk = Dtanah,k + Upanen,k + Udrain,k", "(8)"),
    ("EQ", "Ctotal = NFN · CFN + NFP · CFP + Nhold · Chold + Coperasi;   LCC = C0 + Σ(t=1..T) Ct / (1 + r)t", "(9)"),

    ("P",
     "Pada Persamaan (1)–(6), k adalah langkah waktu (Δt = 1/12 jam); Pk hujan (mm/langkah); Ac luas tangkapan "
     "kedap (m²); Ag luas taman (m²); C koefisien limpasan; η fraksi tangkapan saluran masuk (0–1); Vr volume "
     "limpasan pendekat (L); Vi masukan tertangkap (L); B volume *bypass* (L); A air permukaan tersedia (L); "
     "S simpanan permukaan (L); W simpanan media (L); K kapasitas laju media (mm/jam); F transfer ke media (L); "
     "O luapan (L); dan D aliran keluar bawah (L), dengan Smaks = 1.500 L dan Wmaks = 1.400 L untuk taman 10 m². "
     "L adalah limpasan tak tertangani, Rh rasio pengosongan relatif, G gerbang pemulihan, dan ε residu "
     "konservasi massa (galat maksimum 2,73 × 10⁻¹² L). Koefisien 0,8; 0,5; 18 mm/jam; dan eksponen 1,4 "
     "merupakan asumsi model sintetis, bukan hasil kalibrasi lapangan. Persamaan (7) adalah linearisasi lokal "
     "(*Small-Signal Bode Plot*) di rezim tak-meluap dengan konstanta waktu cekungan τs dan media τw untuk "
     "memisahkan tanda tangan *bypass* (penurunan *gain* DC −9,54 dB tanpa perubahan fase) terhadap *clogging* "
     "(pergeseran frekuensi potong ωc ke kiri dan *phase lag* lebih awal, Gambar B1). Persamaan (8) memisahkan "
     "aliran bawah ke tanah (Dtanah), panen tandon komunal (Upanen, hanya dibuka saat G = 1, kekeruhan aman, "
     "daya aktif, dan tandon < 2.000 L), serta buangan *fail-safe* ke drainase (Udrain). Persamaan (9) "
     "merumuskan biaya keputusan (NFN gangguan terlewat, NFP alarm keliru, Nhold ditahan) dan biaya siklus "
     "hidup diskonto LCC pada tingkat r = 6%/tahun.", 0.0),

    ("IMG_SLOT", "[[IMG_GAMBAR_B1]]", True, "figB1_bode_masterpiece.png", 390),
    ("CAPTION", "**Gambar B1.** Analisis respons frekuensi terlinearisasi lokal (*Small-Signal Bode Plot*) empat kondisi fisik yang memisahkan tanda tangan *bypass* terhadap *clogging*. Sumber: simulasi analitik penulis.", False),

    ("P", "**B.2 Parameter Model Sintetis, Evaluasi 50.000 Skenario, Audit per Kelas, dan Sensitivitas Biaya**", 0.0),
    ("P",
     "Model sintetis memakai langkah 5 menit selama 3 jam, taman 10 m², tangkapan efektif 90 m², hujan 8–48 mm "
     "(durasi 20–60 menit), kelembapan awal 0,08–0,92, dan kapasitas media sehat 30–75 mm/jam. Pada gangguan "
     "masuk, η = 0,15–0,65 (sehat 0,80–1,00); pada gangguan media, K dikalikan 0,12–0,45. Saksi biner "
     "disimulasikan dengan p = 1 − exp(−Q/500) (Q dalam L/jam), derau tinggi air σ = 2 mm, kelembapan σ = 0,06, "
     "dan data invalid nominal 4% (uji stres: K × 0,75; invalid 12%). M4a menambahkan indeks tangkapan genangan "
     "Ψh (rasio kenaikan simpanan terukur terhadap proyeksi hujan efektif dari sensor eksisting), sedangkan "
     "usulan pengembangan M4b menambahkan rasio durasi aktif saksi Ψd untuk pengujian fisik lanjutan. Ambang "
     "dikunci pada 2.000 skenario kalibrasi (benih 20261209) lalu diuji pada 10.000 evaluasi (20261210) serta "
     "lima benih terpisah (20261210–20261214; total 50.000 skenario; Tabel B1–B3).", 0.0),

    ("TABLE_TITLE", "**Tabel B1.** Evaluasi nominal (10.000 skenario: 7.512 gangguan, 2.488 sehat) dan rerata lima benih (50.000 skenario).", True),
    ("TABLE", [
        ["Metode", "Benar + (TP)", "Salah − (FN)", "Salah + (FP)", "Tahan (+/−)", "Akurasi*", "5-Benih FN / FP"],
        ["M1 (tinggi air)", "3.754", "3.289 (43,78%)", "241 (9,69%)", "469 / 98", "62,58%", "44,09% / 10,08%"],
        ["M2 (+ kelembapan)", "4.086", "2.957 (39,36%)", "274 (11,01%)", "469 / 98", "65,75%", "40,03% / 10,76%"],
        ["M3 (+ 2 saksi biner)", "5.662", "1.511 (20,11%)", "456 (18,33%)", "339 / 98", "79,43%", "20,73% / 19,15%"],
        ["M3-alt (alarm setara)", "5.317", "1.855 (24,69%)", "311 (12,50%)", "340 / 98", "77,35%", "25,35% / 12,92%"],
        ["**M4a (+ indeks Ψh)**", "**5.917**", "**1.257 (16,73%)**", "**278 (11,17%)**", "**338 / 98**", "**83,95%**", "**17,48% / 12,09%**"],
        ["M4b† (+ durasi Ψd)", "6.779", "404 (5,38%)", "352 (14,15%)", "329 / 98", "92,10%", "5,60% / 13,96%"],
    ], [76, 46, 62, 56, 46, 44, 65], 8.5),
    ("CAPTION", "*Akurasi bersyarat pada kasus yang diputuskan (cakupan M1–M2: 94,33%; M3: 95,63%; M4a: 95,64%; M4b: 95,73%). †M4b adalah usulan pengembangan berbasis durasi aktif untuk validasi lab.", False),

    ("TABLE_TITLE", "**Tabel B2.** Audit kesalahan salah wajar (FN) per jenis gangguan pada 10.000 skenario nominal (mengungkap saturasi biner M3).", False),
    ("TABLE", [
        ["Kondisi Sebenarnya", "Jumlah", "M1 FN", "M2 FN", "M3 FN (u = v)", "M4a FN", "M4b† FN"],
        ["Saluran masuk tunggal", "2.475", "85,13%", "85,49%", "47,31% (1.145/1.171)", "30,87%", "5,78%"],
        ["Media tunggal", "2.486", "13,60%", "7,24%", "5,71% (120/142)", "12,47%", "10,14%"],
        ["Gangguan gabungan", "2.551", "33,09%", "25,91%", "7,76% (178/198)", "7,17%", "0,35%"],
        ["**Seluruh gangguan**", "**7.512**", "**43,78%**", "**39,36%**", "**20,11% (1.443/1.511)**", "**16,73%**", "**5,38%**"],
    ], [84, 38, 44, 44, 92, 46, 47], 8.8),

    ("IMG_SLOT", "[[IMG_GAMBAR_B2]]", True, "figB2_saturation_cost.png", 390),
    ("CAPTION", "**Gambar B2.** Mekanisme saturasi deteksi biner dua saksi pada debit tinggi dan kurva titik impas biaya kesalahan keputusan (prevalensi 10%). Sumber: analisis penulis.", False),

    ("TABLE_TITLE", "**Tabel B3.** Proyeksi beban inspeksi per 1.000 kejadian (prevalensi gangguan 10%), titik impas biaya kesalahan, dan aturan 2-dari-3 hujan independen.", False),
    ("TABLE", [
        ["Metode", "FN / 1.000", "FP / 1.000", "Total Alarm", "Presisi (PPV)", "Impas CFN/CFP vs M1", "2-dari-3 (TPR / FPR / PPV)*"],
        ["M1", "43,78", "87,18", "137,15", "36,44%", "Acuan", "49,96% / 2,64% / 67,79%"],
        ["M2", "39,36", "99,12", "153,51", "35,43%", "2,70×", "56,57% / 3,37% / 65,09%"],
        ["M3", "20,11", "164,95", "240,32", "31,36%", "3,29×", "84,79% / 8,84% / 51,60%"],
        ["M3-alt", "24,69", "112,50", "183,28", "38,62%", "1,33×", "79,38% / 4,58% / 65,84%"],
        ["**M4a**", "**16,73**", "**100,56**", "**179,33**", "**43,92%**", "**0,49×**", "**88,32% / 3,46% / 73,96%**"],
        ["M4b†", "5,38", "127,33", "217,57", "41,48%", "1,05×", "97,36% / 5,45% / 66,53%"],
    ], [44, 46, 46, 48, 48, 60, 103], 8.5),
    ("CAPTION", "*Batas independen 3p² − 2p³ (M3-alt memakai rerata 5-benih FP = 12,92% dan nominal TP = 70,78%; M4a memakai nominal TP = 78,77% dan FP = 11,17%). Jika galat antarhujan berkorelasi positif akibat tanah jenuh berkepanjangan atau kotoran sensor (ρ > 0), FPR aktual berada di antara batas independen dan kejadian tunggal, sehingga penyaringan visual skala sedimen dan QR warga tetap wajib. Mengingat lembar spesifikasi VL53L1X mencatat galat hingga ±20 mm pada kondisi tertentu (STMicroelectronics, 2020), pengujian lab Bulan 1–2 memprioritaskan sensitivitas derau 10–20 mm, gangguan percikan/sedimen pada saksi, serta data hujan tropis tak seragam BMKG.", False),

    ("H2", "Lampiran C. Komponen, audit ekologi, kelayakan biaya (*Feasibility Envelope*), dan modul *Bio-Harvest*", True),
    ("TABLE_TITLE", "**Tabel C1.** Pagu dua unit laboratorium dan *kit* uji (estimasi desain, bukan kuotasi pemasok).", False),
    ("TABLE", [
        ["Komponen Perangkat & Uji Laboratorium", "Jumlah", "Pagu (Rp)"],
        ["Mikrokontroler ESP32 (I²C GPIO21/22, 3,3 V)", "2 unit", "160.000"],
        ["Sensor jarak optik Time-of-Flight VL53L1X", "2 unit", "300.000"],
        ["Probe kelembapan kapasitif media", "4 unit", "120.000"],
        ["Konverter ADC 16-bit ADS1115", "2 unit", "80.000"],
        ["Saksi keberadaan aliran (hulu–hilir saluran sampel)", "4 unit", "200.000"],
        ["Wadah uji, media biofiltrasi, & vegetasi lokal", "2 set", "680.000"],
        ["Timbangan kalibrasi massa air", "1 unit", "220.000"],
        ["Cincin uji infiltrasi lokal", "1 unit", "120.000"],
        ["Pipa uji, katup, & saringan sedimen", "2 set", "250.000"],
        ["Daya, dudukan, bahan kalibrasi, & cadangan", "1 paket", "470.000"],
        ["**Total Pagu Laboratorium + Kit Uji**", "**2 unit + kit**", "**2.600.000**"],
    ], [225, 80, 90], 9.2),

    ("P",
     "Pada rancangan lapangan, node memakai arsitektur modular terpisah (*split-head*): hanya sensor pasif "
     "(dua saksi aliran, pelampung jarak VL53L1X, dan dua probe kelembapan) yang berada di zona basah melalui "
     "konduit tertanam, sedangkan kotak kendali tahan cuaca IP67, baterai LiFePO4 mode tidur (terpicu interupsi "
     "penakar hujan), dan antena berkunci ditempatkan di atas muka luapan maksimum (*freeboard* ≥30 cm) dengan "
     "konektor cepat (*quick-release*) agar bebas risiko terendam, bersinyal stabil, dan lepas-pasang < 5 menit "
     "saat rotasi antar-aset.", 0.0),

    ("TABLE_TITLE", "**Tabel C2.** Peta jalan implementasi bertahap dan kriteria kelanjutan (*stage-gate*).", False),
    ("TABLE", [
        ["Tahap & Linimasa", "Pelaksana Utama", "Kriteria Lanjut (Go/No-Go)"],
        ["Bulan 1–2: lab & pra-*pilot*", "Tim & ahli hidrologi-ekologi", "Kalibrasi mistar; uji derau 10–20 mm, durasi M4b, & *power-cut* katup *fail-safe*; validasi SSH lokal & 3–5 tapak berizin"],
        ["Bulan 3–6: *pilot* terbatas", "Pengelola kampus & RT/RW", "Izin operasi, kajian tapak, biaya aktual, validasi kinerja lapangan, & uji lab mutu air keluaran (Permenkes 2/2023)"],
        ["Bulan 7–12: replikasi", "Pengelola, PUPR/DLH, & mitra", "Bukti lintas musim kering–basah, vegetasi ≥70%, akses publik, SOP terbuka, & audit LCC aktual"],
    ], [95, 95, 205], 9.0),

    ("TABLE_TITLE", "**Tabel C3.** Matriks audit ekologi enam dimensi dan aturan gerbang pemulihan tiga status.", True),
    ("TABLE", [
        ["Dimensi", "Indikator Lapangan", "Metode Verifikasi", "Respons Jika Memburuk"],
        ["Vegetasi", "Tutupan hidup (target ≥70%) & kesehatan", "Foto titik tetap berkala", "Evaluasi spesies toleran basah–kering & penyulaman"],
        ["Stabilitas media", "Luas gerusan / erosi permukaan", "Dokumentasi visual & ukur luas", "Perbaikan penyebar aliran & batu penahan energi"],
        ["Sedimentasi", "Ketebalan endapan *forebay*", "Skala ukur sedimen (Lapis 1)", "Pengerukan selektif berkala (tiket PUPR)"],
        ["Hidrologi", "Waktu pengosongan & indeks Ψh", "Perbandingan hujan sebanding + cincin uji", "Pembersihan *inlet* atau rehabilitasi media"],
        ["Habitat & mikro", "Keragaman spesies & beda suhu permukaan", "Inventarisasi & termometer permukaan", "Diversifikasi vegetasi lokal non-invasif"],
        ["Aksesibilitas", "Gangguan jalur pejalan kaki & keselamatan", "Audit fisik & laporan QR warga", "Prioritas penanganan keselamatan publik"],
    ], [68, 102, 108, 117], 8.8),

    ("P",
     "**Aturan Operasional Gerbang Pemulihan Tiga Status:** Setiap komponen G = H × E × Q menetapkan tiga "
     "status tegas: *Lulus* (bukti sahih memenuhi ambang tapak setempat), *Gagal* (bukti menunjukkan ambang "
     "belum terpenuhi), dan *Belum Diketahui* (bukti belum tersedia atau sensor tak valid). Temuan hanya "
     "dapat ditutup apabila ketiga komponen berstatus *Lulus*, hasil uji ulang pascaperawatan tersedia, dan "
     "PPK atau pengelola memberikan persetujuan tertulis. Ambang rinci tiap tapak dikalibrasi terhadap "
     "kondisi rujukan setempat, tanpa mengklaim penurunan suhu skala kota atau kualitas air minum sebelum "
     "pengukuran lapangan.", 0.0),

    ("TABLE_TITLE", "**Tabel C4.** Estimasi biaya siklus hidup lima tahun (TCO nominal & LCC diskonto r = 6%) dan titik impas per 10 aset (asumsi konseptual).", True),
    ("TABLE", [
        ["Strategi (10 Aset, 5 Tahun)", "Modal C0 (Rp jt)", "Operasi Ct/th (Rp jt)", "TCO Nominal (Rp jt)", "LCC r=6% (Rp jt)", "Titik Impas & Evaluasi"],
        ["Reaktif (tanpa audit; 4× rehab @7,5 jt + genangan 4 jt)", "0,00", "6,80*", "34,00", "28,64", "Acuan; risiko media mati permanen"],
        ["Jadwal buta (kru 350 rb/bln + 2× *clogging* luput)", "0,00", "7,20*", "36,00", "30,33", "Layak hanya bila beban sedimen sangat rendah"],
        ["**VERIGREEN 10 aset / 2 node (dasar)**", "**5,95**", "**2,80**", "**19,95**", "**17,74**", "**Hemat 41,3%–44,6% nominal (38,1%–41,5% LCC); impas ≥3 rehab**"],
        ["VERIGREEN 15 aset / 2 node (proporsional /10 aset)", "3,97", "2,40", "15,97", "14,08", "Adaptif bila rehab daerah Rp4,00 jt/aset"],
        ["Tidak layak: 1 node permanen / aset (10 node)", "28,00", "6,00", "58,00", "53,27", "*Over-instrumented*; dihindari arsitektur 2 lapis"],
    ], [108, 44, 48, 48, 46, 101], 8.3),
    ("CAPTION", "*Rata-rata tahunan setara untuk pembandingan LCC diskonto. Satu node lapangan Rp2,80 juta meliputi elektronika inti (Rp0,86 jt), rumah IP67 split-head berkunci (Rp0,75 jt), baterai LiFePO4/panel mini (Rp0,65 jt), dan transmisi luar ruang (Rp0,54 jt); kit uji Rp0,35 jt. Bila beban sedimen < 2 kerusakan/5 tahun, direkomendasikan audit visual tanpa sensor elektronik.", False),

    ("IMG_SLOT", "[[IMG_GAMBAR_C1]]", True, "figC1_tea_lcc_envelope.png", 390),
    ("CAPTION", "**Gambar C1.** Perbandingan TCO nominal dan LCC diskonto lima tahun (10 aset) serta peta daerah kelayakan 2D (*Feasibility Envelope*) berdasarkan Ndicegah × Crehab > TCO. Sumber: analisis penulis.", False),

    ("P",
     "Guna menyiasati kekakuan APBD berbasis Rencana Kerja dan Anggaran (RKA) tahunan, tiket kerja VERIGREEN "
     "menjadi dasar prioritas alokasi kuota pekerjaan bulanan di dalam pagu swakelola atau kontrak payung "
     "pemeliharaan rutin PUPR dan DLH. Pemisahan wewenang (*separation of duties*) dikunci sejak awal: "
     "*Youth Green Auditors* (15–20 mahasiswa/semester) menyusun berkas bukti teknis secara independen, "
     "sedangkan kewenangan hukum, pembayaran, dan penutupan berita acara tetap pada PPK (Tabel C5).", 0.0),

    ("TABLE_TITLE", "**Tabel C5.** Pemetaan peran dan sumber pendanaan pemangku kepentingan (*who pays*; konseptual).", False),
    ("TABLE", [
        ["Pemangku Kepentingan", "Peran Operasional VERIGREEN", "Sumber Pendanaan / Insentif"],
        ["Pengelola Kampus (*Pilot*)", "Penyedia tapak berizin, verifikasi bukti, & persetujuan tutup temuan", "Anggaran pemeliharaan fasilitas kampus & hibah riset terapan"],
        ["Dinas PUPR / Drainase", "Eksekusi tiket saluran masuk (*inlet*), kanstin, & *forebay*", "Pagu swakelola / kontrak payung pemeliharaan drainase APBD"],
        ["Dinas Lingkungan Hidup (DLH)", "Eksekusi tiket media biofiltrasi, vegetasi lokal, & gerbang ekologi", "Anggaran pemeliharaan RTH APBD & dukungan CSR perusahaan"],
        ["Mahasiswa & Warga", "Audit berkala (*Youth Green Auditors*) & pelaporan cepat kode QR", "Praktikum/pengabdian kampus, panen air non-minum, & bebas genangan"],
    ], [95, 155, 145], 8.8),

    ("P", "**Modul Distribusi Air Non-Minum Komunal (*Bio-Harvest & Non-Potable Reuse Loop*)**", 0.0),
    ("P",
     "Mengacu kaidah pemanenan air hujan perkotaan (Campisano *et al.*, 2017) dan standar baku mutu higiene "
     "sanitasi (Peraturan Menteri Kesehatan RI Nomor 2 Tahun 2023), limpasan jalan tidak pernah diklaim "
     "sebagai air minum dan dilarang memiliki sambungan silang (*zero cross-connection*) dengan PDAM atau sumur "
     "minum. Rangkaian pengolahan meliputi: (1) *forebay* dan pengalih aliran awal membuang 1–2 mm limpasan "
     "terkotor awal hujan; (2) biofiltrasi media ditambah kartrid zeolit–karbon aktif isi ulang; (3) sensor "
     "kekeruhan/TDS dan katup *fail-safe* ke tandon semi-tertanam 2.000 L hanya saat G = 1 dan mutu lulus; "
     "serta (4) distribusi lewat pipa ungu (*purple pipe*) menuju kran berlabel *“Air Non-Minum”*. Berdasarkan "
     "curah hujan aktual Kota Malang 2025 sebesar 2.506,5 mm (kontras 125× antara November 476,9 mm dan Juli "
     "3,8 mm; BPS Kota Malang, 2026), digunakan batas bawah klimatologis konservatif 1.800 mm/tahun pada "
     "tangkapan 100 m² (C = 0,90; fraksi lolos panen 25%), menghasilkan ~40,5 m³/tahun (~20× pengisian penuh "
     "tandon) dengan penghematan Rp284–405 ribu/tahun yang menutup penuh OPEX filter Rp300 ribu/tahun (Tabel C6).", 0.0),

    ("TABLE_TITLE", "**Tabel C6.** Rincian biaya dan proyeksi manfaat modul distribusi air non-minum komunal (1 klaster RT / 10–15 KK; estimasi desain).", True),
    ("TABLE", [
        ["Komponen / Indikator Modul Bio-Harvest", "Kapasitas / Basis", "Estimasi Nilai (Rp / Manfaat)"],
        ["Tandon modular semi-tertanam + tutup berkunci & luapan aman", "1 unit (2.000 L)", "2.200.000"],
        ["Pengalih aliran awal (*first-flush*), *underdrain*, & filter zeolit–karbon", "1 set isi ulang", "850.000"],
        ["Pipa non-minum berkode ungu (*purple pipe*), kran komunal, & pompa DC 12 V", "1 set klaster", "600.000"],
        ["Sensor kekeruhan/TDS + katup pengalih *fail-safe* (terintegrasi ESP32)", "1 set kontrol", "650.000"],
        ["**Total Modal (CAPEX) Modul Distribusi Komunal**", "**1 klaster (10–15 KK)**", "**4.300.000 (~Rp287–430 rb/KK)**"],
        ["Biaya Operasi (OPEX) pembersihan & isi ulang media zeolit–karbon", "Per tahun", "300.000 / tahun"],
        ["**Proyeksi Panen Air Non-Minum** (hujan 1.800 mm/th, 100 m², lolos 25%)", "Siram, cuci, bilas toilet umum", "**~40,5 m³/th (hemat Rp284–405 rb/th)**"],
    ], [180, 95, 120], 8.8),

    ("H2", "Lampiran D. Rencana pembuktian, reproduksibilitas, dan kepatuhan orisinalitas", False),
    ("P",
     "Seluruh skrip simulasi Python (`verigreen_audit_v2.py`), pembangkit visualisasi 300 DPI "
     "(`generate_masterpiece_figures.py`), keluaran JSON/CSV (evaluasi 50.000 skenario, audit per kelas, "
     "respons frekuensi, dan sensitivitas biaya keputusan), serta prototipe laboratorium web interaktif "
     "disimpan dalam paket reproduksibilitas terpisah. Simulasi numerik tidak memerlukan perangkat keras "
     "fisik pada tahap esai, sedangkan pengujian meja, validasi mutu air keluaran, dan *pilot* lapangan "
     "merupakan tahapan implementasi berjenjang. Tautan demonstrasi daring digunakan secara terbatas sesuai "
     "ketentuan orisinalitas dan status publikasi panitia.", 0.0),
]


def strip_md(s: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"\*(.+?)\*", r"\1", s)
    return s.replace("`", "")


def parse_runs(s: str, font_size=12, base_bold=False, base_italic=False):
    runs = []
    pattern = re.compile(r"(\*\*.*?\*\*|\*[^\*]+?\*|`[^`]+?`)")
    pos = 0
    for m in pattern.finditer(s):
        if m.start() > pos:
            runs.append((s[pos:m.start()], base_bold, base_italic))
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            inner = tok[2:-2]
            subp = re.compile(r"(\*[^\*]+?\*)")
            sp = 0
            for sm in subp.finditer(inner):
                if sm.start() > sp:
                    runs.append((inner[sp:sm.start()], True, base_italic))
                runs.append((sm.group(0)[1:-1], True, True))
                sp = sm.end()
            if sp < len(inner):
                runs.append((inner[sp:], True, base_italic))
        elif tok.startswith("*") and tok.endswith("*"):
            runs.append((tok[1:-1], base_bold, True))
        elif tok.startswith("`") and tok.endswith("`"):
            runs.append((tok[1:-1], base_bold, base_italic))
        pos = m.end()
    if pos < len(s):
        runs.append((s[pos:], base_bold, base_italic))
    out = []
    for txt, b, it in runs:
        if not txt:
            continue
        out.append({
            "text": txt,
            "bold": b,
            "italic": it,
            "font_family": "Times New Roman",
            "font_size": font_size,
            "text_color": "#000000",
        })
    return out


def raw_op(req: dict):
    return {"op": "raw", "raw_request": req}


def main():
    # Word count check
    wc = 0
    for blk in MAIN_BLOCKS:
        if blk[0] in ("H1", "H2", "P", "CAPTION", "TABLE_TITLE"):
            wc += len(strip_md(blk[1]).split())
        elif blk[0] == "TABLE":
            for row in blk[1]:
                for cell in row:
                    wc += len(strip_md(cell).split())
    print(f"Main body word count: {wc} words")
    assert 1300 <= wc <= 1480

    # Batch 1: Reset TM1 body after Cover [1..475], update Title, preserve Logo + 3 NIMs!
    tm1 = json.loads(TM1_JSON.read_text(encoding="utf-8-sig"))
    content = tm1["content"]
    doc_end = content[-1]["endIndex"]
    title_el = content[1]
    t_s, t_e = title_el["startIndex"], title_el["endIndex"]
    pend_start = next(
        el["startIndex"] for el in content
        if "paragraph" in el and "".join(e.get("textRun", {}).get("content", "") for e in el["paragraph"]["elements"]).strip() == "PENDAHULUAN"
    )
    b1 = [
        raw_op({"deleteContentRange": {"range": {"startIndex": pend_start, "endIndex": doc_end - 1, "tabId": TAB_ID}}}),
        raw_op({"deleteContentRange": {"range": {"startIndex": t_s, "endIndex": t_e - 1, "tabId": TAB_ID}}}),
        raw_op({"insertText": {"location": {"index": t_s, "tabId": TAB_ID}, "text": NEW_TITLE}}),
        raw_op({"updateTextStyle": {
            "range": {"startIndex": t_s, "endIndex": t_s + len(NEW_TITLE), "tabId": TAB_ID},
            "textStyle": {
                "bold": True,
                "fontSize": {"magnitude": 14, "unit": "PT"},
                "weightedFontFamily": {"fontFamily": "Times New Roman"},
            },
            "fields": "bold,fontSize,weightedFontFamily",
        }}),
    ]
    (OUT_DIR / "batch1_reset.json").write_text(json.dumps(b1, ensure_ascii=False, indent=2), encoding="utf-8")

    # Batch 2: Full structured content appended right after Cover page
    b2 = [
        {
            "op": "set-default-style",
            "font_family": "Times New Roman",
            "font_size": 12,
            "text_color": "#000000",
            "line_spacing": 150,
            "alignment": "JUSTIFIED",
            "space_above": 0,
            "space_below": 6,
        }
    ]
    img_manifest = []
    tbl_meta = []

    for blk in MAIN_BLOCKS + APPENDIX_BLOCKS:
        kind = blk[0]
        if kind == "H1":
            _, text, pb = blk
            if pb:
                b2.append({"op": "page-break"})
            b2.append({
                "op": "rich-text",
                "alignment": "START",
                "line_spacing": 150,
                "space_above": 12,
                "space_below": 6,
                "runs": parse_runs(text, font_size=12, base_bold=True),
            })
        elif kind == "H2":
            _, text, pb = blk
            if pb:
                b2.append({"op": "page-break"})
            b2.append({
                "op": "rich-text",
                "alignment": "START",
                "line_spacing": 150,
                "space_above": 10,
                "space_below": 4,
                "runs": parse_runs(text, font_size=12, base_bold=True),
            })
        elif kind == "P":
            _, text, indent = blk
            op = {
                "op": "rich-text",
                "alignment": "JUSTIFIED",
                "line_spacing": 150,
                "space_above": 0,
                "space_below": 6,
                "runs": parse_runs(text, font_size=12),
            }
            if indent > 0:
                op["indent_first_line"] = indent
            b2.append(op)
        elif kind == "CAPTION":
            _, text, _ = blk
            b2.append({
                "op": "rich-text",
                "alignment": "JUSTIFIED",
                "line_spacing": 125,
                "space_above": 2,
                "space_below": 8,
                "runs": parse_runs(text, font_size=10),
            })
        elif kind == "TABLE_TITLE":
            _, text, pb = blk
            if pb:
                b2.append({"op": "page-break"})
            b2.append({
                "op": "rich-text",
                "alignment": "START",
                "line_spacing": 130,
                "space_above": 8,
                "space_below": 3,
                "runs": parse_runs(text, font_size=10.5),
            })
        elif kind == "TABLE":
            _, rows, col_widths, fsize = blk
            rich_rows = []
            for r_i, row in enumerate(rows):
                rich_row = []
                for cell in row:
                    rich_row.append(parse_runs(cell, font_size=fsize, base_bold=(r_i == 0)))
                rich_rows.append(rich_row)
            b2.append({
                "op": "insert-table",
                "table_rich_data": rich_rows,
                "table_header_bold": True,
                "table_header_bg_color": "#FFFFFF",
                "table_header_text_color": "#000000",
                "table_font_family": "Times New Roman",
                "table_font_size": fsize,
                "table_col_widths": col_widths,
                "table_border_color": "#FFFFFF",
                "table_border_width": 0,
            })
            tbl_meta.append({"rows": len(rows), "cols": len(rows[0]), "col_widths": col_widths, "font_size": fsize})
        elif kind == "EQ":
            _, eq_text, eq_num = blk
            b2.append({
                "op": "rich-text",
                "alignment": "CENTER",
                "line_spacing": 135,
                "space_above": 3,
                "space_below": 3,
                "runs": [
                    {"text": f"{eq_num}   ", "bold": True, "italic": False, "font_family": "Times New Roman", "font_size": 10.5, "text_color": "#000000"},
                    {"text": eq_text, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 10.5, "text_color": "#000000"},
                ],
            })
        elif kind == "IMG_SLOT":
            _, token, pb, fname, width_pt = blk
            if pb:
                b2.append({"op": "page-break"})
            b2.append({
                "op": "rich-text",
                "alignment": "CENTER",
                "line_spacing": 115,
                "space_above": 4,
                "space_below": 2,
                "runs": [{"text": token, "bold": False, "italic": False, "font_family": "Times New Roman", "font_size": 10, "text_color": "#000000"}],
            })
            img_manifest.append({"token": token, "file": str(FIG_DIR / fname), "width": width_pt})
        elif kind == "REF":
            _, text = blk
            b2.append({
                "op": "rich-text",
                "alignment": "START",
                "line_spacing": 135,
                "space_above": 0,
                "space_below": 4,
                "indent_start": 36,
                "indent_first_line": 0,
                "runs": parse_runs(text, font_size=11.5),
            })

    (OUT_DIR / "batch2_full_body.json").write_text(json.dumps(b2, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT_DIR / "post_manifest.json").write_text(json.dumps({"images": img_manifest, "tables": tbl_meta, "wc": wc}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote batch1_reset.json ({len(b1)} ops), batch2_full_body.json ({len(b2)} ops), {len(tbl_meta)} tables, {len(img_manifest)} images")


if __name__ == "__main__":
    main()
