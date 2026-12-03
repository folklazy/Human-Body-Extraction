# Project Overview & Engineering Status (`v1.0.0` — 2026-12-03)

| Module | Repository | Release Commit | Verified Engineering Evidence |
|---|---|---|---|
| 1. Person Instance Segmentation | [YOLO-Instance-Segmentation](https://github.com/folklazy/YOLO-Instance-Segmentation) | `4014c7b` | 17 models on MOTS20 (`60.373%` Mask AP) & CCTV600 (`TP 624` #1 coverage); 24 unit tests + CI |
| 2. Human Parsing | [Human-Parsing](https://github.com/folklazy/Human-Parsing) | `23a8330` | 9 models on CIHP VAL 5,000 & CCTV600; `QANet` #1 Upper (`62.93%`) & Lower (`55.98%`), ~39.5x faster than Sapiens2 1B; 6/6 pytest + CI |
| 3. Clothing Color Extraction | [Clothing-Color-Extraction](https://github.com/folklazy/Clothing-Color-Extraction) | `a4a2bf7` | 7 methods + CPU Timing V2 (`614/614` parity PASS); `M4` #1 Macro-F1 (`58.075%`, `2.3 ms` CPU) + `T4 MLP` #1 Strict Acc (`68.730%`); 33 tests + CI |
| 4. CCTV Dataset & QA | [CCTV-Ground-Truth-Dataset](https://github.com/folklazy/CCTV-Ground-Truth-Dataset) | `62fc350` | 600 images (`243` day / `357` night), `600/600` decode PASS, `0` duplicates, leakage-safe splitters; 64 tests + CI |
| 5. Full-Stack Web Platform | [Human-Body-Extraction-Web-Platform](https://github.com/folklazy/Human-Body-Extraction-Web-Platform) | `4900c50` | 262 passing full-suite tests, 31,458-file backup/restore verified, 24-attempt DB pool study; 14 pure-CPU CI checks |
| 6. Portfolio Hub | [Human-Body-Extraction](https://github.com/folklazy/Human-Body-Extraction) | `HEAD` | Registry, Architecture & `ADR-001`–`ADR-007`; automated link & privacy CI |
| 7. End-to-End Capstone | [A-Comparative-Study-of-YOLO-Based-Instance-Segmentation](https://github.com/folklazy/A-Comparative-Study-of-YOLO-Based-Instance-Segmentation) | `8042784` | Pinned `RELEASE_MANIFEST.json`, frozen `CONTRACTS.md`, consolidated QA report; 3/3 pytest + CI |

## Transparent Engineering Limitations & Future Work

- **GPU Acceleration Quality Parity:** Code default for `QANet` is FP32 batch <= 4; full end-to-end quality parity across FP16, TensorRT, and Triton serving paths remains a tracked engineering milestone.
- **Large-Scale CCTV Color Benchmark:** `M4` accuracy/Macro-F1 metrics (`67.59%` / `58.075%`) reflect the 614-region CCIHP oracle benchmark; broader labeled CCTV color ground truth is marked for future dataset expansion.
- **Data Privacy:** Raw company CCTV media and per-image annotations are intentionally kept off GitHub.
