/* ==========================================================================
   VERIGREEN 4D CAD / BLENDER-STYLE 3D PROTOTYPE ENGINE (Three.js r128 Offline)
   Powers BOTH the Sticky Scroll Choreography Canvas AND the 4D CAD Studio
   ========================================================================== */
window.Verigreen3D = (function () {
  const UNIT_SPECS = {
    garden: [
      {
        id: '01', nameId: 'Saksi Aliran Hulu Bertudung', nameEn: 'Hooded Upstream Flow Witness',
        descId: 'Dipasang sebelum bukaan kanstin dengan tudung anti-hujan agar hanya merekam aliran limpasan pendekat dari jalan, bukan tetesan hujan langsung.',
        descEn: 'Mounted upstream of the curb cut under a rain hood so it logs approach street runoff rather than direct rainfall drops.',
        specs: [['Posisi', 'Hulu bukaan kanstin (-25 cm)'], ['Fungsi', 'Deteksi keberadaan aliran (u)'], ['Proteksi', 'Tudung polikarbonat + saringan'], ['Pagu Lab', 'Rp50.000 / kanal']],
        pos: [-2.45, 0.55, 0.10], exp: [-1.1, 0.9, 0.3]
      },
      {
        id: '02', nameId: 'Bukaan Kanstin & Forebay Sedimen', nameEn: 'Curb Inlet & Sediment Forebay',
        descId: 'Pintu masuk air berpelindung saringan kasar serta bak penangkap sedimen dengan tanda skala ukur pasif Lapis 1 (tanpa listrik).',
        descEn: 'Runoff intake with coarse screen and sediment trap forebay featuring passive Layer-1 depth gauge markings (zero power).',
        specs: [['Peran', 'Tangkap sedimen & ukur Lapis 1'], ['Mode Gagal', 'Bypass sampah/lanau (η turun)'], ['Tiket Kerja', 'Dinas PUPR'], ['Audit Visual', 'Skala mm + QR warga']],
        pos: [-1.35, 0.38, 0.0], exp: [-0.45, 0.65, 0.0]
      },
      {
        id: '03', nameId: 'Saksi Aliran Hilir Bertudung', nameEn: 'Hooded Downstream Flow Witness',
        descId: 'Mengamati aliran yang benar-benar berhasil melewati bukaan masuk. Rasio (v+0,5)/(u+0,5) mendeteksi bypass, diperkuat Ψₕ saat saturasi biner.',
        descEn: 'Monitors water successfully crossing the inlet throat. Ratio (v+0.5)/(u+0.5) flags bypass, backed by Ψₕ under binary saturation.',
        specs: [['Posisi', 'Hilir apron masuk (+30 cm)'], ['Fungsi', 'Konfirmasi aliran masuk (v)'], ['Celah Kritis', 'Saturasi Q>2000 L/j → M4a Ψₕ'], ['Pagu Lab', 'Rp50.000 / kanal']],
        pos: [-0.55, 0.45, 0.15], exp: [-0.15, 0.95, 0.35]
      },
      {
        id: '04', nameId: 'Sumur Pelampung & Sensor Laser VL53L1X', nameEn: 'Float Stilling Well & VL53L1X ToF',
        descId: 'Pipa penenang berlubang meredam riak permukaan; sensor laser VL53L1X mengukur tinggi genangan & puncak Ψₕ dengan presisi ±2 mm.',
        descEn: 'Perforated stilling well dampens ripples; VL53L1X laser ToF measures ponding depth and peak yield Ψₕ to ±2 mm.',
        specs: [['Antarmuka', 'I²C 0x29 (3,3 V logic)'], ['Akurasi', '±2 mm (target pelampung)'], ['Peran M4a', 'Ukur h_peak untuk indeks Ψₕ'], ['Pagu Lab', 'Rp150.000 / unit']],
        pos: [0.55, 0.72, -0.25], exp: [0.25, 1.35, -0.3]
      },
      {
        id: '05', nameId: 'Vegetasi Lokal Adaptif Basah-Kering', nameEn: 'Wet-Dry Tolerant Native Flora',
        descId: 'Komponen utama Nature-Based Solution: akar menstabilkan struktur pori tanah, menekan erosi, dan menjadi objek audit ekologi 6-dimensi.',
        descEn: 'Core Nature-Based Solution layer: root systems sustain soil macropores, curb erosion, and anchor the 6-dimension ecological audit.',
        specs: [['Peran NBS', 'Makropori akar & habitat lokal'], ['Verifikasi', 'Foto titik tetap & kuadrat'], ['Gerbang E', 'Wajib Lulus sebelum tutup temuan'], ['Tiket Kerja', 'Dinas Lingkungan Hidup (DLH)']],
        pos: [0.15, 1.25, 0.45], exp: [0.10, 1.85, 0.55]
      },
      {
        id: '06', nameId: 'Media Berpori & 2× Probe Kelembapan', nameEn: 'Porous Media & Dual Moisture Probes',
        descId: 'Lapisan pasir-kompos-tanah berpori dipantau probe kapasitif kedalaman 15 & 35 cm lewat ADS1115 untuk membedakan media basah alami vs tersumbat.',
        descEn: 'Engineered bioretention soil monitored at 15 & 35 cm via capacitive probes + ADS1115 to distinguish antecedent wetness from clogging.',
        specs: [['Kedalaman', '15 cm & 35 cm (ADS1115 0x48)'], ['Tampungan', 'W_maks = 1.400 L (model 10 m²)'], ['Ambang M2+', 'Kering vs basah (batas θ₀=0,5)'], ['Pagu Lab', 'Rp60.000 (2 probe)']],
        pos: [0.25, -0.22, 0.25], exp: [0.0, -0.55, 0.25]
      },
      {
        id: '07', nameId: 'Kerikil Drainase, Penguras & Katup Bio-Harvest', nameEn: 'Gravel Base, Underdrain & Bio-Harvest Valve',
        descId: 'Zona resapan bawah berpori besar dengan penguras bersensor kekeruhan & katup fail-safe menuju tandon non-minum 2.000 L (pipa ungu, ~40,5 m³/th).',
        descEn: 'High-void gravel sub-base with turbidity-gated underdrain & fail-safe diverter feeding the 2,000 L purple-pipe non-potable tank (~40.5 m³/yr).',
        specs: [['Tebal', '25–30 cm batu pecah tercuci'], ['Katup', 'Fail-safe NC (daya padam → drain)'], ['Panen', '~40,5 m³/th (Permenkes 2/2023)'], ['Pipa', 'Kode ungu (0 cross-connection)']],
        pos: [0.30, -0.82, -0.10], exp: [0.0, -1.35, 0.0]
      },
      {
        id: '08', nameId: 'Tiang Split-Head IP67 (Freeboard ≥ 30 cm)', nameEn: 'IP67 Split-Head Mast (≥ 30 cm Freeboard)',
        descId: 'Menempatkan ESP32, SD logger, dan baterai LiFePO4 sepenuhnya di luar zona genangan dengan konektor cepat siap rotasi antar-aset.',
        descEn: 'Elevates ESP32, microSD backup, and LiFePO4 pack well above maximum ponding with quick-disconnect plugs for rotational deployment.',
        specs: [['Ketinggian', 'Freeboard ≥ 30 cm di atas bibir'], ['Enclosure', 'Polikarbonat IP67 + gasket'], ['Daya', 'LiFePO4 3,2 V + mode deep-sleep'], ['Total Lab', 'Rp2.600.000 (2 unit + kit)']],
        pos: [2.15, 1.52, -0.35], exp: [0.95, 1.45, -0.45]
      }
    ],
    node: [
      {
        id: '01', nameId: 'Tutup Polikarbonat IP67 & Gasket Silikon', nameEn: 'IP67 Polycarbonate Lid & Silicone Gasket',
        descId: 'Pelindung kedap debu dan semprotan air hujan tropis dengan jendela inspeksi LED status untuk audit visual cepat.',
        descEn: 'Weatherproof dust/water-tight lid with status LED viewport for rapid field visual checks.',
        specs: [['Rating', 'IP67 luar ruang'], ['Material', 'Polikarbonat UV-stabil'], ['Segel', 'O-ring silikon 3 mm'], ['Pemasangan', '4 sekrup stainless M4']],
        pos: [0, 1.12, 0], exp: [0, 1.9, 0]
      },
      {
        id: '02', nameId: 'Mikrokontroler ESP32-WROOM-32', nameEn: 'ESP32-WROOM-32 Controller',
        descId: 'Otak pemrosesan tepi (edge): menjalankan validasi data, deteksi saturasi M4a (Ψₕ), penyimpanan lokal, dan transmisi Wi-Fi/LoRa berkala.',
        descEn: 'Edge compute unit executing validity gating, M4a Ψₕ saturation logic, SD buffering, and burst telemetry upload.',
        specs: [['Tegangan', '3,3 V DC logika'], ['Bus I²C', 'GPIO21 (SDA) & GPIO22 (SCL)'], ['Mode Hemat', 'Deep-sleep antarhujan'], ['Pagu Lab', 'Rp80.000 / unit']],
        pos: [-0.55, 0.35, 0.20], exp: [-0.85, 0.85, 0.35]
      },
      {
        id: '03', nameId: 'ADC Presisi 16-Bit ADS1115', nameEn: 'ADS1115 16-Bit Precision ADC',
        descId: 'Mengonversi sinyal analog dua probe kelembapan kapasitif serta sensor saksi aliran tanpa derau ADC internal mikrokontroler.',
        descEn: 'Digitizes dual capacitive moisture probes and flow witness channels cleanly without MCU ADC nonlinearity.',
        specs: [['Resolusi', '16-bit diferensial / 4 kanal'], ['Alamat I²C', '0x48 (shared bus)'], ['Laju Sampel', '860 SPS maks'], ['Pagu Lab', 'Rp40.000 / unit']],
        pos: [0.62, 0.34, 0.25], exp: [0.95, 0.80, 0.40]
      },
      {
        id: '04', nameId: 'Modul Pencatat microSD Cadangan', nameEn: 'Backup microSD Data Logger',
        descId: 'Menjamin nol kehilangan data hujan ketika jaringan seluler/Wi-Fi kampus terganggu, lengkap penanda waktu RTC.',
        descEn: 'Guarantees zero storm data loss during Wi-Fi/cellular dropouts with timestamped local logs.',
        specs: [['Antarmuka', 'SPI 3,3 V'], ['Format Log', 'CSV/JSON bertanda waktu'], ['Kapasitas', 'Hingga > 5 tahun rekaman'], ['Keandalan', 'Syarat wajib indikator Q']],
        pos: [0.58, 0.30, -0.45], exp: [0.90, 0.65, -0.75]
      },
      {
        id: '05', nameId: 'Baterai LiFePO4 3,2 V & Manajemen Daya', nameEn: 'LiFePO4 3.2V Cell & Power Stage',
        descId: 'Kimia baterai aman panas tropis dengan siklus pengisian panjang untuk operasi otonom berminggu-minggu.',
        descEn: 'Thermally stable tropical-safe battery chemistry engineered for multi-week autonomous storm monitoring.',
        specs: [['Tegangan', '3,2 V nominal (stabil)'], ['Keamanan', 'Tahan suhu ruang tropis'], ['Regulasi', 'LDO ultra-low quiescent'], ['Pagu Paket', 'Bagian kit daya Rp470.000']],
        pos: [-0.45, -0.25, -0.35], exp: [-0.75, -0.65, -0.65]
      },
      {
        id: '06', nameId: 'Kepala Sensor VL53L1X & Bus Kabel Lapangan', nameEn: 'VL53L1X Sensor Head & Field Harness',
        descId: 'Unit optik laser ToF 940 nm terhubung lewat kabel berpelindung untuk ditempatkan di puncak sumur pelampung.',
        descEn: '940 nm Time-of-Flight optical ranging module mounted via shielded harness atop the float stilling well.',
        specs: [['Rentang', '40 – 4.000 mm'], ['Alamat I²C', '0x29'], ['Kalibrasi', 'Mistar laboratorium'], ['Pagu Lab', 'Rp150.000 / unit']],
        pos: [0.0, -0.68, 0.72], exp: [0.0, -1.25, 1.10]
      },
      {
        id: '07', nameId: 'Konektor Cepat Kedap Air IP67 (4-Port)', nameEn: 'IP67 Quick-Disconnect Bulkhead Plugs',
        descId: 'Memungkinkan satu node portabel dilepas-pasang dalam < 5 menit untuk rotasi audit lintas taman dalam klaster 10 aset.',
        descEn: 'Enables < 5-minute tool-free swap so one rotational node can audit multiple rain gardens across a 10-asset cluster.',
        specs: [['Jumlah', '4 port (Hulu, Hilir, ToF, Lembap)'], ['Mekanisme', 'Bayonet kedap air IP67'], ['Manfaat LCC', 'Hemat belanja perangkat 80%'], ['Pemeliharaan', 'Ganti sensor aus tanpa solder']],
        pos: [0.0, -0.42, -0.82], exp: [0.0, -0.85, -1.35]
      },
      {
        id: '08', nameId: 'Sasis Dasar Anodized & Standoff Kuningan', nameEn: 'Anodized Baseplate & Brass Standoffs',
        descId: 'Rangka aluminium penopang PCB tahan korosi dengan 4 standoff kuningan dan klem tiang freeboard ≥ 30 cm.',
        descEn: 'Corrosion-resistant aluminum chassis with machined brass PCB standoffs and ≥ 30 cm freeboard mast clamp.',
        specs: [['Material', 'Aluminium anodized + kuningan'], ['Tinggi Tiang', 'Freeboard ≥ 30 cm'], ['Isolasi', 'Terpisah penuh dari air hujan'], ['Status', 'Desain konseptual lab']],
        pos: [0.0, -0.85, 0.0], exp: [0.0, -1.55, 0.0]
      }
    ]
  };

  function makeEnvTexture(THREE, renderer) {
    try {
      const pmrem = new THREE.PMREMGenerator(renderer);
      const envScene = new THREE.Scene();
      const g = new THREE.SphereGeometry(20, 16, 12);
      const m = new THREE.MeshBasicMaterial({ color: 0x101c26, side: THREE.BackSide });
      envScene.add(new THREE.Mesh(g, m));
      const p1 = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), new THREE.MeshBasicMaterial({ color: 0x00f0d4, side: THREE.DoubleSide }));
      p1.position.set(8, 8, 6); p1.lookAt(0, 0, 0); envScene.add(p1);
      const p2 = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), new THREE.MeshBasicMaterial({ color: 0xc8ff2e, side: THREE.DoubleSide }));
      p2.position.set(-9, 6, -4); p2.lookAt(0, 0, 0); envScene.add(p2);
      const p3 = new THREE.Mesh(new THREE.PlaneGeometry(8, 8), new THREE.MeshBasicMaterial({ color: 0xff5c28, side: THREE.DoubleSide }));
      p3.position.set(0, -8, 8); p3.lookAt(0, 0, 0); envScene.add(p3);
      const rt = pmrem.fromScene(envScene);
      pmrem.dispose();
      return rt.texture;
    } catch (_) { return null; }
  }

  function addCadEdges(THREE, group, colorHex) {
    const edgeLines = [];
    group.traverse(obj => {
      if (obj.isMesh && obj.geometry && !obj.userData.noEdge) {
        const eg = new THREE.EdgesGeometry(obj.geometry, 24);
        const em = new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: 0.0 });
        const line = new THREE.LineSegments(eg, em);
        obj.add(line);
        edgeLines.push(line);
      }
    });
    return edgeLines;
  }

  function buildGardenAssembly(THREE) {
    const root = new THREE.Group();
    const parts = [];
    const register = (meshOrGroup, idx) => {
      const spec = UNIT_SPECS.garden[idx];
      meshOrGroup.userData.basePos = meshOrGroup.position.clone();
      meshOrGroup.userData.expVec = new THREE.Vector3(spec.exp[0], spec.exp[1], spec.exp[2]);
      meshOrGroup.userData.partIdx = idx;
      parts.push(meshOrGroup);
      root.add(meshOrGroup);
      return meshOrGroup;
    };

    // 07: Gravel base + perforated underdrain pipe
    const gGravel = new THREE.Group();
    const gravel = new THREE.Mesh(
      new THREE.BoxGeometry(4.2, 0.52, 2.5),
      new THREE.MeshStandardMaterial({ color: 0x3b444f, roughness: 0.92, metalness: 0.08 })
    );
    gravel.position.set(0.25, -0.82, 0);
    gGravel.add(gravel);
    const pipe = new THREE.Mesh(
      new THREE.CylinderGeometry(0.13, 0.13, 4.4, 18),
      new THREE.MeshStandardMaterial({ color: 0x00b4a2, roughness: 0.35, metalness: 0.35 })
    );
    pipe.rotation.z = Math.PI / 2;
    pipe.position.set(0.25, -0.82, 0.45);
    gGravel.add(pipe);
    // Bio-Harvest purple non-potable outlet branch + motorized fail-safe valve housing
    const purplePipe = new THREE.Mesh(
      new THREE.CylinderGeometry(0.095, 0.095, 1.35, 14),
      new THREE.MeshStandardMaterial({ color: 0x8b5cf6, emissive: 0x2a145c, roughness: 0.3, metalness: 0.4 })
    );
    purplePipe.rotation.z = Math.PI / 2;
    purplePipe.position.set(2.55, -0.82, 0.45);
    gGravel.add(purplePipe);
    const valveBody = new THREE.Mesh(
      new THREE.BoxGeometry(0.32, 0.30, 0.30),
      new THREE.MeshStandardMaterial({ color: 0x1a222d, roughness: 0.35, metalness: 0.65 })
    );
    valveBody.position.set(2.38, -0.82, 0.45);
    gGravel.add(valveBody);
    const valveLedMat = new THREE.MeshStandardMaterial({ color: 0x8b5cf6, emissive: 0x8b5cf6, emissiveIntensity: 0.9 });
    const valveLed = new THREE.Mesh(new THREE.SphereGeometry(0.065, 10, 10), valveLedMat);
    valveLed.position.set(2.38, -0.62, 0.45);
    gGravel.add(valveLed);
    gGravel.userData.valveLedMat = valveLedMat;
    register(gGravel, 6);

    // 06: Porous Bioretention Media + Dual Moisture Probes
    const gMedia = new THREE.Group();
    const mediaMat = new THREE.MeshStandardMaterial({ color: 0x5c422c, roughness: 0.88, metalness: 0.04 });
    const media = new THREE.Mesh(new THREE.BoxGeometry(4.2, 0.68, 2.5), mediaMat);
    media.position.set(0.25, -0.22, 0);
    gMedia.add(media);
    // Two capacitive moisture probes (15 cm & 35 cm)
    [0.25, 0.65].forEach((zOff, i) => {
      const pr = new THREE.Mesh(
        new THREE.BoxGeometry(0.08, i === 0 ? 0.38 : 0.62, 0.16),
        new THREE.MeshStandardMaterial({ color: 0xc8ff2e, emissive: 0x223300, roughness: 0.35, metalness: 0.5 })
      );
      pr.position.set(0.85 + i * 0.35, i === 0 ? -0.05 : -0.18, zOff);
      gMedia.add(pr);
    });
    gMedia.userData.mediaMat = mediaMat;
    register(gMedia, 5);

    // 02: Concrete Curb Apron + Forebay Sediment Trap + Passive Layer-1 Scale
    const gInlet = new THREE.Group();
    const road = new THREE.Mesh(
      new THREE.BoxGeometry(1.5, 0.44, 2.5),
      new THREE.MeshStandardMaterial({ color: 0x2a313a, roughness: 0.82, metalness: 0.12 })
    );
    road.position.set(-2.4, 0.20, 0);
    gInlet.add(road);
    // Curb walls flanking the opening
    [-0.95, 0.95].forEach(z => {
      const curb = new THREE.Mesh(
        new THREE.BoxGeometry(0.32, 0.55, 0.62),
        new THREE.MeshStandardMaterial({ color: 0x7a858e, roughness: 0.72, metalness: 0.1 })
      );
      curb.position.set(-1.72, 0.42, z);
      gInlet.add(curb);
    });
    // Forebay basin apron + passive sediment scale pole
    const forebay = new THREE.Mesh(
      new THREE.BoxGeometry(0.95, 0.12, 1.35),
      new THREE.MeshStandardMaterial({ color: 0x56626c, roughness: 0.78 })
    );
    forebay.position.set(-1.18, 0.16, 0);
    gInlet.add(forebay);
    const sedMesh = new THREE.Mesh(
      new THREE.BoxGeometry(0.42, 0.24, 0.95),
      new THREE.MeshStandardMaterial({ color: 0xb85828, roughness: 0.95 })
    );
    sedMesh.position.set(-1.58, 0.28, 0);
    sedMesh.visible = false;
    gInlet.add(sedMesh);
    gInlet.userData.sedMesh = sedMesh;
    // Passive Layer 1 scale post
    const scalePost = new THREE.Mesh(
      new THREE.CylinderGeometry(0.035, 0.035, 0.55, 10),
      new THREE.MeshStandardMaterial({ color: 0xffb020, roughness: 0.4 })
    );
    scalePost.position.set(-1.05, 0.44, -0.58);
    gInlet.add(scalePost);
    register(gInlet, 1);

    // 01: Hooded Upstream Flow Witness
    const gUp = new THREE.Group();
    const hood1 = new THREE.Mesh(
      new THREE.CylinderGeometry(0.18, 0.22, 0.26, 14, 1, false, 0, Math.PI),
      new THREE.MeshStandardMaterial({ color: 0x1d2935, roughness: 0.3, metalness: 0.65, side: THREE.DoubleSide })
    );
    hood1.rotation.z = Math.PI / 2;
    hood1.position.set(-2.35, 0.54, 0.10);
    gUp.add(hood1);
    const led1Mat = new THREE.MeshStandardMaterial({ color: 0x00f0d4, emissive: 0x00f0d4, emissiveIntensity: 0.9 });
    const led1 = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 12), led1Mat);
    led1.position.set(-2.35, 0.66, 0.10);
    gUp.add(led1);
    gUp.userData.ledMat = led1Mat;
    register(gUp, 0);

    // 03: Hooded Downstream Flow Witness
    const gDn = new THREE.Group();
    const hood2 = new THREE.Mesh(
      new THREE.CylinderGeometry(0.18, 0.22, 0.26, 14, 1, false, 0, Math.PI),
      new THREE.MeshStandardMaterial({ color: 0x1d2935, roughness: 0.3, metalness: 0.65, side: THREE.DoubleSide })
    );
    hood2.rotation.z = Math.PI / 2;
    hood2.position.set(-0.62, 0.36, 0.15);
    gDn.add(hood2);
    const led2Mat = new THREE.MeshStandardMaterial({ color: 0x00f0d4, emissive: 0x00f0d4, emissiveIntensity: 0.9 });
    const led2 = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 12), led2Mat);
    led2.position.set(-0.62, 0.49, 0.15);
    gDn.add(led2);
    gDn.userData.ledMat = led2Mat;
    register(gDn, 2);

    // 04: Float Stilling Well + VL53L1X Laser Beam
    const gWell = new THREE.Group();
    const wellTube = new THREE.Mesh(
      new THREE.CylinderGeometry(0.18, 0.18, 1.05, 18),
      new THREE.MeshStandardMaterial({ color: 0x8ad8d0, transparent: true, opacity: 0.36, roughness: 0.15, metalness: 0.1 })
    );
    wellTube.position.set(0.55, 0.58, -0.35);
    gWell.add(wellTube);
    const wellCap = new THREE.Mesh(
      new THREE.CylinderGeometry(0.22, 0.22, 0.12, 18),
      new THREE.MeshStandardMaterial({ color: 0x16202a, roughness: 0.35, metalness: 0.7 })
    );
    wellCap.position.set(0.55, 1.12, -0.35);
    gWell.add(wellCap);
    const floatDisc = new THREE.Mesh(
      new THREE.CylinderGeometry(0.13, 0.13, 0.08, 16),
      new THREE.MeshStandardMaterial({ color: 0xff5c28, roughness: 0.35 })
    );
    floatDisc.position.set(0.55, 0.22, -0.35);
    gWell.add(floatDisc);
    const laser = new THREE.Mesh(
      new THREE.CylinderGeometry(0.015, 0.015, 0.85, 8),
      new THREE.MeshBasicMaterial({ color: 0xc8ff2e, transparent: true, opacity: 0.85 })
    );
    laser.position.set(0.55, 0.68, -0.35);
    laser.userData.noEdge = true;
    gWell.add(laser);
    gWell.userData.floatDisc = floatDisc;
    gWell.userData.laser = laser;
    register(gWell, 3);

    // 05: Native Flora Canopy + Root Clusters (NBS core)
    const gFlora = new THREE.Group();
    const leafMat1 = new THREE.MeshStandardMaterial({ color: 0x2ba866, roughness: 0.65, metalness: 0.05 });
    const leafMat2 = new THREE.MeshStandardMaterial({ color: 0x6fd943, roughness: 0.58, metalness: 0.06 });
    [[-0.1, 0.55], [0.45, 0.65], [1.15, 0.35], [1.35, -0.45], [-0.25, -0.65]].forEach(([x, z], idx) => {
      const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.05, 0.65, 8), new THREE.MeshStandardMaterial({ color: 0x4b6e35, roughness: 0.8 }));
      stem.position.set(x, 0.45, z);
      gFlora.add(stem);
      const crown = new THREE.Mesh(new THREE.DodecahedronGeometry(0.28 + (idx % 2) * 0.08, 1), idx % 2 ? leafMat2 : leafMat1);
      crown.position.set(x, 0.85 + (idx % 2) * 0.12, z);
      crown.scale.set(1.1, 0.85, 1.1);
      gFlora.add(crown);
    });
    register(gFlora, 4);

    // 08: Split-Head IP67 Mast (Freeboard >= 30 cm) + Enclosure + Solar Cap
    const gMast = new THREE.Group();
    const mastPole = new THREE.Mesh(
      new THREE.CylinderGeometry(0.06, 0.07, 1.85, 14),
      new THREE.MeshStandardMaterial({ color: 0x8ea0ab, roughness: 0.28, metalness: 0.85 })
    );
    mastPole.position.set(2.15, 0.72, -0.35);
    gMast.add(mastPole);
    const boxBody = new THREE.Mesh(
      new THREE.BoxGeometry(0.76, 0.54, 0.54),
      new THREE.MeshStandardMaterial({ color: 0x151e28, roughness: 0.35, metalness: 0.55 })
    );
    boxBody.position.set(2.15, 1.56, -0.35);
    gMast.add(boxBody);
    const gasket = new THREE.Mesh(
      new THREE.BoxGeometry(0.78, 0.05, 0.56),
      new THREE.MeshStandardMaterial({ color: 0xc8ff2e, emissive: 0x354d00, roughness: 0.35 })
    );
    gMast.add(gasket);
    gasket.position.set(2.15, 1.82, -0.35);
    const solar = new THREE.Mesh(
      new THREE.BoxGeometry(0.84, 0.04, 0.62),
      new THREE.MeshStandardMaterial({ color: 0x13284a, roughness: 0.18, metalness: 0.72 })
    );
    solar.position.set(2.15, 1.92, -0.35);
    solar.rotation.z = -0.18;
    gMast.add(solar);
    register(gMast, 7);

    // Dynamic 4D Ponding Water Mesh + Bypass Runoff Stream + Rain Particles
    const pondMat = new THREE.MeshStandardMaterial({
      color: 0x00d9c0, transparent: true, opacity: 0.52, roughness: 0.12, metalness: 0.15
    });
    const pondMesh = new THREE.Mesh(new THREE.BoxGeometry(3.55, 0.52, 2.32), pondMat);
    pondMesh.position.set(0.45, 0.20, 0);
    pondMesh.scale.y = 0.02;
    pondMesh.userData.noEdge = true;
    root.add(pondMesh);

    const bypassMat = new THREE.MeshStandardMaterial({
      color: 0xff5c28, emissive: 0x802008, transparent: true, opacity: 0.75, roughness: 0.2
    });
    const bypassStream = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.07, 2.75), bypassMat);
    bypassStream.position.set(-2.15, 0.46, 0.05);
    bypassStream.visible = false;
    bypassStream.userData.noEdge = true;
    root.add(bypassStream);

    // Rain particle system (180 crisp drops)
    const dropCount = 180;
    const dropPos = new Float32Array(dropCount * 3);
    for (let i = 0; i < dropCount; i++) {
      dropPos[i * 3] = (Math.random() - 0.5) * 6.2;
      dropPos[i * 3 + 1] = 0.6 + Math.random() * 2.8;
      dropPos[i * 3 + 2] = (Math.random() - 0.5) * 3.0;
    }
    const rainGeo = new THREE.BufferGeometry();
    rainGeo.setAttribute('position', new THREE.BufferAttribute(dropPos, 3));
    const rainPts = new THREE.Points(
      rainGeo,
      new THREE.PointsMaterial({ color: 0x00f0d4, size: 0.065, transparent: true, opacity: 0.72 })
    );
    rainPts.userData.noEdge = true;
    root.add(rainPts);

    const edges = addCadEdges(THREE, root, 0x00f0d4);
    return {
      root, parts, edges, pondMesh, bypassStream, rainPts,
      sedMesh, led1Mat, led2Mat, mediaMat, floatDisc, laser
    };
  }

  function buildNodeAssembly(THREE) {
    const root = new THREE.Group();
    const parts = [];
    const register = (obj, idx) => {
      const spec = UNIT_SPECS.node[idx];
      obj.userData.basePos = obj.position.clone();
      obj.userData.expVec = new THREE.Vector3(spec.exp[0], spec.exp[1], spec.exp[2]);
      obj.userData.partIdx = idx;
      parts.push(obj);
      root.add(obj);
      return obj;
    };

    // 08: Anodized Base Chassis + 4 Brass Standoffs
    const gBase = new THREE.Group();
    const basePlate = new THREE.Mesh(
      new THREE.BoxGeometry(2.6, 0.24, 2.0),
      new THREE.MeshStandardMaterial({ color: 0x1a232e, roughness: 0.35, metalness: 0.78 })
    );
    basePlate.position.set(0, -0.82, 0);
    gBase.add(basePlate);
    const brassMat = new THREE.MeshStandardMaterial({ color: 0xd4a438, roughness: 0.24, metalness: 0.92 });
    [[-1.0, -0.75], [1.0, -0.75], [-1.0, 0.75], [1.0, 0.75]].forEach(([x, z]) => {
      const st = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.72, 12), brassMat);
      st.position.set(x, -0.35, z);
      gBase.add(st);
    });
    register(gBase, 7);

    // 07: 4 IP67 Quick-Disconnect Aviation Bulkhead Plugs
    const gPlugs = new THREE.Group();
    [-0.75, -0.25, 0.25, 0.75].forEach((x, idx) => {
      const p = new THREE.Mesh(
        new THREE.CylinderGeometry(0.11, 0.11, 0.36, 16),
        new THREE.MeshStandardMaterial({ color: idx < 2 ? 0x00f0d4 : 0xc8ff2e, roughness: 0.28, metalness: 0.72 })
      );
      p.rotation.x = Math.PI / 2;
      p.position.set(x, -0.45, -1.06);
      gPlugs.add(p);
    });
    register(gPlugs, 6);

    // 06: VL53L1X Optical ToF Sensor Head
    const gTof = new THREE.Group();
    const tofPcb = new THREE.Mesh(
      new THREE.BoxGeometry(0.66, 0.08, 0.46),
      new THREE.MeshStandardMaterial({ color: 0x5c27b8, roughness: 0.4, metalness: 0.35 })
    );
    tofPcb.position.set(0, -0.66, 0.82);
    gTof.add(tofPcb);
    const lens = new THREE.Mesh(
      new THREE.BoxGeometry(0.24, 0.10, 0.16),
      new THREE.MeshStandardMaterial({ color: 0x0a0d12, roughness: 0.1, metalness: 0.9 })
    );
    lens.position.set(0, -0.60, 0.82);
    gTof.add(lens);
    register(gTof, 5);

    // 05: LiFePO4 3.2V Battery Pack
    const gBat = new THREE.Group();
    const cell = new THREE.Mesh(
      new THREE.CylinderGeometry(0.26, 0.26, 1.25, 20),
      new THREE.MeshStandardMaterial({ color: 0x0e7c7b, roughness: 0.32, metalness: 0.45 })
    );
    cell.rotation.z = Math.PI / 2;
    cell.position.set(-0.42, -0.24, -0.35);
    gBat.add(cell);
    register(gBat, 4);

    // 04: microSD Logger Module
    const gSd = new THREE.Group();
    const sdBoard = new THREE.Mesh(
      new THREE.BoxGeometry(0.64, 0.10, 0.56),
      new THREE.MeshStandardMaterial({ color: 0x17457a, roughness: 0.42, metalness: 0.35 })
    );
    sdBoard.position.set(0.62, 0.24, -0.46);
    gSd.add(sdBoard);
    const sdSlot = new THREE.Mesh(
      new THREE.BoxGeometry(0.42, 0.12, 0.36),
      new THREE.MeshStandardMaterial({ color: 0xbac7d1, roughness: 0.22, metalness: 0.9 })
    );
    sdSlot.position.set(0.62, 0.33, -0.46);
    gSd.add(sdSlot);
    register(gSd, 3);

    // 03: ADS1115 16-bit ADC Module
    const gAdc = new THREE.Group();
    const adcPcb = new THREE.Mesh(
      new THREE.BoxGeometry(0.62, 0.08, 0.48),
      new THREE.MeshStandardMaterial({ color: 0x105d8c, roughness: 0.38, metalness: 0.35 })
    );
    adcPcb.position.set(0.65, 0.32, 0.28);
    gAdc.add(adcPcb);
    const chip = new THREE.Mesh(
      new THREE.BoxGeometry(0.22, 0.08, 0.22),
      new THREE.MeshStandardMaterial({ color: 0x11151a, roughness: 0.25, metalness: 0.5 })
    );
    chip.position.set(0.65, 0.38, 0.28);
    gAdc.add(chip);
    register(gAdc, 2);

    // 02: ESP32-WROOM-32 DevKit
    const gEsp = new THREE.Group();
    const espPcb = new THREE.Mesh(
      new THREE.BoxGeometry(1.18, 0.09, 0.68),
      new THREE.MeshStandardMaterial({ color: 0x0f2e24, roughness: 0.45, metalness: 0.28 })
    );
    espPcb.position.set(-0.48, 0.34, 0.22);
    gEsp.add(espPcb);
    const rfShield = new THREE.Mesh(
      new THREE.BoxGeometry(0.46, 0.12, 0.44),
      new THREE.MeshStandardMaterial({ color: 0xcbd5dc, roughness: 0.2, metalness: 0.95 })
    );
    rfShield.position.set(-0.70, 0.44, 0.22);
    gEsp.add(rfShield);
    const statusLed = new THREE.Mesh(
      new THREE.SphereGeometry(0.05, 10, 10),
      new THREE.MeshStandardMaterial({ color: 0xc8ff2e, emissive: 0xc8ff2e, emissiveIntensity: 1.2 })
    );
    statusLed.position.set(-0.08, 0.44, 0.36);
    gEsp.add(statusLed);
    register(gEsp, 1);

    // 01: Translucent IP67 Polycarbonate Lid + Neon Lime Silicone Gasket
    const gLid = new THREE.Group();
    const lid = new THREE.Mesh(
      new THREE.BoxGeometry(2.68, 0.22, 2.08),
      new THREE.MeshStandardMaterial({ color: 0xaad8e6, transparent: true, opacity: 0.34, roughness: 0.14, metalness: 0.2 })
    );
    lid.position.set(0, 1.08, 0);
    gLid.add(lid);
    const seal = new THREE.Mesh(
      new THREE.BoxGeometry(2.58, 0.07, 1.98),
      new THREE.MeshStandardMaterial({ color: 0xc8ff2e, emissive: 0x3b5200, roughness: 0.4 })
    );
    seal.position.set(0, 0.94, 0);
    gLid.add(seal);
    register(gLid, 0);

    // Subtle vertical CAD assembly guide rails (visible during explode)
    const railMat = new THREE.LineBasicMaterial({ color: 0xc8ff2e, transparent: true, opacity: 0 });
    const rails = new THREE.Group();
    [[-1.0, -0.75], [1.0, -0.75], [-1.0, 0.75], [1.0, 0.75]].forEach(([x, z]) => {
      const geo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(x, -2.2, z), new THREE.Vector3(x, 2.8, z)]);
      const l = new THREE.Line(geo, railMat);
      l.userData.noEdge = true;
      rails.add(l);
    });
    root.add(rails);

    const edges = addCadEdges(THREE, root, 0xc8ff2e);
    return { root, parts, edges, railMat };
  }

  function createStudio(canvasEl, opts) {
    if (!window.THREE || !canvasEl) return null;
    const THREE = window.THREE;
    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: true, powerPreference: 'high-performance' });
    } catch (_) {
      return null;
    }
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.15;

    const scene = new THREE.Scene();
    const env = makeEnvTexture(THREE, renderer);
    if (env) scene.environment = env;

    const camera = new THREE.PerspectiveCamera(38, 1.5, 0.1, 100);
    const state = {
      unit: opts.initialUnit || 'garden',
      renderMode: 'pbr',
      autoRotate: opts.autoRotate !== false,
      explode: 0,
      timeMin: 35,
      playing4d: false,
      fault: 'healthy',
      theta: opts.theta || 0.72,
      phi: opts.phi || 1.10,
      radius: opts.radius || 7.2,
      targetTheta: opts.theta || 0.72,
      targetPhi: opts.phi || 1.10,
      targetRadius: opts.radius || 7.2,
      selectedPin: 0,
      isDragging: false,
      lastX: 0,
      lastY: 0
    };

    // Studio 3-point lighting
    scene.add(new THREE.AmbientLight(0xd8ece8, 0.65));
    const key = new THREE.DirectionalLight(0xffffff, 1.15);
    key.position.set(6, 9, 7); scene.add(key);
    const rim = new THREE.DirectionalLight(0x00f0d4, 0.85);
    rim.position.set(-7, 4, -6); scene.add(rim);
    const fill = new THREE.PointLight(0xff5c28, 0.55, 18);
    fill.position.set(-4, -2, 6); scene.add(fill);

    // Subtle CAD technical floor grid
    const grid = new THREE.GridHelper(10, 20, 0x00f0d4, 0x1b2733);
    grid.position.y = -1.25;
    grid.material.opacity = 0.25;
    grid.material.transparent = true;
    scene.add(grid);

    const garden = buildGardenAssembly(THREE);
    const node = buildNodeAssembly(THREE);
    scene.add(garden.root);
    scene.add(node.root);

    function syncUnitVisibility() {
      garden.root.visible = state.unit === 'garden';
      node.root.visible = state.unit === 'node';
    }
    syncUnitVisibility();

    function applyRenderMode() {
      [garden, node].forEach(asm => {
        asm.root.traverse(obj => {
          if (obj.isMesh && obj.material && !obj.userData.noEdge) {
            if (obj.userData.origOpacity === undefined) {
              obj.userData.origOpacity = obj.material.opacity;
              obj.userData.origTransparent = obj.material.transparent;
            }
            if (state.renderMode === 'xray') {
              obj.material.transparent = true;
              obj.material.opacity = Math.min(obj.userData.origOpacity, 0.24);
              obj.material.wireframe = false;
            } else if (state.renderMode === 'cad') {
              obj.material.transparent = true;
              obj.material.opacity = 0.14;
              obj.material.wireframe = false;
            } else {
              obj.material.transparent = obj.userData.origTransparent;
              obj.material.opacity = obj.userData.origOpacity;
              obj.material.wireframe = false;
            }
          }
        });
        asm.edges.forEach(line => {
          line.material.opacity = state.renderMode === 'cad' ? 0.92 : (state.renderMode === 'xray' ? 0.42 : 0.08);
        });
      });
    }
    applyRenderMode();

    function resize() {
      const rect = canvasEl.parentElement.getBoundingClientRect();
      const w = Math.max(240, Math.floor(rect.width));
      const h = Math.max(220, Math.floor(rect.height));
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    }
    resize();
    window.addEventListener('resize', resize);

    // Interactive 360° Pointer Orbit + Wheel Zoom
    if (opts.interactive) {
      canvasEl.addEventListener('pointerdown', e => {
        state.isDragging = true;
        state.lastX = e.clientX;
        state.lastY = e.clientY;
        canvasEl.setPointerCapture && canvasEl.setPointerCapture(e.pointerId);
      });
      window.addEventListener('pointermove', e => {
        if (!state.isDragging) return;
        const dx = e.clientX - state.lastX;
        const dy = e.clientY - state.lastY;
        state.lastX = e.clientX;
        state.lastY = e.clientY;
        state.targetTheta -= dx * 0.008;
        state.targetPhi = Math.max(0.28, Math.min(2.65, state.targetPhi - dy * 0.007));
      });
      window.addEventListener('pointerup', () => { state.isDragging = false; });
      canvasEl.addEventListener('wheel', e => {
        e.preventDefault();
        state.targetRadius = Math.max(3.6, Math.min(12.5, state.targetRadius + e.deltaY * 0.004));
      }, { passive: false });
    }

    const tmpV = new THREE.Vector3();
    let lastTs = performance.now();

    function animate(now) {
      requestAnimationFrame(animate);
      const dt = Math.min(0.05, (now - lastTs) / 1000);
      lastTs = now;

      if (state.autoRotate && !state.isDragging) {
        state.targetTheta += dt * (opts.autoSpeed || 0.34);
      }
      if (state.playing4d) {
        state.timeMin = (state.timeMin + dt * 16) % 180;
        if (opts.onTimeTick) opts.onTimeTick(state.timeMin);
      }

      state.theta += (state.targetTheta - state.theta) * 0.12;
      state.phi += (state.targetPhi - state.phi) * 0.12;
      state.radius += (state.targetRadius - state.radius) * 0.12;

      camera.position.set(
        state.radius * Math.sin(state.phi) * Math.sin(state.theta),
        state.radius * Math.cos(state.phi),
        state.radius * Math.sin(state.phi) * Math.cos(state.theta)
      );
      camera.lookAt(0, 0.15, 0);

      // Smooth Explode positions
      const activeAsm = state.unit === 'garden' ? garden : node;
      activeAsm.parts.forEach(p => {
        const bp = p.userData.basePos;
        const ev = p.userData.expVec;
        p.position.set(
          bp.x + ev.x * state.explode,
          bp.y + ev.y * state.explode,
          bp.z + ev.z * state.explode
        );
      });
      if (node.railMat) node.railMat.opacity = state.explode * 0.65;

      // 4D Hydrological Animation on Garden Assembly
      if (state.unit === 'garden') {
        const t = state.timeMin;
        const isRaining = t >= 0 && t <= 65;
        const isBypass = state.fault === 'bypass' || state.fault === 'both';
        const isClog = state.fault === 'clog' || state.fault === 'both';
        garden.sedMesh.visible = isBypass;
        garden.bypassStream.visible = isBypass && isRaining;
        garden.rainPts.visible = isRaining;

        // Rain fall motion
        if (isRaining) {
          const arr = garden.rainPts.geometry.attributes.position.array;
          for (let i = 0; i < arr.length; i += 3) {
            arr[i + 1] -= dt * 4.2;
            if (arr[i + 1] < 0.25) arr[i + 1] = 3.2;
          }
          garden.rainPts.geometry.attributes.position.needsUpdate = true;
        }

        // Compute normalized ponding fraction (0..1) from 4D time + fault state
        let pondFrac = 0.04;
        if (isBypass && !isClog) {
          pondFrac = t < 60 ? 0.05 + 0.14 * (t / 60) : Math.max(0.03, 0.19 * Math.exp(-(t - 60) / 28));
        } else if (isClog && !isBypass) {
          pondFrac = t < 60 ? 0.08 + 0.90 * (t / 60) : Math.max(0.22, 0.98 * Math.exp(-(t - 60) / 145));
        } else if (isBypass && isClog) {
          pondFrac = t < 60 ? 0.05 + 0.34 * (t / 60) : Math.max(0.12, 0.39 * Math.exp(-(t - 60) / 135));
        } else {
          pondFrac = t < 60 ? 0.06 + 0.58 * (t / 60) : Math.max(0.03, 0.64 * Math.exp(-(t - 60) / 36));
        }
        garden.pondMesh.scale.y = Math.max(0.02, pondFrac);
        garden.pondMesh.position.y = 0.12 + pondFrac * 0.25;
        // Float disc & laser length track ponding depth!
        const floatY = 0.16 + pondFrac * 0.48;
        garden.floatDisc.position.y = floatY;
        const laserLen = Math.max(0.12, 1.08 - floatY);
        garden.laser.scale.y = laserLen / 0.85;
        garden.laser.position.y = floatY + laserLen / 2;

        // Soil moisture color shift
        const wet = Math.min(1, 0.25 + pondFrac * 0.85);
        garden.mediaMat.color.setRGB(0.36 - 0.16 * wet, 0.26 - 0.10 * wet, 0.17 - 0.06 * wet);

        // Witness LEDs + Bio-Harvest Fail-Safe Valve LED
        garden.led1Mat.color.setHex(isRaining ? 0x00f0d4 : 0x334444);
        garden.led1Mat.emissive.setHex(isRaining ? 0x00f0d4 : 0x000000);
        const dnActive = isRaining && !isBypass;
        garden.led2Mat.color.setHex(dnActive ? 0x00f0d4 : (isBypass && isRaining ? 0xff5c28 : 0x334444));
        garden.led2Mat.emissive.setHex(dnActive ? 0x00f0d4 : (isBypass && isRaining ? 0xff5c28 : 0x000000));
        if (garden.parts[0] && garden.parts[0].userData.valveLedMat) {
          const vMat = garden.parts[0].userData.valveLedMat;
          const safeHarvest = !isBypass && !isClog;
          vMat.color.setHex(safeHarvest ? 0xa855f7 : 0xff5c28);
          vMat.emissive.setHex(safeHarvest ? 0xa855f7 : 0xff5c28);
        }
      }

      renderer.render(scene, camera);

      // Project numbered pins 01–08 onto overlay layer
      if (opts.pinContainer) {
        const specs = UNIT_SPECS[state.unit];
        const w = canvasEl.clientWidth;
        const h = canvasEl.clientHeight;
        const pinEls = opts.pinContainer.children;
        for (let i = 0; i < specs.length && i < pinEls.length; i++) {
          const sp = specs[i];
          tmpV.set(
            sp.pos[0] + sp.exp[0] * state.explode,
            sp.pos[1] + sp.exp[1] * state.explode,
            sp.pos[2] + sp.exp[2] * state.explode
          );
          tmpV.project(camera);
          const visible = tmpV.z < 1 && tmpV.x > -1.05 && tmpV.x < 1.05 && tmpV.y > -1.05 && tmpV.y < 1.05;
          pinEls[i].style.display = visible ? 'grid' : 'none';
          if (visible) {
            pinEls[i].style.left = ((tmpV.x * 0.5 + 0.5) * w) + 'px';
            pinEls[i].style.top = ((-tmpV.y * 0.5 + 0.5) * h) + 'px';
          }
        }
      }
    }
    requestAnimationFrame(animate);

    return {
      state,
      setUnit(u) { state.unit = u; syncUnitVisibility(); applyRenderMode(); },
      setRenderMode(m) { state.renderMode = m; applyRenderMode(); },
      setExplode(v) { state.explode = Math.max(0, Math.min(1, v)); },
      setAutoRotate(b) { state.autoRotate = !!b; },
      setFault(f) { state.fault = f; },
      setTime(m) { state.timeMin = m; },
      setPlaying4d(b) { state.playing4d = !!b; },
      setCamera(theta, phi, radius) {
        state.targetTheta = theta; state.targetPhi = phi; state.targetRadius = radius;
      },
      setPreset(name) {
        state.autoRotate = false;
        if (name === 'iso') { state.targetTheta = 0.72; state.targetPhi = 1.10; state.targetRadius = 7.2; }
        else if (name === 'top') { state.targetTheta = 0.02; state.targetPhi = 0.32; state.targetRadius = 7.8; }
        else if (name === 'inlet') { state.targetTheta = -1.15; state.targetPhi = 1.24; state.targetRadius = 4.9; }
        else if (name === 'node') { state.targetTheta = 1.38; state.targetPhi = 1.15; state.targetRadius = 4.8; }
      },
      resetCamera() {
        state.targetTheta = 0.72; state.targetPhi = 1.10; state.targetRadius = 7.2;
      }
    };
  }

  return { UNIT_SPECS, createStudio };
})();
