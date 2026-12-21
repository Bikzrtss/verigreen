/* ==========================================================================
   VERIGREEN — KINETIC INTERACTION, BILINGUAL & SCIENTIFIC LAB ENGINE
   Exact Python–JS Numerical Parity (verigreen_audit_v2.py)
   ========================================================================== */
(function () {
  'use strict';

  // ------------------------------------------------------------------------
  // 1. EXACT VERIFIED SIMULATION CONSTANTS (FROM results_v2.json)
  // ------------------------------------------------------------------------
  const AUDIT_DATA = {
    nominal: [
      { m: 'M1', lbl: 'M1 (Tinggi Air)', fn: 43.78, fnIn: 85.13, fnMed: 13.60, fp: 9.69, acc: 62.58, tpr: 49.97, hold: 5.67 },
      { m: 'M2', lbl: 'M2 (+Lembap)', fn: 39.36, fnIn: 85.49, fnMed: 7.24, fp: 11.01, acc: 65.75, tpr: 54.39, hold: 5.67 },
      { m: 'M3', lbl: 'M3 (+2 Saksi)', fn: 20.11, fnIn: 47.31, fnMed: 5.71, fp: 18.33, acc: 79.43, tpr: 75.37, hold: 4.37 },
      { m: 'M3_alt', lbl: 'M3-alt (Angg. M1)', fn: 24.69, fnIn: 56.89, fnMed: 7.64, fp: 12.50, acc: 77.35, tpr: 70.78, hold: 4.38 },
      { m: 'M4a', lbl: 'M4a (+Yield Ψₕ)', fn: 16.73, fnIn: 30.87, fnMed: 12.47, fp: 11.17, acc: 83.95, tpr: 78.77, hold: 4.36, hl: true },
      { m: 'M4b', lbl: 'M4b† (+Durasi)', fn: 5.38, fnIn: 5.78, fnMed: 10.14, fp: 14.15, acc: 92.10, tpr: 90.24, hold: 4.27 }
    ],
    stress: [
      { m: 'M1', lbl: 'M1 (Tinggi Air)', fn: 32.43, fnIn: 73.41, fnMed: 4.83, fp: 20.42, acc: 66.02, tpr: 53.99, hold: 13.35 },
      { m: 'M2', lbl: 'M2 (+Lembap)', fn: 29.35, fnIn: 70.91, fnMed: 2.29, fp: 25.92, acc: 67.11, tpr: 57.07, hold: 13.35 },
      { m: 'M3', lbl: 'M3 (+2 Saksi)', fn: 13.68, fnIn: 36.12, fnMed: 1.73, fp: 32.11, acc: 79.08, tpr: 73.64, hold: 12.67 },
      { m: 'M3_alt', lbl: 'M3-alt (Angg. M1)', fn: 17.09, fnIn: 44.65, fnMed: 2.17, fp: 25.96, acc: 77.90, tpr: 70.23, hold: 12.67 },
      { m: 'M4a', lbl: 'M4a (+Yield Ψₕ)', fn: 11.00, fnIn: 25.70, fnMed: 4.55, fp: 19.53, acc: 84.98, tpr: 76.34, hold: 12.66, hl: true },
      { m: 'M4b', lbl: 'M4b† (+Durasi)', fn: 2.54, fnIn: 4.48, fnMed: 3.14, fp: 23.91, acc: 91.00, tpr: 84.85, hold: 12.62 }
    ],
    five_seed: [
      { m: 'M1', lbl: 'M1 (Tinggi Air)', fn: 44.09, fnIn: 85.46, fnMed: 13.97, fp: 10.08, acc: 62.34, tpr: 49.90, hold: 5.47 },
      { m: 'M2', lbl: 'M2 (+Lembap)', fn: 40.03, fnIn: 85.90, fnMed: 7.39, fp: 10.76, acc: 65.38, tpr: 53.97, hold: 5.47 },
      { m: 'M3', lbl: 'M3 (+2 Saksi)', fn: 20.73, fnIn: 47.64, fnMed: 5.88, fp: 19.15, acc: 78.78, tpr: 74.97, hold: 4.18 },
      { m: 'M3_alt', lbl: 'M3-alt (Angg. M1)', fn: 25.35, fnIn: 56.86, fnMed: 7.78, fp: 12.92, acc: 76.78, tpr: 70.34, hold: 4.20 },
      { m: 'M4a', lbl: 'M4a (+Yield Ψₕ)', fn: 17.48, fnIn: 31.97, fnMed: 13.03, fp: 12.09, acc: 83.16, tpr: 78.25, hold: 4.17, hl: true },
      { m: 'M4b', lbl: 'M4b† (+Durasi)', fn: 5.60, fnIn: 6.22, fnMed: 10.11, fp: 13.96, acc: 91.99, tpr: 90.31, hold: 4.03 }
    ]
  };

  const LCC_SCENARIOS = [
    { key: 'react', id: 'Reaktif (4× rehab + genangan)', en: 'Reactive (4× rehab + flood)', c0: 0.00, ct: 6.80 },
    { key: 'blind', id: 'Jadwal buta (kru + 2× luput)', en: 'Blind schedule (crew + 2 misses)', c0: 0.00, ct: 7.20 },
    { key: 'base', id: 'VERIGREEN 10 aset / 2 node', en: 'VERIGREEN 10 assets / 2 nodes', c0: 5.95, ct: 2.80, hl: true },
    { key: 'rot15', id: 'VERIGREEN 15 aset / 2 node*', en: 'VERIGREEN 15 assets / 2 nodes*', c0: 3.97, ct: 2.40, hl: true },
    { key: 'over', id: '1 Node/Aset (tidak layak)', en: '1 Node/Asset (over-instrumented)', c0: 28.00, ct: 6.00 }
  ];

  const JURY_QA = [
    {
      tagId: 'HIDROLOGI • BODE PLOT', tagEn: 'HYDROLOGY • BODE PLOT',
      qId: 'Sistem taman hujan jelas non-linear (ada luapan & jenuh media). Mengapa memakai Bode plot yang mensyaratkan sistem LTI?',
      qEn: 'Rain gardens are strongly non-linear (overflow & soil saturation). Why apply an LTI Bode plot?',
      aId: 'Benar—seluruh 50.000 skenario evaluasi M1–M4b tetap dihitung pada model nonlinear penuh dua simpanan dengan luapan (Persamaan 1–4). Bode plot pada Persamaan (7) adalah Small-Signal Linearized Bode Plot di sekitar titik operasi sub-luapan semata untuk memperlihatkan pemisahan tanda tangan fisik: bypass menjatuhkan gain DC −9,54 dB seragam tanpa mengubah fase, sedangkan clogging menggeser frekuensi potong ke kiri dan mempercepat phase lag.',
      aEn: 'Correct—all 50,000 M1–M4b evaluations run on the full nonlinear two-storage overflow model (Eq. 1–4). Eq. (7) is a local Small-Signal Linearized Bode Plot solely to illustrate signature separation: bypass drops DC gain uniformly (−9.54 dB) with zero phase shift, whereas clogging shifts cutoff leftward and adds early phase lag.',
      href: '#bode', jumpId: 'Buka Lab Bode Plot →', jumpEn: 'Open Bode Lab →'
    },
    {
      tagId: 'AUDIT PER KELAS • SATURASI', tagEn: 'PER-CLASS AUDIT • SATURATION',
      qId: 'Mengapa memakai dua saksi biner jika 47,31% gangguan saluran masuk tunggal masih luput pada M3?',
      qEn: 'Why use dual binary flow witnesses if M3 still misses 47.31% of inlet-only faults?',
      aId: 'Audit per kelas kami sengaja membuka celah ini secara transparan: 1.145 dari 1.171 kasus luput M3 (97,8%) memiliki u = v karena saturasi biner pada debit tinggi (5.000 vs 2.000 L/jam memberi peluang 99,995% vs 98,17%). Solusi M4a memanfaatkan indeks tangkapan genangan Ψₕ dari sensor eksisting (tanpa sensor baru!) untuk memangkas salah wajar agregat ke 16,73% (masuk tunggal 30,87%) dan menurunkan impas ke 0,49×; sementara usulan durasi M4b menurunkannya hingga 5,78% untuk uji lab.',
      aEn: 'Our per-class audit exposes this candidly: 1,145/1,171 M3 misses (97.8%) have u = v due to binary saturation at high discharge. M4a adds peak ponding capture Ψₕ using existing sensors (zero new hardware) to cut aggregate FN to 16.73% (inlet 30.87%) and break-even to 0.49×; proposed duration-ratio M4b cuts inlet FN to 5.78% for lab validation.',
      href: '#audit', jumpId: 'Lihat Audit M1–M4b →', jumpEn: 'Inspect M1–M4b Audit →'
    },
    {
      tagId: 'STATISTIKA • 2-OF-3 VOTING', tagEn: 'STATISTICS • 2-OF-3 VOTING',
      qId: 'Rumus 2-dari-3 hujan mengasumsikan galat independen. Bagaimana jika daun menutup sensor tiga hujan beruntun (ρ > 0)?',
      qEn: '2-of-3 storm voting assumes independence. What if leaves block a sensor across 3 consecutive storms (ρ > 0)?',
      aId: 'Kami menuliskannya eksplisit pada Lampiran B: saat galat persisten (ρ → 1), FPR aktual bergeser dari batas independen (3,46% pada M4a) menuju batas kejadian tunggal (11,17%). Karena itu VERIGREEN memasang tiga lapis pengaman: (1) flag abstain saat sinyal datar/tak wajar; (2) penyaringan visual nyaris nol-biaya via foto QR warga & skala sedimen forebay (Lapis 1); dan (3) audit fisik berkala Youth Green Auditors.',
      aEn: 'We state this explicitly in Appendix B: when errors correlate (ρ → 1), actual FPR lies between the independent bound (3.46% on M4a) and single-event FPR (11.17%). Thus VERIGREEN layers (1) data-validity abstain, (2) near-zero-cost Layer-1 visual/QR screening, and (3) periodic Youth Green Auditors checks.',
      href: '#economics', jumpId: 'Uji Simulator 2-dari-3 →', jumpEn: 'Test 2-of-3 Simulator →'
    },
    {
      tagId: 'KESEHATAN • BIO-HARVEST', tagEn: 'PUBLIC HEALTH • BIO-HARVEST',
      qId: 'Limpasan jalan mengandung logam berat & E. coli. Bagaimana menjamin warga tidak salah memakai air panen untuk minum?',
      qEn: 'Road runoff carries heavy metals & pathogens. How do you guarantee residents never drink harvested water?',
      aId: 'Tiga pengaman ketat mengacu Permenkes RI No. 2/2023 & Campisano et al. (2017): (1) treatment train forebay → first-flush diverter (buang 1–2 mm hujan terkotor) → biofiltrasi → kartrid zeolit–karbon aktif; (2) katup fail-safe normally-closed ke drainase (listrik padam, kekeruhan tinggi, atau G=0 langsung buang aman); (3) pipa berkode ungu (zero cross-connection PDAM), kran berlabel AIR NON-MINUM, dan uji lab mutu wajib sebelum pra-pilot.',
      aEn: 'Three strict safeguards under Permenkes No. 2/2023 & Campisano et al. (2017): (1) forebay → first-flush diverter → biofiltration → zeolite-carbon cartridge; (2) fail-safe normally-closed diverter to city drain on power loss, high turbidity, or G=0; (3) dedicated purple pipes (zero PDAM cross-connection), non-potable signage, and mandatory pre-pilot water lab testing.',
      href: '#economics', jumpId: 'Uji Katup Fail-Safe →', jumpEn: 'Test Fail-Safe Valve →'
    },
    {
      tagId: 'EKONOMI • FEASIBILITY ENVELOPE', tagEn: 'ECONOMICS • FEASIBILITY ENVELOPE',
      qId: 'Jika biaya rehabilitasi lokal swakelola cuma Rp4 juta/aset (bukan Rp7,5 juta), bukankah VERIGREEN merugi?',
      qEn: 'If local municipal media rehab only costs Rp4M/asset instead of Rp7.5M, does VERIGREEN lose money?',
      aId: 'Kami menjawabnya lewat Peta Daerah Kelayakan 2D (Feasibility Envelope): pada C_rehab = Rp4,0 jt, klaster 10 aset masuk Zona 2 (pita kuning). VERIGREEN otomatis beradaptasi memperluas rotasi dari 10 menjadi 15 aset per 2 node (TCO proporsional turun ke Rp15,97 jt/10 aset atau LCC Rp14,08 jt). Bahkan jika beban sedimen kawasan < 2 kerusakan/5 tahun, peta kelayakan jujur merekomendasikan Zona 3: cukup audit visual + QR tanpa sensor elektronik.',
      aEn: 'Answered directly via our 2D Feasibility Envelope: at C_rehab = Rp4.0M, a 10-asset cluster enters Zone 2 (amber band). VERIGREEN adapts by expanding rotation to 15 assets per 2 nodes (proportional TCO drops to Rp15.97M/10 assets; LCC Rp14.08M). Below 2 failures/5 yr, Zone 3 honestly recommends visual+QR audit with zero electronics.',
      href: '#economics', jumpId: 'Buka Peta Kelayakan 2D →', jumpEn: 'Open 2D Envelope →'
    },
    {
      tagId: 'TATA KELOLA • APBD & SDM', tagEn: 'GOVERNANCE • BUDGET & YOUTH',
      qId: 'Mahasiswa lulus tiap 3–4 tahun dan APBD kaku terikat RKA tahunan. Bagaimana sistem tidak mati suri?',
      qEn: 'Students graduate every 3–4 years and municipal budgets are rigid. How does governance survive?',
      aId: 'Dua kunci kelembagaan: (1) Youth Green Auditors (15–20 mahasiswa/semester) dilembagakan sebagai modul praktikum/UKM ber-SOP terbuka sehingga regenerasi otomatis setiap semester; (2) pemisahan wewenang tegas (separation of duties): mahasiswa menyusun berkas bukti independen, sedangkan PPK mengeksekusi tiket PUPR & DLH di dalam pagu swakelola atau kontrak payung pemeliharaan rutin APBD yang sudah berjalan setiap tahun.',
      aEn: 'Two institutional pillars: (1) Youth Green Auditors (15–20 students/semester) are embedded in university practicums/clubs with open SOPs for automatic turnover; (2) strict separation of duties: students compile independent evidence dossiers while municipal PPK managers route PUPR/DLH tickets inside existing annual routine maintenance budgets.',
      href: '#economics', jumpId: 'Cek Gerbang PPK 3-Status →', jumpEn: 'Check 3-State Gate →'
    },
    {
      tagId: 'KETAHANAN TROPIS • IP67', tagEn: 'TROPICAL RUGGEDNESS • IP67',
      qId: 'Hujan Malang mencapai 476,9 mm di November dan perangkat pinggir jalan rawan terendam atau dicuri. Seberapa tangguh desainnya?',
      qEn: 'Malang rainfall hits 476.9 mm in November and roadside electronics face flooding and theft. How durable is it?',
      aId: 'Kami menolak kotak all-in-one yang ditanam di cekungan basah. Arsitektur split-head menempatkan hanya sensor pasif berbiaya rendah di zona basah lewat konduit tertanam, sedangkan ESP32, ADS1115, baterai LiFePO4 mode tidur, dan antena berada di kotak IP67 berkunci baja pada tiang freeboard ≥30 cm dengan konektor cepat lepas-pasang < 5 menit. OPEX Rp2,80 jt/tahun (Rp14 jt/5 th) juga eksplisit menganggarkan penggantian probe aus & baterai.',
      aEn: 'We reject submerged all-in-one boxes. Our split-head design puts only cheap passive sensing heads inside buried conduits, elevating ESP32, ADS1115, sleep-mode LiFePO4 battery, and antenna inside a locked steel-bracket IP67 enclosure at ≥30 cm freeboard with <5-min quick-release plugs. Annual OPEX of Rp2.80M explicitly funds probe & battery swaps.',
      href: '#studio', jumpId: 'Putar Model 3D Split-Head →', jumpEn: 'Inspect 3D Split-Head →'
    }
  ];

  // ------------------------------------------------------------------------
  // 2. BILINGUAL DICTIONARY (INDONESIAN PRIMARY / ENGLISH SWITCH)
  // ------------------------------------------------------------------------
  const I18N = {
    id: {
      brandTag: 'AUDIT DUA SAKSI • REV 2.0',
      nav1: 'Paradoks', nav2: 'Urai 3D', nav3: 'Studio 4D', nav4: 'Bode & Alur', nav5: 'Audit & Fisika', nav6: 'Biaya & Gerbang', nav7: 'Sidang Juri',
      brushOn: 'Kuas: Aktif', brushOff: 'Kuas: Mati', themeDark: 'Gelap', themeLight: 'Terang', camTop: 'Atas',
      isoBwOff: 'ISO 5807 Hitam-Putih', isoBwOn: 'Mode Interaktif M4a',
      bpBoth: 'Gabungan',
      teaTitle: 'Peta Daerah Kelayakan 2D (Feasibility Envelope)', slCrehab: 'Biaya Rehab Satuan (C_rehab)', slNprev: 'Rehab Dicegah / 10 Aset (5 Th)',
      bioTitle: 'Modul Bio-Harvest & Uji Katup Fail-Safe',
      bioSub: 'Berbasis iklim aktual Kota Malang 2025 (2.506,5 mm; Nov 476,9 mm vs Jul 3,8 mm — kontras 125×) & Permenkes RI No. 2/2023. Uji pemutusan daya atau kekeruhan tinggi:',
      bioPowOn: 'Daya Listrik: AKTIF', bioPowOff: 'Daya Listrik: PADAM!',
      bioGateOn: 'Gerbang G: LULUS (1)', bioGateOff: 'Gerbang G: GAGAL (0)',
      bioFlushOn: 'First-Flush: DIBUANG', bioFlushOff: 'First-Flush: BELUM',
      slTurb: 'Kekeruhan Keluaran (NTU)', slRainYr: 'Batas Hujan Tahunan (mm/th)',
      bioYieldLbl: 'Panen Non-Minum (25%)', bioSaveLbl: 'Hemat vs OPEX Rp300 rb', bioRouteLbl: 'Jalur Keluaran D_k',
      defKicker: 'MODUL 07 • KONSOL PERTAHANAN SIDANG DEWAN JURI', defTitle: 'Tujuh Pertanyaan Kritis Juri & Jawaban Berbasis Bukti',
      defLead: 'Setiap kritik paling tajam—dari validitas linearisasi Bode hingga saturasi biner, korelasi galat 2-dari-3, risiko air jalan raya, dan kekakuan APBD—telah dijawab terbuka dengan bukti numerik langsung.',
      heroKicker: 'IEC ESCAPE UI 2026 • SUBTEMA NATURE-BASED SOLUTION',
      heroQ: 'Dua taman kering. Airnya ke mana?',
      heroSub: 'Taman hujan pertama kering karena air meresap sempurna. Taman kedua tampak sama keringnya karena bukaan salurannya tersumbat sehingga 70% limpasan lolos ke jalan. VERIGREEN memadukan diagnosis dua saksi aliran, koreksi saturasi bertingkat (M4a), analisis Bode hidrologis, dan gerbang pemulihan ekologis 3-status.',
      heroCta1: 'Buka Studio CAD 4D', heroCta2: 'Uji Bode Plot & M4a', heroCta3: 'Simulator Biaya & LCC',
      heroCaveat: 'DATA SINTETIS TERVERIFIKASI • PARITAS PYTHON–JS',
      heroStageBadge: 'DEMONSTRASI PARADOKS DUA TAMAN',
      condHealthy: 'Sehat (η=1,0)', condBypass: 'Bypass Inlet (η=0,3)', condClog: 'Media Lambat (K=15)', condBoth: 'Gangguan Gabungan',
      condHealthyShort: 'Sehat', condBypassShort: 'Bypass Inlet', condClogShort: 'Media Lambat', condBothShort: 'Gabungan',
      rdM1: 'Vonis M1 (Tinggi Air)', rdM4: 'Vonis M4a (Bertingkat)', rdRunoff: 'Lolos ke Jalan (3.400 L)',
      kpi1Lbl: 'Audit Komputasional 5-Benih', kpi1Note: 'Skenario sintetis independen • galat massa maks 2,73×10⁻¹² L',
      kpi2Lbl: 'Luput Khusus Inlet (M1 → M3 → M4a)', kpi2Note: 'Koreksi saturasi Ψₕ tanpa sensor baru; target durasi M4b 5,8%',
      kpi3Lbl: 'Titik Impas Biaya (Prevalensi 10%)', kpi3Note: 'M4a jauh lebih hemat dibanding M3 (3,29×) • PPV 2-dari-3: 74,0%',
      kpi4Lbl: 'TCO 5 Tahun & Panen Bio-Harvest', kpi4Note: 'Hemat 41,3%–44,6% (LCC Rp17,74 jt) • panen ~40,5 m³/th non-minum',
      revKicker: 'SEKUENS GULIR KINETIK • ANATOMI SPLIT-HEAD',
      revHeadline: 'Satu modul kering di luar genangan, dua saksi menjaga pintu masuk air, empat lapis verifikasi menjaga ekosistem kota.',
      b0Title: '01 • SAKSI HULU & HILIR BERTUDUNG ANTI-HUJAN', b0Desc: 'Membandingkan keberadaan aliran sebelum dan sesudah bukaan kanstin agar bypass terdeteksi saat cekungan tampak kering.',
      b1Title: '02 • KOTAK KENDALI IP67 FREEBOARD ≥ 30 CM', b1Desc: 'Elektronik ESP32, ADS1115, dan baterai LiFePO4 dipisah total dari zona basah dengan konektor cepat siap rotasi antar-aset.',
      b2Title: '03 • PEMECAH SATURASI BINER M4a (TANPA SENSOR BARU)', b2Desc: 'Saat debit besar menjenuhkan kedua saksi (u = v), indeks hasil genangan puncak Ψₕ mengaudit ulang bukaan terhadap curah hujan & θ₀.',
      b3Title: '04 • GERBANG PEMULIHAN 3-STATUS G = H × E × Q', b3Desc: 'Temuan hanya sah ditutup jika hidrologi (H), ekologi 6-dimensi (E), dan kualitas data (Q) seluruhnya Lulus dengan pengesahan PPK.',
      stKicker: 'MODUL 03 • STUDIO PROTOTIPE CAD 4D INTERAKTIF', stTitle: 'Anatomi 3D 360° & Simulasi Waktu Nyata 180 Menit',
      stLead: 'Putar 360°, aktifkan putar otomatis, urai seluruh rakitan komponen bernomor (01–08), ganti mode PBR Studio / Rangka CAD / Sinar-X, dan geser sumbu waktu ke-4 untuk menyaksikan dinamika hujan secara langsung.',
      asmGarden: 'Unit A: Taman Hujan', asmNode: 'Unit B: Node IP67', modeCad: 'Rangka CAD', modeXray: 'Sinar-X',
      autoRotOn: 'Putar Otomatis: Aktif', autoRotOff: 'Putar Otomatis: Mati', resetCam: 'Reset',
      lblExplode: 'Jarak Urai Komponen (Exploded View)', lblTime4d: 'Dimensi ke-4: Waktu Hujan (0–180 mnt)', stCondLbl: 'KONDISI HIDROLOGIS 4D PADA MODEL 3D:',
      bodeKicker: 'MODUL 04 • DOMAIN FREKUENSI & ALUR VERIFIKASI', bodeTitle: 'Bode Plot Hidrologis & Flowchart Bertingkat M3 → M4a',
      bodeLead: 'Geser efisiensi bukaan (η) dan konduktivitas media (K) untuk melihat bagaimana bypass menjatuhkan penguatan secara rata (−10,46 dB) sementara penyumbatan menggeser kutub ke kiri dan memicu lonjakan genangan (+5,0 dB).',
      bodeCardTitle: 'Bode Plot Linearisasi Dua Simpanan', slEta: 'Efisiensi Inlet (η)', slK: 'Konduktivitas Media (K)',
      bpHealthy: 'Preset Sehat', bpBypass: 'Preset Bypass (η=0,30)', bpClog: 'Preset Clogging (K=15)',
      flowCardTitle: 'Alur Verifikasi Bertingkat Interaktif', flowSub: 'Pilih skenario uji badai untuk menelusuri keputusan mesin M4a langkah demi langkah:',
      flHealthy: '1. Sehat', flBypClear: '2. Bypass (u>v)', flBypSat: '3. Bypass Saturasi (u=v)', flMedia: '4. Clogging Media', flInvalid: '5. Data Tak Sahih',
      g1Title: 'Validitas Data & Ambang Hujan (h ≥ 10 mm / u ≥ 3)', g2Title: 'Rasio Dua Saksi Biner: (v + 0,5) / (u + 0,5) < r*',
      g3Title: 'Pemecah Saturasi M4a: Indeks Genangan Puncak Ψₕ < 0,892', g4Title: 'Pengosongan Media Bersyarat Kelembapan θ₀ (f > f*)',
      g5Title: 'Konfirmasi 2-dari-3 Hujan → Tiket PUPR/DLH → Gerbang H·E·Q',
      audKicker: 'MODUL 05 • AUDIT PER KELAS & NERACA MASSA', audTitle: 'Kejujuran Ilmiah di Balik Angka Agregat & Simulator 180 Menit',
      audLead: 'Audit 50.000 skenario membuka celah saturasi M3 (47,31% gangguan masuk terlewat dengan 1.145/1.171 bernilai u = v) dan membuktikan bagaimana M4a menutupnya tanpa perangkat keras tambahan.',
      audCard1: 'Evaluasi M1 – M4b per Jenis Gangguan', satCardTitle: 'Laboratorium Saturasi Saksi Biner',
      slQup: 'Debit Hulu (Q_hulu)', slSatEta: 'Fraksi Masuk Bukaan (η)', satDiagLbl: 'Status Diskriminasi',
      phyTitle: 'Simulator Neraca Air Dua Simpanan (0 – 180 Menit, Paritas Python)', btnCsv: 'Unduh CSV', btnJson: 'Unduh JSON',
      pRain: 'Curah Hujan (mm)', pCatch: 'Luas Tangkapan (m²)', pArea: 'Luas Taman (m²)', pEta: 'Efisiensi Inlet η', pK: 'Laju Media K (mm/j)', pTheta: 'Kelembapan Awal θ₀',
      phIn: 'Total Masukan Air', phByp: 'Bypass + Luapan (L)', phPeak: 'Genangan Puncak / Ψₕ', phVerdict: 'Keputusan M4a',
      ecoKicker: 'MODUL 06 • EKONOMI KEPUTUSAN, LCC & TATA KELOLA', ecoTitle: 'Simulator Beban Inspeksi, LCC 5 Tahun & Gerbang 3-Status',
      ecoLead: 'Uji sensitivitas prevalensi gangguan, rasio biaya kesalahan, dan tingkat diskonto 5 tahun — lalu simulasikan penguncian serta pembatalan otomatis Gerbang Pemulihan G = H × E × Q.',
      costTitle: 'Simulator Beban Inspeksi (1.000 Kejadian)', voteOff: 'Konfirmasi 2-dari-3: Mati', voteOn: 'Konfirmasi 2-dari-3: Aktif',
      slPrev: 'Prevalensi Gangguan (π)', slRatio: 'Rasio Rugi C_FN / C_FP', lccTitle: 'Biaya Siklus Hidup 5 Tahun Terdiskonto (LCC)', slDisc: 'Tingkat Diskonto Tahunan (r)',
      gateTitle: 'Gerbang Pemulihan 3-Status: G = H × E × Q & Audit Ekologi 6-Dimensi',
      gateSub: 'Pengesahan PPK terkunci sampai H, E, dan Q seluruhnya Lulus. Jika bukti memburuk setelah pengesahan, status penutupan otomatis dibatalkan!',
      gHDesc: 'Uji ulang pengosongan & indeks Ψₕ pada kejadian hujan dan θ₀ sebanding.', gEDesc: 'Tutupan flora hidup, stabilitas erosi, sedimen forebay, & keragaman habitat lokal.',
      gQDesc: 'Kelengkapan log bertanda waktu, foto titik tetap sahih, & keselamatan jalur pejalan.',
      stPass: 'Lulus', stFail: 'Gagal', stUnk: 'Belum', btnApprove: 'Sahkan Penutupan (PPK)',
      pas1Title: 'PASPOR ASET • PELENGKAP IHBI', pas1Body: 'Status hidrologi, vegetasi, sedimen, dan log bukti disajikan terpisah (bukan satu skor komposit) agar kerusakan ekologi tak pernah tersamar.',
      pas2Title: 'PEMISAHAN WEWENANG • PUPR & DLH', pas2Body: 'Youth Green Auditors menyusun bukti independen; PPK merutekan tiket bukaan/forebay ke Dinas PUPR serta media/vegetasi ke Dinas DLH.',
      pas3Title: 'PAGU LAB Rp2,60 JT • SDGs', pas3Body: '2 unit lab lengkap (ESP32, VL53L1X, ADS1115, 4 saksi, wadah, cincin uji) senilai Rp2.600.000. Mendukung SDGs 11.5, 13.1, 6.6, 15.9, 4.7 & 17.17.',
      footDesc: 'Prototipe demonstrasi interaktif untuk Insightnovation Essay Competition (IEC) ESCAPE UI 2026. Seluruh nilai metrik terhubung langsung pada audit Python 50.000 skenario.',
      footVerify: 'KETERLACAKAN KOMPUTASIONAL'
    },
    en: {
      brandTag: 'DUAL-WITNESS AUDIT • REV 2.0',
      nav1: 'Paradox', nav2: '3D Reveal', nav3: '4D Studio', nav4: 'Bode & Flow', nav5: 'Audit & Physics', nav6: 'Cost & Gate', nav7: 'Jury Defense',
      brushOn: 'Brush: On', brushOff: 'Brush: Off', themeDark: 'Dark', themeLight: 'Light', camTop: 'Top',
      isoBwOff: 'ISO 5807 B&W Blueprint', isoBwOn: 'Interactive M4a Mode',
      bpBoth: 'Combined',
      teaTitle: '2D TEA Feasibility Envelope', slCrehab: 'Unit Media Rehab Cost (C_rehab)', slNprev: 'Rehabs Prevented / 10 Assets (5 Yr)',
      bioTitle: 'Bio-Harvest & Fail-Safe Valve Lab',
      bioSub: 'Anchored in verified Malang 2025 rainfall (2,506.5 mm; Nov 476.9 mm vs Jul 3.8 mm — 125× contrast) & Permenkes No. 2/2023. Test power-cut or high turbidity:',
      bioPowOn: 'Power Supply: ON', bioPowOff: 'Power Supply: CUT!',
      bioGateOn: 'Gate G: PASS (1)', bioGateOff: 'Gate G: FAIL (0)',
      bioFlushOn: 'First-Flush: DIVERTED', bioFlushOff: 'First-Flush: PENDING',
      slTurb: 'Outlet Turbidity (NTU)', slRainYr: 'Annual Rain Floor (mm/yr)',
      bioYieldLbl: 'Non-Potable Harvest (25%)', bioSaveLbl: 'Savings vs Rp300k OPEX', bioRouteLbl: 'Underdrain Route D_k',
      defKicker: 'MODULE 07 • TOP-5 JURY DEFENSE CONSOLE', defTitle: 'Seven Toughest Jury Questions & Evidence-Backed Rebuttals',
      defLead: 'Every hard technical critique—from Small-Signal Bode validity to binary saturation, 2-of-3 correlated errors, road runoff safety, and rigid budgets—is answered transparently with live proof.',
      heroKicker: 'IEC ESCAPE UI 2026 • NATURE-BASED SOLUTIONS TRACK',
      heroQ: 'Two dry rain gardens. Where did the water go?',
      heroSub: 'The first rain garden is dry because runoff infiltrated properly. The second looks equally dry because a clogged curb cut diverted 70% of runoff back to the street. VERIGREEN unites dual flow witnesses, zero-hardware saturation tiering (M4a), hydrological Bode plots, and a 3-state ecological recovery gate.',
      heroCta1: 'Open 4D CAD Studio', heroCta2: 'Test Bode Plot & M4a', heroCta3: 'Cost & LCC Simulator',
      heroCaveat: 'VERIFIED SYNTHETIC BENCHMARK • PYTHON–JS PARITY',
      heroStageBadge: 'DUAL-GARDEN PARADOX DEMONSTRATION',
      condHealthy: 'Healthy (η=1.0)', condBypass: 'Inlet Bypass (η=0.3)', condClog: 'Clogged Media (K=15)', condBoth: 'Combined Fault',
      condHealthyShort: 'Healthy', condBypassShort: 'Inlet Bypass', condClogShort: 'Media Clog', condBothShort: 'Combined',
      rdM1: 'M1 Verdict (Depth Only)', rdM4: 'M4a Verdict (Tiered)', rdRunoff: 'Street Runoff (3,400 L)',
      kpi1Lbl: '5-Seed Computational Audit', kpi1Note: 'Independent synthetic scenarios • max mass error 2.73×10⁻¹² L',
      kpi2Lbl: 'Inlet-Only Miss (M1 → M3 → M4a)', kpi2Note: 'Ψₕ saturation tiebreaker with zero new sensors; M4b target 5.8%',
      kpi3Lbl: 'Decision Break-Even (10% Prev.)', kpi3Note: 'M4a outperforms M3 (3.29×) • 2-of-3 storm PPV: 74.0%',
      kpi4Lbl: '5-Yr TCO & Bio-Harvest Yield', kpi4Note: 'Saves 41.3%–44.6% (LCC Rp17.74M) • ~40.5 m³/yr non-potable harvest',
      revKicker: 'KINETIC SCROLL SEQUENCE • SPLIT-HEAD ANATOMY',
      revHeadline: 'One dry control head above ponding, two flow witnesses guarding the curb inlet, four verification tiers protecting urban ecology.',
      b0Title: '01 • HOODED UPSTREAM & DOWNSTREAM WITNESSES', b0Desc: 'Compares flow presence before and after the curb cut so bypass is caught even when the basin stays dry.',
      b1Title: '02 • IP67 CONTROL BOX (≥ 30 CM FREEBOARD)', b1Desc: 'Isolates ESP32, ADS1115, and LiFePO4 battery outside the wet basin with quick-disconnect plugs for multi-site rotation.',
      b2Title: '03 • M4a BINARY SATURATION BREAKER (ZERO EXTRA HARDWARE)', b2Desc: 'When high discharge saturates both witnesses (u = v), peak ponding yield Ψₕ re-audits inlet capture against rainfall & θ₀.',
      b3Title: '04 • 3-STATE RECOVERY GATE G = H × E × Q', b3Desc: 'Findings close only when hydrology (H), 6-dimension ecology (E), and data quality (Q) all Pass with manager sign-off.',
      stKicker: 'MODULE 03 • INTERACTIVE 4D CAD PROTOTYPE STUDIO', stTitle: '360° 3D Anatomy & 180-Minute Real-Time Hydrograph',
      stLead: 'Orbit 360°, toggle auto-rotate, explode numbered components (01–08), switch PBR Studio / CAD Wireframe / X-Ray, and scrub the 4th time dimension to observe live rainfall dynamics.',
      asmGarden: 'Unit A: Rain Garden', asmNode: 'Unit B: IP67 Node', modeCad: 'CAD Frame', modeXray: 'X-Ray',
      autoRotOn: 'Auto-Rotate: On', autoRotOff: 'Auto-Rotate: Off', resetCam: 'Reset',
      lblExplode: 'Component Explode Distance', lblTime4d: '4th Dimension: Storm Time (0–180 min)', stCondLbl: '4D HYDROLOGICAL CONDITION ON 3D MODEL:',
      bodeKicker: 'MODULE 04 • FREQUENCY DOMAIN & VERIFICATION FLOW', bodeTitle: 'Hydrological Bode Plot & M3 → M4a Tiered Flowchart',
      bodeLead: 'Drag inlet capture efficiency (η) and media conductivity (K) to see bypass drop gain uniformly (−10.46 dB) while clogging shifts poles leftward and spikes ponding (+5.0 dB).',
      bodeCardTitle: 'Linearized Two-Storage Bode Plot', slEta: 'Inlet Efficiency (η)', slK: 'Media Conductivity (K)',
      bpHealthy: 'Healthy Preset', bpBypass: 'Bypass Preset (η=0.30)', bpClog: 'Clogging Preset (K=15)',
      flowCardTitle: 'Interactive Tiered Verification Flowchart', flowSub: 'Select a test storm case to trace M4a diagnostic gates step by step:',
      flHealthy: '1. Healthy', flBypClear: '2. Bypass (u>v)', flBypSat: '3. Saturated Bypass (u=v)', flMedia: '4. Media Clog', flInvalid: '5. Invalid Data',
      g1Title: 'Data Validity & Storm Gate (h ≥ 10 mm / u ≥ 3)', g2Title: 'Binary Dual-Witness Ratio: (v + 0.5) / (u + 0.5) < r*',
      g3Title: 'M4a Saturation Breaker: Peak Ponding Yield Ψₕ < 0.892', g4Title: 'Moisture-Conditioned Drawdown θ₀ (f > f*)',
      g5Title: '2-of-3 Storm Confirmation → PUPR/DLH Ticket → H·E·Q Gate',
      audKicker: 'MODULE 05 • PER-CLASS AUDIT & MASS BALANCE', audTitle: 'Scientific Honesty Behind Aggregates & 180-Min Simulator',
      audLead: 'Our 50,000-scenario audit exposes M3 binary saturation (47.31% inlet faults missed with 1,145/1,171 having u = v) and proves how M4a closes the gap with zero extra sensors.',
      audCard1: 'M1 – M4b Evaluation by Fault Class', satCardTitle: 'Binary Witness Saturation Lab',
      slQup: 'Upstream Discharge (Q_up)', slSatEta: 'Inlet Capture Fraction (η)', satDiagLbl: 'Discrimination Status',
      phyTitle: 'Two-Storage Water Balance Simulator (0 – 180 Min, Python Parity)', btnCsv: 'Download CSV', btnJson: 'Download JSON',
      pRain: 'Rainfall (mm)', pCatch: 'Catchment Area (m²)', pArea: 'Garden Area (m²)', pEta: 'Inlet Efficiency η', pK: 'Media Rate K (mm/h)', pTheta: 'Initial Moisture θ₀',
      phIn: 'Total Water Input', phByp: 'Bypass + Overflow (L)', phPeak: 'Peak Ponding / Ψₕ', phVerdict: 'M4a Decision',
      ecoKicker: 'MODULE 06 • DECISION ECONOMICS, LCC & GOVERNANCE', ecoTitle: 'Inspection Load, 5-Year LCC & 3-State Recovery Gate',
      ecoLead: 'Explore fault prevalence sensitivity, error cost ratios, and 5-year discounting — then test strict PPK locking and automatic revocation on Recovery Gate G = H × E × Q.',
      costTitle: 'Inspection Workload Simulator (1,000 Events)', voteOff: '2-of-3 Voting: Off', voteOn: '2-of-3 Voting: On',
      slPrev: 'Fault Prevalence (π)', slRatio: 'Loss Ratio C_FN / C_FP', lccTitle: '5-Year Discounted Lifecycle Cost (LCC)', slDisc: 'Annual Discount Rate (r)',
      gateTitle: '3-State Recovery Gate: G = H × E × Q & 6-Dimension Ecology',
      gateSub: 'Manager approval stays locked until H, E, and Q all Pass. If any evidence degrades post-approval, closure is automatically revoked!',
      gHDesc: 'Comparable-storm drawdown re-test & peak yield Ψₕ verification.', gEDesc: 'Live flora cover, erosion stability, forebay silt, & local habitat diversity.',
      gQDesc: 'Timestamped sensor integrity, fixed-point photos, & pedestrian safety.',
      stPass: 'Pass', stFail: 'Fail', stUnk: 'Unknown', btnApprove: 'Approve Closure (PPK)',
      pas1Title: 'ASSET PASSPORT • IHBI COMPLEMENT', pas1Body: 'Hydrology, flora, sediment, and proof logs stay strictly separated (never a single composite score) so ecological decay cannot hide.',
      pas2Title: 'SEPARATION OF DUTIES • PUPR & DLH', pas2Body: 'Youth Green Auditors compile independent evidence; facility managers route curb/forebay tickets to PUPR and media/flora to DLH.',
      pas3Title: 'LAB BUDGET Rp2.60M • SDGs', pas3Body: '2 complete lab units (ESP32, VL53L1X, ADS1115, 4 witnesses, basins, ring kit) at Rp2,600,000. Supports SDGs 11.5, 13.1, 6.6, 15.9, 4.7 & 17.17.',
      footDesc: 'Interactive engineering prototype for Insightnovation Essay Competition (IEC) ESCAPE UI 2026. All metrics trace directly to the 50,000-scenario Python audit.',
      footVerify: 'COMPUTATIONAL TRACEABILITY'
    }
  };

  let lang = 'id';
  let theme = 'dark';
  let brushActive = true;
  let vote2of3 = false;
  let isoBwMode = false;
  let bioPower = true;
  let bioGate = true;
  let bioFlush = true;
  let bodeHoverNorm = null;
  let currentDs = 'nominal';
  let currentHeroCond = 'healthy';
  let currentCrtMode = 'healthy';
  let lastPhysicsRun = null;

  const fmtNum = (n, d = 1) => {
    const s = Number(n).toFixed(d);
    return lang === 'id' ? s.replace('.', ',') : s;
  };
  const fmtInt = (n) => Math.round(n).toLocaleString(lang === 'id' ? 'id-ID' : 'en-US');

  // ------------------------------------------------------------------------
  // 3. FAST BOOT PRELOADER (420ms, NEVER BLOCKS)
  // ------------------------------------------------------------------------
  (function runPreloader() {
    const pre = document.getElementById('preloader');
    const num = document.getElementById('preNum');
    if (!pre || !num) return;
    let p = 0;
    const iv = setInterval(() => {
      p = Math.min(100, p + 25);
      num.textContent = String(p).padStart(3, '0') + '%';
      if (p >= 100) {
        clearInterval(iv);
        setTimeout(() => pre.classList.add('done'), 60);
      }
    }, 30);
  })();

  // ------------------------------------------------------------------------
  // 4. CONTENTARCHITECTURE.DEV FIXED-WIDTH ODOMETER NAV + ALGORITHMIC SCRAMBLE
  // ------------------------------------------------------------------------
  const GLYPHS = '0123456789ABCDEFΨΩηΔ';
  function buildOdometerNav() {
    document.querySelectorAll('[data-odo]').forEach(el => {
      const txt = el.textContent.trim();
      el.innerHTML = '';
      [...txt].forEach((ch, idx) => {
        if (ch === ' ') { el.appendChild(document.createTextNode(' ')); return; }
        const slot = document.createElement('span');
        slot.className = 'odo-slot';
        const strip = document.createElement('span');
        strip.className = 'odo-strip';
        strip.style.setProperty('--d', (idx * 22) + 'ms');
        const seq = [ch, GLYPHS[(idx * 3 + 2) % GLYPHS.length], GLYPHS[(idx * 5 + 7) % GLYPHS.length], ch];
        seq.forEach(g => {
          const s = document.createElement('span');
          s.className = 'odo-glyph';
          s.textContent = g;
          strip.appendChild(s);
        });
        slot.appendChild(strip);
        el.appendChild(slot);
      });
    });
  }

  function scrambleElement(el) {
    const target = el.getAttribute('data-scramble') || el.textContent;
    let frame = 0;
    const total = 18;
    const step = () => {
      frame++;
      const progress = frame / total;
      let out = '';
      for (let i = 0; i < target.length; i++) {
        const c = target[i];
        if (c === ' ' || c === '→' || i < target.length * progress) out += c;
        else out += GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
      }
      el.textContent = out;
      if (frame < total) requestAnimationFrame(step);
      else el.textContent = target;
    };
    requestAnimationFrame(step);
  }

  // ------------------------------------------------------------------------
  // 5. NOTH.IN PER-CHARACTER KINETIC MORPH & FLUID CURSOR BRUSH CANVAS
  // ------------------------------------------------------------------------
  function initNothinText() {
    document.querySelectorAll('[data-nothin]').forEach(el => {
      const text = el.textContent.trim();
      el.innerHTML = '';
      text.split(/(\s+)/).forEach(part => {
        if (/^\s+$/.test(part)) { el.appendChild(document.createTextNode(part)); return; }
        const wSpan = document.createElement('span');
        wSpan.style.display = 'inline-block';
        [...part].forEach(ch => {
          const sp = document.createElement('span');
          sp.className = 'nc';
          sp.dataset.orig = ch;
          sp.textContent = ch;
          sp.addEventListener('mouseenter', () => {
            sp.classList.add('hit');
            const orig = sp.dataset.orig;
            sp.textContent = GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
            setTimeout(() => { sp.textContent = orig; }, 95);
            setTimeout(() => { sp.classList.remove('hit'); }, 320);
          });
          wSpan.appendChild(sp);
        });
        el.appendChild(wSpan);
      });
    });
  }

  function initScrollLitHeadline() {
    const el = document.getElementById('scrollLitHeadline');
    if (!el) return;
    const text = el.textContent.trim();
    const accents = new Set(['dua', 'saksi', 'empat', 'ekosistem', 'two', 'witnesses', 'four', 'ecology.']);
    el.innerHTML = '';
    text.split(/\s+/).forEach((word, i) => {
      const sp = document.createElement('span');
      sp.className = 'scroll-lit-word' + (accents.has(word.toLowerCase().replace(/[.,]/g, '')) ? ' accent' : '');
      sp.textContent = word;
      el.appendChild(sp);
      if (i < text.split(/\s+/).length - 1) el.appendChild(document.createTextNode(' '));
    });
  }

  // Fluid Cursor Brush Ribbon (noth.in / jeda-relay)
  (function initBrush() {
    const cv = document.getElementById('brushCanvas');
    if (!cv) return;
    const ctx = cv.getContext('2d');
    const pts = [];
    function resize() { cv.width = window.innerWidth; cv.height = window.innerHeight; }
    resize();
    window.addEventListener('resize', resize);

    window.addEventListener('pointermove', e => {
      // Also feed 4D chromatic-ghost shadow parallax
      const nx = (e.clientX / window.innerWidth - 0.5) * 2;
      const ny = (e.clientY / window.innerHeight - 0.5) * 2;
      document.documentElement.style.setProperty('--gx', nx.toFixed(2));
      document.documentElement.style.setProperty('--gy', ny.toFixed(2));
      if (!brushActive) return;
      pts.push({ x: e.clientX, y: e.clientY, life: 1.0, hue: (performance.now() * 0.08) % 360 });
      if (pts.length > 36) pts.shift();
    });

    function draw() {
      requestAnimationFrame(draw);
      ctx.clearRect(0, 0, cv.width, cv.height);
      if (!brushActive || pts.length < 2) return;
      for (let i = pts.length - 1; i >= 0; i--) {
        pts[i].life -= 0.036;
        if (pts[i].life <= 0) pts.splice(i, 1);
      }
      for (let i = 1; i < pts.length; i++) {
        const a = pts[i - 1], b = pts[i];
        if (Math.hypot(b.x - a.x, b.y - a.y) > 90) continue;
        const col = theme === 'dark'
          ? (i % 2 ? `rgba(200,255,46,${b.life * 0.36})` : `rgba(0,240,212,${b.life * 0.42})`)
          : `rgba(0,125,113,${b.life * 0.22})`;
        ctx.strokeStyle = col;
        ctx.lineWidth = Math.max(1.5, b.life * 14);
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(a.x, a.y);
        ctx.lineTo(b.x, b.y);
        ctx.stroke();
      }
    }
    requestAnimationFrame(draw);
  })();

  // ------------------------------------------------------------------------
  // 6. HERO DUAL-GARDEN INTERACTIVE ISOMETRIC CUTAWAY CANVAS
  // ------------------------------------------------------------------------
  const HERO_STATES = {
    healthy: {
      m1Id: 'Wajar (air surut)', m1En: 'Normal (drains well)',
      m4Id: 'Terverifikasi Wajar', m4En: 'Verified Healthy',
      runId: '1.300 L (acuan)', runEn: '1,300 L (baseline)',
      badgeId: 'M3/M4a: WAJAR', badgeEn: 'M3/M4a: NORMAL',
      color: '#c8ff2e'
    },
    bypass: {
      m1Id: 'Tahan / Keliru Wajar!', m1En: 'Hold / False Normal!',
      m4Id: 'INDIKASI BYPASS INLET', m4En: 'INLET BYPASS FLAGGED',
      runId: '2.142 L (+842 L lolos!)', runEn: '2,142 L (+842 L lost!)',
      badgeId: 'M4a: GANGGUAN MASUK', badgeEn: 'M4a: INLET FAULT',
      color: '#ff5c28'
    },
    clog: {
      m1Id: 'Indikasi Media Lambat', m1En: 'Slow Drawdown Alert',
      m4Id: 'INDIKASI CLOGGING MEDIA', m4En: 'MEDIA CLOG FLAGGED',
      runId: '1.700 L (+400 L luapan)', runEn: '1,700 L (+400 L spill)',
      badgeId: 'M4a: GANGGUAN MEDIA', badgeEn: 'M4a: MEDIA FAULT',
      color: '#ffb020'
    },
    both: {
      m1Id: 'Tersamar (parsial)', m1En: 'Masked (partial)',
      m4Id: 'AUDIT GABUNGAN (PUPR+DLH)', m4En: 'COMBINED AUDIT (PUPR+DLH)',
      runId: '2.280 L (+980 L lolos)', runEn: '2,280 L (+980 L lost)',
      badgeId: 'M4a: AUDIT GABUNGAN', badgeEn: 'M4a: COMBINED AUDIT',
      color: '#ff5c28'
    }
  };

  function updateHeroText() {
    const st = HERO_STATES[currentHeroCond];
    const isId = lang === 'id';
    document.getElementById('rdM1Val').textContent = isId ? st.m1Id : st.m1En;
    const m4 = document.getElementById('rdM4Val');
    m4.textContent = isId ? st.m4Id : st.m4En;
    m4.style.color = st.color;
    document.getElementById('rdRunoffVal').textContent = isId ? st.runId : st.runEn;
    const vb = document.getElementById('heroVerdictBadge');
    vb.textContent = isId ? st.badgeId : st.badgeEn;
    vb.style.color = st.color;
  }

  (function initHeroGarden() {
    const cv = document.getElementById('heroGardenCanvas');
    if (!cv) return;
    const ctx = cv.getContext('2d');
    const drops = Array.from({ length: 48 }, () => ({ x: Math.random(), y: Math.random(), s: 0.4 + Math.random() * 0.8 }));
    let t = 0;

    function draw() {
      requestAnimationFrame(draw);
      t += 0.03;
      const rect = cv.parentElement.getBoundingClientRect();
      const w = Math.max(300, Math.floor(rect.width));
      const h = Math.max(200, Math.floor(rect.height));
      if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }

      const isLight = theme === 'light';
      ctx.clearRect(0, 0, w, h);
      const isByp = currentHeroCond === 'bypass' || currentHeroCond === 'both';
      const isClog = currentHeroCond === 'clog' || currentHeroCond === 'both';

      // Sky rain streaks
      ctx.strokeStyle = isLight ? 'rgba(0,125,113,0.45)' : 'rgba(0,240,212,0.45)';
      ctx.lineWidth = 1.2;
      drops.forEach(d => {
        d.y += 0.018 * d.s;
        if (d.y > 0.65) { d.y = 0.02; d.x = Math.random(); }
        ctx.beginPath();
        ctx.moveTo(d.x * w, d.y * h);
        ctx.lineTo(d.x * w - 4, d.y * h + 11);
        ctx.stroke();
      });

      const baseY = h * 0.62;
      // Road / Curb left
      ctx.fillStyle = isLight ? '#b8b2a5' : '#252e38';
      ctx.fillRect(0, baseY - 12, w * 0.28, h * 0.38 + 12);
      // Gravel layer bottom
      ctx.fillStyle = isLight ? '#9e9788' : '#2d353e';
      ctx.fillRect(w * 0.28, baseY + h * 0.21, w * 0.62, h * 0.17);
      // Porous media layer
      ctx.fillStyle = isClog ? '#61412a' : (isLight ? '#7a5c3e' : '#4a3525');
      ctx.fillRect(w * 0.28, baseY + h * 0.05, w * 0.62, h * 0.16);
      // Basin right wall
      ctx.fillStyle = isLight ? '#b8b2a5' : '#252e38';
      ctx.fillRect(w * 0.90, baseY - 12, w * 0.10, h * 0.38 + 12);

      // Ponding water depth
      const pondH = isClog ? (isByp ? h * 0.09 : h * 0.15) : (isByp ? h * 0.02 : h * 0.08);
      ctx.fillStyle = isClog ? 'rgba(255,176,32,0.52)' : 'rgba(0,240,212,0.45)';
      ctx.fillRect(w * 0.28, baseY + h * 0.05 - pondH, w * 0.62, pondH);

      // Animated street approach flow
      ctx.strokeStyle = '#00f0d4';
      ctx.lineWidth = 4;
      ctx.setLineDash([8, 6]);
      ctx.lineDashOffset = -t * 28;
      ctx.beginPath();
      ctx.moveTo(8, baseY - 16);
      ctx.lineTo(w * 0.27, baseY - 16);
      ctx.stroke();

      if (isByp) {
        // Clog debris plug at curb cut
        ctx.setLineDash([]);
        ctx.fillStyle = '#ff5c28';
        ctx.fillRect(w * 0.265, baseY - 25, 16, 22);
        // Bypass red flow deflecting away along curb!
        ctx.strokeStyle = '#ff5c28';
        ctx.lineWidth = 4;
        ctx.setLineDash([7, 5]);
        ctx.lineDashOffset = -t * 36;
        ctx.beginPath();
        ctx.moveTo(w * 0.26, baseY - 18);
        ctx.quadraticCurveTo(w * 0.18, baseY - 46, w * 0.04, baseY - 36);
        ctx.stroke();
      } else {
        // Smooth water entering forebay & basin
        ctx.strokeStyle = '#00f0d4';
        ctx.beginPath();
        ctx.moveTo(w * 0.27, baseY - 16);
        ctx.quadraticCurveTo(w * 0.33, baseY - 14, w * 0.36, baseY + h * 0.04 - pondH);
        ctx.stroke();
      }
      ctx.setLineDash([]);

      // Infiltration downward arrows
      const infSpeed = isClog ? 8 : 26;
      ctx.strokeStyle = isClog ? 'rgba(255,176,32,0.55)' : 'rgba(200,255,46,0.72)';
      ctx.lineWidth = 1.6;
      [0.42, 0.56, 0.70, 0.80].forEach(fx => {
        const yy = (t * infSpeed) % (h * 0.14);
        ctx.beginPath();
        ctx.moveTo(w * fx, baseY + h * 0.06 + yy * 0.5);
        ctx.lineTo(w * fx, baseY + h * 0.11 + yy * 0.5);
        ctx.stroke();
      });

      // Flora silhouettes
      [0.48, 0.64, 0.76].forEach((fx, i) => {
        ctx.fillStyle = i % 2 ? '#34b572' : '#7ae846';
        ctx.beginPath();
        ctx.ellipse(w * fx, baseY - 16 - (i % 2) * 8, 16, 22, 0, 0, Math.PI * 2);
        ctx.fill();
      });

      // Two Witness LEDs (Upstream & Downstream) + IP67 Split-Head Mast
      const drawLed = (x, y, on, warn, lbl) => {
        ctx.fillStyle = warn ? '#ff5c28' : (on ? '#c8ff2e' : '#556');
        ctx.beginPath(); ctx.arc(x, y, 6, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = isLight ? '#111619' : '#eef4f1';
        ctx.font = 'bold 10px monospace';
        ctx.textAlign = 'center';
        ctx.fillText(lbl, x, y - 11);
      };
      drawLed(w * 0.19, baseY - 26, true, false, lang === 'id' ? 'S1 HULU' : 'S1 UP');
      drawLed(w * 0.36, baseY - 12, !isByp, isByp, lang === 'id' ? 'S2 HILIR' : 'S2 DOWN');

      // Mast IP67 on right
      ctx.strokeStyle = '#9aaeb8';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(w * 0.94, baseY - 12);
      ctx.lineTo(w * 0.94, baseY - 72);
      ctx.stroke();
      ctx.fillStyle = '#151e28';
      ctx.strokeStyle = '#c8ff2e';
      ctx.lineWidth = 1.6;
      ctx.fillRect(w * 0.88, baseY - 96, 46, 28);
      ctx.strokeRect(w * 0.88, baseY - 96, 46, 28);
      ctx.fillStyle = '#c8ff2e';
      ctx.font = 'bold 9px monospace';
      ctx.fillText('IP67', w * 0.88 + 23, baseY - 79);

      // Status overlay banner inside cutaway
      ctx.fillStyle = isLight ? 'rgba(250,248,242,0.90)' : 'rgba(7,9,13,0.82)';
      ctx.fillRect(10, 10, 224, 26);
      ctx.fillStyle = HERO_STATES[currentHeroCond].color;
      ctx.font = 'bold 11px monospace';
      ctx.textAlign = 'left';
      const cap = lang === 'id'
        ? (isByp && isClog ? 'BYPASS + CLOGGING AKTIF' : isByp ? 'CEKUNGAN KERING • 70% LOLOS!' : isClog ? 'GENANGAN LAMA SURUT!' : 'RESAPAN OPTIMAL • SEHAT')
        : (isByp && isClog ? 'BYPASS + CLOGGING ACTIVE' : isByp ? 'DRY BASIN • 70% BYPASSED!' : isClog ? 'SLOW DRAWDOWN PONDING!' : 'OPTIMAL INFILTRATION');
      ctx.fillText(cap, 18, 27);
    }
    requestAnimationFrame(draw);
  })();

  // ------------------------------------------------------------------------
  // 7. 3D STUDIOS (SCROLL CHOREOGRAPHY TRACK + 4D INTERACTIVE CAD STUDIO)
  // ------------------------------------------------------------------------
  let scrollStudio = null;
  let mainStudio = null;

  function init3D() {
    const scrollCv = document.getElementById('scrollProtoCanvas');
    const cadCv = document.getElementById('cad3dCanvas');
    const pinLayer = document.getElementById('pinLayer');

    if (window.Verigreen3D && window.THREE) {
      scrollStudio = window.Verigreen3D.createStudio(scrollCv, {
        initialUnit: 'node', autoRotate: false, interactive: false, theta: 0.4, phi: 1.05, radius: 5.2
      });
      mainStudio = window.Verigreen3D.createStudio(cadCv, {
        initialUnit: 'garden', autoRotate: true, interactive: true, theta: 0.72, phi: 1.10, radius: 7.2,
        pinContainer: pinLayer,
        onTimeTick: (m) => {
          const sl = document.getElementById('time4dSlider');
          const out = document.getElementById('time4dOut');
          if (sl) sl.value = Math.round(m);
          if (out) out.textContent = Math.round(m) + (lang === 'id' ? ' mnt' : ' min');
        }
      });
    }

    if (!mainStudio) {
      // Clean WebGL Fallback
      if (cadCv) cadCv.style.display = 'none';
      const fb = document.getElementById('cad2dFallback');
      if (fb) fb.style.display = 'flex';
    }

    renderPinsAndInspector(0);
  }

  function renderPinsAndInspector(selectedIdx) {
    const unit = mainStudio ? mainStudio.state.unit : 'garden';
    const specs = window.Verigreen3D.UNIT_SPECS[unit];
    const idx = Math.max(0, Math.min(specs.length - 1, selectedIdx));
    if (mainStudio) mainStudio.state.selectedPin = idx;

    // Floating 3D overlay pins
    const pinLayer = document.getElementById('pinLayer');
    if (pinLayer && pinLayer.children.length !== specs.length) {
      pinLayer.innerHTML = '';
      specs.forEach((sp, i) => {
        const btn = document.createElement('button');
        btn.className = 'cad-pin';
        btn.textContent = sp.id;
        btn.type = 'button';
        btn.addEventListener('click', () => renderPinsAndInspector(i));
        pinLayer.appendChild(btn);
      });
    }
    if (pinLayer) {
      [...pinLayer.children].forEach((b, i) => b.classList.toggle('selected', i === idx));
    }

    // Inspector pills
    const pills = document.getElementById('pinPills');
    pills.innerHTML = '';
    specs.forEach((sp, i) => {
      const b = document.createElement('button');
      b.className = 'pin-pill' + (i === idx ? ' active' : '');
      b.type = 'button';
      b.textContent = sp.id;
      b.addEventListener('click', () => renderPinsAndInspector(i));
      pills.appendChild(b);
    });

    const sp = specs[idx];
    document.getElementById('inspBadge').textContent = (lang === 'id' ? 'KOMPONEN ' : 'COMPONENT ') + sp.id;
    document.getElementById('inspUnitTag').textContent = unit === 'garden' ? 'UNIT A' : 'UNIT B';
    document.getElementById('inspName').textContent = lang === 'id' ? sp.nameId : sp.nameEn;
    document.getElementById('inspDesc').textContent = lang === 'id' ? sp.descId : sp.descEn;
    const dl = document.getElementById('inspSpecs');
    dl.innerHTML = sp.specs.map(([k, v]) => `<div class="spec-row"><dt>${k}</dt><dd>${v}</dd></div>`).join('');
  }

  // ------------------------------------------------------------------------
  // 8. INTERACTIVE SMALL-SIGNAL BODE PLOT (MAGNITUDE + PHASE, EQ. 7 PARITY)
  // ------------------------------------------------------------------------
  function computeBodeCurves(eta, K) {
    // Harmonized directly with Eq. (7) & Gambar 1 / B1:
    // Healthy K=60 -> tau_s=0.45 h, tau_w=1.20 h; Clogging K=15 -> tau_s=1.80 h, tau_w=2.40 h
    const kRatio = Math.max(0.2, Math.min(2.0, K / 60.0));
    const ts = 0.45 / kRatio;
    const tw = 1.20 / Math.sqrt(kRatio);

    const ws = [], magDb = [], phaseDeg = [];
    for (let i = 0; i < 160; i++) {
      const w = Math.pow(10, -2 + (4.0 * i) / 159); // 0.01 to 100 rad/h
      ws.push(w);
      const mag = eta / (Math.sqrt(1 + (w * ts) * (w * ts)) * Math.sqrt(1 + (w * tw) * (w * tw)));
      magDb.push(20 * Math.log10(Math.max(1e-9, mag)));
      phaseDeg.push(-(Math.atan(w * ts) + Math.atan(w * tw)) * (180 / Math.PI));
    }
    const dcDb = 20 * Math.log10(Math.max(1e-6, eta));
    let wc = 1.0 / tw;
    for (let i = 0; i < ws.length; i++) {
      if (magDb[i] <= dcDb - 3.0) { wc = ws[i]; break; }
    }
    return { ws, magDb, phaseDeg, dcDb, wc, ts, tw };
  }

  function renderBode() {
    const cv = document.getElementById('bodeCanvas');
    if (!cv) return;
    const eta = parseFloat(document.getElementById('bodeEta').value);
    const K = parseFloat(document.getElementById('bodeK').value);
    document.getElementById('bodeEtaOut').textContent = fmtNum(eta, 2);
    document.getElementById('bodeKOut').textContent = Math.round(K) + (lang === 'id' ? ' mm/jam' : ' mm/h');

    const ref = computeBodeCurves(0.90, 60);
    const cur = computeBodeCurves(eta, K);
    const dGain = cur.dcDb - ref.dcDb;

    document.getElementById('bodeDcVal').textContent = fmtNum(cur.dcDb, 2) + ' dB';
    document.getElementById('bodeWcVal').textContent = fmtNum(cur.wc, 2) + (lang === 'id' ? ' rad/j' : ' rad/h');
    const dpEl = document.getElementById('bodePondVal');
    dpEl.textContent = (dGain >= 0 ? '+' : '') + fmtNum(dGain, 2) + ' dB';
    dpEl.style.color = dGain < -2.0 ? '#ff5c28' : (K < 35 ? '#ffb020' : '#c8ff2e');

    const expEl = document.getElementById('bodeExplain');
    if (eta < 0.70 && K < 35) {
      expEl.textContent = lang === 'id'
        ? `Gangguan Gabungan: Gain DC jatuh ${fmtNum(dGain, 2)} dB (bypass) sekaligus ω_c menyempit ke ${fmtNum(cur.wc, 2)} rad/jam dan fase menukik lebih awal (clogging).`
        : `Combined Fault: DC gain drops ${fmtNum(dGain, 2)} dB (bypass) while ω_c shifts left to ${fmtNum(cur.wc, 2)} rad/h with early phase lag (clogging).`;
    } else if (eta < 0.70) {
      expEl.textContent = lang === 'id'
        ? `Tanda Tangan Bypass: Gain DC turun seragam ${fmtNum(dGain, 2)} dB di semua frekuensi sementara kurva FASE berimpit 100% dengan sehat (media normal; masalah murni di saluran masuk).`
        : `Bypass Signature: DC gain drops uniformly by ${fmtNum(dGain, 2)} dB across all frequencies while PHASE overlaps Healthy identically (media fine; pure inlet problem).`;
    } else if (K < 35) {
      expEl.textContent = lang === 'id'
        ? `Tanda Tangan Clogging: Gain DC bertahan dekat sehat, tetapi frekuensi potong ω_c bergeser kiri ke ${fmtNum(cur.wc, 2)} rad/jam dan fase menukik dini (genangan tertahan lama).`
        : `Clogging Signature: DC gain stays near baseline, but cutoff ω_c shifts left to ${fmtNum(cur.wc, 2)} rad/h and phase drops early (prolonged ponding).`;
    } else {
      expEl.textContent = lang === 'id'
        ? `Referensi Sehat (τs=${fmtNum(cur.ts, 2)} j, τw=${fmtNum(cur.tw, 2)} j): pita lulus rata sampai ω_c = ${fmtNum(cur.wc, 2)} rad/jam; hujan deras singkat diredam mulus.`
        : `Healthy Baseline (τs=${fmtNum(cur.ts, 2)} h, τw=${fmtNum(cur.tw, 2)} h): flat passband up to ω_c = ${fmtNum(cur.wc, 2)} rad/h; cloudburst peaks attenuate smoothly.`;
    }

    const w = cv.width = cv.parentElement.clientWidth - 20;
    const h = cv.height = 346;
    const ctx = cv.getContext('2d');
    const isLight = theme === 'light';
    ctx.clearRect(0, 0, w, h);

    const xL = 50, xR = w - 16;
    const toX = om => xL + ((Math.log10(om) + 2) / 4.0) * (xR - xL);

    // Layperson rainfall frequency zones
    ctx.fillStyle = isLight ? 'rgba(27,67,50,0.06)' : 'rgba(200,255,46,0.045)';
    ctx.fillRect(xL, 24, toX(0.25) - xL, 294);
    ctx.fillStyle = isLight ? 'rgba(192,86,33,0.06)' : 'rgba(255,92,40,0.05)';
    ctx.fillRect(toX(4.0), 24, xR - toX(4.0), 294);
    ctx.fillStyle = isLight ? '#1b4332' : '#c8ff2e';
    ctx.font = 'bold 9.5px monospace'; ctx.textAlign = 'left';
    ctx.fillText(lang === 'id' ? '← Hujan Merata' : '← Steady Rain', xL + 4, 15);
    ctx.fillStyle = isLight ? '#b43409' : '#ff5c28'; ctx.textAlign = 'right';
    ctx.fillText(lang === 'id' ? 'Cloudburst →' : 'Cloudburst →', xR - 4, 15);

    const drawPanel = (yTop, yBot, title, arrRef, arrCur, yMin, yMax, ticks, unit, colCur) => {
      const toY = val => yBot - ((Math.max(yMin, Math.min(yMax, val)) - yMin) / (yMax - yMin)) * (yBot - yTop);
      ctx.strokeStyle = isLight ? 'rgba(17,22,25,0.12)' : 'rgba(166,204,198,0.13)';
      ctx.lineWidth = 1;
      ticks.forEach(tv => {
        const py = toY(tv);
        ctx.beginPath(); ctx.moveTo(xL, py); ctx.lineTo(xR, py); ctx.stroke();
        ctx.fillStyle = isLight ? '#46545c' : '#8596a0';
        ctx.font = '9.5px monospace'; ctx.textAlign = 'right';
        ctx.fillText(tv + unit, xL - 6, py + 3);
      });
      // Vertical decade grid
      [0.01, 0.1, 1, 10, 100].forEach(dec => {
        const px = toX(dec);
        ctx.beginPath(); ctx.moveTo(px, yTop); ctx.lineTo(px, yBot); ctx.stroke();
      });

      // Healthy dashed reference
      ctx.strokeStyle = isLight ? 'rgba(17,22,25,0.45)' : 'rgba(200,255,46,0.55)';
      ctx.setLineDash([5, 4]); ctx.lineWidth = 1.6;
      ctx.beginPath();
      ref.ws.forEach((om, i) => {
        const x = toX(om), y = toY(arrRef[i]);
        i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      });
      ctx.stroke(); ctx.setLineDash([]);

      // Active curve
      ctx.strokeStyle = colCur; ctx.lineWidth = 2.6;
      ctx.beginPath();
      cur.ws.forEach((om, i) => {
        const x = toX(om), y = toY(arrCur[i]);
        i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      });
      ctx.stroke();

      ctx.fillStyle = isLight ? '#111619' : '#eef4f1';
      ctx.font = 'bold 10.5px monospace'; ctx.textAlign = 'left';
      ctx.fillText(title, xL + 4, yTop + 12);

      // Hover crosshair dot
      if (bodeHoverNorm !== null) {
        const idx = Math.max(0, Math.min(cur.ws.length - 1, Math.round(bodeHoverNorm * (cur.ws.length - 1))));
        const hx = toX(cur.ws[idx]);
        const hy = toY(arrCur[idx]);
        ctx.strokeStyle = 'rgba(0,240,212,0.45)'; ctx.setLineDash([3, 3]); ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(hx, yTop); ctx.lineTo(hx, yBot); ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = '#00f0d4';
        ctx.beginPath(); ctx.arc(hx, hy, 4.5, 0, Math.PI * 2); ctx.fill();
      }
    };

    const col = eta < 0.70 ? '#ff5c28' : (K < 35 ? '#ffb020' : '#00f0d4');
    drawPanel(26, 166, lang === 'id' ? 'MAGNITUD |H(jω)| dB (putus = Sehat)' : 'MAGNITUDE |H(jω)| dB (dashed = Healthy)',
              ref.magDb, cur.magDb, -50, 5, [-50, -30, -10, 0], '', col);
    drawPanel(186, 316, lang === 'id' ? 'PERGESERAN FASE ∠H(jω) ° (putus = Sehat)' : 'PHASE SHIFT ∠H(jω) ° (dashed = Healthy)',
              ref.phaseDeg, cur.phaseDeg, -185, 5, [-180, -135, -90, -45, 0], '°', col);

    ctx.fillStyle = isLight ? '#46545c' : '#8596a0';
    ctx.font = '9.5px monospace'; ctx.textAlign = 'center';
    [0.01, 0.1, 1, 10, 100].forEach(dec => {
      ctx.fillText(String(dec).replace('.', lang === 'id' ? ',' : '.'), toX(dec), 331);
    });
    ctx.fillText('ω (rad/jam — skala log)', (xL + xR) / 2, 343);

    const hr = document.getElementById('bodeHoverReadout');
    if (hr) {
      if (bodeHoverNorm !== null) {
        const idx = Math.max(0, Math.min(cur.ws.length - 1, Math.round(bodeHoverNorm * (cur.ws.length - 1))));
        hr.textContent = `ω=${fmtNum(cur.ws[idx], 2)} rad/j | ${fmtNum(cur.magDb[idx], 1)} dB | ${fmtNum(cur.phaseDeg[idx], 0)}°`;
      } else {
        hr.textContent = lang === 'id' ? 'Arahkan kursor pada grafik' : 'Hover plot for live readout';
      }
    }
  }

  // ------------------------------------------------------------------------
  // 9. INTERACTIVE TIERED FLOWCHART (M3 -> M4a -> 2-OF-3 -> H·E·Q)
  // ------------------------------------------------------------------------
  const FLOW_CASES = {
    healthy: {
      badge: 'RESPONS WAJAR', bCls: 'badge lime',
      steps: [
        ['pass', 'LOLOS', 'Data sahih • P = 28 mm • h_peak = 88 mm • u = 6, v = 6'],
        ['pass', 'AMAN', 'Rasio = 1,00 ≥ 0,92 → aliran melewati bukaan'],
        ['pass', 'AMAN', 'Cek saturasi: Ψₕ = 1,02 ≥ 0,892 → genangan sesuai harapan'],
        ['pass', 'NORMAL', 'Sisa genangan f = 0,44 ≤ 0,828 → pengosongan normal'],
        ['pass', 'PANTAU', 'Pantau berkala (tetap wajib audit flora pada siklus rutin)']
      ]
    },
    bypass_clear: {
      badge: 'BYPASS TERDETEKSI (G2)', bCls: 'badge warn',
      steps: [
        ['pass', 'LOLOS', 'Data sahih • P = 18 mm • u = 5, v = 2 (aliran terhambat)'],
        ['trigger', 'BYPASS!', 'Rasio = (2+0,5)/(5+0,5) = 0,45 < 0,92 → INDIKASI INLET'],
        ['', 'DILEWATI', 'Sudah terpicu langsung oleh rasio dua saksi'],
        ['', 'DILEWATI', 'Menunggu verifikasi bukaan terlebih dahulu'],
        ['trigger', 'TIKET PUPR', 'Konfirmasi 2-dari-3 hujan → audit kanstin & forebay (PUPR)']
      ]
    },
    bypass_sat: {
      badge: 'BYPASS SATURASI DITANGKAP M4a!', bCls: 'badge warn',
      steps: [
        ['pass', 'LOLOS', 'Data sahih • P = 34 mm • u = 7, v = 7 (debit tinggi!)'],
        ['hold', 'SATURASI', 'Rasio = 1,00 ≥ 0,92 → M3 biner biasa TERLEWAT (u = v)!'],
        ['trigger', 'TERPICU!', 'u = v ≥ 3 & P ≥ 16 mm → Ψₕ = 0,48 < 0,892 → M4a MENANGKAP BYPASS!'],
        ['pass', 'NORMAL', 'Media f = 0,41 ≤ 0,828 (media tidak tersumbat)'],
        ['trigger', 'TIKET PUPR', 'Konfirmasi 2-dari-3 hujan → buka sumbatan kanstin (PUPR)']
      ]
    },
    media: {
      badge: 'CLOGGING MEDIA TERDETEKSI (G4)', bCls: 'badge amber',
      steps: [
        ['pass', 'LOLOS', 'Data sahih • P = 30 mm • θ₀ = 0,32 (kondisi awal kering)'],
        ['pass', 'AMAN', 'Rasio = 1,00 ≥ 0,92 → saluran masuk terbuka penuh'],
        ['pass', 'AMAN', 'Ψₕ = 1,14 ≥ 0,892 → air masuk & menggenang tinggi'],
        ['trigger', 'CLOGGING!', 'Sisa genangan f = 0,91 > 0,828 → pengosongan jauh melambat'],
        ['trigger', 'TIKET DLH', 'Uji cincin <15 L → rawat media berpori & flora (DLH)']
      ]
    },
    invalid: {
      badge: 'KEPUTUSAN DITAHAN (HOLD)', bCls: 'badge amber',
      steps: [
        ['hold', 'TAHAN!', 'Flag sensor tak sahih / h = 6 mm < 10 mm & u = 1 < 3'],
        ['', 'BERHENTI', 'Mesin tidak memaksa vonis sehat/gangguan tanpa bukti sahih'],
        ['', 'BERHENTI', 'Tidak dihitung sebagai vonis benar pada akurasi'],
        ['', 'BERHENTI', 'Dicatat pada log kualitas data (indikator Q)'],
        ['hold', 'CEK NODE', 'Jika HOLD berulang → eskalasi cek sensor & audit visual']
      ]
    }
  };

  function renderFlow(caseKey) {
    const fc = FLOW_CASES[caseKey];
    const b = document.getElementById('flowResultBadge');
    b.textContent = fc.badge;
    b.className = fc.bCls;
    fc.steps.forEach(([cls, tag, det], i) => {
      const node = document.getElementById('fn' + (i + 1));
      node.className = 'flow-node' + (cls ? ' ' + cls : '');
      document.getElementById('fn' + (i + 1) + 'Detail').textContent = det;
      const tEl = document.getElementById('fn' + (i + 1) + 'Tag');
      tEl.textContent = tag;
      tEl.className = 'badge' + (cls === 'trigger' ? ' warn' : cls === 'hold' ? ' amber' : cls === 'pass' ? ' lime' : '');
    });
  }

  // ------------------------------------------------------------------------
  // 10. PER-CLASS AUDIT CHART & TABLE + SATURATION LAB
  // ------------------------------------------------------------------------
  function renderAudit() {
    const rows = AUDIT_DATA[currentDs];
    const tb = document.querySelector('#auditTable tbody');
    tb.innerHTML = rows.map(r => `
      <tr class="${r.hl ? 'hl' : ''}">
        <td>${r.lbl}</td>
        <td>${fmtNum(r.fn, 2)}%</td>
        <td style="color:${r.fnIn > 40 ? 'var(--vermilion)' : 'var(--lime)'}; font-weight:700;">${fmtNum(r.fnIn, 2)}%</td>
        <td>${fmtNum(r.fnMed, 2)}%</td>
        <td>${fmtNum(r.fp, 2)}%</td>
        <td>${fmtNum(r.acc, 2)}%</td>
      </tr>
    `).join('');

    const cv = document.getElementById('auditBarCanvas');
    if (!cv) return;
    const w = cv.width = cv.parentElement.clientWidth - 20;
    const h = cv.height = 230;
    const ctx = cv.getContext('2d');
    const isLight = theme === 'light';
    ctx.clearRect(0, 0, w, h);

    const xL = 38, xR = w - 12, yT = 24, yB = h - 34;
    const step = (xR - xL) / rows.length;
    const bw = Math.min(18, step * 0.24);

    // Y grid
    ctx.strokeStyle = isLight ? 'rgba(17,22,25,0.12)' : 'rgba(166,204,198,0.14)';
    [0, 25, 50, 75, 100].forEach(v => {
      const py = yB - (v / 100) * (yB - yT);
      ctx.beginPath(); ctx.moveTo(xL, py); ctx.lineTo(xR, py); ctx.stroke();
      ctx.fillStyle = isLight ? '#46545c' : '#8596a0';
      ctx.font = '10px monospace'; ctx.textAlign = 'right';
      ctx.fillText(v + '%', xL - 5, py + 3);
    });

    rows.forEach((r, i) => {
      const cx = xL + (i + 0.5) * step;
      const bars = [
        [r.fn, isLight ? '#334155' : '#6b7e8c'],
        [r.fnIn, '#ff5c28'],
        [r.fp, '#00f0d4']
      ];
      bars.forEach(([val, col], bi) => {
        const bh = (val / 100) * (yB - yT);
        const bx = cx + (bi - 1.5) * (bw + 2);
        ctx.fillStyle = col;
        ctx.fillRect(bx, yB - bh, bw, bh);
      });
      ctx.fillStyle = r.hl ? (isLight ? '#3c6900' : '#c8ff2e') : (isLight ? '#111619' : '#d6e2df');
      ctx.font = (r.hl ? 'bold ' : '') + '10px monospace';
      ctx.textAlign = 'center';
      ctx.fillText(r.m.replace('_alt', '-a'), cx, yB + 15);
    });

    // Legend
    const leg = [['FN Total', isLight ? '#334155' : '#6b7e8c'], ['FN Inlet', '#ff5c28'], ['FP Sehat', '#00f0d4']];
    let lx = xL + 4;
    leg.forEach(([txt, col]) => {
      ctx.fillStyle = col; ctx.fillRect(lx, 6, 10, 10);
      ctx.fillStyle = isLight ? '#111619' : '#d6e2df';
      ctx.font = '10px monospace'; ctx.textAlign = 'left';
      ctx.fillText(txt, lx + 14, 15);
      lx += 82;
    });
  }

  function renderSaturation() {
    const cv = document.getElementById('satCanvas');
    if (!cv) return;
    const Qup = parseFloat(document.getElementById('satQ').value);
    const etaPct = parseFloat(document.getElementById('satEta').value);
    const Qdn = Qup * (etaPct / 100);
    document.getElementById('satQOut').textContent = fmtInt(Qup) + (lang === 'id' ? ' L/jam' : ' L/h');
    document.getElementById('satEtaOut').textContent = `${etaPct}% (${100 - etaPct}% ${lang === 'id' ? 'lolos' : 'bypass'})`;

    const pUp = 100 * (1 - Math.exp(-Qup / 500));
    const pDn = 100 * (1 - Math.exp(-Qdn / 500));
    const dUp = 100 * (1 - Math.exp(-Qup / 2800));
    const dDn = 100 * (1 - Math.exp(-Qdn / 2800));

    document.getElementById('satBinVal').textContent = `${fmtNum(pUp, 1)}% vs ${fmtNum(pDn, 1)}%`;
    document.getElementById('satDurVal').textContent = `${fmtNum(dUp, 1)}% vs ${fmtNum(dDn, 1)}%`;
    const stEl = document.getElementById('satStatusVal');
    if (etaPct < 80 && Math.abs(pUp - pDn) < 8) {
      stEl.textContent = lang === 'id' ? 'Tersaturasi → M4a Ψₕ' : 'Saturated → M4a Ψₕ';
      stEl.style.color = '#ff5c28';
    } else if (etaPct < 80) {
      stEl.textContent = lang === 'id' ? 'Terpisah di M3' : 'Resolved in M3';
      stEl.style.color = '#c8ff2e';
    } else {
      stEl.textContent = lang === 'id' ? 'Aliran Sehat' : 'Healthy Flow';
      stEl.style.color = '#00f0d4';
    }

    const w = cv.width = cv.parentElement.clientWidth - 20;
    const h = cv.height = 230;
    const ctx = cv.getContext('2d');
    const isLight = theme === 'light';
    ctx.clearRect(0, 0, w, h);

    const xL = 42, xR = w - 16, yT = 22, yB = h - 30;
    const toX = q => xL + (q / 5500) * (xR - xL);
    const toY = p => yB - (p / 108) * (yB - yT);

    // Saturation zone highlight
    ctx.fillStyle = isLight ? 'rgba(204,58,12,0.08)' : 'rgba(255,92,40,0.10)';
    ctx.fillRect(toX(1800), yT, xR - toX(1800), yB - yT);

    // Curves
    const plotCurve = (Q0, col, dash) => {
      ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.setLineDash(dash);
      ctx.beginPath();
      for (let q = 0; q <= 5500; q += 100) {
        const x = toX(q), y = toY(100 * (1 - Math.exp(-q / Q0)));
        q === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      }
      ctx.stroke(); ctx.setLineDash([]);
    };
    plotCurve(500, '#ff5c28', []);
    plotCurve(2800, '#00f0d4', [6, 4]);

    // Interactive dots
    const dot = (q, p, col) => {
      ctx.fillStyle = col;
      ctx.beginPath(); ctx.arc(toX(q), toY(p), 5.5, 0, Math.PI * 2); ctx.fill();
    };
    dot(Qup, pUp, '#ff5c28'); dot(Qdn, pDn, '#ff5c28');
    dot(Qup, dUp, '#00f0d4'); dot(Qdn, dDn, '#00f0d4');

    ctx.fillStyle = isLight ? '#46545c' : '#8596a0';
    ctx.font = '10px monospace'; ctx.textAlign = 'center';
    ctx.fillText('Debit Q [0 – 5.500 L/jam] • Oranye = Biner M3 | Cyan = Durasi M4b', (xL + xR) / 2, h - 8);
  }

  // ------------------------------------------------------------------------
  // 11. 180-MINUTE TWO-STORAGE PHYSICS SIMULATOR (EXACT EQ. 1–6 PARITY)
  // ------------------------------------------------------------------------
  function runPhysics() {
    const Ptot = parseFloat(document.getElementById('pRain').value);
    const Ac = parseFloat(document.getElementById('pCatch').value);
    const Ag = parseFloat(document.getElementById('pArea').value);
    const eta = parseFloat(document.getElementById('pEta').value);
    const K = parseFloat(document.getElementById('pK').value);
    const theta0 = parseFloat(document.getElementById('pTheta').value);

    document.getElementById('pRainOut').textContent = `${Ptot} mm`;
    document.getElementById('pCatchOut').textContent = `${Ac} m²`;
    document.getElementById('pAreaOut').textContent = `${Ag} m²`;
    document.getElementById('pEtaOut').textContent = fmtNum(eta, 2);
    document.getElementById('pKOut').textContent = `${K} ${lang === 'id' ? 'mm/j' : 'mm/h'}`;
    document.getElementById('pThetaOut').textContent = fmtNum(theta0, 2);

    const dt = 1 / 12; // 5-minute steps, 0..180 min (36 steps)
    const C = 0.90, Smax = 150 * Ag, Wmax = 140 * Ag;
    let S = 0, W = theta0 * Wmax;
    const S0 = S, W0 = W;
    let sumIn = 0, sumB = 0, sumO = 0, sumD = 0, hPeak = 0;

    // Start at minute 0 cleanly!
    const series = [{ min: 0, h_mm: 0, w_frac: theta0, cum_L: 0 }];
    for (let k = 1; k <= 36; k++) {
      const Pk = k <= 12 ? Ptot / 12 : 0; // uniform 60-min storm
      const Vr = Pk * C * Ac;
      const Vi = eta * Vr + Pk * Ag;
      const Bk = (1 - eta) * Vr;
      const Ak = S + Vi;
      const Fmax = K * Ag * (1 - 0.8 * (W / Wmax)) * (1 + 0.5 * Math.min(Ak / Smax, 1)) * dt;
      const Fk = Math.min(Ak, Fmax, Wmax - W);
      const Ok = Math.max(0, Ak - Fk - Smax);
      S = Ak - Fk - Ok;
      const Wmid = W + Fk;
      const Dk = Math.min(Wmid, 18 * Ag * Math.pow(Wmid / Wmax, 1.4) * dt);
      W = Wmid - Dk;

      sumIn += Vr + Pk * Ag;
      sumB += Bk; sumO += Ok; sumD += Dk;
      const hMm = S / Ag;
      if (hMm > hPeak) hPeak = hMm;
      series.push({ min: k * 5, h_mm: hMm, w_frac: W / Wmax, cum_L: sumB + sumO });
    }
    const eps = Math.abs(sumIn - (sumB + sumO + sumD) - (S - S0) - (W - W0));
    const hExp = Math.min(150, Math.max(10, 9.8 * Ptot - 55 * (1 - 0.65 * theta0)));
    const psiH = hPeak / hExp;
    const endFrac = (series[series.length - 1].h_mm) / Math.max(1, hPeak);

    lastPhysicsRun = { params: { Ptot, Ac, Ag, eta, K, theta0 }, eps, sumIn, L_total: sumB + sumO, hPeak, psiH, series };

    document.getElementById('phyMassBadge').textContent =
      (lang === 'id' ? 'Residu Konservasi Massa ε = ' : 'Mass Conservation Residual ε = ') + eps.toExponential(2) + ' L';
    document.getElementById('phInVal').textContent = fmtInt(sumIn) + ' L';
    document.getElementById('phBypVal').textContent = fmtInt(sumB + sumO) + ' L';
    document.getElementById('phPeakVal').textContent = `${fmtNum(hPeak, 0)} mm / Ψₕ=${fmtNum(psiH, 2)}`;

    const vEl = document.getElementById('phVerdictVal');
    const inletFlag = eta < 0.72 || psiH < 0.892;
    const mediaFlag = endFrac > (theta0 < 0.5 ? 0.828 : 0.902) || K < 26;
    if (inletFlag && mediaFlag) { vEl.textContent = lang === 'id' ? 'GABUNGAN (PUPR+DLH)' : 'COMBINED FAULT'; vEl.style.color = '#ff5c28'; }
    else if (inletFlag) { vEl.textContent = lang === 'id' ? 'INDIKASI INLET (M4a)' : 'INLET ALERT (M4a)'; vEl.style.color = '#ff5c28'; }
    else if (mediaFlag) { vEl.textContent = lang === 'id' ? 'INDIKASI MEDIA (DLH)' : 'MEDIA ALERT (DLH)'; vEl.style.color = '#ffb020'; }
    else { vEl.textContent = lang === 'id' ? 'RESPONS WAJAR' : 'NORMAL RESPONSE'; vEl.style.color = '#c8ff2e'; }

    // Draw hydrograph
    const cv = document.getElementById('phyCanvas');
    if (!cv) return;
    const w = cv.width = cv.parentElement.clientWidth - 20;
    const h = cv.height = 240;
    const ctx = cv.getContext('2d');
    const isLight = theme === 'light';
    ctx.clearRect(0, 0, w, h);

    const xL = 46, xR = w - 48, yT = 22, yB = h - 28;
    const toX = m => xL + (m / 180) * (xR - xL);
    const maxL = Math.max(1500, sumB + sumO * 1.1, sumIn * 0.8);

    // Grid
    ctx.strokeStyle = isLight ? 'rgba(17,22,25,0.12)' : 'rgba(166,204,198,0.14)';
    [0, 50, 100, 150].forEach(mm => {
      const py = yB - (mm / 160) * (yB - yT);
      ctx.beginPath(); ctx.moveTo(xL, py); ctx.lineTo(xR, py); ctx.stroke();
      ctx.fillStyle = isLight ? '#46545c' : '#8596a0';
      ctx.font = '10px monospace'; ctx.textAlign = 'right';
      ctx.fillText(mm + 'mm', xL - 5, py + 3);
    });

    // Ponding depth curve (Cyan)
    ctx.strokeStyle = '#00f0d4'; ctx.lineWidth = 2.5;
    ctx.beginPath();
    series.forEach((pt, i) => {
      const x = toX(pt.min), y = yB - (pt.h_mm / 160) * (yB - yT);
      i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    });
    ctx.stroke();

    // Cumulative Bypass + Overflow curve (Vermilion)
    ctx.strokeStyle = '#ff5c28'; ctx.lineWidth = 2.2; ctx.setLineDash([6, 4]);
    ctx.beginPath();
    series.forEach((pt, i) => {
      const x = toX(pt.min), y = yB - (pt.cum_L / maxL) * (yB - yT);
      i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    });
    ctx.stroke(); ctx.setLineDash([]);

    // Moisture curve (Lime)
    ctx.strokeStyle = '#c8ff2e'; ctx.lineWidth = 1.8;
    ctx.beginPath();
    series.forEach((pt, i) => {
      const x = toX(pt.min), y = yB - pt.w_frac * (yB - yT);
      i === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    });
    ctx.stroke();

    ctx.fillStyle = isLight ? '#111619' : '#d6e2df';
    ctx.font = '10px monospace'; ctx.textAlign = 'left';
    ctx.fillText('Cyan: Tinggi Genangan (mm)   |   Oranye Putus: Bypass+Luapan (L)   |   Lime: Kelembapan θ', xL + 4, 14);
    ctx.textAlign = 'center';
    ctx.fillText('Waktu simulasi: 0 → 180 menit (langkah 5 menit)', (xL + xR) / 2, h - 6);
  }

  // ------------------------------------------------------------------------
  // 12. DECISION-COST & 5-YEAR LCC SIMULATORS
  // ------------------------------------------------------------------------
  function renderEconomics() {
    const prevPct = parseFloat(document.getElementById('prevSlider').value);
    const ratio = parseFloat(document.getElementById('ratioSlider').value);
    document.getElementById('prevOut').textContent = prevPct + '%';
    document.getElementById('ratioOut').textContent = fmtNum(ratio, 1) + '×';

    const nPos = 1000 * (prevPct / 100);
    const nNeg = 1000 - nPos;
    const base = AUDIT_DATA.nominal.filter(r => ['M1', 'M3', 'M3_alt', 'M4a', 'M4b'].includes(r.m));

    const vote2 = p => 3 * p * p - 2 * p * p * p; // exact 2-of-3 binomial under independence
    const rows = base.map(r => {
      const tpr = vote2of3 ? vote2(r.tpr / 100) : r.tpr / 100;
      const fpr = vote2of3 ? vote2(r.fp / 100) : r.fp / 100;
      const fnRate = vote2of3 ? (1 - tpr) : r.fn / 100;
      const fn = nPos * fnRate;
      const tp = nPos * tpr;
      const fp = nNeg * fpr;
      const tot = tp + fp;
      const ppv = tot > 0 ? (100 * tp) / tot : 0;
      const cost = fn * ratio + fp;
      return { ...r, fn, fp, tot, ppv, cost };
    });

    const minCost = Math.min(...rows.map(r => r.cost));
    document.querySelector('#costTable tbody').innerHTML = rows.map(r => `
      <tr class="${r.cost === minCost ? 'hl' : ''}">
        <td>${r.lbl}</td>
        <td>${fmtNum(r.fn, 1)}</td>
        <td>${fmtNum(r.fp, 1)}</td>
        <td>${fmtNum(r.tot, 1)}</td>
        <td>${fmtNum(r.ppv, 1)}%</td>
        <td style="color:${r.cost === minCost ? 'var(--lime)' : 'inherit'}; font-weight:700;">${fmtNum(r.cost, 1)}×</td>
      </tr>
    `).join('');

    const cv = document.getElementById('costCanvas');
    if (cv) {
      const w = cv.width = cv.parentElement.clientWidth - 20;
      const h = cv.height = 220;
      const ctx = cv.getContext('2d');
      const isLight = theme === 'light';
      ctx.clearRect(0, 0, w, h);

      const xL = 44, xR = w - 16, yT = 22, yB = h - 28;
      const maxC = Math.max(...rows.map(r => r.fn * 10 + r.fp), 200);
      const colors = { M1: '#8596a0', M3: '#ffb020', M3_alt: '#6b5bff', M4a: '#c8ff2e', M4b: '#00f0d4' };

      // Vertical marker at current ratio
      const rx = xL + ((ratio - 0.2) / 9.8) * (xR - xL);
      ctx.strokeStyle = isLight ? 'rgba(17,22,25,0.35)' : 'rgba(255,255,255,0.35)';
      ctx.setLineDash([4, 4]);
      ctx.beginPath(); ctx.moveTo(rx, yT); ctx.lineTo(rx, yB); ctx.stroke();
      ctx.setLineDash([]);

      rows.forEach(r => {
        ctx.strokeStyle = colors[r.m];
        ctx.lineWidth = r.m === 'M4a' ? 3 : 1.9;
        ctx.beginPath();
        const y0 = yB - ((r.fn * 0.2 + r.fp) / maxC) * (yB - yT);
        const y1 = yB - ((r.fn * 10.0 + r.fp) / maxC) * (yB - yT);
        ctx.moveTo(xL, y0); ctx.lineTo(xR, y1); ctx.stroke();
      });

      ctx.fillStyle = isLight ? '#111619' : '#d6e2df';
      ctx.font = '10px monospace'; ctx.textAlign = 'left';
      ctx.fillText('Lime tebal: M4a | Cyan: M4b | Oranye: M3 | Abu: M1', xL + 4, 13);
      ctx.textAlign = 'center';
      ctx.fillText(`Rasio kerugian C_FN / C_FP (0,2× → 10×) • aktif: ${fmtNum(ratio, 1)}×`, (xL + xR) / 2, h - 6);
    }

    // 5-Year Discounted LCC
    const rDisc = parseFloat(document.getElementById('discSlider').value) / 100;
    document.getElementById('discOut').textContent = fmtNum(rDisc * 100, 1) + '%';
    let pv = 0;
    for (let t = 1; t <= 5; t++) pv += 1 / Math.pow(1 + rDisc, t);
    const lccRows = LCC_SCENARIOS.map(s => ({ ...s, lcc: s.c0 + s.ct * pv }));
    const reactLcc = lccRows[0].lcc;

    document.querySelector('#lccTable tbody').innerHTML = lccRows.map(s => {
      const diff = ((s.lcc - reactLcc) / reactLcc) * 100;
      return `
        <tr class="${s.hl ? 'hl' : ''}">
          <td>${lang === 'id' ? s.id : s.en}</td>
          <td>Rp${fmtNum(s.c0, 2)} jt</td>
          <td>Rp${fmtNum(s.ct, 2)} jt</td>
          <td style="font-weight:700;">Rp${fmtNum(s.lcc, 2)} jt</td>
          <td style="color:${diff < 0 ? 'var(--lime)' : 'var(--vermilion)'};">${diff >= 0 ? '+' : ''}${fmtNum(diff, 1)}%</td>
        </tr>
      `;
    }).join('');

    const lcv = document.getElementById('lccCanvas');
    if (lcv) {
      const w = lcv.width = lcv.parentElement.clientWidth - 20;
      const h = lcv.height = 220;
      const ctx = lcv.getContext('2d');
      const isLight = theme === 'light';
      ctx.clearRect(0, 0, w, h);
      const maxL = Math.max(...lccRows.map(x => x.lcc)) * 1.18;
      const yStep = (h - 24) / lccRows.length;
      lccRows.forEach((s, i) => {
        const y = 12 + i * yStep;
        const barW = (s.lcc / maxL) * (w - 185);
        ctx.fillStyle = s.key === 'over' ? '#dc2626' : s.key === 'react' ? '#ff5c28' : s.key === 'blind' ? '#ffb020' : s.hl ? '#c8ff2e' : '#00f0d4';
        ctx.fillRect(118, y + 6, barW, yStep - 16);
        ctx.fillStyle = isLight ? '#111619' : '#d6e2df';
        ctx.font = '10px monospace'; ctx.textAlign = 'right';
        ctx.fillText(s.key.toUpperCase(), 110, y + yStep / 2 + 2);
        ctx.textAlign = 'left';
        ctx.fillText('Rp' + fmtNum(s.lcc, 2) + ' jt', 124 + barW, y + yStep / 2 + 2);
      });
    }
    renderTeaEnvelope();
    renderBioHarvest();
  }

  // ------------------------------------------------------------------------
  // 12B. INTERACTIVE 2D TEA FEASIBILITY ENVELOPE & BIO-HARVEST FAIL-SAFE LAB
  // ------------------------------------------------------------------------
  function renderTeaEnvelope() {
    const cv = document.getElementById('teaCanvas');
    if (!cv) return;
    const crehab = parseFloat(document.getElementById('teaCrehab').value);
    const nprev = parseFloat(document.getElementById('teaNprev').value);
    document.getElementById('teaCrehabOut').textContent = `Rp${fmtNum(crehab, 1)} jt`;
    document.getElementById('teaNprevOut').textContent = `${fmtNum(nprev, 1)} ${lang === 'id' ? 'aset' : 'assets'}`;

    const benefit = crehab * nprev;
    const zb = document.getElementById('teaZoneBadge');
    const vd = document.getElementById('teaVerdict');
    if (benefit >= 19.95) {
      zb.textContent = lang === 'id' ? 'ZONA 1: OPTIMAL 10 ASET / 2 NODE' : 'ZONE 1: OPTIMAL 10 ASSETS / 2 NODES';
      zb.className = 'badge lime';
      vd.textContent = lang === 'id'
        ? `Manfaat tercegah Rp${fmtNum(benefit, 2)} jt ≥ TCO Rp19,95 jt (surplus bersih +Rp${fmtNum(benefit - 19.95, 2)} jt dalam 5 tahun). Klaster 10 aset / 2 node sangat layak!`
        : `Avoided rehab Rp${fmtNum(benefit, 2)}M ≥ TCO Rp19.95M (net surplus +Rp${fmtNum(benefit - 19.95, 2)}M over 5 yr). Optimal 10-asset cluster!`;
    } else if (benefit >= 15.97) {
      zb.textContent = lang === 'id' ? 'ZONA 2: PERLUAS ROTASI 15 ASET' : 'ZONE 2: EXPAND ROTATION TO 15 ASSETS';
      zb.className = 'badge amber';
      vd.textContent = lang === 'id'
        ? `Manfaat Rp${fmtNum(benefit, 2)} jt berada di pita kuning (Rp15,97–19,95 jt). Solusi adaptif: perluas rotasi menjadi 15 aset / 2 node agar TCO proporsional turun ke Rp15,97 jt!`
        : `Avoided cost Rp${fmtNum(benefit, 2)}M sits in the amber band. Adaptive fix: expand rotation to 15 assets / 2 nodes (proportional TCO drops to Rp15.97M).`;
    } else {
      zb.textContent = lang === 'id' ? 'ZONA 3: AUDIT VISUAL TANPA SENSOR' : 'ZONE 3: VISUAL AUDIT (NO IOT)';
      zb.className = 'badge warn';
      vd.textContent = lang === 'id'
        ? `Manfaat Rp${fmtNum(benefit, 2)} jt < Rp15,97 jt. Kejujuran desain VERIGREEN: pada beban sedimen/rehab sangat rendah, cukup gunakan Lapis 1 (skala sedimen + QR + cincin uji) tanpa membeli node elektronik.`
        : `Avoided cost Rp${fmtNum(benefit, 2)}M < Rp15.97M. Honest engineering rule: use Layer-1 visual scale + QR + ring test without buying electronics.`;
    }

    const w = cv.width = cv.parentElement.clientWidth - 20;
    const h = cv.height = 230;
    const ctx = cv.getContext('2d');
    const isLight = theme === 'light';
    ctx.clearRect(0, 0, w, h);

    const xL = 42, xR = w - 16, yT = 18, yB = h - 30;
    const toX = c => xL + ((c - 2) / 8) * (xR - xL);
    const toY = n => yB - (n / 8) * (yB - yT);

    // Zone 3 background
    ctx.fillStyle = isLight ? 'rgba(71,85,105,0.08)' : 'rgba(148,163,184,0.08)';
    ctx.fillRect(xL, yT, xR - xL, yB - yT);

    // Zone 2 fill (above N = 15.97 / C)
    ctx.beginPath();
    ctx.moveTo(xL, yT);
    for (let i = 0; i <= 100; i++) {
      const c = 2 + 8 * (i / 100);
      ctx.lineTo(toX(c), toY(Math.min(8, 15.97 / c)));
    }
    ctx.lineTo(xR, yT); ctx.closePath();
    ctx.fillStyle = isLight ? 'rgba(217,119,6,0.16)' : 'rgba(255,176,32,0.16)';
    ctx.fill();

    // Zone 1 fill (above N = 19.95 / C)
    ctx.beginPath();
    ctx.moveTo(xL, yT);
    for (let i = 0; i <= 100; i++) {
      const c = 2 + 8 * (i / 100);
      ctx.lineTo(toX(c), toY(Math.min(8, 19.95 / c)));
    }
    ctx.lineTo(xR, yT); ctx.closePath();
    ctx.fillStyle = isLight ? 'rgba(27,67,50,0.18)' : 'rgba(200,255,46,0.16)';
    ctx.fill();

    // Boundary hyperbolas
    const drawHyper = (tco, col, dash) => {
      ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.setLineDash(dash);
      ctx.beginPath();
      let started = false;
      for (let i = 0; i <= 100; i++) {
        const c = 2 + 8 * (i / 100);
        const n = tco / c;
        if (n <= 8) {
          if (!started) { ctx.moveTo(toX(c), toY(n)); started = true; }
          else ctx.lineTo(toX(c), toY(n));
        }
      }
      ctx.stroke(); ctx.setLineDash([]);
    };
    drawHyper(19.95, isLight ? '#1b4332' : '#c8ff2e', []);
    drawHyper(15.97, '#ffb020', [6, 4]);

    // Active crosshair point
    const px = toX(crehab), py = toY(nprev);
    ctx.strokeStyle = 'rgba(0,240,212,0.5)'; ctx.setLineDash([3, 3]); ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(px, yT); ctx.lineTo(px, yB); ctx.moveTo(xL, py); ctx.lineTo(xR, py); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = benefit >= 19.95 ? '#c8ff2e' : (benefit >= 15.97 ? '#ffb020' : '#ff5c28');
    ctx.beginPath(); ctx.arc(px, py, 6.5, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2; ctx.stroke();

    // Labels
    ctx.fillStyle = isLight ? '#14532d' : '#c8ff2e';
    ctx.font = 'bold 10px monospace'; ctx.textAlign = 'right';
    ctx.fillText('ZONA 1: OPTIMAL', xR - 8, yT + 16);
    ctx.fillStyle = isLight ? '#475569' : '#94a3b8'; ctx.textAlign = 'left';
    ctx.fillText('ZONA 3: VISUAL SAJA', xL + 8, yB - 10);
    ctx.fillStyle = isLight ? '#46545c' : '#8596a0'; ctx.textAlign = 'center';
    ctx.fillText('C_rehab: Rp2 jt → Rp10 jt / aset   |   Y: Rehab Dicegah (0–8 aset)', (xL + xR) / 2, h - 8);
  }

  function renderBioHarvest() {
    const cv = document.getElementById('bioCanvas');
    if (!cv) return;
    const turb = parseFloat(document.getElementById('bioTurb').value);
    const rainYr = parseFloat(document.getElementById('bioRain').value);
    const turbOk = turb <= 5.0;
    const harvestOpen = bioPower && bioGate && bioFlush && turbOk;

    document.getElementById('bioTurbOut').textContent = `${fmtNum(turb, 1)} NTU (${turbOk ? (lang === 'id' ? 'Aman' : 'Safe') : (lang === 'id' ? 'KERUH!' : 'TURBID!')})`;
    document.getElementById('bioRainOut').textContent = `${fmtInt(rainYr)} mm/${lang === 'id' ? 'th' : 'yr'}`;

    const yieldM3 = (rainYr / 1000.0) * 100 * 0.90 * 0.25; // 100 m2 catchment, C=0.90, 25% net harvest
    const saveLo = Math.round(yieldM3 * 7); // Rp7k/m3 in thousands
    const saveHi = Math.round(yieldM3 * 10); // Rp10k/m3 in thousands

    document.getElementById('bioYieldVal').textContent = `${fmtNum(yieldM3, 1)} m³/${lang === 'id' ? 'th' : 'yr'}`;
    document.getElementById('bioSaveVal').textContent = `Rp${saveLo}–${saveHi} ${lang === 'id' ? 'rb/th' : 'k/yr'}`;
    const routeEl = document.getElementById('bioRouteVal');
    const vb = document.getElementById('bioValveBadge');
    if (harvestOpen) {
      routeEl.textContent = lang === 'id' ? 'Upanen → Tandon 2.000 L' : 'Upanen → 2,000 L Tank';
      routeEl.style.color = '#c084fc';
      vb.textContent = lang === 'id' ? 'PANEN AKTIF → PIPA UNGU' : 'HARVEST OPEN → PURPLE PIPE';
      vb.style.borderColor = '#a855f7'; vb.style.color = '#c084fc';
    } else {
      const reason = !bioPower ? (lang === 'id' ? 'DAYA PADAM' : 'POWER CUT')
        : !bioGate ? 'G = 0'
        : !bioFlush ? 'FIRST-FLUSH'
        : (lang === 'id' ? 'KERUH > 5 NTU' : 'TURBID > 5 NTU');
      routeEl.textContent = `Udrain (${reason})`;
      routeEl.style.color = '#ff5c28';
      vb.textContent = (lang === 'id' ? 'FAIL-SAFE → DRAINASE (' : 'FAIL-SAFE → DRAIN (') + reason + ')';
      vb.style.borderColor = '#ff5c28'; vb.style.color = '#ff5c28';
    }

    const w = cv.width = cv.parentElement.clientWidth - 20;
    const h = cv.height = 145;
    const ctx = cv.getContext('2d');
    const isLight = theme === 'light';
    ctx.clearRect(0, 0, w, h);

    // Schematic boxes: Underdrain -> Filter -> 3-Way Valve -> Purple Tank (top) OR City Drain (bottom)
    const box = (x, y, bw, bh, title, sub, strokeCol) => {
      ctx.fillStyle = isLight ? '#faf8f2' : '#0f1620';
      ctx.strokeStyle = strokeCol; ctx.lineWidth = 1.8;
      ctx.fillRect(x, y, bw, bh); ctx.strokeRect(x, y, bw, bh);
      ctx.fillStyle = isLight ? '#111619' : '#eef4f1';
      ctx.font = 'bold 10px monospace'; ctx.textAlign = 'center';
      ctx.fillText(title, x + bw / 2, y + bh * 0.44);
      ctx.fillStyle = strokeCol;
      ctx.font = '9px monospace';
      ctx.fillText(sub, x + bw / 2, y + bh * 0.76);
    };

    const bw = Math.min(120, w * 0.22);
    const x1 = 10, x2 = w * 0.34, x3 = w - bw - 10;
    box(x1, 46, bw, 52, 'ZEOLIT+KARBON', 'D_k Underdrain', '#00f0d4');
    box(x2, 46, bw, 52, 'KATUP FAIL-SAFE', harvestOpen ? 'OPEN (NC->U)' : 'TRIP -> DRAIN', harvestOpen ? '#c084fc' : '#ff5c28');
    box(x3, 12, bw, 52, 'TANDON 2.000 L', 'PIPA UNGU (NON-MINUM)', harvestOpen ? '#c084fc' : '#5b6a73');
    box(x3, 82, bw, 52, 'DRAINASE KOTA', 'Udrain (AMAN)', harvestOpen ? '#5b6a73' : '#ff5c28');

    // Pipe connections
    ctx.lineWidth = 3;
    ctx.strokeStyle = '#00f0d4';
    ctx.beginPath(); ctx.moveTo(x1 + bw, 72); ctx.lineTo(x2, 72); ctx.stroke();

    // Top branch (Purple Pipe)
    ctx.strokeStyle = harvestOpen ? '#a855f7' : 'rgba(130,140,150,0.28)';
    ctx.beginPath(); ctx.moveTo(x2 + bw, 62); ctx.lineTo((x2 + bw + x3) / 2, 62); ctx.lineTo((x2 + bw + x3) / 2, 38); ctx.lineTo(x3, 38); ctx.stroke();

    // Bottom branch (Fail-Safe Drain)
    ctx.strokeStyle = !harvestOpen ? '#ff5c28' : 'rgba(130,140,150,0.28)';
    ctx.beginPath(); ctx.moveTo(x2 + bw, 82); ctx.lineTo((x2 + bw + x3) / 2, 82); ctx.lineTo((x2 + bw + x3) / 2, 108); ctx.lineTo(x3, 108); ctx.stroke();
  }

  function renderJuryQA() {
    const grid = document.getElementById('qaGrid');
    if (!grid) return;
    const isId = lang === 'id';
    grid.innerHTML = JURY_QA.map((item, i) => `
      <article class="qa-card ${i === 0 ? 'open' : ''}">
        <button class="qa-head" type="button" aria-expanded="${i === 0}">
          <div>
            <span class="qa-num">Q0${i + 1} • ${isId ? item.tagId : item.tagEn}</span>
            <span class="qa-q">${isId ? item.qId : item.qEn}</span>
          </div>
          <span class="qa-plus">+</span>
        </button>
        <div class="qa-body">
          <p class="qa-a">${isId ? item.aId : item.aEn}</p>
          <a class="qa-jump" href="${item.href}">${isId ? item.jumpId : item.jumpEn}</a>
        </div>
      </article>
    `).join('');
    grid.querySelectorAll('.qa-head').forEach(btn => {
      btn.addEventListener('click', () => {
        const card = btn.closest('.qa-card');
        const next = !card.classList.contains('open');
        card.classList.toggle('open', next);
        btn.setAttribute('aria-expanded', String(next));
      });
    });
  }

  // ------------------------------------------------------------------------
  // 13. 3-STATE RECOVERY GATE (G = H x E x Q) WITH AUTO-REVOCATION
  // ------------------------------------------------------------------------
  const gateState = { H: 'pass', E: 'unk', Q: 'pass', approved: false, revoked: false };

  function updateGateUI() {
    const allPass = gateState.H === 'pass' && gateState.E === 'pass' && gateState.Q === 'pass';
    if (gateState.approved && !allPass) {
      gateState.approved = false;
      gateState.revoked = true;
    }
    const gVal = allPass ? 1 : 0;
    const eqB = document.getElementById('gateEqBadge');
    const banner = document.getElementById('gateBanner');
    const title = document.getElementById('gateStatusTitle');
    const msg = document.getElementById('gateStatusMsg');
    const btn = document.getElementById('approveGateBtn');

    btn.disabled = !allPass || gateState.approved;

    if (gateState.approved) {
      eqB.textContent = 'G = 1 (DISAHKAN PPK)';
      eqB.className = 'badge lime';
      banner.className = 'gate-banner approved';
      title.textContent = lang === 'id' ? 'TEMUAN SAH DITUTUP & DIARSIPKAN KE PASPOR' : 'FINDING OFFICIALLY CLOSED & ARCHIVED';
      msg.textContent = lang === 'id'
        ? 'Coba ubah salah satu indikator H/E/Q ke Gagal atau Belum untuk melihat pembatalan otomatis!'
        : 'Try degrading H, E, or Q to Fail or Unknown to observe automatic closure revocation!';
    } else if (gateState.revoked) {
      eqB.textContent = 'G = 0 (DIBATALKAN!)';
      eqB.className = 'badge warn';
      banner.className = 'gate-banner revoked';
      title.textContent = lang === 'id' ? 'PENGESAHAN SEBELUMNYA DIBATALKAN OTOMATIS!' : 'PREVIOUS CLOSURE AUTOMATICALLY REVOKED!';
      msg.textContent = lang === 'id'
        ? 'Perubahan bukti pascapengesahan memicu audit ulang wajib sebelum penutupan boleh dibuka kembali.'
        : 'Post-approval evidence degradation triggered mandatory re-audit before closure can reopen.';
    } else if (allPass) {
      eqB.textContent = 'G = 1 (SIAP DISAHKAN)';
      eqB.className = 'badge lime';
      banner.className = 'gate-banner';
      title.textContent = lang === 'id' ? 'SELURUH SYARAT H, E, Q LULUS — MENUNGGU PPK' : 'ALL H, E, Q GATES PASSED — AWAITING SIGN-OFF';
      msg.textContent = lang === 'id'
        ? 'Klik Sahkan Penutupan (PPK) untuk mengunci arsip pemulihan pada paspor aset.'
        : 'Click Approve Closure (PPK) to record verified recovery in the digital asset passport.';
    } else {
      eqB.textContent = 'G = 0 (TERKUNCI)';
      eqB.className = 'badge';
      banner.className = 'gate-banner';
      title.textContent = lang === 'id' ? 'TEMUAN BELUM DAPAT DITUTUP' : 'FINDING CANNOT BE CLOSED YET';
      msg.textContent = lang === 'id'
        ? 'Setel H, E, dan Q ke status Lulus untuk membuka kunci pengesahan PPK.'
        : 'Set H, E, and Q to Pass to unlock manager sign-off.';
    }
  }

  // ------------------------------------------------------------------------
  // 14. MINI RETRO CRT HYDRO-OSCILLOSCOPE
  // ------------------------------------------------------------------------
  (function initCRT() {
    const cv = document.getElementById('crtCanvas');
    if (!cv) return;
    const ctx = cv.getContext('2d');
    let phase = 0;
    function tick() {
      requestAnimationFrame(tick);
      phase += 0.08;
      const w = cv.width, h = cv.height;
      ctx.fillStyle = 'rgba(4, 10, 9, 0.28)';
      ctx.fillRect(0, 0, w, h);

      // Subtle CRT graticule
      ctx.strokeStyle = 'rgba(0, 240, 212, 0.12)';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(0, h / 2); ctx.lineTo(w, h / 2);
      ctx.moveTo(w / 2, 0); ctx.lineTo(w / 2, h);
      ctx.stroke();

      // Upstream inflow wave (Cyan)
      ctx.strokeStyle = '#00f0d4'; ctx.lineWidth = 1.6;
      ctx.beginPath();
      for (let x = 0; x < w; x++) {
        const y = h * 0.42 - Math.sin(x * 0.055 - phase) * 18 - Math.sin(x * 0.13 - phase * 1.4) * 5;
        x === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      }
      ctx.stroke();

      // Response wave (Lime for healthy, Vermilion flat for bypass, Amber sluggish for clog)
      const col = currentCrtMode === 'bypass' ? '#ff5c28' : currentCrtMode === 'clog' ? '#ffb020' : '#c8ff2e';
      ctx.strokeStyle = col; ctx.lineWidth = 2.0;
      ctx.beginPath();
      for (let x = 0; x < w; x++) {
        let y;
        if (currentCrtMode === 'bypass') {
          y = h * 0.72 - Math.sin(x * 0.055 - phase) * 4;
        } else if (currentCrtMode === 'clog') {
          y = h * 0.56 - Math.sin(x * 0.025 - phase * 0.45) * 22;
        } else {
          y = h * 0.58 - Math.sin(x * 0.055 - phase + 0.5) * 15;
        }
        x === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
      }
      ctx.stroke();
    }
    requestAnimationFrame(tick);
  })();

  // ------------------------------------------------------------------------
  // 15. SCROLL CHOREOGRAPHY (SONY WALKMAN / JEDA-RELAY STICKY TRACK)
  // ------------------------------------------------------------------------
  function onScroll() {
    const docH = document.documentElement.scrollHeight - window.innerHeight;
    const sc = Math.max(0, Math.min(1, window.scrollY / Math.max(1, docH)));
    document.getElementById('scrollBar').style.width = (sc * 100).toFixed(2) + '%';

    const track = document.getElementById('revealTrack');
    if (track) {
      const r = track.getBoundingClientRect();
      const span = Math.max(1, r.height - window.innerHeight);
      const prog = Math.max(0, Math.min(1, -r.top / span));
      document.getElementById('revFill').style.width = (prog * 100).toFixed(1) + '%';
      document.getElementById('revPct').textContent = String(Math.round(prog * 100)).padStart(3, '0') + '%';
      document.getElementById('revAngle').textContent = 'ORBIT ' + String(Math.round(prog * 360)).padStart(3, '0') + '°';

      const ribbon = document.getElementById('retroRibbon');
      if (ribbon) ribbon.style.setProperty('--ribbon-y', ((prog - 0.5) * -90).toFixed(1) + 'px');

      // Highlight words sequentially on scroll (Sony Walkman word illumination!)
      const words = document.querySelectorAll('#scrollLitHeadline .scroll-lit-word');
      words.forEach((wEl, i) => {
        const thresh = (i / Math.max(1, words.length)) * 0.85;
        wEl.classList.toggle('lit', prog >= thresh);
      });

      // Active beat card
      const beatIdx = Math.min(3, Math.floor(prog * 4));
      document.querySelectorAll('#beatList .beat-item').forEach((b, i) => b.classList.toggle('active', i === beatIdx));
      const stageNamesId = ['LAPIS 01 • TAMPAK UTUH', 'LAPIS 02 • KOTAK IP67 TERBUKA', 'LAPIS 03 • URAI PCB & ADC', 'LAPIS 04 • ANATOMI PENUH 100%'];
      const stageNamesEn = ['STAGE 01 • ASSEMBLED', 'STAGE 02 • IP67 LID LIFT', 'STAGE 03 • PCB & ADC SPLIT', 'STAGE 04 • FULL EXPLODE 100%'];
      document.getElementById('revStageName').textContent = (lang === 'id' ? stageNamesId : stageNamesEn)[beatIdx];

      // Drive sticky 3D model rotation & explode directly from scroll!
      if (scrollStudio) {
        scrollStudio.setExplode(prog);
        scrollStudio.setCamera(0.4 + prog * Math.PI * 2, 1.05 - prog * 0.22, 5.2 + prog * 1.1);
      }
    }
  }

  // ------------------------------------------------------------------------
  // 16. APPLY LANGUAGE & EVENT WIRING
  // ------------------------------------------------------------------------
  function applyLang() {
    const dict = I18N[lang];
    document.documentElement.lang = lang;
    document.querySelectorAll('[data-i18n]').forEach(el => {
      const k = el.getAttribute('data-i18n');
      if (dict[k]) el.textContent = dict[k];
    });
    document.getElementById('brushToggle').querySelector('span:last-child').textContent = brushActive ? dict.brushOn : dict.brushOff;
    document.getElementById('themeToggle').textContent = theme === 'dark' ? dict.themeDark : dict.themeLight;
    const autoBtn = document.getElementById('autoRotateBtn');
    if (autoBtn && mainStudio) autoBtn.textContent = mainStudio.state.autoRotate ? dict.autoRotOn : dict.autoRotOff;
    const voteBtn = document.getElementById('voteToggle');
    if (voteBtn) voteBtn.textContent = vote2of3 ? dict.voteOn : dict.voteOff;
    const isoBtn = document.getElementById('isoBwToggle');
    if (isoBtn) isoBtn.textContent = isoBwMode ? dict.isoBwOn : dict.isoBwOff;
    const bp = document.getElementById('bioPowerBtn');
    if (bp) bp.textContent = bioPower ? dict.bioPowOn : dict.bioPowOff;
    const bg = document.getElementById('bioGateBtn');
    if (bg) bg.textContent = bioGate ? dict.bioGateOn : dict.bioGateOff;
    const bf = document.getElementById('bioFlushBtn');
    if (bf) bf.textContent = bioFlush ? dict.bioFlushOn : dict.bioFlushOff;

    buildOdometerNav();
    initNothinText();
    initScrollLitHeadline();
    updateHeroText();
    renderPinsAndInspector(mainStudio ? mainStudio.state.selectedPin : 0);
    renderBode();
    renderAudit();
    renderSaturation();
    runPhysics();
    renderEconomics();
    updateGateUI();
    renderJuryQA();
    onScroll();
  }

  function wireEvents() {
    // Nav controls
    document.getElementById('brushToggle').addEventListener('click', function () {
      brushActive = !brushActive;
      document.body.classList.toggle('brush-off', !brushActive);
      this.classList.toggle('on', brushActive);
      this.setAttribute('aria-pressed', String(brushActive));
      this.querySelector('span:last-child').textContent = brushActive ? I18N[lang].brushOn : I18N[lang].brushOff;
    });

    document.getElementById('langToggle').addEventListener('click', () => {
      lang = lang === 'id' ? 'en' : 'id';
      applyLang();
    });

    document.getElementById('themeToggle').addEventListener('click', () => {
      theme = theme === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', theme);
      document.getElementById('themeToggle').textContent = theme === 'dark' ? I18N[lang].themeDark : I18N[lang].themeLight;
      renderBode(); renderAudit(); renderSaturation(); runPhysics(); renderEconomics();
    });

    document.getElementById('menuBtn').addEventListener('click', () => {
      document.getElementById('mobileDrawer').classList.toggle('open');
    });
    document.querySelectorAll('#mobileDrawer a').forEach(a => a.addEventListener('click', () => {
      document.getElementById('mobileDrawer').classList.remove('open');
    }));

    // Hero garden tabs
    document.querySelectorAll('[data-garden]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-garden]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentHeroCond = btn.getAttribute('data-garden');
        updateHeroText();
      });
    });

    // 4D CAD Studio controls
    document.getElementById('asmGarden').addEventListener('click', function () {
      this.classList.add('active'); document.getElementById('asmNode').classList.remove('active');
      if (mainStudio) mainStudio.setUnit('garden');
      renderPinsAndInspector(0);
    });
    document.getElementById('asmNode').addEventListener('click', function () {
      this.classList.add('active'); document.getElementById('asmGarden').classList.remove('active');
      if (mainStudio) mainStudio.setUnit('node');
      renderPinsAndInspector(0);
    });
    document.querySelectorAll('[data-render]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-render]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        if (mainStudio) mainStudio.setRenderMode(btn.getAttribute('data-render'));
      });
    });
    document.getElementById('autoRotateBtn').addEventListener('click', function () {
      if (!mainStudio) return;
      const next = !mainStudio.state.autoRotate;
      mainStudio.setAutoRotate(next);
      this.classList.toggle('active', next);
      this.textContent = next ? I18N[lang].autoRotOn : I18N[lang].autoRotOff;
    });
    document.getElementById('resetCamBtn').addEventListener('click', () => {
      if (mainStudio) mainStudio.resetCamera();
    });
    document.querySelectorAll('[data-campreset]').forEach(btn => {
      btn.addEventListener('click', () => {
        if (!mainStudio) return;
        mainStudio.setPreset(btn.getAttribute('data-campreset'));
        const autoBtn = document.getElementById('autoRotateBtn');
        if (autoBtn) { autoBtn.classList.remove('active'); autoBtn.textContent = I18N[lang].autoRotOff; }
      });
    });
    document.getElementById('explodeSlider').addEventListener('input', function () {
      document.getElementById('explodeOut').textContent = this.value + '%';
      if (mainStudio) mainStudio.setExplode(parseFloat(this.value) / 100);
    });
    document.getElementById('time4dSlider').addEventListener('input', function () {
      document.getElementById('time4dOut').textContent = this.value + (lang === 'id' ? ' mnt' : ' min');
      if (mainStudio) mainStudio.setTime(parseFloat(this.value));
    });
    document.getElementById('play4dBtn').addEventListener('click', function () {
      if (!mainStudio) return;
      const next = !mainStudio.state.playing4d;
      mainStudio.setPlaying4d(next);
      this.classList.toggle('active', next);
      this.textContent = next ? 'JEDA' : 'MAIN';
    });
    document.querySelectorAll('[data-cadfault]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-cadfault]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        if (mainStudio) mainStudio.setFault(btn.getAttribute('data-cadfault'));
      });
    });

    // Bode Plot controls + live mouse hover readout
    ['bodeEta', 'bodeK'].forEach(id => document.getElementById(id).addEventListener('input', renderBode));
    const bodeCv = document.getElementById('bodeCanvas');
    if (bodeCv) {
      bodeCv.addEventListener('pointermove', e => {
        const rect = bodeCv.getBoundingClientRect();
        const xL = 50, xR = rect.width - 16;
        const norm = (e.clientX - rect.left - xL) / Math.max(1, xR - xL);
        bodeHoverNorm = Math.max(0, Math.min(1, norm));
        renderBode();
      });
      bodeCv.addEventListener('pointerleave', () => { bodeHoverNorm = null; renderBode(); });
    }
    document.querySelectorAll('[data-bodepreset]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-bodepreset]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const p = btn.getAttribute('data-bodepreset');
        document.getElementById('bodeEta').value = (p === 'bypass' || p === 'both') ? '0.30' : '0.90';
        document.getElementById('bodeK').value = (p === 'clog' || p === 'both') ? '15' : '60';
        renderBode();
      });
    });
    const isoBtn = document.getElementById('isoBwToggle');
    if (isoBtn) {
      isoBtn.addEventListener('click', () => {
        isoBwMode = !isoBwMode;
        isoBtn.classList.toggle('active', isoBwMode);
        isoBtn.textContent = isoBwMode ? I18N[lang].isoBwOn : I18N[lang].isoBwOff;
        document.getElementById('isoBwPanel').style.display = isoBwMode ? 'block' : 'none';
        document.getElementById('flowInteractivePanel').style.display = isoBwMode ? 'none' : 'block';
      });
    }

    // Flowchart controls
    document.querySelectorAll('[data-flow]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-flow]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        renderFlow(btn.getAttribute('data-flow'));
      });
    });

    // Audit & Saturation controls
    document.querySelectorAll('[data-ds]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-ds]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentDs = btn.getAttribute('data-ds');
        renderAudit();
      });
    });
    ['satQ', 'satEta'].forEach(id => document.getElementById(id).addEventListener('input', renderSaturation));

    // Physics controls & Export
    ['pRain', 'pCatch', 'pArea', 'pEta', 'pK', 'pTheta'].forEach(id => {
      document.getElementById(id).addEventListener('input', runPhysics);
    });
    document.getElementById('exportCsvBtn').addEventListener('click', () => {
      if (!lastPhysicsRun) return;
      const lines = ['menit,tinggi_genangan_mm,fraksi_kelembapan,bypass_luapan_kumulatif_L'];
      lastPhysicsRun.series.forEach(s => lines.push(`${s.min},${s.h_mm.toFixed(3)},${s.w_frac.toFixed(4)},${s.cum_L.toFixed(3)}`));
      downloadFile('verigreen_hydrograph_180m.csv', lines.join('\n'), 'text/csv');
    });
    document.getElementById('exportJsonBtn').addEventListener('click', () => {
      if (!lastPhysicsRun) return;
      downloadFile('verigreen_hydrograph_180m.json', JSON.stringify(lastPhysicsRun, null, 2), 'application/json');
    });

    // Economics, TEA Envelope & Bio-Harvest Fail-Safe controls
    ['prevSlider', 'ratioSlider', 'discSlider'].forEach(id => document.getElementById(id).addEventListener('input', renderEconomics));
    ['teaCrehab', 'teaNprev'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.addEventListener('input', renderTeaEnvelope);
    });
    ['bioTurb', 'bioRain'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.addEventListener('input', renderBioHarvest);
    });
    const wireBioBtn = (id, getV, setV, kOn, kOff) => {
      const b = document.getElementById(id);
      if (!b) return;
      b.addEventListener('click', () => {
        const nxt = !getV();
        setV(nxt);
        b.classList.toggle('active', nxt);
        b.classList.toggle('danger', !nxt);
        b.textContent = nxt ? I18N[lang][kOn] : I18N[lang][kOff];
        renderBioHarvest();
      });
    };
    wireBioBtn('bioPowerBtn', () => bioPower, v => { bioPower = v; }, 'bioPowOn', 'bioPowOff');
    wireBioBtn('bioGateBtn', () => bioGate, v => { bioGate = v; }, 'bioGateOn', 'bioGateOff');
    wireBioBtn('bioFlushBtn', () => bioFlush, v => { bioFlush = v; }, 'bioFlushOn', 'bioFlushOff');
    document.getElementById('voteToggle').addEventListener('click', function () {
      vote2of3 = !vote2of3;
      this.classList.toggle('active', vote2of3);
      this.textContent = vote2of3 ? I18N[lang].voteOn : I18N[lang].voteOff;
      renderEconomics();
    });

    // 3-State Recovery Gate
    document.querySelectorAll('.gate-states').forEach(grp => {
      const k = grp.getAttribute('data-gate');
      grp.querySelectorAll('button').forEach(btn => {
        btn.addEventListener('click', () => {
          grp.querySelectorAll('button').forEach(b => b.className = '');
          const v = btn.getAttribute('data-val');
          btn.className = v === 'pass' ? 'st-pass' : v === 'fail' ? 'st-fail' : 'st-unk';
          gateState[k] = v;
          updateGateUI();
        });
      });
    });
    document.getElementById('approveGateBtn').addEventListener('click', () => {
      if (gateState.H === 'pass' && gateState.E === 'pass' && gateState.Q === 'pass') {
        gateState.approved = true;
        gateState.revoked = false;
        updateGateUI();
      }
    });

    // Mini CRT
    document.getElementById('crtToggleBtn').addEventListener('click', function () {
      const dock = document.getElementById('crtDock');
      if (window.innerWidth <= 720) {
        const opened = dock.classList.toggle('force-open');
        dock.classList.toggle('minimized', !opened);
        this.textContent = opened ? '−' : '+';
      } else {
        const min = dock.classList.toggle('minimized');
        this.textContent = min ? '+' : '−';
      }
    });
    document.querySelectorAll('[data-crt]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('[data-crt]').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentCrtMode = btn.getAttribute('data-crt');
      });
    });

    // Scroll & resize
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', () => { renderBode(); renderAudit(); renderSaturation(); runPhysics(); renderEconomics(); });
  }

  function downloadFile(name, content, mime) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([content], { type: mime }));
    a.download = name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }

  // Boot everything cleanly on DOMContentLoaded
  document.addEventListener('DOMContentLoaded', () => {
    if (window.innerWidth <= 720) {
      const dock = document.getElementById('crtDock');
      const btn = document.getElementById('crtToggleBtn');
      if (dock && btn) { dock.classList.add('minimized'); btn.textContent = '+'; }
    }
    init3D();
    wireEvents();
    renderFlow('bypass_sat');
    applyLang();
    // Algorithmic scramble on KPI counters after preloader
    setTimeout(() => {
      document.querySelectorAll('[data-scramble]').forEach(scrambleElement);
    }, 520);
  });
})();
