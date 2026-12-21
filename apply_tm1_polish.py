"""
Reads tm1_after_body.json and generates:
1. batch3_polish.json:
   - Winning booktabs borders (1 pt horizontal, 0 pt vertical, white bg, 3 pt padding)
   - Exact column widths (<= 395 pt inside A4 4-3-3-3 cm margins)
   - Native Google Docs SUBSCRIPT / SUPERSCRIPT on ALL equations & inline math symbols
   - keepWithNext on all headings, table titles, and image slots
2. Six bottom-up single-image batches (img_step_1.json .. img_step_6.json)
"""
import json
import pathlib
import re

SCRATCH = pathlib.Path(r"C:\Users\ASUS\.gemini\antigravity\brain\5791af7c-e08b-4b80-8558-9063e82aa4c2\scratch")
OUT_DIR = SCRATCH / "tm1_batches"
TAB_ID = "t.5gmcek6kz9bi"


def utf16_len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


def raw(req: dict):
    return {"op": "raw", "raw_request": req}


def rng(s: int, e: int):
    return {"startIndex": s, "endIndex": e, "tabId": TAB_ID}


def collect_paragraphs(elements):
    """Yield (para_el, full_text, runs_with_utf16_starts) recursively across body & tables."""
    for el in elements:
        if "paragraph" in el:
            p = el["paragraph"]
            txt_parts = []
            runs = []
            for r in p.get("elements", []):
                tr = r.get("textRun")
                if tr and "content" in tr:
                    runs.append((r["startIndex"], r["endIndex"], tr["content"]))
                    txt_parts.append(tr["content"])
            yield el, "".join(txt_parts), runs
        elif "table" in el:
            for row in el["table"].get("tableRows", []):
                for cell in row.get("tableCells", []):
                    yield from collect_paragraphs(cell.get("content", []))


def char_to_doc_idx(runs, full_text, char_pos):
    """Convert Python str index in full_text to exact Google Docs UTF-16 index."""
    acc = 0
    for s_idx, e_idx, content in runs:
        ln = len(content)
        if char_pos <= acc + ln:
            sub = content[: max(0, char_pos - acc)]
            return s_idx + utf16_len(sub)
        acc += ln
    return runs[-1][1] if runs else 1


def main():
    doc = json.loads((SCRATCH / "tm1_after_body.json").read_text(encoding="utf-8-sig"))
    manifest = json.loads((OUT_DIR / "post_manifest.json").read_text(encoding="utf-8"))
    content = doc["content"]

    ops = []

    # -------------------------------------------------------------------------
    # 1. BOOKTABS STYLING FOR ALL BODY/APPENDIX TABLES (skip Cover NIM Table #1)
    # -------------------------------------------------------------------------
    tables = [el for el in content if "table" in el]
    print(f"Found {len(tables)} total tables (1 cover + {len(tables)-1} body/appendix)")
    body_tables = tables[1:]
    assert len(body_tables) == len(manifest["tables"]), (
        f"Expected {len(manifest['tables'])} body tables, found {len(body_tables)}"
    )

    black_border = {
        "color": {"color": {"rgbColor": {"red": 0.01176, "green": 0.01176, "blue": 0.01176}}},
        "width": {"magnitude": 1.0, "unit": "PT"},
        "dashStyle": "SOLID",
    }
    no_border = {
        "color": {"color": {"rgbColor": {"red": 1.0, "green": 1.0, "blue": 1.0}}},
        "width": {"magnitude": 0.0, "unit": "PT"},
        "dashStyle": "SOLID",
    }
    pad3 = {"magnitude": 3.0, "unit": "PT"}

    for t_el, meta in zip(body_tables, manifest["tables"]):
        t_start = t_el["startIndex"]
        n_rows = len(t_el["table"]["tableRows"])
        n_cols = len(t_el["table"]["tableRows"][0]["tableCells"])
        # All cells: white bg, 1 pt black top/bottom, 0 pt left/right, 3 pt padding, vertical middle
        ops.append(raw({
            "updateTableCellStyle": {
                "tableRange": {
                    "tableCellLocation": {
                        "tableStartLocation": {"index": t_start, "tabId": TAB_ID},
                        "rowIndex": 0,
                        "columnIndex": 0,
                    },
                    "rowSpan": n_rows,
                    "columnSpan": n_cols,
                },
                "tableCellStyle": {
                    "backgroundColor": {"color": {"rgbColor": {"red": 1.0, "green": 1.0, "blue": 1.0}}},
                    "borderTop": black_border,
                    "borderBottom": black_border,
                    "borderLeft": no_border,
                    "borderRight": no_border,
                    "paddingTop": pad3,
                    "paddingBottom": pad3,
                    "paddingLeft": pad3,
                    "paddingRight": pad3,
                    "contentAlignment": "MIDDLE",
                },
                "fields": "backgroundColor,borderTop,borderBottom,borderLeft,borderRight,paddingTop,paddingBottom,paddingLeft,paddingRight,contentAlignment",
            }
        }))
        # Exact column widths
        for ci, w_pt in enumerate(meta["col_widths"]):
            ops.append(raw({
                "updateTableColumnProperties": {
                    "tableStartLocation": {"index": t_start, "tabId": TAB_ID},
                    "columnIndices": [ci],
                    "tableColumnProperties": {
                        "widthType": "FIXED_WIDTH",
                        "width": {"magnitude": float(w_pt), "unit": "PT"},
                    },
                    "fields": "widthType,width",
                }
            }))
        # Compact line spacing inside table cells + prevent row split across pages
        for r_i in range(n_rows):
            ops.append(raw({
                "updateTableRowStyle": {
                    "tableStartLocation": {"index": t_start, "tabId": TAB_ID},
                    "rowIndices": [r_i],
                    "tableRowStyle": {
                        "preventOverflow": True,
                    },
                    "fields": "preventOverflow",
                }
            }))
        # Table cell paragraph spacing
        for p_el, _, _ in collect_paragraphs([t_el]):
            ops.append(raw({
                "updateParagraphStyle": {
                    "range": rng(p_el["startIndex"], p_el["endIndex"]),
                    "paragraphStyle": {
                        "lineSpacing": 120,
                        "spaceAbove": {"magnitude": 0, "unit": "PT"},
                        "spaceBelow": {"magnitude": 0, "unit": "PT"},
                        "alignment": "START",
                        "indentFirstLine": {"magnitude": 0, "unit": "PT"},
                        "indentStart": {"magnitude": 0, "unit": "PT"},
                    },
                    "fields": "lineSpacing,spaceAbove,spaceBelow,alignment,indentFirstLine,indentStart",
                }
            }))

    # -------------------------------------------------------------------------
    # 2. KEEP-WITH-NEXT & NATIVE SUBSCRIPT/SUPERSCRIPT STYLING
    # -------------------------------------------------------------------------
    sub_patterns_prose = [
        # (regex matching whole token, group index to subscript)
        (r"Ψ(h|d)\b", 1),
        (r"\bC(FN|FP|rehab|0|t)\b", 1),
        (r"\bN(dicegah|FN|FP|hold)\b", 1),
        (r"\bτ(s|w)\b", 1),
        (r"\bω(c)\b", 1),
        (r"\bD(tanah)\b", 1),
        (r"\bU(panen|drain)\b", 1),
        (r"\bS(maks|awal|akhir)\b", 1),
        (r"\bW(maks|awal|akhir)\b", 1),
        (r"\bR(h)\b", 1),
        (r"\bA(c|g)\b", 1),
        (r"\bV(r|i)\b", 1),
        (r"\bP(k)\b", 1),
    ]

    eq_sub_patterns = [
        (r"\bV(r,k|i,k)\b", 1),
        (r"\bP(k)\b", 1),
        (r"\bA(c|g|k)\b", 1),
        (r"\bB(k)\b", 1),
        (r"\bS(k−1|k|maks|akhir|awal)\b", 1),
        (r"\bW(k−1|k|maks|akhir|awal)\b", 1),
        (r"\bF(k)\b", 1),
        (r"\bO(k)\b", 1),
        (r"\bD(k|tanah,k)\b", 1),
        (r"\bU(panen,k|drain,k)\b", 1),
        (r"\bR(h)\b", 1),
        (r"\br(aktual|referensi)\b", 1),
        (r"\bQ(keluar|masuk)\(", 1),
        (r"τ(s|w)\b", 1),
        (r"\bC(total|FN|FP|hold|operasi|0|t)\b", 1),
        (r"\bN(FN|FP|hold)\b", 1),
        (r"Σ\((t=1\.\.T)\)", 1),
    ]
    eq_sup_patterns = [
        (r"\)(1,4)\b", 1),
        (r"\(1 \+ r\)(t)\b", 1),
    ]

    img_slots_found = {}

    for p_el, full_txt, runs in collect_paragraphs(content):
        if p_el["startIndex"] < 440:
            continue
        stripped = full_txt.strip()

        # Detect image anchor paragraphs
        if stripped.startswith("[[IMG_GAMBAR_") and stripped.endswith("]]"):
            img_slots_found[stripped] = (p_el["startIndex"], p_el["endIndex"])
            ops.append(raw({
                "updateParagraphStyle": {
                    "range": rng(p_el["startIndex"], p_el["endIndex"]),
                    "paragraphStyle": {"keepWithNext": True, "alignment": "CENTER"},
                    "fields": "keepWithNext,alignment",
                }
            }))
            continue

        # keepWithNext on headings & table titles
        if (
            stripped in ("PENDAHULUAN", "ISI", "PENUTUPAN", "DAFTAR PUSTAKA", "LAMPIRAN")
            or re.match(r"^([1-4]\.|Lampiran [A-D]\.|Tabel [A-C0-9]+\.|B\.[12] |Modul Distribusi)", stripped)
        ):
            ops.append(raw({
                "updateParagraphStyle": {
                    "range": rng(p_el["startIndex"], p_el["endIndex"]),
                    "paragraphStyle": {"keepWithNext": True, "keepLinesTogether": True},
                    "fields": "keepWithNext,keepLinesTogether",
                }
            }))

        # Equation paragraphs: (1) .. (9)
        if re.match(r"^\([1-9]\)\s+", stripped):
            for pat, grp in eq_sub_patterns:
                for m in re.finditer(pat, full_txt):
                    ds = char_to_doc_idx(runs, full_txt, m.start(grp))
                    de = char_to_doc_idx(runs, full_txt, m.end(grp))
                    ops.append(raw({
                        "updateTextStyle": {
                            "range": rng(ds, de),
                            "textStyle": {"baselineOffset": "SUBSCRIPT"},
                            "fields": "baselineOffset",
                        }
                    }))
            for pat, grp in eq_sup_patterns:
                for m in re.finditer(pat, full_txt):
                    ds = char_to_doc_idx(runs, full_txt, m.start(grp))
                    de = char_to_doc_idx(runs, full_txt, m.end(grp))
                    ops.append(raw({
                        "updateTextStyle": {
                            "range": rng(ds, de),
                            "textStyle": {"baselineOffset": "SUPERSCRIPT"},
                            "fields": "baselineOffset",
                        }
                    }))
            # Italicize base mathematical variables inside equations (excluding eq number & min/maks)
            eq_body_start = full_txt.find(")") + 1
            for m in re.finditer(r"(?<![A-Za-z])([A-Za-z])(?=[,;·\s\)\(\[\]/=+\-−]|$)", full_txt[eq_body_start:]):
                abs_s = eq_body_start + m.start(1)
                abs_e = eq_body_start + m.end(1)
                ds = char_to_doc_idx(runs, full_txt, abs_s)
                de = char_to_doc_idx(runs, full_txt, abs_e)
                ops.append(raw({
                    "updateTextStyle": {
                        "range": rng(ds, de),
                        "textStyle": {"italic": True},
                        "fields": "italic",
                    }
                }))
        else:
            # Prose & table cells inline math subscripts
            for pat, grp in sub_patterns_prose:
                for m in re.finditer(pat, full_txt):
                    ds = char_to_doc_idx(runs, full_txt, m.start(grp))
                    de = char_to_doc_idx(runs, full_txt, m.end(grp))
                    ops.append(raw({
                        "updateTextStyle": {
                            "range": rng(ds, de),
                            "textStyle": {"baselineOffset": "SUBSCRIPT"},
                            "fields": "baselineOffset",
                        }
                    }))

    (OUT_DIR / "batch3_polish.json").write_text(json.dumps(ops, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote batch3_polish.json ({len(ops)} raw style ops)")

    # -------------------------------------------------------------------------
    # 3. 6 BOTTOM-UP SINGLE-IMAGE BATCHES (1 image per API call -> zero quota hit!)
    # -------------------------------------------------------------------------
    img_items = []
    for item in manifest["images"]:
        tok = item["token"]
        assert tok in img_slots_found, f"Missing image slot {tok}!"
        s, e = img_slots_found[tok]
        img_items.append((s, e, item))

    # Sort descending by startIndex so replacing bottom-up never shifts higher indices!
    img_items.sort(key=lambda x: x[0], reverse=True)
    for step_idx, (s, e, item) in enumerate(img_items, start=1):
        img_ops = [
            {"op": "delete-range", "start": s, "end": e - 1},
            {
                "op": "insert-image-from-file",
                "start": s,
                "image_path": item["file"],
                "image_width": item["width"],
            },
        ]
        out_f = OUT_DIR / f"batch4_img_{step_idx}.json"
        out_f.write_text(json.dumps(img_ops, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  Image step {step_idx}: {item['token']} at [{s}..{e}] <- {pathlib.Path(item['file']).name} ({item['width']} pt)")


if __name__ == "__main__":
    main()
