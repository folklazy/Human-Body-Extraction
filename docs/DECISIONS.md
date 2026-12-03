# Architecture Decision Log

## ADR-001 — Modular Seven-Repository Architecture
**Decision:** Organize the project into 5 domain modules (YOLO Segmentation, Human Parsing, Clothing Color Extraction, CCTV Dataset & QA, Web Platform), 1 Portfolio Hub (`Human-Body-Extraction`), and 1 version-pinned End-to-End Capstone (`A-Comparative-Study-of-YOLO-Based-Instance-Segmentation`).

**Rationale:** Separates empirical benchmark evidence, data-engineering tooling, and full-stack application code by responsibility while offering a single pinned integration entrypoint.

## ADR-002 — Clean Release Packaging Separated from Experimental Archives
**Decision:** Publish curated release repositories rather than dumping raw experimental logs and multi-GB caches; retain original experimental archives read-only for scientific traceability.

**Rationale:** Ensures fast cloning, clean code navigation, and clear separation between production modules and exploratory drafts.

## ADR-003 — Reproducible Provenance & CI Hygiene
**Decision:** Every repository enforces automated pure-CPU contract/regression tests via GitHub Actions CI, records SHA256 digests for model checkpoints and canonical tables, and excludes temporary logs, local environments, and build caches.

**Rationale:** Guarantees reproducible engineering rigor and immediate verifiability without requiring GPU hardware or large weight downloads for CI.

## ADR-004 — Decoupled Web Platform & End-to-End Integration Manifest
**Decision:** Keep the full-stack application codebase in `Human-Body-Extraction-Web-Platform` while pinning cross-module contracts and release manifests in the Capstone repository without duplicating histories.

**Rationale:** Prevents drift between mirrored codebases while maintaining explicit versioned contracts (`YOLO -> QANet -> Color -> API/DB`).

## ADR-005 — Privacy-First Data & Infrastructure Hygiene
**Decision:** Strictly exclude raw company CCTV footage, per-image camera annotations, internal endpoints/IPs, `.env` credentials, and binary model weights from Git repositories.

**Rationale:** Enables open academic/portfolio presentation while fully protecting private operational data and third-party model licenses.

## ADR-006 — Scientific Measurement Integrity
**Decision:** Keep canonical benchmark metrics immutable and explicitly separate isolated model evaluations (MOTS20, CIHP 5,000, CCIHP 614, CCTV600) from end-to-end production system tests.

**Rationale:** Prevents conflating single-stage oracle benchmarks with full-pipeline latency or accuracy.

## ADR-007 — Selected End-to-End Runtime Stack & Reversible Color Switch
**Decision:** Pin the production pipeline stack to:
1. **Person Instance Segmentation:** `YOLO26x-Seg` (`yolo26x-seg.pt`, SHA256 `92b3de0065766a17180d6219858717dc9d03cdce8a3ca9576c97fd75aabb64f3`)
2. **Human Parsing:** `QANet_CIHP_HRNetW48_512x384` (`weights_latest.pth`, SHA256 `cf7374ea109e05c18f06f9b6aa4747336914fa0523663b01cc771513c1cec365`)
3. **Clothing Color Extraction (Web Live Default):** `M4 Category LAB Prototypes` (`BODY_COLOR_METHOD=m4_lab` on CPU, SHA256 `a61547feb9aa5fef1ff9546a4078f2a97416498314def87381e2e8c2af893bad`), displayed separately from **Observed Image Appearance (RGB/HEX + pixel fractions)**, with an explicit reversible switch to `T4_MLP_62_64_32_12_v1` (`BODY_COLOR_METHOD=t4_mlp`, SHA256 `4145b416f9020422e389210af6eab6adc6d92d6c37af6033f60ffc712969bfde`) that never mutates historical DB records.

**Rationale:**
- `YOLO26x-Seg` leads MOTS20 Mask AP (`60.373%`) & Recall (`84.629%`) and delivers the highest CCTV600 person coverage (`TP 624/769`) across 17 checkpoints.
- Across 9 checkpoints on **CIHP VAL 5,000** (`24,062` ROIs) and **CCTV600** (`763` ROIs), `M2FP` leads on CIHP (`75.02%` Macro4 / `68.16%` Native) but drops sharply to `42.07%` on CCTV600, whereas `QANet_CIHP_HRNetW48_512x384` achieves **#1 Upper (`62.93%`) and #1 Lower (`55.98%`) IoU** on CCTV600 at **~39.5x–56.7x faster latency** than `Sapiens2 1B` (`73.20 ms` CIHP / `103.00 ms` CCTV600).
- On harmonized CPU timing (`COLOR_SEVEN_METHOD_CPU_TIMING_V2`, 614/614 parity PASS), `M4` achieves **#1 Macro-F1 (`58.075%`)** at `2.34 ms` (CCIHP) / `2.29 ms` (CCTV600-first200) — **~6x faster on CPU** than `T4_MLP_62_64_32_12_v1` (`13.65 ms` / `14.09 ms`, Color Benchmark #1 Strict Accuracy `68.730%`).
