"""
Builds BOTH:
1. VERIGREEN.html — 100% self-contained offline single-file HTML (Three.js r128 embedded)
2. index.html — Ultra-fast production entry point for GitHub Pages / Vercel Edge CDN
   (references ./src/styles.css, ./src/engine_3d.js, ./src/app.js + Three.js r128 CDN with local fallback)
"""
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ASUS\.gemini\antigravity\scratch\verigreen-showcase")
SRC = ROOT / "src"

css = (SRC / "styles.css").read_text(encoding="utf-8")
body = (SRC / "body.html").read_text(encoding="utf-8")
three_js = (ROOT / "vendor_three_r128.js").read_text(encoding="utf-8")
engine_3d = (SRC / "engine_3d.js").read_text(encoding="utf-8")
app_js = (SRC / "app.js").read_text(encoding="utf-8")

# Sanity check: ensure zero AI-style '//' labels appear in visible HTML text
visible_html = re.sub(r"<!--.*?-->", "", body, flags=re.S)
visible_html_no_urls = re.sub(r"https?://\S+", "", visible_html)
assert "//" not in visible_html_no_urls, "Found '//' cliché in visible HTML!"

HEAD_COMMON = """  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="VERIGREEN — Diagnosis Dua Saksi Aliran, Studio CAD 4D Taman Hujan, Small-Signal Bode Plot, 2D TEA Feasibility Envelope & Modul Bio-Harvest Fail-Safe (IEC ESCAPE UI 2026)." />
  <title>VERIGREEN — Diagnosis Dua Saksi Aliran &amp; Studio CAD 4D Taman Hujan</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;600;700&family=Space+Grotesk:wght@400;500;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet" />"""

# 1. Offline single-file bundle
offline_html = f"""<!DOCTYPE html>
<html lang="id" data-theme="dark">
<head>
{HEAD_COMMON}
  <style>
{css}
  </style>
</head>
<body>
{body}
  <script>
{three_js}
  </script>
  <script>
{engine_3d}
  </script>
  <script>
{app_js}
  </script>
</body>
</html>
"""
(ROOT / "VERIGREEN.html").write_text(offline_html, encoding="utf-8")

# 2. Fast Vercel / GitHub static web entry
web_html = f"""<!DOCTYPE html>
<html lang="id" data-theme="dark">
<head>
{HEAD_COMMON}
  <link rel="stylesheet" href="./src/styles.css" />
</head>
<body>
{body}
  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js" crossorigin="anonymous"></script>
  <script>if (!window.THREE) {{ document.write('<script src="./vendor_three_r128.js"><\\/script>'); }}</script>
  <script src="./src/engine_3d.js"></script>
  <script src="./src/app.js"></script>
</body>
</html>
"""
(ROOT / "index.html").write_text(web_html, encoding="utf-8")

print(f"BUILT VERIGREEN.html ({len(offline_html):,} bytes offline) & index.html ({len(web_html):,} bytes web) — zero '//' clichés!")
