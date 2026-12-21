"""
VERIGREEN v2.0 — Reproducible Hydro-Ecological Audit, Tiered Verification (M1–M4),
Linearized Two-Storage Bode Analysis, Decision-Cost Economics, and Publication Figures.

All metrics are computed on synthetic scenarios (not calibrated field data).
Original M1–M3 results (seed_cal=20261209, seed_test=20261210..20261214) are
reproduced bit-for-bit before evaluating tiered M4a (zero new hardware) and M4b.
"""
import csv
import json
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

ROOT = pathlib.Path(__file__).resolve().parent
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 1. TWO-STORAGE SYNTHETIC GENERATOR (BIT-EXACT ORIGINAL + EXTENDED SENSORS)
# ---------------------------------------------------------------------------
def generate(n, seed, shift=1.0, fail=0.04):
    rng = np.random.default_rng(seed)
    label = rng.integers(0, 4, n)
    inlet = (label & 1) > 0
    media = (label & 2) > 0
    wet = rng.uniform(0.08, 0.92, n)
    eta = np.where(inlet, rng.uniform(0.15, 0.65, n), rng.uniform(0.8, 1.0, n))
    k = rng.uniform(30, 75, n) * np.where(media, rng.uniform(0.12, 0.45, n), 1.0) * shift
    rain = rng.uniform(8, 48, n)
    dur = rng.integers(4, 13, n)
    area = 10.0
    cap = 1500.0
    wcap = 1400.0
    s = np.zeros(n)
    w = wet * wcap
    bypass = np.zeros(n)
    over = np.zeros(n)
    deep = np.zeros(n)
    total = np.zeros(n)
    u = np.zeros(n)
    v = np.zeros(n)
    peak = np.zeros(n)
    before = w.copy()
    h_end = np.zeros(n)
    h_later = np.zeros(n)
    dt = 1.0 / 12.0
    dur_u = np.zeros(n)
    dur_v = np.zeros(n)

    pattern = rng.uniform(0.65, 1.35, (12, n))
    denom = np.sum(pattern * (np.arange(12)[:, None] < dur), axis=0)
    for t in range(36):
        p = rain * pattern[t % 12] / denom * (t < dur) if t < 12 else np.zeros(n)
        run = p * 90.0
        direct = p * area
        capture = run * eta
        total += run + direct
        bypass += run - capture
        a = run / dt
        b = capture / dt
        u += (rng.random(n) < (1.0 - np.exp(-a / 500.0))) * (t < dur)
        v += (rng.random(n) < (1.0 - np.exp(-b / 500.0))) * (t < dur)
        avail = s + capture + direct
        f = np.minimum.reduce([
            avail,
            k * area * (1.0 - 0.8 * w / wcap) * (1.0 + 0.5 * np.minimum(avail / cap, 1.0)) * dt,
            np.maximum(0.0, wcap - w),
        ])
        w += f
        d = np.minimum(w, area * 18.0 * (w / wcap) ** 1.4 * dt)
        w -= d
        deep += d
        o = np.maximum(0.0, avail - f - cap)
        over += o
        s = avail - f - o
        peak = np.maximum(peak, s)
        if t == 11:
            h_end = s / area
        if t == 23:
            h_later = s / area
        if t < 12:
            dur_u += (1.0 - np.exp(-a / 2800.0)) * (t < dur)
            dur_v += (1.0 - np.exp(-b / 2800.0)) * (t < dur)

    residual = float(np.max(np.abs(total - (bypass + over + deep + s + w - before))))
    h_end_obs = np.maximum(0.0, h_end + rng.normal(0, 2, n))
    h_later_obs = np.maximum(0.0, h_later + rng.normal(0, 2, n))
    moist = np.clip(wet + rng.normal(0, 0.06, n), 0, 1)
    rate = h_end_obs - h_later_obs
    ratio = (v + 0.5) / (u + 0.5)
    valid = rng.random(n) > fail

    # Independent auxiliary RNG so original draws stay bit-identical
    rng2 = np.random.default_rng(seed + 99991)
    rain_obs = np.maximum(0.5, rain + rng2.normal(0, 0.05 * rain))
    h_peak_obs = np.maximum(0.0, peak / area + rng2.normal(0, 2, n))
    dur_u_obs = np.maximum(0.05, dur_u + rng2.normal(0, 0.12 * np.sqrt(np.maximum(dur_u, 0.1))))
    dur_v_obs = np.maximum(0.0, dur_v + rng2.normal(0, 0.12 * np.sqrt(np.maximum(dur_v, 0.1))))
    dur_ratio = (dur_v_obs + 0.15) / (dur_u_obs + 0.15)

    return dict(
        y=label, wet=moist, u=u, v=v, ratio=ratio, h=h_end_obs, h_peak=h_peak_obs,
        rate=rate, valid=valid, residual=residual, bypass=bypass, overflow=over,
        total=total, peak=peak, rain_obs=rain_obs, dur_ratio=dur_ratio
    )


def yield_index(d):
    """Normalized peak ponding yield relative to expected healthy storage response."""
    h_exp = np.minimum(150.0, np.maximum(10.0, 9.8 * d["rain_obs"] - 55.0 * (1.0 - 0.65 * d["wet"])))
    return d["h_peak"] / h_exp


def calibrate_all(cal):
    normal = (cal["y"] == 0) & cal["valid"]
    frac = 1.0 - cal["rate"] / np.maximum(cal["h"], 1.0)
    elig = normal & (cal["h"] >= 10)
    thr_m1 = float(np.quantile(frac[elig], 0.90))
    cuts_m2 = [
        float(np.quantile(frac[elig & (cal["wet"] >= lo) & (cal["wet"] < hi)], 0.90))
        for lo, hi in [(0.0, 0.5), (0.5, 1.01)]
    ]
    rat_m3 = float(np.quantile(cal["ratio"][normal & (cal["u"] >= 3)], 0.10))
    pars_orig = (thr_m1, cuts_m2, rat_m3)

    # Equal-alarm budget cap from M1 on calibration set
    cap = eval_metrics(cal, predict_rule(cal, "M1", pars_orig))["false_alert"]

    # M3-alt (exact equal_alarm.py grid search)
    best_m3a = None
    for q in np.linspace(0.90, 0.995, 20):
        cc = [float(np.quantile(frac[elig & (cal["wet"] >= lo) & (cal["wet"] < hi)], q))
              for lo, hi in [(0.0, 0.5), (0.5, 1.01)]]
        for rt in np.linspace(0.5, 1.0, 51):
            p = (thr_m1, cc, float(rt))
            m = eval_metrics(cal, predict_rule(cal, "M3", p))
            if m["false_alert"] <= cap + 1e-12:
                sc = (m["tp"], m["coverage"], -m["false_alert"])
                if best_m3a is None or sc > best_m3a[0]:
                    best_m3a = (sc, p)

    # M4a-budget: ZERO extra hardware — adds Peak-Ponding Yield tiebreaker when u==v
    yi_cal = yield_index(cal)
    sat_mask = normal & (cal["u"] >= 3) & (cal["rain_obs"] >= 16.0)
    best_m4a = None
    for q in np.linspace(0.92, 0.995, 16):
        cc = [float(np.quantile(frac[elig & (cal["wet"] >= lo) & (cal["wet"] < hi)], q))
              for lo, hi in [(0.0, 0.5), (0.5, 1.01)]]
        for rt in [0.85, 0.89, 0.92, 0.95]:
            for yq in [0.005, 0.01, 0.02, 0.03, 0.05]:
                yt = float(np.quantile(yi_cal[sat_mask], yq))
                p = dict(cuts=cc, rat=float(rt), yi=yt)
                m = eval_metrics(cal, predict_rule(cal, "M4a", p))
                if m["false_alert"] <= cap + 1e-12:
                    sc = (m["tp"], m["coverage"], -m["false_alert"])
                    if best_m4a is None or sc > best_m4a[0]:
                        best_m4a = (sc, p)

    # M4b-budget: Firmware/stage upgrade — adds sub-step active duration ratio
    best_m4b = None
    for q in np.linspace(0.92, 0.995, 16):
        cc = [float(np.quantile(frac[elig & (cal["wet"] >= lo) & (cal["wet"] < hi)], q))
              for lo, hi in [(0.0, 0.5), (0.5, 1.01)]]
        for rt in [0.85, 0.89, 0.92]:
            for yq in [0.005, 0.01, 0.02]:
                yt = float(np.quantile(yi_cal[sat_mask], yq))
                for dq in [0.005, 0.01, 0.02, 0.03, 0.05]:
                    dt_thr = float(np.quantile(cal["dur_ratio"][normal & (cal["u"] >= 3)], dq))
                    p = dict(cuts=cc, rat=float(rt), yi=yt, dr=dt_thr)
                    m = eval_metrics(cal, predict_rule(cal, "M4b", p))
                    if m["false_alert"] <= cap + 1e-12:
                        sc = (m["tp"], m["coverage"], -m["false_alert"])
                        if best_m4b is None or sc > best_m4b[0]:
                            best_m4b = (sc, p)

    return dict(
        orig=pars_orig,
        cal_alarm_budget=cap,
        m3_alt=best_m3a[1],
        m4a=best_m4a[1],
        m4b=best_m4b[1],
    )


def predict_rule(d, mode, pars):
    valid = d["valid"]
    enough = d["h"] >= 10.0
    f = 1.0 - d["rate"] / np.maximum(d["h"], 1.0)
    if mode in ("M1", "M2", "M3"):
        thr, cuts, rat = pars
        cutoff = thr if mode == "M1" else np.where(d["wet"] < 0.5, cuts[0], cuts[1])
        slow = enough & (f > cutoff)
        flag = slow.copy()
        decided = valid & enough
        if mode == "M3":
            suspect = (d["u"] >= 3) & (d["ratio"] < rat)
            flag |= suspect
            decided = valid & (enough | suspect)
        return np.where(decided, flag.astype(int), -1)
    else:
        cuts = pars["cuts"]
        rat = pars["rat"]
        yi_t = pars["yi"]
        cutoff = np.where(d["wet"] < 0.5, cuts[0], cuts[1])
        slow = enough & (f > cutoff)
        suspect = (d["u"] >= 3) & (d["ratio"] < rat)
        yi = yield_index(d)
        suspect |= (d["u"] >= 3) & (d["u"] == d["v"]) & (d["rain_obs"] >= 16.0) & (yi < yi_t)
        if mode == "M4b":
            suspect |= (d["u"] >= 3) & (d["dur_ratio"] < pars["dr"])
        flag = slow | suspect
        decided = valid & (enough | suspect)
        return np.where(decided, flag.astype(int), -1)


def eval_metrics(d, p):
    fault = d["y"] != 0
    healthy = ~fault
    decided = p != -1
    tp = int((fault & (p == 1)).sum())
    fn = int((fault & (p == 0)).sum())
    fp = int((healthy & (p == 1)).sum())
    tn = int((healthy & (p == 0)).sum())
    af = int((fault & ~decided).sum())
    ah = int((healthy & ~decided).sum())
    out = dict(
        n=len(p), fault=int(fault.sum()), healthy=int(healthy.sum()),
        tp=tp, fn=fn, fp=fp, tn=tn, abstain_fault=af, abstain_healthy=ah,
        coverage=float(decided.mean()),
        accuracy=float(((p == fault) & decided).sum() / max(1, decided.sum())),
        precision=float(tp / max(1, tp + fp)),
        tpr=float(tp / fault.sum()),
        false_normal=float(fn / fault.sum()),
        false_alert=float(fp / healthy.sum()),
    )
    for cls, cname in [(0, "healthy"), (1, "inlet"), (2, "media"), (3, "both")]:
        m = d["y"] == cls
        out[f"cls_{cname}"] = dict(
            n=int(m.sum()),
            normal=int((m & (p == 0)).sum()),
            alert=int((m & (p == 1)).sum()),
            hold=int((m & (p == -1)).sum()),
            normal_equal_uv=int((m & (p == 0) & (d["u"] == d["v"])).sum()),
        )
    return out


# ---------------------------------------------------------------------------
# 2. LINEARIZED TWO-STORAGE HYDRAULIC TRANSFER FUNCTION (BODE ANALYSIS)
# ---------------------------------------------------------------------------
def compute_bode():
    Ag, Smax, Wmax = 10.0, 1500.0, 1400.0
    s_star, w_star = 0.35, 0.55
    ws = np.logspace(-3, 1.5, 600)  # rad/hour
    specs = [
        ("healthy", "Taman Sehat (η = 1,00; K = 60 mm/jam)", 1.00, 60.0),
        ("clog", "Clogging Media (η = 1,00; K = 15 mm/jam)", 1.00, 15.0),
        ("bypass", "Bypass Inlet (η = 0,30; K = 60 mm/jam)", 0.30, 60.0),
    ]
    out = {"w_rad_h": ws.tolist(), "operating_point": {"s_star": s_star, "w_star": w_star}, "modes": {}}
    for key, label, eta, K in specs:
        gS = 0.5 * K * Ag * (1.0 - 0.8 * w_star) / Smax
        gW = 0.8 * K * Ag * (1.0 + 0.5 * s_star) / Wmax
        gD = 25.2 * Ag * (w_star ** 0.4) / Wmax
        b = gS + gW + gD
        c = gS * gD
        disc = np.sqrt(b * b - 4.0 * c)
        p1, p2 = float((b - disc) / 2.0), float((b + disc) / 2.0)

        jw = 1j * ws
        denom = -ws ** 2 + jw * b + c
        # H_filter(s) = dD(s)/dQr(s) : normalized subsurface filtration gain
        H_f = (eta * c) / denom
        # H_pond(s) = dS(s)/dQr(s) : ponding volume sensitivity (hours)
        H_p = (eta * (jw + gW + gD)) / denom

        mag_f_db = 20.0 * np.log10(np.maximum(np.abs(H_f), 1e-12))
        ph_f_deg = np.degrees(np.angle(H_f))
        mag_p_db = 20.0 * np.log10(np.maximum(np.abs(H_p), 1e-12))
        ph_p_deg = np.degrees(np.angle(H_p))

        dc_db = float(20.0 * np.log10(eta))
        idx_3db = int(np.argmin(np.abs(mag_f_db - (dc_db - 3.0))))
        wc = float(ws[idx_3db])
        out["modes"][key] = dict(
            label=label, eta=eta, K=K,
            gS=float(gS), gW=float(gW), gD=float(gD),
            poles=[-p1, -p2], dc_db=dc_db, wc_rad_h=wc, tau_h=float(1.0 / wc),
            mag_f_db=mag_f_db.tolist(), ph_f_deg=ph_f_deg.tolist(),
            mag_p_db=mag_p_db.tolist(), ph_p_deg=ph_p_deg.tolist(),
        )
    return out


# ---------------------------------------------------------------------------
# 3. PUBLICATION-GRADE FIGURES (300 DPI, CRISP SERIF, ZERO OVERLAP)
# ---------------------------------------------------------------------------
def setup_style():
    plt.rcParams.update({
        "font.family": "DejaVu Serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#2C3532",
        "axes.linewidth": 0.9,
        "grid.color": "#C5D0CC",
        "grid.linewidth": 0.6,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })


def plot_fig1_response_and_bode(bode):
    """Gambar 1: Two-panel Time-Domain Runoff + Frequency-Domain Bode Attenuation."""
    setup_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    fig.subplots_adjust(wspace=0.27, left=0.07, right=0.98, top=0.86, bottom=0.15)

    # Panel (a): Time-domain cumulative bypass + overflow (3,400 L reference scenario)
    t = np.arange(0, 61)
    curves = [
        (1.00, 600, "Referensi Sehat (η=1,0; q=600 L/jam)", "#0F766E", "-", 2.3),
        (1.00, 200, "Media Lambat / Clogging (q=200 L/jam)", "#D97706", "--", 2.2),
        (0.30, 600, "Bypass Inlet (η=0,30; cekungan kering)", "#C2410C", ":", 2.5),
    ]
    for eta, q, lbl, col, ls, lw in curves:
        byp = 3060.0 * (1.0 - eta) * t / 60.0
        rec = (3060.0 * eta + 340.0) * t / 60.0
        L = byp + np.maximum(0.0, rec - q * t / 60.0 - 1500.0)
        ax1.plot(t, L, label=lbl, color=col, linestyle=ls, linewidth=lw)

    # Direct right-edge endpoint labels (Tufte-style, zero line collisions)
    ax1.scatter([60, 60, 60], [2142, 1700, 1300], color=["#C2410C", "#D97706", "#0F766E"], s=28, zorder=6)
    ax1.text(61.5, 2142, "2.142 L\n(+842 L)", va="center", ha="left", fontsize=7.5, color="#9A3412", fontweight="bold")
    ax1.text(61.5, 1700, "1.700 L\n(+400 L)", va="center", ha="left", fontsize=7.5, color="#92400E", fontweight="bold")
    ax1.text(61.5, 1300, "1.300 L\n(acuan)", va="center", ha="left", fontsize=7.5, color="#0F766E", fontweight="bold")

    # Callout cleanly in the empty middle-left pocket below legend and above red curve
    ax1.annotate("Cekungan tidak meluap,\ntetapi 70% air lolos ke jalan!",
                 xy=(44, 1571), xytext=(3.0, 1320),
                 fontsize=7.5, color="#9A3412", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#C2410C", lw=1.0, connectionstyle="arc3,rad=-0.12"),
                 bbox=dict(boxstyle="round,pad=0.28", fc="#FFF7ED", ec="#C2410C", lw=0.7))

    ax1.set_title("(a) Domain Waktu: Limpasan Tak Tertangani (3.400 L)", pad=10)
    ax1.set_xlabel("Waktu sejak awal hujan seragam (menit)")
    ax1.set_ylabel("Bypass + luapan kumulatif, $L(t)$ [Liter]")
    ax1.set_xlim(0, 73)
    ax1.set_xticks([0, 10, 20, 30, 40, 50, 60])
    ax1.set_ylim(-60, 2650)
    ax1.grid(True, alpha=0.55)
    ax1.legend(loc="upper left", fontsize=7.3, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#CBD5E1")

    # Panel (b): Frequency-domain Bode Magnitude of H_filter(jw)
    ws = np.array(bode["w_rad_h"])
    ax2.axvspan(0.8, 3.5, color="#ECFDF5", alpha=0.85, zorder=0)
    ax2.text(1.70, -4.8, "Pita badai\n20–60 mnt", ha="center", va="top", fontsize=7.3, color="#065F46", style="italic")

    styles = [
        ("healthy", "Sehat ($\\omega_c$ = 0,025 rad/jam; DC = 0 dB)", "#0F766E", "-", 2.3),
        ("clog", "Clogging ($\\omega_c$ geser kiri → 0,016 rad/jam)", "#D97706", "--", 2.2),
        ("bypass", "Bypass Inlet (penguatan jatuh −10,46 dB)", "#C2410C", ":", 2.5),
    ]
    for key, lbl, col, ls, lw in styles:
        m = bode["modes"][key]
        ax2.semilogx(ws, m["mag_f_db"], label=lbl, color=col, linestyle=ls, linewidth=lw)

    ax2.axhline(-3.0, color="#64748B", lw=0.8, ls="-.")
    ax2.text(0.11, -1.8, "Batas −3 dB", fontsize=7.2, color="#475569", va="bottom")
    ax2.annotate("Penurunan pita lulus\n−10,46 dB (70% lolos)",
                 xy=(0.0045, -10.5), xytext=(0.0022, -29.0),
                 fontsize=7.5, color="#9A3412", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#C2410C", lw=1.0),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#FFF7ED", ec="#C2410C", lw=0.7))

    ax2.set_title("(b) Bode Plot: Penguatan Filter Resapan $|H_{\\mathrm{filter}}(j\\omega)|$", pad=10)
    ax2.set_xlabel("Frekuensi sudut masukan hujan, $\\omega$ [rad/jam] (skala log)")
    ax2.set_ylabel("Magnitudo, $20\\log_{10}|\\Delta D / \\Delta Q_r|$ [dB]")
    ax2.set_xlim(1e-3, 10)
    ax2.set_ylim(-60, 5)
    ax2.grid(True, which="both", alpha=0.45)
    ax2.legend(loc="lower left", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#CBD5E1")

    fig.savefig(FIG_DIR / "fig1_response_bode.png", dpi=300)
    plt.close(fig)


def plot_fig2_audit_and_cost(nom):
    """Gambar 2: Per-Class Audit (M1–M4b) + Decision-Cost Break-Even Curve."""
    setup_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), dpi=300)
    fig.subplots_adjust(wspace=0.26, left=0.07, right=0.98, top=0.85, bottom=0.18)

    methods = ["M1", "M2", "M3", "M4a", "M4b"]
    labels = ["M1\n(Tinggi Air)", "M2\n(+Lembap)", "M3\n(+2 Saksi)", "M4a*\n(+Yield $\\Psi_h$)", "M4b†\n(+Durasi)"]
    fn_all = [100 * nom[m]["false_normal"] for m in methods]
    fn_in = [100 * nom[m]["cls_inlet"]["normal"] / nom[m]["cls_inlet"]["n"] for m in methods]
    fp_all = [100 * nom[m]["false_alert"] for m in methods]

    x = np.arange(len(methods))
    w = 0.26
    b1 = ax1.bar(x - w, fn_all, w, label="Salah wajar total (FN)", color="#334155", edgecolor="black", lw=0.4)
    b2 = ax1.bar(x, fn_in, w, label="Salah wajar khusus inlet (FN-Inlet)", color="#C2410C", edgecolor="black", lw=0.4)
    b3 = ax1.bar(x + w, fp_all, w, label="Alarm keliru sehat (FP)", color="#0F766E", edgecolor="black", lw=0.4)

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            lbl_id = f"{h:.1f}".replace(".", ",")
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 1.4, lbl_id, ha="center", va="bottom", fontsize=6.6)

    ax1.annotate("Celah saturasi M3:\n47,3% inlet terlewat",
                 xy=(2.02, 52.8), xytext=(2.25, 68),
                 fontsize=7.3, color="#9A3412", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#C2410C", lw=0.95),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#FFF7ED", ec="#C2410C", lw=0.7))

    ax1.set_title("(a) Evaluasi 10.000 Skenario per Jenis Kesalahan", pad=12)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=7.9)
    ax1.set_ylabel("Persentase terhadap kelas asli (%)")
    ax1.set_ylim(0, 100)
    ax1.grid(axis="y", alpha=0.5)
    ax1.legend(loc="upper right", fontsize=7.1, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#CBD5E1")

    # Panel (b): Decision-Cost Ratio C_err / C_FP per 1,000 events at prevalence 10%
    ratios = np.linspace(0.2, 8.0, 200)
    pi = 0.10
    npos, nneg = 1000 * pi, 1000 * (1 - pi)
    cost_styles = [
        ("M1", "M1 (Tinggi Air saja)", "#64748B", "-.", 1.9),
        ("M3", "M3 (+Dua Saksi Biner)", "#D97706", "--", 2.1),
        ("M4a", "M4a* (+Yield $\\Psi_h$, tanpa sensor baru)", "#0F766E", "-", 2.4),
        ("M4b", "M4b† (+Durasi sub-langkah)", "#1D4ED8", ":", 2.1),
    ]
    c_vals = {}
    for m, lbl, col, ls, lw in cost_styles:
        fn_cnt = npos * nom[m]["false_normal"]
        fp_cnt = nneg * nom[m]["false_alert"]
        c_curve = fn_cnt * ratios + fp_cnt
        c_vals[m] = (fn_cnt, fp_cnt)
        ax2.plot(ratios, c_curve, label=lbl, color=col, linestyle=ls, linewidth=lw)

    be_m3 = (c_vals["M3"][1] - c_vals["M1"][1]) / (c_vals["M1"][0] - c_vals["M3"][0])
    be_m4a = (c_vals["M4a"][1] - c_vals["M1"][1]) / (c_vals["M1"][0] - c_vals["M4a"][0])
    y_be3 = c_vals["M1"][0] * be_m3 + c_vals["M1"][1]
    y_be4 = c_vals["M1"][0] * be_m4a + c_vals["M1"][1]
    ax2.scatter([be_m3, be_m4a], [y_be3, y_be4], color=["#D97706", "#0F766E"], s=40, zorder=6)

    be3_str = f"{be_m3:.2f}".replace(".", ",")
    be4_str = f"{be_m4a:.2f}".replace(".", ",")
    ax2.annotate(f"Impas M3 vs M1: {be3_str}×",
                 xy=(be_m3, y_be3), xytext=(4.35, 222),
                 fontsize=7.3, color="#92400E", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#D97706", lw=0.95),
                 bbox=dict(boxstyle="round,pad=0.22", fc="#FFFBEB", ec="#D97706", lw=0.7))
    ax2.annotate(f"Impas M4a vs M1: {be4_str}×",
                 xy=(be_m4a, y_be4), xytext=(0.95, 248),
                 fontsize=7.3, color="#065F46", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#0F766E", lw=0.95),
                 bbox=dict(boxstyle="round,pad=0.22", fc="#ECFDF5", ec="#0F766E", lw=0.7))

    ax2.set_title("(b) Biaya Kesalahan Keputusan (1.000 Kejadian, $\\pi = 10\\%$)", pad=12)
    ax2.set_xlabel("Rasio kerugian gangguan terlewat / alarm keliru ($C_{\\mathrm{FN}} / C_{\\mathrm{FP}}$)")
    ax2.set_ylabel("Biaya kesalahan relatif (satuan $\\times C_{\\mathrm{FP}}$)")
    ax2.set_xlim(0.2, 8.0)
    ax2.set_ylim(80, 480)
    ax2.grid(True, alpha=0.5)
    ax2.legend(loc="upper left", fontsize=7.1, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#CBD5E1")

    fig.text(0.5, 0.02, "*M4a memakai sensor eksisting (tanpa perangkat baru) pada anggaran alarm setara M1; †M4b adalah batas atas teoritis durasi sub-langkah.",
             ha="center", fontsize=7.3, style="italic", color="#475569")
    fig.savefig(FIG_DIR / "fig2_audit_cost.png", dpi=300)
    plt.close(fig)


def draw_box(ax, x, y, w, h, text, fc="#F8FAFC", ec="#1E293B", lw=1.1, fs=8.0, bold=False, tc="#0F172A"):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.07",
                         facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=tc, zorder=4, linespacing=1.30)


def draw_diamond(ax, cx, cy, hw, hh, text, fc="#FEF3C7", ec="#B45309", lw=1.1, fs=7.8):
    pts = [(cx, cy + hh), (cx + hw, cy), (cx, cy - hh), (cx - hw, cy)]
    poly = Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3)
    ax.add_patch(poly)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, fontweight="bold", color="#78350F", zorder=4, linespacing=1.22)


def draw_arrow(ax, x1, y1, x2, y2, label="", lx=None, ly=None, col="#334155", ls="-", rad=0.0, fs=7.2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=col, lw=1.15, linestyle=ls,
                                connectionstyle=f"arc3,rad={rad}"), zorder=2)
    if label:
        tx = (x1 + x2) / 2 if lx is None else lx
        ty = (y1 + y2) / 2 if ly is None else ly
        ax.text(tx, ty, label, ha="center", va="center", fontsize=fs, color=col, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.92), zorder=5)


def plot_figA1_architecture():
    """Gambar A1: Clean Split-Head IP67 & Two-Tier Architecture Diagram (Zero Overlap)."""
    setup_style()
    fig, ax = plt.subplots(figsize=(12.6, 6.2), dpi=300)
    ax.set_xlim(0, 12.6)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    # Zone containers with clear center gutter (x=6.05..6.65)
    zones = [
        (0.15, 3.30, 5.85, 2.75, "LAPIS 2 — NODE SPLIT-HEAD (PRIORITAS & ROTASI)", "#F0FDFA", "#0F766E"),
        (0.15, 0.18, 5.85, 2.75, "LAPIS 1 — PANTAU PASIF & SERVER ANALITIK", "#F8FAFC", "#334155"),
        (6.70, 0.18, 5.75, 5.87, "TATA KELOLA & PEMISAHAN WEWENANG", "#FFFBEB", "#B45309"),
    ]
    for x, y, w, h, title, fc, ec in zones:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor=fc, edgecolor=ec, linewidth=1.25, linestyle="--", zorder=1))
        ax.text(x + 0.16, y + h - 0.16, title, fontsize=8.0, fontweight="bold", color=ec, va="top")

    # Inside Zone 1 (Lapis 2 — Split-Head Hardware)
    draw_box(ax, 0.34, 4.62, 1.72, 0.96, "Saksi Hulu & Hilir\nBertudung Anti-Hujan\n(Deteksi Aliran)", fc="#CCFBF1", ec="#0F766E", fs=7.5)
    draw_box(ax, 2.22, 4.62, 1.72, 0.96, "VL53L1X (I²C 0x29)\n+ Sumur Pelampung\n& Penakar Hujan", fc="#CCFBF1", ec="#0F766E", fs=7.5)
    draw_box(ax, 4.10, 4.62, 1.72, 0.96, "2× Probe Lembap\n15 & 35 cm + ADC\nADS1115 (0x48)", fc="#CCFBF1", ec="#0F766E", fs=7.5)
    draw_box(ax, 0.42, 3.52, 5.30, 0.78, "Kotak Kendali IP67 (Freeboard ≥ 30 cm, Konektor Cepat)\nESP32 3,3 V • Log SD Cadangan • Baterai LiFePO4 Mode Tidur", fc="#0F766E", ec="#115E59", fs=7.6, bold=True, tc="white")

    draw_arrow(ax, 1.20, 4.62, 1.85, 4.30, col="#0F766E")
    draw_arrow(ax, 3.08, 4.62, 3.08, 4.30, col="#0F766E")
    draw_arrow(ax, 4.96, 4.62, 4.30, 4.30, col="#0F766E")

    # Inside Zone 2 (Lapis 1 & Analytics)
    draw_box(ax, 0.34, 1.50, 2.60, 0.98, "Lapis 1 (Tanpa Listrik)\nSkala Sedimen Forebay\n& Laporan Warga via QR", fc="white", ec="#475569", fs=7.5)
    draw_box(ax, 3.16, 1.50, 2.66, 0.98, "Mesin Diagnosis Bertingkat\nValiditas → M3/M4a ($\\Psi_h$)\n→ Konfirmasi 2-dari-3 Hujan", fc="#E0F2FE", ec="#0369A1", fs=7.5, bold=True)
    draw_box(ax, 0.42, 0.36, 5.30, 0.80, "Paspor Aset Digital (Pelengkap IHBI Permen ATR/BPN 14/2022)\nStatus Hidrologi, Ekologi, Bukti Uji & Riwayat Terpisah", fc="#1E293B", ec="#0F172A", fs=7.6, bold=True, tc="white")

    draw_arrow(ax, 4.49, 3.52, 4.49, 2.48, label="Wi-Fi / Log", lx=5.12, ly=3.02, col="#0369A1", fs=7.2)
    draw_arrow(ax, 1.64, 1.50, 2.10, 1.16, col="#475569")
    draw_arrow(ax, 4.49, 1.50, 4.00, 1.16, col="#0369A1")

    # Inside Zone 3 (Governance & Separation of Duties)
    draw_box(ax, 6.96, 4.62, 5.22, 0.96, "Aktor 1: Youth Green Auditors (15–20 Mhs/Semester)\nInspeksi Terarah, Cincin Infiltrasi (<15 L), Foto Titik Tetap,\nAudit Vegetasi & Penyusunan Berkas Bukti Independen", fc="white", ec="#B45309", fs=7.5)
    draw_box(ax, 6.96, 3.10, 5.22, 1.02, "Aktor 2: Pengelola Fasilitas / PPK (Pemegang Otoritas)\nVerifikasi Prioritas (Keselamatan → Risiko → Biaya),\nPenerbitan Perintah Kerja & Pengesahan Gerbang $G = H \\cdot E \\cdot Q$", fc="#FEF3C7", ec="#B45309", fs=7.5, bold=True)
    draw_box(ax, 6.96, 1.56, 2.48, 0.98, "Tiket Dinas PUPR\nBukaan Kanstin,\nForebay & Penguras", fc="#FFEDD5", ec="#C2410C", fs=7.5, bold=True)
    draw_box(ax, 9.70, 1.56, 2.48, 0.98, "Tiket Dinas DLH\nMedia Berpori, Mulsa\n& Penyulaman Flora", fc="#DCFCE7", ec="#15803D", fs=7.5, bold=True)
    draw_box(ax, 6.96, 0.36, 5.22, 0.80, "Uji Ulang Pascaperawatan (Kondisi Hujan Sebanding)\nLulus $H, E, Q$ + Tanda Tangan PPK → Tutup Temuan", fc="#15803D", ec="#14532D", fs=7.6, bold=True, tc="white")

    # Orthogonal cross-zone routing through dedicated center gutter (x=6.35)
    ax.plot([5.82, 6.35, 6.35], [1.99, 1.99, 5.10], color="#B45309", lw=1.25, zorder=2)
    draw_arrow(ax, 6.35, 5.10, 6.96, 5.10, col="#B45309")
    ax.text(6.35, 3.60, "Pemicu\nAudit", ha="center", va="center", fontsize=7.0, color="#B45309", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="#FDE68A", lw=0.6), zorder=5)

    draw_arrow(ax, 9.57, 4.62, 9.57, 4.12, label="Berkas Bukti", lx=10.35, ly=4.37, col="#B45309", fs=7.2)
    draw_arrow(ax, 8.20, 3.10, 8.20, 2.54, label="Inlet", lx=7.78, ly=2.82, col="#C2410C", fs=7.2)
    draw_arrow(ax, 10.94, 3.10, 10.94, 2.54, label="Media/Flora", lx=11.62, ly=2.82, col="#15803D", fs=7.2)
    draw_arrow(ax, 8.20, 1.56, 8.70, 1.16, col="#334155")
    draw_arrow(ax, 10.94, 1.56, 10.45, 1.16, col="#334155")
    draw_arrow(ax, 6.96, 0.76, 5.72, 0.76, label="Arsip", lx=6.34, ly=0.52, col="#15803D", ls="--", fs=7.1)

    fig.savefig(FIG_DIR / "figA1_architecture.png", dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def plot_figA2_flowchart():
    """Gambar A2: Tiered Verification & 3-State Recovery Gate Flowchart (Clean 3-Column Grid)."""
    setup_style()
    fig, ax = plt.subplots(figsize=(12.2, 9.2), dpi=300)
    ax.set_xlim(0, 12.2)
    ax.set_ylim(0, 9.2)
    ax.axis("off")

    ax.text(6.1, 8.95, "ALUR VERIFIKASI BERTINGKAT VERIGREEN (M3 → M4a) & GERBANG PEMULIHAN 3-STATUS",
            ha="center", va="center", fontsize=10.0, fontweight="bold", color="#0F172A")

    # Center spine x=6.10
    draw_box(ax, 2.50, 7.92, 7.20, 0.74, "1. Kejadian Hujan Lokal ($P_{\\mathrm{obs}}$) & Akuisisi Multi-Sensor\nRekam Saksi Hulu ($u$), Hilir ($v$), Tinggi Air ($h, h_{\\mathrm{peak}}$), & Lembap ($\\theta_0$)", fc="#E0F2FE", ec="#0369A1", fs=8.0, bold=True)

    # Gate 1
    draw_diamond(ax, 6.10, 6.90, 2.05, 0.50, "Data sahih &\n$h \\geq 10$ mm atau $u \\geq 3$?", fs=7.9)
    draw_box(ax, 9.05, 6.50, 2.95, 0.80, "TAHAN KEPUTUSAN (HOLD)\nCek sensor / audit visual\n(tidak dihitung vonis benar)", fc="#FEF3C7", ec="#B45309", fs=7.5, bold=True)

    # Gate 2
    draw_diamond(ax, 6.10, 5.52, 2.15, 0.52, "Rasio dua saksi\n$(v+0,5)/(u+0,5) < r^*$ ?", fs=7.9)

    # Gate 3 (Saturation tiebreaker)
    draw_diamond(ax, 6.10, 4.10, 2.35, 0.56, "Saturasi biner ($u = v \\geq 3$, $P \\geq 16$ mm)\n& Indeks Genangan $\\Psi_h < \\Psi^*$\natau Durasi $\\rho_\\tau < \\rho^*$ ?", fs=7.5)

    # Gate 4 (Media drawdown)
    draw_diamond(ax, 6.10, 2.68, 2.15, 0.50, "Sisa genangan $f > f^*(\\theta_0)$\n(ambang kering vs basah)?", fs=7.9)

    # Right branch: Normal
    draw_box(ax, 9.05, 2.28, 2.95, 0.80, "RESPONS HIDROLOGI WAJAR\nPantau berkala (jangan klaim\nsehat ekologis tanpa cek flora)", fc="#ECFDF5", ec="#0F766E", fs=7.4, bold=True)

    # Left column: Fault Action Track (x=0.20..3.15)
    draw_box(ax, 0.20, 4.78, 2.95, 1.05, "INDIKASI GANGGUAN\nKonfirmasi 2-dari-3 hujan\n(atau eskalasi QR warga)\n→ Pemicu Inspeksi Terarah", fc="#FFEDD5", ec="#C2410C", fs=7.6, bold=True)
    draw_box(ax, 0.20, 3.05, 2.95, 1.15, "INSPEKSI & PERAWATAN\n• PUPR: bukaan, forebay\n• DLH: media, vegetasi\n• Cincin infiltrasi (<15 L)\n  jika perlu bukti lokal", fc="#FFF7ED", ec="#C2410C", fs=7.5)

    # Bottom row: 3-state Recovery Gate (cleanly separated!)
    draw_box(ax, 0.20, 1.06, 5.45, 1.08, "GERBANG PEMULIHAN 3-STATUS: $G = H \\times E \\times Q$\nTiap indikator: [Lulus = 1] | [Gagal = 0] | [Belum = Tahan]\n• $H$: Uji ulang hujan sebanding  • $E$: Tutupan hidup, erosi, sedimen\n• $Q$: Log sensor, foto titik tetap & bukti lapangan sahih", fc="#F0FDFA", ec="#0F766E", fs=7.3, bold=True)
    draw_diamond(ax, 7.65, 1.60, 1.45, 0.48, "$H=1, E=1, Q=1$\n& Sah PPK?", fs=7.8)
    draw_box(ax, 4.70, 0.16, 6.20, 0.66, "TUTUP TEMUAN & PERBARUI PASPOR ASET DIGITAL\nArsipkan bukti hidroekologis → kembali ke pemantauan siklus berikutnya", fc="#15803D", ec="#14532D", fs=7.8, bold=True, tc="white")

    # Spine arrows
    draw_arrow(ax, 6.10, 7.92, 6.10, 7.40)
    draw_arrow(ax, 8.15, 6.90, 9.05, 6.90, label="Tidak", lx=8.60, ly=7.08, col="#B45309")
    draw_arrow(ax, 6.10, 6.40, 6.10, 6.04, label="Ya", lx=6.36, ly=6.22, col="#0F766E")
    draw_arrow(ax, 6.10, 5.00, 6.10, 4.66, label="Tidak", lx=6.45, ly=4.83, col="#334155")
    draw_arrow(ax, 6.10, 3.54, 6.10, 3.18, label="Tidak", lx=6.45, ly=3.36, col="#334155")
    draw_arrow(ax, 8.25, 2.68, 9.05, 2.68, label="Tidak", lx=8.65, ly=2.86, col="#0F766E")

    # Fault triggers cleanly routed into a left vertical bus x=3.45 -> INDIKASI GANGGUAN
    ax.plot([3.95, 3.45], [5.52, 5.52], color="#C2410C", lw=1.2, zorder=2)
    draw_arrow(ax, 3.45, 5.52, 3.15, 5.52, col="#C2410C")
    ax.text(3.62, 5.74, "Ya (Bypass)", ha="center", va="center", fontsize=7.0, color="#C2410C", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"), zorder=5)

    ax.plot([3.75, 3.45, 3.45], [4.10, 4.10, 5.20], color="#C2410C", lw=1.2, zorder=2)
    draw_arrow(ax, 3.45, 5.20, 3.15, 5.20, col="#C2410C")
    ax.text(3.52, 4.55, "Ya\n(Saturasi)", ha="center", va="center", fontsize=6.8, color="#C2410C", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"), zorder=5)

    ax.plot([3.95, 3.45, 3.45], [2.68, 2.68, 4.92], color="#C2410C", lw=1.2, zorder=2)
    draw_arrow(ax, 3.45, 4.92, 3.15, 4.92, col="#C2410C")
    ax.text(3.62, 2.92, "Ya (Media)", ha="center", va="center", fontsize=7.0, color="#C2410C", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"), zorder=5)

    # Action flow on left column
    draw_arrow(ax, 1.68, 4.78, 1.68, 4.20, col="#C2410C")
    draw_arrow(ax, 1.68, 3.05, 1.68, 2.14, col="#0F766E")

    # Bottom gate flow
    draw_arrow(ax, 5.65, 1.60, 6.20, 1.60, col="#0F766E")
    draw_arrow(ax, 7.65, 1.12, 7.65, 0.82, label="Ya (Lulus)", lx=8.28, ly=0.97, col="#15803D")

    # Gagal/Belum loop cleanly via bottom-left gutter without touching any diamond
    ax.plot([7.65, 7.65, 3.30, 3.30], [2.08, 2.22, 2.22, 3.55], color="#C2410C", ls="--", lw=1.15, zorder=2)
    draw_arrow(ax, 3.30, 3.55, 3.15, 3.55, col="#C2410C", ls="--")
    ax.text(5.40, 2.22, "Gagal / Belum Diketahui (Ulangi Inspeksi)", ha="center", va="center", fontsize=6.9,
            color="#C2410C", fontweight="bold", bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#FED7AA", lw=0.6), zorder=5)

    # HOLD repeated audit note cleanly on the right side without crossing center diamonds
    ax.annotate("", xy=(10.52, 5.35), xytext=(10.52, 6.50),
                arrowprops=dict(arrowstyle="-|>", color="#B45309", lw=1.1, ls=":"), zorder=2)
    draw_box(ax, 9.20, 4.65, 2.65, 0.68, "Jika HOLD berulang:\nEskalasi cek sensor &\naudit fisik oleh auditor", fc="#FFFBEB", ec="#D97706", lw=0.9, fs=7.1, tc="#92400E")

    fig.savefig(FIG_DIR / "figA2_flowchart.png", dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def plot_figA3_state_and_saturation():
    """Gambar A3: Clean Orthogonal UML State Machine + Binary Saturation Curve."""
    setup_style()
    fig = plt.figure(figsize=(11.6, 4.9), dpi=300)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.22, 1.0], wspace=0.22)
    ax1 = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1])

    # Panel (a): Clean Orthogonal State Machine with generous box widths
    ax1.set_xlim(0, 6.6)
    ax1.set_ylim(0, 5.5)
    ax1.axis("off")
    ax1.set_title("(a) Mesin Keadaan Siklus Aset (S0–S7)", pad=8, fontsize=10.0)

    draw_box(ax1, 2.15, 4.82, 2.30, 0.50, "S0: Siaga Hujan", fc="#F1F5F9", ec="#334155", fs=7.9, bold=True)
    draw_box(ax1, 2.15, 3.92, 2.30, 0.50, "S1: Rekam Kejadian", fc="#E0F2FE", ec="#0369A1", fs=7.9, bold=True)
    draw_box(ax1, 0.10, 2.90, 1.88, 0.58, "S2: Wajar\n(Pantau Berkala)", fc="#ECFDF5", ec="#0F766E", fs=7.4)
    draw_box(ax1, 2.26, 2.90, 1.98, 0.58, "S3: Tahan (Hold)\n(Bukti Tak Valid)", fc="#FEF3C7", ec="#B45309", fs=7.4)
    draw_box(ax1, 4.52, 2.90, 1.98, 0.58, "S4: Audit Terarah\n(2-dari-3 / QR)", fc="#FFEDD5", ec="#C2410C", fs=7.4, bold=True)
    draw_box(ax1, 4.52, 1.90, 1.98, 0.58, "S5: Perawatan\nDisetujui PPK", fc="#FFF7ED", ec="#C2410C", fs=7.4)
    draw_box(ax1, 1.65, 0.96, 3.30, 0.58, "S6: Uji Ulang $H, E, Q$\n(Kondisi Hujan Sebanding)", fc="#E0F2FE", ec="#0369A1", fs=7.5, bold=True)
    draw_box(ax1, 1.65, 0.10, 3.30, 0.52, "S7: Temuan Ditutup ($G = 1$)", fc="#15803D", ec="#14532D", fs=7.7, bold=True, tc="white")

    draw_arrow(ax1, 3.30, 4.82, 3.30, 4.42, label="Hujan", lx=3.68, ly=4.62, fs=7.0)
    draw_arrow(ax1, 2.50, 3.92, 1.05, 3.48, label="Wajar", lx=1.55, ly=3.75, col="#0F766E", fs=6.9)
    draw_arrow(ax1, 3.30, 3.92, 3.25, 3.48, label="Invalid", lx=3.66, ly=3.70, col="#B45309", fs=6.9)
    draw_arrow(ax1, 4.05, 3.92, 5.45, 3.48, label="Indikasi", lx=4.95, ly=3.75, col="#C2410C", fs=6.9)
    draw_arrow(ax1, 4.24, 3.19, 4.52, 3.19, col="#B45309")
    draw_arrow(ax1, 5.51, 2.90, 5.51, 2.48, label="Sah", lx=5.82, ly=2.69, col="#C2410C", fs=6.9)
    draw_arrow(ax1, 5.51, 1.90, 4.95, 1.25, label="Selesai", lx=5.65, ly=1.50, col="#0369A1", fs=6.9)
    draw_arrow(ax1, 3.30, 0.96, 3.30, 0.62, label="$G=1$", lx=3.68, ly=0.79, col="#15803D", fs=6.9)
    # Clean outside loopbacks
    draw_arrow(ax1, 0.15, 3.48, 2.15, 5.07, label="Siklus baru", lx=0.72, ly=4.48, col="#64748B", ls="--", rad=-0.22, fs=6.7)
    draw_arrow(ax1, 2.35, 1.54, 4.52, 3.00, label="Gagal ($G=0$)", lx=2.92, ly=2.22, col="#C2410C", ls="--", rad=-0.10, fs=6.7)
    draw_arrow(ax1, 1.65, 0.36, 0.25, 2.90, label="Arsip → S0", lx=0.72, ly=1.35, col="#15803D", ls=":", rad=-0.20, fs=6.7)

    # Panel (b): Binary Witness Saturation Curve p = 1 - exp(-Q/500) vs Q0=2800
    Q = np.linspace(0, 5500, 400)
    p_bin = 100.0 * (1.0 - np.exp(-Q / 500.0))
    p_dur = 100.0 * (1.0 - np.exp(-Q / 2800.0))
    ax2.plot(Q, p_bin, color="#C2410C", lw=2.3, label="Saksi biner M3: $p = 1 - e^{-Q/500}$")
    ax2.plot(Q, p_dur, color="#0F766E", lw=2.2, ls="--", label="Durasi sub-langkah M4b ($Q_0 = 2.800$)")

    q_up, q_dn = 5000.0, 2000.0
    p_up, p_dn = 100 * (1 - np.exp(-q_up / 500)), 100 * (1 - np.exp(-q_dn / 500))
    d_up, d_dn = 100 * (1 - np.exp(-q_up / 2800)), 100 * (1 - np.exp(-q_dn / 2800))
    ax2.scatter([q_dn, q_up], [p_dn, p_up], color="#C2410C", s=45, zorder=6)
    ax2.scatter([q_dn, q_up], [d_dn, d_up], color="#0F766E", s=45, zorder=6)
    ax2.axvspan(1800, 5500, color="#FEF2F2", alpha=0.55, zorder=0)

    pdn_s = f"{p_dn:.1f}".replace(".", ",")
    pup_s = f"{p_up:.2f}".replace(".", ",")
    ddn_s = f"{d_dn:.1f}".replace(".", ",")
    dup_s = f"{d_up:.1f}".replace(".", ",")

    # Put saturation callout cleanly ABOVE 100% line with generous ylim(0, 128) — ZERO curve overlap!
    ax2.annotate(f"Zona saturasi biner! Hilir 2.000 L/j ({pdn_s}%) ≈ Hulu 5.000 L/j ({pup_s}%)\n→ 1.145/1.171 kasus gagal inlet bernilai $u = v$",
                 xy=(3400, 99.9), xytext=(450, 111),
                 fontsize=7.0, color="#9A3412", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#C2410C", lw=0.95),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#FFF7ED", ec="#C2410C", lw=0.7))
    ax2.annotate(f"Selisih durasi terbaca:\n{ddn_s}% vs {dup_s}%",
                 xy=(2000, d_dn), xytext=(2850, 32),
                 fontsize=7.3, color="#065F46", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#0F766E", lw=0.95),
                 bbox=dict(boxstyle="round,pad=0.22", fc="#ECFDF5", ec="#0F766E", lw=0.7))

    ax2.set_title("(b) Mekanisme Saturasi Deteksi Biner vs Durasi", pad=8, fontsize=10.0)
    ax2.set_xlabel("Debit sesaat saluran, $Q$ [L/jam]")
    ax2.set_ylabel("Peluang / fraksi aktivasi saksi (%)")
    ax2.set_xlim(0, 5500)
    ax2.set_ylim(0, 128)
    ax2.set_yticks([0, 20, 40, 60, 80, 100])
    ax2.grid(True, alpha=0.5)
    ax2.legend(loc="lower right", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.95, edgecolor="#CBD5E1")

    fig.savefig(FIG_DIR / "figA3_state_saturation.png", dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def plot_figB1_full_bode(bode):
    """Gambar B1: Full 4-Panel Control-Systems Bode Plot (H_filter & H_pond)."""
    setup_style()
    fig, axs = plt.subplots(2, 2, figsize=(11.2, 6.6), dpi=300, sharex=True)
    fig.subplots_adjust(hspace=0.18, wspace=0.25, left=0.08, right=0.98, top=0.88, bottom=0.10)
    ws = np.array(bode["w_rad_h"])

    styles = [
        ("healthy", "Sehat ($\\eta=1,0$; $K=60$ mm/jam)", "#0F766E", "-", 2.2),
        ("clog", "Clogging ($\\eta=1,0$; $K=15$ mm/jam)", "#D97706", "--", 2.1),
        ("bypass", "Bypass Inlet ($\\eta=0,30$; $K=60$ mm/jam)", "#C2410C", ":", 2.4),
    ]

    for ax_row in axs:
        for ax in ax_row:
            ax.axvspan(0.8, 3.5, color="#F0FDFA", alpha=0.85, zorder=0)
            ax.grid(True, which="both", alpha=0.45)

    for key, lbl, col, ls, lw in styles:
        m = bode["modes"][key]
        axs[0, 0].semilogx(ws, m["mag_f_db"], label=lbl, color=col, ls=ls, lw=lw)
        axs[1, 0].semilogx(ws, m["ph_f_deg"], label=lbl, color=col, ls=ls, lw=lw)
        axs[0, 1].semilogx(ws, m["mag_p_db"], label=lbl, color=col, ls=ls, lw=lw)
        axs[1, 1].semilogx(ws, m["ph_p_deg"], label=lbl, color=col, ls=ls, lw=lw)

    # Panel A (Top-Left): |H_filter|
    axs[0, 0].axhline(-3.0, color="#64748B", lw=0.8, ls="-.")
    axs[0, 0].text(1.70, -6.0, "Pita badai\n20–60 mnt", ha="center", va="top", fontsize=7.0, color="#065F46", style="italic")
    axs[0, 0].set_title("A. Filter Resapan $H_{\\mathrm{filter}}(j\\omega) = \\Delta D(j\\omega)/\\Delta Q_r(j\\omega)$", pad=8)
    axs[0, 0].set_ylabel("Magnitudo [dB]")
    axs[0, 0].set_ylim(-60, 5)
    axs[0, 0].legend(loc="lower left", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.95)

    # Panel C (Bottom-Left): Phase H_filter
    axs[1, 0].annotate("Clogging: fase turun lebih awal\n→ respons resapan tertunda",
                       xy=(0.035, -75), xytext=(0.0014, -168),
                       fontsize=7.2, color="#92400E", fontweight="bold",
                       arrowprops=dict(arrowstyle="->", color="#D97706", lw=0.9),
                       bbox=dict(boxstyle="round,pad=0.22", fc="#FFFBEB", ec="#D97706", lw=0.7))
    axs[1, 0].set_ylabel("Fase $\\angle H_{\\mathrm{filter}}$ [derajat]")
    axs[1, 0].set_xlabel("Frekuensi sudut hujan, $\\omega$ [rad/jam]")
    axs[1, 0].set_ylim(-190, 10)
    axs[1, 0].set_yticks([0, -45, -90, -135, -180])

    # Panel B (Top-Right): |H_pond| with generous headroom so callouts NEVER touch title!
    axs[0, 1].set_title("B. Sensitivitas Genangan $H_{\\mathrm{pond}}(j\\omega) = \\Delta S(j\\omega)/\\Delta Q_r(j\\omega)$", pad=8)
    axs[0, 1].set_ylabel("Magnitudo [dB re 1 jam]")
    axs[0, 1].set_ylim(-44, 52)
    axs[0, 1].annotate("Clogging: genangan naik +5,0 dB\n(1,78×) pada hujan durasi panjang",
                       xy=(0.004, 35.7), xytext=(0.055, 34.5),
                       fontsize=7.1, color="#92400E", fontweight="bold",
                       arrowprops=dict(arrowstyle="->", color="#D97706", lw=0.95),
                       bbox=dict(boxstyle="round,pad=0.22", fc="#FFFBEB", ec="#D97706", lw=0.7))
    axs[0, 1].annotate("Bypass: genangan turun −10,5 dB\n(sensor tinggi air tertipu!)",
                       xy=(0.012, 19.6), xytext=(0.0014, -28.0),
                       fontsize=7.1, color="#9A3412", fontweight="bold",
                       arrowprops=dict(arrowstyle="->", color="#C2410C", lw=0.95),
                       bbox=dict(boxstyle="round,pad=0.22", fc="#FFF7ED", ec="#C2410C", lw=0.7))

    # Panel D (Bottom-Right): Phase H_pond
    axs[1, 1].annotate("Bypass tidak mengubah fase\n(hanya menurunkan amplitudo)",
                       xy=(0.03, -52), xytext=(0.0014, -85),
                       fontsize=7.1, color="#9A3412", fontweight="bold",
                       arrowprops=dict(arrowstyle="->", color="#C2410C", lw=0.9),
                       bbox=dict(boxstyle="round,pad=0.22", fc="#FFF7ED", ec="#C2410C", lw=0.7))
    axs[1, 1].set_ylabel("Fase $\\angle H_{\\mathrm{pond}}$ [derajat]")
    axs[1, 1].set_xlabel("Frekuensi sudut hujan, $\\omega$ [rad/jam]")
    axs[1, 1].set_ylim(-98, 10)
    axs[1, 1].set_yticks([0, -30, -60, -90])

    fig.suptitle("Bode Plot Linearisasi Model Dua Simpanan Taman Hujan (Titik Operasi $s^* = 0,35$; $w^* = 0,55$)",
                 fontsize=11.0, fontweight="bold", y=0.965)
    fig.savefig(FIG_DIR / "figB1_full_bode.png", dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 4. MAIN PIPELINE EXECUTION
# ---------------------------------------------------------------------------
def main():
    cal = generate(2000, 20261209)
    pars = calibrate_all(cal)
    test = generate(10000, 20261210)
    stress = generate(10000, 20261210, shift=0.75, fail=0.12)

    def run_all(d):
        return {
            "M1": eval_metrics(d, predict_rule(d, "M1", pars["orig"])),
            "M2": eval_metrics(d, predict_rule(d, "M2", pars["orig"])),
            "M3": eval_metrics(d, predict_rule(d, "M3", pars["orig"])),
            "M3_alt": eval_metrics(d, predict_rule(d, "M3", pars["m3_alt"])),
            "M4a": eval_metrics(d, predict_rule(d, "M4a", pars["m4a"])),
            "M4b": eval_metrics(d, predict_rule(d, "M4b", pars["m4b"])),
        }

    nom = run_all(test)
    str_res = run_all(stress)

    # 5-seed evaluation (50,000 scenarios)
    seeds_data = []
    for sd in range(20261210, 20261215):
        d = generate(10000, sd)
        seeds_data.append({"seed": sd, "metrics": run_all(d)})

    five_seed_avg = {}
    for m in ["M1", "M2", "M3", "M3_alt", "M4a", "M4b"]:
        five_seed_avg[m] = {
            k: float(np.mean([s["metrics"][m][k] for s in seeds_data]))
            for k in ["false_normal", "false_alert", "coverage", "accuracy", "precision", "tpr"]
        }
        five_seed_avg[m]["fn_inlet"] = float(np.mean([
            s["metrics"][m]["cls_inlet"]["normal"] / s["metrics"][m]["cls_inlet"]["n"]
            for s in seeds_data
        ]))
        five_seed_avg[m]["fn_media"] = float(np.mean([
            s["metrics"][m]["cls_media"]["normal"] / s["metrics"][m]["cls_media"]["n"]
            for s in seeds_data
        ]))
        five_seed_avg[m]["fn_both"] = float(np.mean([
            s["metrics"][m]["cls_both"]["normal"] / s["metrics"][m]["cls_both"]["n"]
            for s in seeds_data
        ]))

    bode = compute_bode()

    # Verify exact original assertions
    assert max(cal["residual"], test["residual"], stress["residual"]) < 1e-8
    assert nom["M1"]["fn"] == 3289 and nom["M3"]["fn"] == 1511
    assert nom["M3"]["cls_inlet"]["normal"] == 1171
    assert nom["M3"]["cls_inlet"]["normal_equal_uv"] == 1145

    # Export JSON & CSVs
    bundle = dict(
        mass_error_L=max(cal["residual"], test["residual"], stress["residual"]),
        calibration_alarm_budget=pars["cal_alarm_budget"],
        thresholds=pars,
        nominal=nom,
        stress=str_res,
        five_seed_avg=five_seed_avg,
    )
    (ROOT / "results_v2.json").write_text(json.dumps(bundle, indent=2), encoding="utf-8")
    (ROOT / "bode_response.json").write_text(json.dumps(bode, indent=2), encoding="utf-8")

    with (ROOT / "audit_kelas_v2.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Kelas", "Metode", "N", "Wajar", "Alarm", "Tahan", "Wajar_u_sama_v", "Persen_Wajar"])
        for cls_key, cls_lbl in [("healthy", "Sehat"), ("inlet", "Masuk"), ("media", "Media"), ("both", "Gabungan")]:
            for m in ["M1", "M2", "M3", "M3_alt", "M4a", "M4b"]:
                c = nom[m][f"cls_{cls_key}"]
                w.writerow([cls_lbl, m, c["n"], c["normal"], c["alert"], c["hold"],
                            c["normal_equal_uv"], round(100 * c["normal"] / c["n"], 2)])

    with (ROOT / "beban_ekonomi_v2.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Prevalensi", "Metode", "FN_per_1000", "FP_per_1000", "Total_Alarm", "Tahan", "PPV"])
        for pct in [1, 5, 10, 20, 50]:
            pos, neg = 10 * pct, 1000 - 10 * pct
            for m in ["M1", "M2", "M3", "M4a", "M4b"]:
                r = nom[m]
                tp = pos * r["tpr"]
                fn = pos * r["false_normal"]
                fp = neg * r["false_alert"]
                hld = pos * r["abstain_fault"] / r["fault"] + neg * r["abstain_healthy"] / r["healthy"]
                w.writerow([pct / 100, m, round(fn, 2), round(fp, 2), round(tp + fp, 2),
                            round(hld, 2), round(tp / max(1e-9, tp + fp), 4)])

    # Generate all 5 publication figures
    plot_fig1_response_and_bode(bode)
    plot_fig2_audit_and_cost(nom)
    plot_figA1_architecture()
    plot_figA2_flowchart()
    plot_figA3_state_and_saturation()
    plot_figB1_full_bode(bode)

    print("ALL VERIGREEN v2.0 AUDITS & 6 PUBLICATION FIGURES GENERATED SUCCESSFULLY!")
    print("Mass error max:", bundle["mass_error_L"])
    for m in ["M1", "M2", "M3", "M3_alt", "M4a", "M4b"]:
        r = five_seed_avg[m]
        print(f"5-seed {m:6s} | FN={r['false_normal']*100:5.2f}% (Inlet={r['fn_inlet']*100:5.2f}%, Media={r['fn_media']*100:5.2f}%) | FP={r['false_alert']*100:5.2f}% | Acc={r['accuracy']*100:5.2f}%")


if __name__ == "__main__":
    main()
