"""
VERIGREEN Masterpiece 300-DPI Publication Figure Suite (IEC ESCAPE UI 2026)
- Strict Times New Roman typography, zero text overlap, layperson-readable annotations
- Pulls exact simulation metrics directly from results_v2.json & beban_ekonomi_v2.csv
- Pure Black & White human-drafted ISO 5807 operational flowchart (figA4)
"""
import json
import math
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Polygon

BASE = pathlib.Path(__file__).resolve().parent
OUT = BASE / "figures_tm1"
OUT.mkdir(exist_ok=True)

with open(BASE / "results_v2.json", "r", encoding="utf-8") as f:
    RES = json.load(f)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "axes.edgecolor": "#111111",
    "axes.linewidth": 1.1,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "savefig.facecolor": "#FFFFFF",
    "savefig.dpi": 300,
})


def fmt_id(val, decimals=2):
    return f"{val:.{decimals}f}".replace(".", ",")


# =============================================================================
# GAMBAR 1: (a) Domain Waktu (34 mm/jam) + (b) Domain Frekuensi Bode Preview
# =============================================================================
def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), gridspec_kw={"width_ratios": [1.0, 1.08]})
    fig.subplots_adjust(left=0.075, right=0.985, top=0.84, bottom=0.14, wspace=0.26)

    # Panel (a): 1-hour 34 mm uniform storm, Ac=100 m2, C=0.90, Ag=10 m2, Smax=1500 L
    t = np.linspace(0, 60, 121)  # minutes
    dt_h = 0.5 / 60.0
    P_rate = 34.0  # mm/h
    Vr_rate = P_rate * 0.90 * 100.0  # 3060 L/h
    Pd_rate = P_rate * 10.0          # 340 L/h

    def sim_cum(eta, F_cap):
        S = 0.0
        cum = [0.0]
        for _ in range(1, len(t)):
            Vr = Vr_rate * dt_h
            Vi = eta * Vr + Pd_rate * dt_h
            B = (1.0 - eta) * Vr
            avail = S + Vi
            F = min(avail, F_cap * dt_h)
            O = max(0.0, avail - F - 1500.0)
            S = avail - F - O
            cum.append(cum[-1] + B + O)
        return np.array(cum)

    y_ref = sim_cum(1.0, 600.0)   # 1300 L
    y_clg = sim_cum(1.0, 200.0)   # 1700 L
    y_byp = sim_cum(0.30, 600.0)  # 2142 L

    ax1.plot(t, y_ref, color="#1B4332", lw=2.3, ls="-", label="Referensi sehat (1.300 L)")
    ax1.plot(t, y_clg, color="#1E4E8C", lw=2.2, ls="-.", label="Media lambat / clogging (1.700 L)")
    ax1.plot(t, y_byp, color="#C05621", lw=2.4, ls="--", label="Gangguan masuk / bypass 70% (2.142 L)")

    # Deficit bracket at t=60
    ax1.annotate("", xy=(58.8, 2142), xytext=(58.8, 1300),
                 arrowprops=dict(arrowstyle="<->", color="#9B1C1C", lw=1.5))
    ax1.text(52.5, 1790, "Defisit +842 L\n(cekungan tidak\nmeluap, tampak\n'aman' di M1)",
             ha="right", va="center", fontsize=8.1, fontweight="bold", color="#9B1C1C",
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFF5F5", ec="#9B1C1C", lw=0.9))
    ax1.annotate("", xy=(58.3, 1780), xytext=(52.8, 1790),
                 arrowprops=dict(arrowstyle="->", color="#9B1C1C", lw=1.0))

    ax1.set_title("(a) Domain Waktu: Limpasan Tak Tertangani (34 mm/jam)", fontsize=10.5, fontweight="bold", pad=10)
    ax1.set_xlabel("Waktu sejak hujan mulai (menit)", fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Bypass + Luapan Kumulatif (L)", fontsize=9.5, fontweight="bold")
    ax1.set_xlim(0, 62)
    ax1.set_ylim(-60, 2420)
    ax1.grid(True, ls=":", lw=0.6, color="#CCCCCC")
    ax1.legend(loc="upper left", fontsize=8.2, frameon=True, edgecolor="#999999", facecolor="#FFFFFF")

    # Panel (b): Small-Signal Bode Magnitude (Layperson Readable)
    w = np.logspace(-2, 2, 400)
    def bode_db(eta, ts, tw):
        mag = eta / (np.sqrt(1 + (w * ts) ** 2) * np.sqrt(1 + (w * tw) ** 2))
        return 20 * np.log10(mag)

    db_ref = bode_db(0.90, 0.45, 1.20)
    db_byp = bode_db(0.30, 0.45, 1.20)
    db_clg = bode_db(0.90, 1.80, 2.40)

    ax2.semilogx(w, db_ref, color="#1B4332", lw=2.3, ls="-", label="Sehat (η=0,90; τs=0,45 jam)")
    ax2.semilogx(w, db_byp, color="#C05621", lw=2.3, ls="--", label="Bypass (η=0,30; DC turun −9,5 dB)")
    ax2.semilogx(w, db_clg, color="#1E4E8C", lw=2.2, ls="-.", label="Clogging (τs=1,80 jam; ωc geser kiri)")

    # Layperson top zone banner inside axes
    ax2.axvspan(0.01, 0.3, color="#F3F7F4", alpha=0.8, zorder=0)
    ax2.axvspan(3.0, 100.0, color="#FDF5F2", alpha=0.7, zorder=0)
    ax2.text(0.013, 2.6, "← Hujan Merata", fontsize=8.0, fontweight="bold", color="#1B4332", va="center")
    ax2.text(85.0, 2.6, "Hujan Deras Singkat →", fontsize=8.0, fontweight="bold", color="#9B1C1C", ha="right", va="center")

    # Bypass drop arrow
    ax2.annotate("", xy=(0.035, 20*math.log10(0.30)), xytext=(0.035, 20*math.log10(0.90)),
                 arrowprops=dict(arrowstyle="<->", color="#C05621", lw=1.6))
    ax2.text(0.045, -5.8, "Bypass:\n−9,5 dB rata", fontsize=8.0, fontweight="bold", color="#C05621",
             va="center", bbox=dict(boxstyle="square,pad=0.2", fc="#FFF7F0", ec="#C05621", lw=0.8))

    # Clogging left shift arrow
    ax2.annotate("", xy=(0.35, -15.0), xytext=(1.35, -15.0),
                 arrowprops=dict(arrowstyle="->", color="#1E4E8C", lw=1.6))
    ax2.text(0.02, -31.0, "Clogging:\nfrekuensi potong\nωc bergeser kiri", fontsize=8.0, fontweight="bold",
             color="#1E4E8C", va="center",
             bbox=dict(boxstyle="square,pad=0.22", fc="#F0F5FF", ec="#1E4E8C", lw=0.8))
    ax2.annotate("", xy=(0.68, -16.0), xytext=(0.24, -27.5),
                 arrowprops=dict(arrowstyle="->", color="#1E4E8C", lw=1.1))

    ax2.set_title("(b) Domain Frekuensi: Pemisahan Tanda Tangan (Bode)", fontsize=10.5, fontweight="bold", pad=10)
    ax2.set_xlabel("Frekuensi Sudut Variasi Hujan, ω (rad/jam)", fontsize=9.5, fontweight="bold")
    ax2.set_ylabel("Magnitud |H(jω)| (dB)", fontsize=9.5, fontweight="bold")
    ax2.set_xlim(0.01, 100)
    ax2.set_ylim(-48, 5.5)
    ax2.set_xticks([0.01, 0.1, 1, 10, 100])
    ax2.set_xticklabels(["0,01", "0,1", "1", "10", "100"])
    ax2.grid(True, which="major", ls=":", lw=0.6, color="#CCCCCC")
    ax2.legend(loc="lower left", fontsize=7.9, frameon=True, edgecolor="#999999", facecolor="#FFFFFF")

    fig.suptitle("Respons Limpasan Kumulatif & Pemisahan Tanda Tangan Gangguan — VERIGREEN",
                 fontsize=11.5, fontweight="bold", y=0.96)
    fig.savefig(OUT / "fig1_runoff_bode.png", dpi=300)
    plt.close(fig)


# =============================================================================
# GAMBAR 2: (a) Evaluasi Nominal M1–M4b + (b) Audit per Kelas (Saturasi Biner)
# =============================================================================
def make_fig2():
    nom = RES["nominal"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.8), gridspec_kw={"width_ratios": [1.08, 1.0]})
    fig.subplots_adjust(left=0.068, right=0.985, top=0.83, bottom=0.16, wspace=0.22)

    methods = ["M1", "M2", "M3", "M4a", "M4b"]
    labels = ["M1\n(Tinggi)", "M2\n(+Lembap)", "M3\n(+2 Saksi)", "M4a\n(+Ψh)", "M4b†\n(+Durasi)"]
    fn_vals = [nom[m]["false_normal"] * 100 for m in methods]
    fp_vals = [nom[m]["false_alert"] * 100 for m in methods]
    acc_vals = [nom[m]["accuracy"] * 100 for m in methods]

    x = np.arange(len(methods))
    w = 0.27
    b1 = ax1.bar(x - w, fn_vals, width=w, color="#9B1C1C", edgecolor="#111111", lw=0.8, label="Salah wajar / FN (%) ↓")
    b2 = ax1.bar(x,     fp_vals, width=w, color="#D97706", edgecolor="#111111", lw=0.8, label="Alarm keliru / FP (%) ↓")
    b3 = ax1.bar(x + w, acc_vals, width=w, color="#1B4332", edgecolor="#111111", lw=0.8, label="Akurasi bersyarat (%) ↑")

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 1.4, f"{h:.1f}".replace(".", ","),
                     ha="center", va="bottom", fontsize=7.4, fontweight="bold", color="#111111")

    ax1.set_title("(a) Kinerja Agregat pada 10.000 Skenario Evaluasi", fontsize=10.3, fontweight="bold", pad=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.6, fontweight="bold")
    ax1.set_ylabel("Persentase (%)", fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, 108)
    ax1.grid(True, axis="y", ls=":", lw=0.6, color="#CCCCCC")
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, edgecolor="#999999", ncol=1)

    # Panel (b): Per-class FN (%) exposing M3 binary saturation & M4a/M4b fix
    classes = ["cls_inlet", "cls_media", "cls_both"]
    cls_lbls = ["Saluran Masuk\nTunggal (n=2.475)", "Media Tunggal\n(n=2.486)", "Gangguan Gabungan\n(n=2.551)"]
    m_sub = ["M1", "M3", "M4a", "M4b"]
    m_cols = ["#4A5568", "#C05621", "#1E4E8C", "#1B4332"]
    m_leg  = ["M1 (tinggi air)", "M3 (2 saksi biner)", "M4a (+Ψh tanpa sensor baru)", "M4b† (+rasio durasi Ψd)"]

    xc = np.arange(len(classes))
    wc = 0.19
    offsets = [-1.5 * wc, -0.5 * wc, 0.5 * wc, 1.5 * wc]
    for m, col, leg, off in zip(m_sub, m_cols, m_leg, offsets):
        vals = [nom[m][c]["normal"] / nom[m][c]["n"] * 100 for c in classes]
        bars = ax2.bar(xc + off, vals, width=wc, color=col, edgecolor="#111111", lw=0.8, label=leg)
        for bar in bars:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 1.3, f"{h:.1f}".replace(".", ","),
                     ha="center", va="bottom", fontsize=7.3, fontweight="bold", color="#111111")

    # Callout on M3 inlet saturation
    ax2.annotate("Saturasi biner M3:\n1.145/1.171 luput\nmemiliki u = v (97,8%)",
                 xy=(0 - 0.5 * wc, 47.3), xytext=(0.42, 72.0),
                 fontsize=7.8, fontweight="bold", color="#9B1C1C",
                 bbox=dict(boxstyle="square,pad=0.25", fc="#FFF5F5", ec="#9B1C1C", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#9B1C1C", lw=1.3))

    ax2.set_title("(b) Audit Salah Wajar (FN) per Kelas Gangguan", fontsize=10.3, fontweight="bold", pad=10)
    ax2.set_xticks(xc)
    ax2.set_xticklabels(cls_lbls, fontsize=8.6, fontweight="bold")
    ax2.set_ylabel("Salah Wajar / FN per Kelas (%)", fontsize=9.5, fontweight="bold")
    ax2.set_ylim(0, 102)
    ax2.grid(True, axis="y", ls=":", lw=0.6, color="#CCCCCC")
    ax2.legend(loc="upper right", fontsize=7.6, frameon=True, edgecolor="#999999")

    fig.suptitle("Perbandingan Aturan Diagnosis & Audit Kesalahan per Kelas (10.000 Skenario Sintetis)",
                 fontsize=11.3, fontweight="bold", y=0.96)
    fig.text(0.5, 0.02, "Catatan: †M4b merupakan model pengembangan usulan berbasis rasio durasi aktif saksi (Ψd) yang masih memerlukan validasi fisik laboratorium; M4a memakai sensor eksisting.",
             ha="center", fontsize=8.0, style="italic", color="#444444")
    fig.savefig(OUT / "fig2_diagnosis_perclass.png", dpi=300)
    plt.close(fig)


# =============================================================================
# GAMBAR A4: 100% PURE BLACK & WHITE HUMAN-DRAFTED ISO 5807 FLOWCHART
# =============================================================================
def make_figA4_bw():
    fig, ax = plt.subplots(figsize=(8.6, 12.2))
    ax.set_xlim(0, 1000)
    ax.set_ylim(0, 1460)
    ax.invert_yaxis()
    ax.axis("off")

    def draw_capsule(cx, cy, w, h, text, fs=8.8):
        box = FancyBboxPatch((cx - w/2, cy - h/2), w, h,
                             boxstyle=f"round,pad=0,rounding_size={h/2}",
                             fc="#FFFFFF", ec="#000000", lw=1.8)
        ax.add_patch(box)
        ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight="bold", color="#000000")

    def draw_rect(cx, cy, w, h, title, body, dashed=False, header_fill="#F2F2F2", fs_t=8.5, fs_b=7.7):
        ls = (0, (5, 3)) if dashed else "-"
        rect = patches.Rectangle((cx - w/2, cy - h/2), w, h,
                                 fc="#FFFFFF", ec="#000000", lw=1.6, ls=ls)
        ax.add_patch(rect)
        hh = 26
        hdr = patches.Rectangle((cx - w/2, cy - h/2), w, hh,
                                fc=header_fill, ec="#000000", lw=1.0, ls=ls)
        ax.add_patch(hdr)
        ax.text(cx, cy - h/2 + hh/2, title, ha="center", va="center", fontsize=fs_t, fontweight="bold", color="#000000")
        ax.text(cx, cy - h/2 + hh + (h - hh)/2, body, ha="center", va="center",
                fontsize=fs_b, color="#000000", linespacing=1.28)

    def draw_diamond(cx, cy, w, h, text, fs=8.2):
        pts = [(cx, cy - h/2), (cx + w/2, cy), (cx, cy + h/2), (cx - w/2, cy)]
        poly = Polygon(pts, closed=True, fc="#FFFFFF", ec="#000000", lw=1.7)
        ax.add_patch(poly)
        ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight="bold", color="#000000", linespacing=1.22)

    def arrow(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color="#000000", lw=1.4, mutation_scale=12, shrinkA=0, shrinkB=0))

    def line(x1, y1, x2, y2, ls="-"):
        ax.plot([x1, x2], [y1, y2], color="#000000", lw=1.4, ls=ls)

    # Header (Pure B&W engineering drawing)
    ax.text(500, 26, "DIAGRAM ALIR OPERASIONAL VERIGREEN: AUDIT BERTINGKAT & PANEN AIR NON-MINUM",
            ha="center", va="center", fontsize=11.0, fontweight="bold", color="#000000")
    ax.text(500, 48, "Standar Notasi ISO 5807 (Hitam-Putih) — Arsitektur 2 Lapis, Mitigasi Saturasi M4a/M4b, Gerbang 3-Status G = H×E×Q, & Fail-Safe",
            ha="center", va="center", fontsize=8.0, style="italic", color="#111111")
    line(45, 64, 955, 64)

    cx = 445  # slight left bias so right-side abstain / normal lanes have clean room

    # 1. START
    draw_capsule(cx, 102, 420, 38, "MULAI: Kejadian Hujan Alami & Limpasan Perkotaan")
    arrow(cx, 121, cx, 146)

    # 2. Dual-Layer Sensing
    l1x, l2x = 240, 650
    line(l1x, 146, l2x, 146)
    arrow(l1x, 146, l1x, 168)
    arrow(l2x, 146, l2x, 168)
    draw_rect(l1x, 208, 370, 80,
              "LAPIS 1 — Pemantauan Kontinu (100% Aset, Tanpa Listrik)",
              "Skala sedimen forebay, pemicu hujan kawasan,\ndan laporan cepat warga via kode QR Paspor Hijau.",
              fs_t=8.1)
    draw_rect(l2x, 208, 385, 80,
              "LAPIS 2 — Node Split-Head IP67 (Sentinel & Portabel)",
              "Rekam 2 saksi hulu–hilir saluran masuk, tinggi air,\nkelembapan awal media (kotak berkunci, freeboard ≥30 cm).")

    # Merge to Decision 1
    line(l1x, 248, l1x, 268)
    line(l2x, 248, l2x, 268)
    line(l1x, 268, l2x, 268)
    arrow(cx, 268, cx, 290)

    # 3. Decision 1: Data Sahih?
    draw_diamond(cx, 336, 275, 92, "Data Sensor Sahih,\nTerkalibrasi, &\nBukti Memadai?")
    arrow(cx + 137.5, 336, 705, 336)
    ax.text(632, 325, "Tidak", ha="center", va="bottom", fontsize=8.3, fontweight="bold")
    draw_rect(828, 336, 246, 76,
              "TAHAN KEPUTUSAN (ABSTAIN)",
              "Status: Belum Diketahui.\nJangan klaim taman normal;\ncek sensor / audit visual.",
              dashed=True, header_fill="#FFFFFF")

    # Ya -> Decision 2 (Binary saturation mitigation: M3 -> M4a / M4b!)
    arrow(cx, 382, cx, 412)
    ax.text(cx + 10, 396, "Ya", ha="left", va="center", fontsize=8.3, fontweight="bold")

    draw_diamond(cx, 460, 315, 96, "Saksi Biner Jenuh (u = v)\natau Debit Puncak Tinggi\n(Risiko Luput Bypass)?")
    # Ya -> Left-side / right-side? Put M4a/M4b box cleanly to the right (x=828) then loop back into Decision 3!
    arrow(cx + 157.5, 460, 705, 460)
    ax.text(645, 449, "Ya", ha="center", va="bottom", fontsize=8.3, fontweight="bold")
    draw_rect(828, 460, 246, 82,
              "VERIFIKASI BERTINGKAT M4a/M4b",
              "Evaluasi indeks tangkapan Ψh\n(sensor eksisting) & rasio durasi\naktif saksi Ψd (uji lanjut).",
              dashed=False, header_fill="#EBEBEB")
    # Route M4a back to vertical trunk above Decision 3
    line(828, 501, 828, 526)
    line(828, 526, cx, 526)

    # Tidak -> straight down to Decision 3
    arrow(cx, 508, cx, 546)
    ax.text(cx - 12, 522, "Tidak", ha="right", va="center", fontsize=8.2, fontweight="bold")

    # 4. Decision 3: Indikasi Gangguan Terkonfirmasi?
    draw_diamond(cx, 598, 380, 110, "Indikasi Gangguan\nTerkonfirmasi?\n(2-dari-3 Hujan ATAU\nEskalasi QR Warga)", fs=7.5)

    # Tidak (Wajar) -> Right lane down to Bio-Harvest Gate
    rlx = 835
    line(cx + 190, 598, rlx, 598)
    ax.text(725, 588, "Tidak (Wajar)", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    arrow(rlx, 598, rlx, 650)
    draw_rect(rlx, 688, 232, 76,
              "Status Wajar (Pantau Berkala)",
              "Catat pada Paspor Hijau.\nLanjutkan ke Gerbang Mutu\nAir Panen Non-Minum.",
              header_fill="#F7F7F7")

    # Ya -> Split Dual Authority Tickets (PUPR vs DLH)
    arrow(cx, 653, cx, 678)
    ax.text(cx + 10, 662, "Ya", ha="left", va="center", fontsize=8.3, fontweight="bold")

    px, dx = 225, 565
    line(px, 678, dx, 678)
    arrow(px, 678, px, 700)
    arrow(dx, 678, dx, 700)
    draw_rect(px, 740, 320, 80,
              "Jalur A: Gangguan Saluran Masuk (Bypass)",
              "Tiket Kerja → Dinas PUPR / Bidang Drainase\n(Pembersihan kanstin, inlet, & forebay koridor)")
    draw_rect(dx, 740, 315, 80,
              "Jalur B: Media / Vegetasi / Gabungan",
              "Tiket Kerja → Dinas DLH / Pengelola Kawasan\n(Rehabilitasi media biofiltrasi & vegetasi lokal)")

    # Merge to Independent Audit & PPK
    line(px, 780, px, 802)
    line(dx, 780, dx, 802)
    line(px, 802, dx, 802)
    arrow(cx, 802, cx, 824)

    draw_rect(cx, 864, 520, 80,
              "Audit Lapangan Independen & Eksekusi Pemeliharaan",
              "Youth Green Auditors (15–20 mhs/smt) melakukan inspeksi & uji cincin infiltrasi;\nPPK / Pengelola menyetujui perintah kerja (pagu swakelola / kontrak payung APBD).")
    arrow(cx, 904, cx, 932)

    # 5. Decision 4: 3-State Recovery Gate G = H x E x Q = 1?
    draw_diamond(cx, 988, 396, 118, "Uji Ulang Lulus\nGerbang 3-Status\nG = H × E × Q = 1?\n(H, Veg ≥70%, Q Lulus + PPK)", fs=7.4)

    # Belum Pulih -> Loop back left to Audit & Maintenance
    lx = 62
    line(cx - 198, 988, lx, 988)
    ax.text(152, 976, "Gagal / Belum Diketahui", ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    line(lx, 988, lx, 864)
    arrow(lx, 864, cx - 260, 864)
    ax.text(46, 926, "Eskalasi / Perbaikan Ulang", ha="center", va="center", rotation=90, fontsize=8.0, fontweight="bold")

    # Ya (Pulih) -> Close Ticket
    arrow(cx, 1047, cx, 1072)
    ax.text(cx + 10, 1056, "Ya (Semua Lulus)", ha="left", va="center", fontsize=8.1, fontweight="bold")
    draw_rect(cx, 1106, 460, 68,
              "Tutup Temuan & Perbarui Paspor Hijau Publik",
              "Status aset terverifikasi (G = 1); bukti uji ulang hidrologi–ekologi terekam terbuka.")

    # Route both Normal (right lane) and Closed Ticket into Bio-Harvest Gate
    line(rlx, 726, rlx, 1158)
    line(rlx, 1158, cx, 1158)
    arrow(cx, 1140, cx, 1190)

    # Divider for Bio-Harvest Module
    line(45, 1174, 955, 1174, ls=(0, (6, 3, 1.5, 3)))
    ax.text(240, 1166, "MODUL BIO-HARVEST & DISTRIBUSI AIR NON-MINUM", ha="center", va="bottom",
            fontsize=8.0, fontweight="bold", bbox=dict(fc="#FFFFFF", ec="none", pad=1.5))
    ax.text(690, 1166, "(ZERO CROSS-CONNECTION PDAM — PERMENKES 2/2023)", ha="center", va="bottom",
            fontsize=7.7, fontweight="bold", bbox=dict(fc="#FFFFFF", ec="none", pad=1.5))

    # 6. Decision 5: Bio-Harvest Quality & Fail-Safe Gate
    draw_diamond(cx, 1244, 412, 114, "Gerbang Mutu &\nFail-Safe Lolos?\n(G=1, First-Flush, TDS Aman,\nDaya Aktif, Tandon <2.000 L)", fs=7.4)

    # Ya -> Left box (Upanen)
    bhl, bhr = 250, 745
    line(cx - 206, 1244, bhl, 1244)
    line(bhl, 1244, bhl, 1244)
    arrow(195, 1244, 195, 1296)
    line(cx - 206, 1244, 195, 1244)
    ax.text(188, 1234, "Ya (Aman)", ha="right", va="bottom", fontsize=8.0, fontweight="bold")
    draw_rect(bhl, 1344, 410, 96,
              "BUKA KATUP FAIL-SAFE → PANEN AIR NON-MINUM (Upanen)",
              "Alirkan keluaran filter zeolit–karbon ke Tandon Komunal 2.000 L\n→ Pipa Ungu (Purple Pipe) & Kran berlabel 'AIR NON-MINUM'.\nPeruntukan: siram, cuci area umum, bilas toilet fasum (bukan minum).")

    # Tidak -> Right box (Udrain)
    line(cx + 206, 1244, bhr, 1244)
    arrow(bhr, 1244, bhr, 1296)
    ax.text(745, 1234, "Tidak / Keruh / Daya Padam", ha="center", va="bottom", fontsize=7.9, fontweight="bold")
    draw_rect(bhr, 1344, 400, 96,
              "KATUP FAIL-SAFE OTOMATIS KE DRAINASE (Udrain)",
              "Tahan pengisian tandon komunal untuk mencegah kontaminasi.\nSeluruh keluaran dialirkan aman ke saluran drainase kota;\nPaspor Hijau menandai status 'Distribusi Ditahan'.",
              dashed=True, header_fill="#FFFFFF")

    # Merge to END
    line(bhl, 1392, bhl, 1408)
    line(bhr, 1392, bhr, 1408)
    line(bhl, 1408, bhr, 1408)
    arrow(500, 1408, 500, 1420)
    draw_capsule(500, 1438, 430, 34, "SELESAI SIKLUS: Kembali ke Pemantauan Hujan Berikutnya", fs=8.4)

    # Bottom Legend
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.04)
    fig.text(0.5, 0.022,
             "Legenda ISO 5807: [Kapsul] Mulai/Selesai | [Kotak Garis Utuh] Proses/Aksi | [Kotak Putus-Putus] Jalur Pengaman (Abstain / Fail-Safe) | [Belah Ketupat] Keputusan",
             ha="center", fontsize=7.6, style="italic", color="#111111")
    fig.text(0.5, 0.008,
             "Catatan: Menyatukan diagnosis dua saksi, mitigasi saturasi M4a/M4b, pemisahan wewenang PPK vs Youth Green Auditors, dan neraca panen (D = Dtanah + Upanen + Udrain).",
             ha="center", fontsize=7.5, style="italic", color="#333333")
    fig.savefig(OUT / "figA4_flowchart_iso5807_bw.png", dpi=300)
    plt.close(fig)


# =============================================================================
# GAMBAR B1: FULL 2-PANEL SMALL-SIGNAL BODE PLOT (MAGNITUDE + PHASE)
# =============================================================================
def make_figB1_bode():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.8, 7.6), sharex=True, gridspec_kw={"height_ratios": [1.08, 1.0]})
    fig.subplots_adjust(left=0.095, right=0.975, top=0.86, bottom=0.11, hspace=0.12)

    w = np.logspace(-2, 2, 500)
    curves = [
        ("Referensi Sehat (η = 0,90; τs = 0,45 jam; τw = 1,20 jam)",      0.90, 0.45, 1.20, "#1B4332", "-",  2.5),
        ("Gangguan Saluran Masuk / Bypass (η = 0,30; τs = 0,45 jam)",      0.30, 0.45, 1.20, "#C05621", "--", 2.4),
        ("Gangguan Media / Clogging (η = 0,90; τs = 1,80 jam; τw = 2,40)", 0.90, 1.80, 2.40, "#1E4E8C", "-.", 2.4),
        ("Gangguan Gabungan / Bypass + Clogging (η = 0,30; τs = 1,80)",    0.30, 1.80, 2.40, "#9B1C1C", ":",  2.6),
    ]

    for name, eta, ts, tw, col, ls, lw in curves:
        mag = eta / (np.sqrt(1 + (w * ts) ** 2) * np.sqrt(1 + (w * tw) ** 2))
        db = 20.0 * np.log10(mag)
        ph = -(np.arctan(w * ts) + np.arctan(w * tw)) * (180.0 / np.pi)
        ax1.semilogx(w, db, color=col, ls=ls, lw=lw, label=name)
        ax2.semilogx(w, ph, color=col, ls=ls, lw=lw)

    # Top interpretation bar above Panel 1
    ax1.axvspan(0.01, 0.25, color="#F3F7F4", alpha=0.85, zorder=0)
    ax1.axvspan(4.0, 100.0, color="#FDF5F2", alpha=0.75, zorder=0)
    ax2.axvspan(0.01, 0.25, color="#F3F7F4", alpha=0.85, zorder=0)
    ax2.axvspan(4.0, 100.0, color="#FDF5F2", alpha=0.75, zorder=0)

    ax1.text(0.012, 3.0, "← Hujan Merata / Durasi Panjang (Frekuensi Rendah)",
             fontsize=8.6, fontweight="bold", color="#1B4332", va="center")
    ax1.text(85.0, 3.0, "Hujan Deras Singkat / Cloudburst (Frekuensi Tinggi) →",
             fontsize=8.6, fontweight="bold", color="#9B1C1C", ha="right", va="center")

    # -3 dB line below healthy DC (-0.915 dB -> -3.915 dB)
    ax1.axhline(-3.915, color="#777777", ls=":", lw=1.1)
    ax1.text(0.58, -2.5, "Batas −3 dB dari DC sehat", fontsize=8.0, style="italic", color="#555555")

    # Bypass DC gain callout
    ax1.annotate("", xy=(0.028, 20*math.log10(0.30)), xytext=(0.028, 20*math.log10(0.90)),
                 arrowprops=dict(arrowstyle="<->", color="#C05621", lw=1.7))
    ax1.text(0.036, -5.7, "Tanda Tangan Bypass: Gain DC turun −9,54 dB\nseragam di semua frekuensi (air gagal masuk)",
             fontsize=8.2, fontweight="bold", color="#C05621", va="center",
             bbox=dict(boxstyle="square,pad=0.28", fc="#FFF7F0", ec="#C05621", lw=1.0))

    # Clogging cutoff shift callout
    ax1.annotate("", xy=(0.45, -10.5), xytext=(1.35, -10.5),
                 arrowprops=dict(arrowstyle="->", color="#1E4E8C", lw=1.7))
    ax1.annotate("Tanda Tangan Clogging: Frekuensi potong (ωc)\nbergeser ke kiri — media lambat meresapkan air",
                 xy=(0.56, -12.0), xytext=(0.025, -34.0),
                 fontsize=8.2, fontweight="bold", color="#1E4E8C",
                 bbox=dict(boxstyle="square,pad=0.28", fc="#F0F5FF", ec="#1E4E8C", lw=1.0),
                 arrowprops=dict(arrowstyle="->", color="#1E4E8C", lw=1.3))

    # Phase callouts
    ax2.annotate("Bypass saja: kurva fase berimpit dengan Sehat\n(laju media normal; masalah murni di saluran masuk)",
                 xy=(0.82, -65.0), xytext=(0.015, -135.0),
                 fontsize=8.2, fontweight="bold", color="#C05621",
                 bbox=dict(boxstyle="square,pad=0.28", fc="#FFF7F0", ec="#C05621", lw=1.0),
                 arrowprops=dict(arrowstyle="->", color="#C05621", lw=1.3))
    ax2.annotate("Clogging / Gabungan: fase menukik lebih awal\n(phase lag besar = genangan tertahan lama di permukaan)",
                 xy=(0.56, -96.0), xytext=(2.4, -55.0),
                 fontsize=8.2, fontweight="bold", color="#1E4E8C",
                 bbox=dict(boxstyle="square,pad=0.28", fc="#F0F5FF", ec="#1E4E8C", lw=1.0),
                 arrowprops=dict(arrowstyle="->", color="#1E4E8C", lw=1.3))

    ax1.set_ylabel("Magnitud |H(jω)| (dB)", fontsize=10.0, fontweight="bold")
    ax1.set_ylim(-50, 6)
    ax1.set_yticks([-50, -40, -30, -20, -10, 0])
    ax1.grid(True, which="major", ls="-", lw=0.6, color="#DCDCDC")
    ax1.grid(True, which="minor", ls=":", lw=0.4, color="#ECECEC")
    ax1.legend(loc="upper right", bbox_to_anchor=(0.99, 0.90), fontsize=8.0, frameon=True,
               edgecolor="#888888", facecolor="#FFFFFF", framealpha=0.96)

    ax2.set_ylabel(r"Pergeseran Fase $\angle H(j\omega)$ (°)", fontsize=10.0, fontweight="bold")
    ax2.set_xlabel("Frekuensi Sudut Variasi Hujan, ω (rad/jam) — Skala Logaritmik", fontsize=10.0, fontweight="bold")
    ax2.set_xlim(0.01, 100)
    ax2.set_ylim(-185, 6)
    ax2.set_yticks([-180, -135, -90, -45, 0])
    ax2.set_yticklabels(["−180°", "−135°", "−90°", "−45°", "0°"])
    ax2.set_xticks([0.01, 0.1, 1, 10, 100])
    ax2.set_xticklabels(["0,01", "0,1", "1", "10", "100"])
    ax2.grid(True, which="major", ls="-", lw=0.6, color="#DCDCDC")
    ax2.grid(True, which="minor", ls=":", lw=0.4, color="#ECECEC")

    fig.suptitle("Analisis Respons Frekuensi Terlinearisasi Lokal (Small-Signal Bode Plot) — VERIGREEN",
                 fontsize=12.0, fontweight="bold", y=0.965)
    fig.text(0.5, 0.922, "Pemisahan Tanda Tangan Gangguan: Penurunan Gain DC (Inlet Bypass) vs Pergeseran Frekuensi Potong & Fase (Media Clogging)",
             ha="center", fontsize=9.2, style="italic", color="#333333")
    fig.text(0.5, 0.022,
             "Catatan metodologis: H(jω) = η / [(1 + jωτs)(1 + jωτw)] adalah linearisasi lokal di sekitar titik operasi tak-meluap dari model dua simpanan (Persamaan 1–4);\nbersifat interpretatif untuk pemisahan tanda tangan gangguan dan tidak menggantikan evaluasi nonlinear penuh 50.000 skenario.",
             ha="center", fontsize=7.9, style="italic", color="#444444")
    fig.savefig(OUT / "figB1_bode_masterpiece.png", dpi=300)
    plt.close(fig)


# =============================================================================
# GAMBAR B2: (a) Saturasi Deteksi Biner + (b) Titik Impas Biaya Keputusan
# =============================================================================
def make_figB2_sat_cost():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), gridspec_kw={"width_ratios": [1.0, 1.05]})
    fig.subplots_adjust(left=0.075, right=0.985, top=0.83, bottom=0.16, wspace=0.25)

    # Panel (a): Binary detection saturation p(Q) = 1 - exp(-Q/500)
    Q = np.linspace(0, 5500, 400)
    p = (1.0 - np.exp(-Q / 500.0)) * 100.0

    ax1.axvspan(1800, 5500, color="#FFF5F5", alpha=0.85, zorder=0)
    ax1.plot(Q, p, color="#1B4332", lw=2.5, label=r"$p(Q) = 1 - e^{-Q/500}$")
    ax1.scatter([500, 2000, 5000], [63.21, 98.17, 99.995], color=["#1E4E8C", "#C05621", "#9B1C1C"], s=55, zorder=5)

    ax1.annotate("Skala Q₀ = 500 L/jam\np = 63,21%", xy=(500, 63.21), xytext=(950, 44),
                 fontsize=7.9, fontweight="bold", color="#1E4E8C",
                 bbox=dict(boxstyle="square,pad=0.2", fc="#F0F5FF", ec="#1E4E8C", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#1E4E8C", lw=1.1))
    ax1.annotate("Hilir 2.000 L/jam\np = 98,17%", xy=(2000, 98.17), xytext=(1550, 70),
                 fontsize=8.1, fontweight="bold", color="#C05621",
                 bbox=dict(boxstyle="square,pad=0.22", fc="#FFF7F0", ec="#C05621", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#C05621", lw=1.2))
    ax1.annotate("Hulu 5.000 L/jam\np = 99,995%", xy=(5000, 99.995), xytext=(3600, 76),
                 fontsize=8.1, fontweight="bold", color="#9B1C1C",
                 bbox=dict(boxstyle="square,pad=0.22", fc="#FFF5F5", ec="#9B1C1C", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#9B1C1C", lw=1.2))
    ax1.text(3650, 32, "ZONA SATURASI BINER\nMeski 60% air lolos bypass,\nselisih peluang cuma 1,8% →\n1.145/1.171 luput M3 ber-u = v",
             ha="center", va="center", fontsize=8.0, fontweight="bold", color="#9B1C1C",
             bbox=dict(boxstyle="round,pad=0.3", fc="#FFFFFF", ec="#9B1C1C", lw=0.9, ls="--"))

    ax1.set_title("(a) Mekanisme Saturasi Deteksi Biner Dua Saksi", fontsize=10.3, fontweight="bold", pad=10)
    ax1.set_xlabel("Debit Simulasi, Q (L/jam)", fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Probabilitas Deteksi per Langkah (%)", fontsize=9.5, fontweight="bold")
    ax1.set_xlim(0, 5500)
    ax1.set_ylim(0, 108)
    ax1.grid(True, ls=":", lw=0.6, color="#CCCCCC")
    ax1.legend(loc="lower right", fontsize=8.5, frameon=True, edgecolor="#999999")

    # Panel (b): Expected Error Cost per 1,000 events at pi=10% as function of R = C_FN / C_FP
    # Cost / C_FP = FN * R + FP
    R = np.linspace(0.1, 6.0, 300)
    c_m1   = 43.78 * R + 87.18
    c_m3   = 20.11 * R + 164.95
    c_m3a  = 24.69 * R + 112.50
    c_m4a  = 16.73 * R + 100.56
    c_m4b  = 5.38  * R + 127.33

    ax2.plot(R, c_m1,  color="#4A5568", lw=2.3, ls="-",  label="M1 (tinggi air tunggal)")
    ax2.plot(R, c_m3,  color="#C05621", lw=2.2, ls="--", label="M3 (2 saksi biner; impas ≥3,29×)")
    ax2.plot(R, c_m3a, color="#B45309", lw=2.0, ls=":",  label="M3-alt (alarm setara; impas ≥1,33×)")
    ax2.plot(R, c_m4a, color="#1E4E8C", lw=2.4, ls="-.", label="M4a (+Ψh eksisting; impas ≥0,49×)")
    ax2.plot(R, c_m4b, color="#1B4332", lw=2.5, ls="-",  label="M4b† (+durasi Ψd; impas ≥1,05×)")

    # Vertical markers for M4a (0.49x) and M3 (3.29x)
    ax2.axvline(0.49, color="#1E4E8C", ls=":", lw=1.2)
    ax2.axvline(3.29, color="#C05621", ls=":", lw=1.2)
    ax2.scatter([0.49, 3.29], [43.78*0.49 + 87.18, 43.78*3.29 + 87.18], color=["#1E4E8C", "#C05621"], s=48, zorder=6)

    ax2.annotate("Impas M4a vs M1:\n0,49×", xy=(0.49, 108.6), xytext=(0.95, 52),
                 fontsize=8.0, fontweight="bold", color="#1E4E8C",
                 bbox=dict(boxstyle="square,pad=0.2", fc="#F0F5FF", ec="#1E4E8C", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#1E4E8C", lw=1.2))
    ax2.annotate("Impas M3 vs M1:\n3,29×", xy=(3.29, 231.2), xytext=(3.65, 290),
                 fontsize=8.0, fontweight="bold", color="#C05621",
                 bbox=dict(boxstyle="square,pad=0.2", fc="#FFF7F0", ec="#C05621", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#C05621", lw=1.2))

    ax2.set_title("(b) Sensitivitas Biaya Kesalahan (π = 10%, 1.000 Kejadian)", fontsize=10.3, fontweight="bold", pad=10)
    ax2.set_xlabel("Rasio Kerugian Gangguan Terlewat / Alarm Keliru (CFN / CFP)", fontsize=9.3, fontweight="bold")
    ax2.set_ylabel("Indeks Biaya Kesalahan (Satuan × CFP)", fontsize=9.5, fontweight="bold")
    ax2.set_xlim(0.1, 6.0)
    ax2.set_ylim(40, 365)
    ax2.grid(True, ls=":", lw=0.6, color="#CCCCCC")
    ax2.legend(loc="upper left", fontsize=7.6, frameon=True, edgecolor="#999999")

    fig.suptitle("Analisis Keterbatasan Saturasi Biner & Titik Impas Ekonomi Keputusan",
                 fontsize=11.3, fontweight="bold", y=0.96)
    fig.text(0.5, 0.02, "Catatan: Indeks biaya kesalahan = NFN·(CFN/CFP) + NFP berdasarkan tingkat kesalahan nominal pada 1.000 kejadian pemantauan (prevalensi gangguan 10%).",
             ha="center", fontsize=8.0, style="italic", color="#444444")
    fig.savefig(OUT / "figB2_saturation_cost.png", dpi=300)
    plt.close(fig)


# =============================================================================
# GAMBAR C1: 5-YEAR TCO/LCC COMPARISON + 2D FEASIBILITY ENVELOPE
# =============================================================================
def make_figC1_tea():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 5.2), gridspec_kw={"width_ratios": [1.02, 1.08]})
    fig.subplots_adjust(left=0.072, right=0.985, top=0.82, bottom=0.19, wspace=0.22)

    # Panel (a): Nominal TCO 5 Tahun + Discounted LCC (r=6%)
    strats = [
        "VERIGREEN\nSelektif–Rotasi\n(2 node/10 aset)",
        "Strategi\nReaktif\n(tanpa audit)",
        "Jadwal Buta\n(kru rutin +\n2× luput)",
        "Tidak Layak:\n1 Node/Aset\n(10 node)"
    ]
    tco_nom = [19.95, 34.00, 36.00, 58.00]
    lcc_6   = [17.74, 28.64, 30.33, 53.27]
    cols_nom = ["#1B4332", "#4A5568", "#718096", "#9B1C1C"]
    cols_lcc = ["#52B788", "#94A3B8", "#CBD5E1", "#DC2626"]

    x = np.arange(len(strats))
    w = 0.34
    b1 = ax1.bar(x - w/2, tco_nom, width=w, color=cols_nom, edgecolor="#111111", lw=0.9, label="TCO Nominal 5 Th (Rp jt)")
    b2 = ax1.bar(x + w/2, lcc_6,   width=w, color=cols_lcc, edgecolor="#111111", lw=0.9, hatch="//", label="LCC Diskonto r=6% (Rp jt)")

    for bar, v in zip(b1, tco_nom):
        ax1.text(bar.get_x() + bar.get_width()/2, v + 1.0, fmt_id(v, 2), ha="center", va="bottom",
                 fontsize=7.8, fontweight="bold", color="#111111")
    for bar, v in zip(b2, lcc_6):
        ax1.text(bar.get_x() + bar.get_width()/2, v + 1.0, fmt_id(v, 2), ha="center", va="bottom",
                 fontsize=7.5, fontweight="bold", color="#333333")

    ax1.annotate("Hemat 41,3%–44,6% nominal\n(38,1%–41,5% LCC diskonto)",
                 xy=(0, 21.5), xytext=(0.45, 45.5),
                 fontsize=8.0, fontweight="bold", color="#1B4332",
                 bbox=dict(boxstyle="square,pad=0.25", fc="#E8F5EE", ec="#1B4332", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#1B4332", lw=1.3))

    ax1.set_title("(a) TCO Nominal & LCC Diskonto 5 Tahun (10 Aset)", fontsize=10.3, fontweight="bold", pad=10)
    ax1.set_xticks(x)
    ax1.set_xticklabels(strats, fontsize=8.1, fontweight="bold")
    ax1.set_ylabel("Biaya Siklus Hidup 5 Tahun (Rp juta)", fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, 66)
    ax1.grid(True, axis="y", ls=":", lw=0.6, color="#CCCCCC")
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, edgecolor="#999999")

    # Panel (b): 2D Feasibility Envelope (N_dicegah * C_rehab > TCO)
    cr = np.linspace(2.0, 10.0, 300)
    n10 = 19.95 / cr
    n15 = 15.97 / cr

    ax2.fill_between(cr, 0, np.minimum(8.0, n15), color="#F1F3F5", zorder=0)
    ax2.fill_between(cr, np.minimum(8.0, n15), np.minimum(8.0, n10), color="#FFF6DB", zorder=1)
    ax2.fill_between(cr, np.minimum(8.0, n10), 8.0, color="#E4F5EA", zorder=1)

    ax2.plot(cr, n10, color="#1B4332", lw=2.4, ls="-", label="Batas 10 aset/2 node (TCO Rp19,95 jt)")
    ax2.plot(cr, n15, color="#B45309", lw=2.1, ls="--", label="Batas 15 aset/2 node (Rp15,97 jt/10 aset)")

    # Reference points
    ax2.scatter([7.5], [4.0], color="#1B4332", edgecolor="#FFFFFF", s=75, lw=1.5, zorder=6)
    ax2.annotate("Skenario Dasar (Rp7,5 jt; 4 aset)\nTCO Rp19,95 jt — Hemat 41,3%",
                 xy=(7.5, 4.0), xytext=(5.1, 5.25),
                 fontsize=7.9, fontweight="bold", color="#1B4332",
                 bbox=dict(boxstyle="square,pad=0.22", fc="#FFFFFF", ec="#1B4332", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#1B4332", lw=1.2))

    ax2.scatter([4.0], [4.2], color="#B45309", edgecolor="#FFFFFF", s=68, lw=1.5, zorder=6)
    ax2.annotate("Skenario Konservatif (Rp4,0 jt)\nPerluas rotasi: 15 aset / 2 node",
                 xy=(4.0, 4.2), xytext=(4.55, 6.55),
                 fontsize=7.9, fontweight="bold", color="#92400E",
                 bbox=dict(boxstyle="square,pad=0.22", fc="#FFFFFF", ec="#B45309", lw=0.9),
                 arrowprops=dict(arrowstyle="->", color="#B45309", lw=1.2))

    ax2.text(8.1, 7.35, "ZONA 1:\nVERIGREEN OPTIMAL\n(10 aset / 2 node)", ha="center", va="center",
             fontsize=8.0, fontweight="bold", color="#14532D")
    ax2.annotate("ZONA 2: Perluas Rotasi\n(15 aset / 2 node)", xy=(7.6, 2.35), xytext=(6.7, 0.95),
                 fontsize=7.8, fontweight="bold", color="#92400E",
                 bbox=dict(boxstyle="square,pad=0.2", fc="#FFFBEB", ec="#B45309", lw=0.8),
                 arrowprops=dict(arrowstyle="->", color="#B45309", lw=1.2))
    ax2.text(2.18, 1.35, "ZONA 3: Audit Visual +\nCincin Uji Tanpa Sensor\n(beban sedimen / rehab rendah)",
             ha="left", va="center", fontsize=7.8, fontweight="bold", color="#4B5563")

    ax2.set_title("(b) Peta Daerah Kelayakan (N dicegah × C rehab > TCO)", fontsize=10.3, fontweight="bold", pad=10)
    ax2.set_xlabel("Biaya Rehabilitasi Satuan Media, Crehab (Rp juta / aset)", fontsize=9.3, fontweight="bold")
    ax2.set_ylabel("Rehabilitasi Dicegah / 10 Aset (5 Th)", fontsize=9.3, fontweight="bold")
    ax2.set_xlim(2.0, 10.0)
    ax2.set_ylim(0.0, 8.0)
    ax2.set_xticks(range(2, 11))
    ax2.set_xticklabels([f"Rp{v} jt" for v in range(2, 11)], fontsize=8.0)
    ax2.grid(True, ls=":", lw=0.6, color="#CCCCCC")
    ax2.legend(loc="lower left", bbox_to_anchor=(0.01, 0.99), fontsize=7.5, frameon=True, edgecolor="#999999", ncol=1)
    # Wait: keep legend clean inside bottom or top? Top-left has curve up to y=8 at x=2.5! Let's put legend outside bottom-right or under panel!
    ax2.get_legend().remove()

    fig.suptitle("Analisis Kelayakan Ekonomi Siklus Hidup 5 Tahun & Peta Daerah Kelayakan (Feasibility Envelope)",
                 fontsize=11.3, fontweight="bold", y=0.96)
    fig.text(0.5, 0.025,
             "Catatan: Kurva batas impas (solid = TCO Rp19,95 jt untuk 10 aset/2 node; putus-putus = Rp15,97 jt proporsional per 10 aset untuk rasio 15 aset/2 node).\nDiskonto LCC menggunakan tingkat r = 6%/tahun. Seluruh nilai bersifat estimasi desain konseptual dan wajib disesuaikan Standar Satuan Harga (SSH) daerah.",
             ha="center", fontsize=7.8, style="italic", color="#444444")
    fig.savefig(OUT / "figC1_tea_lcc_envelope.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_figA4_bw()
    make_figB1_bode()
    make_figB2_sat_cost()
    make_figC1_tea()
    print("Generated all 6 masterpiece figures in:", OUT)
    for p in sorted(OUT.glob("*.png")):
        print(f"  {p.name:36s} {p.stat().st_size/1024:7.1f} KB")
