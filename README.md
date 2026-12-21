# VERIGREEN — Verified Green Infrastructure Audit (IEC ESCAPE UI 2026)

**Tim A A A Anooooo — Teknik Komputer, Universitas Brawijaya**
- Muhammad Raiz Belyaa (`245150307111055`)
- Bimo Satrio (`245150307111060`)
- Ferry Rizky Kurniawan (`245150307111051`)

## Overview
VERIGREEN (*Verified Green Infrastructure Audit*) is an evidence-based diagnostic and maintenance governance framework for tropical urban rain gardens combining:
1. **Dual-Witness Inlet Flow Sensing & Tiered Saturation Breaker (`M3 → M4a → M4b`)**: Exposes binary saturation at high discharge (`47.31%` inlet-only FN on `M3` with `1,145/1,171` equal `u = v`), resolved zero-hardware via peak ponding capture index `Ψ_h` (`M4a`: `16.73%` aggregate FN, `11.17%` FP, `0.49×` decision break-even vs `M1`, `73.96%` PPV under independent 2-of-3 storm confirmation) and proposed duration-ratio tiering `Ψ_d` (`M4b`: `5.38%` aggregate FN, `5.78%` inlet-only FN).
2. **Small-Signal Linearized Bode Analysis**: Separates inlet bypass (`−9.54 dB` uniform DC drop with zero phase shift) from media clogging (leftward cutoff `ω_c` shift and early phase lag).
3. **5-Year Lifecycle Economics & 2D TEA Feasibility Envelope**: `Rp19.95M` nominal TCO (`Rp17.74M` discounted LCC at `r = 6%`) for 2 split-head IP67 nodes rotating across 10 assets — `41.3%–44.6%` nominal savings vs reactive (`Rp34.00M`) and blind schedules (`Rp36.00M`), plus adaptive 15-asset rotation at `C_rehab = Rp4.0M`.
4. **Bio-Harvest & Fail-Safe Non-Potable Reuse Loop (`Permenkes RI No. 2/2023`)**: Anchored in verified Malang 2025 rainfall (`2,506.5 mm`; Nov `476.9 mm` vs Jul `3.8 mm` — `125×` contrast), harvesting `~40.5 m³/yr` via purple-pipe zero-cross-connection architecture with normally-closed fail-safe drainage bypass.
5. **Interactive 4D CAD / Hydro-Telemetry Showcase (`index.html` / `VERIGREEN.html`)**: 100% self-contained single-file bundle with embedded Three.js r128, 360° exploded CAD studio with camera presets, 2-panel interactive Bode plot, pure B&W ISO 5807 flowchart toggle, 180-minute Python-parity mass-balance simulator (`ε ≤ 2.73×10⁻¹² L`), 2D TEA Feasibility Envelope, Bio-Harvest fail-safe valve lab, 3-state recovery gate (`G = H × E × Q`), and Top-5 Jury Q&A Defense Console.

## Reproducibility
```bash
python verigreen_audit_v2.py
python generate_masterpiece_figures.py
python build_site.py
```
