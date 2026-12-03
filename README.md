# Human Body Extraction from CCTV — Research & Engineering Portfolio Hub

![CI](https://github.com/folklazy/Human-Body-Extraction/actions/workflows/ci.yml/badge.svg)
![Domain](https://img.shields.io/badge/Domain-Computer%20Vision%20%26%20CCTV%20Analytics-6366F1)
![Stack](https://img.shields.io/badge/Stack-YOLO26x--Seg%20%7C%20QANet%20%7C%20M4%20LAB%20%7C%20FastAPI%20%7C%20React%20%7C%20PostgreSQL-10B981)
![Hardware](https://img.shields.io/badge/Target%20GPU-1x%20NVIDIA%20Tesla%20T4-76B900?logo=nvidia&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue)

**Central portfolio index, system architecture overview, and decision log for the end-to-end _Human Body Extraction from CCTV_ system — spanning 3 empirical computer-vision benchmarks, CCTV dataset engineering, and a production full-stack retrospective search web platform.**

ศูนย์รวมผลงานวิจัยและวิศวกรรมระบบ **Human Body Extraction from CCTV** ที่ครอบคลุมตั้งแต่การทดลองเปรียบเทียบโมเดล 3 ขั้นตอนหลัก (`17 YOLO` -> `9 Human Parsing` -> `7 Clothing Color`), วิศวกรรมข้อมูลและระบบ QA ไปจนถึงเว็บแอปพลิเคชันสำหรับวิเคราะห์และค้นหาย้อนหลัง

---

## End-to-End Pipeline Architecture

```mermaid
flowchart LR
    Input["CCTV Image / Video"] --> S1["1. Person Segmentation
YOLO26x-Seg"]
    S1 --> S2["2. Human Parsing
QANet CIHP HRNet-W48"]
    S2 --> S3["3. Clothing Color
M4 LAB Prototypes (CPU)
+ Observed RGB/HEX Palette"]
    S3 --> Web["4. Full-Stack Platform
React/TS · FastAPI · PostgreSQL
Smart 4-Lane Worker"]
```

*Scope focuses strictly on clothing & body appearance attributes for retrospective search — excluding biometric face recognition and cross-camera identity tracking.*

---

## Portfolio Repositories (`v1.0.0`)

| # | Workstream | Repository | Commit (`main`) | Key Highlights |
|---:|---|---|---:|---|
| 1 | **Person Instance Segmentation** | [YOLO-Instance-Segmentation](https://github.com/folklazy/YOLO-Instance-Segmentation) | `4014c7b` | 17 checkpoints across MOTS20 (`60.37%` Mask AP) & CCTV600 (`TP 624` #1 coverage) -> **`YOLO26x-Seg`** |
| 2 | **Human Parsing** | [Human-Parsing](https://github.com/folklazy/Human-Parsing) | `23a8330` | 9 checkpoints across CIHP 5,000 & CCTV600 -> **`QANet HRNet-W48`** (#1 Upper `62.93%`, #1 Lower `55.98%`, ~39.5x faster than Sapiens2 1B) |
| 3 | **Clothing Color Extraction** | [Clothing-Color-Extraction](https://github.com/folklazy/Clothing-Color-Extraction) | `a4a2bf7` | 7 methods + CPU Timing V2 -> **`M4 LAB Prototypes`** (#1 Macro-F1 `58.07%`, `2.3 ms` CPU) + **`T4 MLP`** (#1 Strict Acc `68.73%`) |
| 4 | **CCTV Dataset & QA Suite** | [CCTV-Ground-Truth-Dataset](https://github.com/folklazy/CCTV-Ground-Truth-Dataset) | `62fc350` | Annotation spec, JSON schemas, leakage-safe splitters & 64 passing QA tests (zero raw CCTV imagery) |
| 5 | **Full-Stack Web Platform** | [Human-Body-Extraction-Web-Platform](https://github.com/folklazy/Human-Body-Extraction-Web-Platform) | `4900c50` | React/TS + FastAPI (`api-contract-3`) + PostgreSQL + Smart 4-Lane Worker (**262 passing tests**, 31,458-file backup verified) |
| 6 | **Portfolio Hub** | **Human-Body-Extraction** *(This Repo)* | `HEAD` | Architecture overview, repository registry & `ADR-001`–`ADR-007` |
| 7 | **End-to-End Capstone** | [A-Comparative-Study-of-YOLO-Based-Instance-Segmentation](https://github.com/folklazy/A-Comparative-Study-of-YOLO-Based-Instance-Segmentation) | `8042784` | Pinned `RELEASE_MANIFEST.json`, frozen contracts & consolidated research/QA report |

---

## Architecture & Engineering Documentation

- [Repository Registry & SHA256 Matrix](REPOSITORY_REGISTRY.md) — Exact commits, checkpoint SHA256 digests & CI suites
- [Project Status & Engineering Roadmap](PROJECT_STATUS.md) — Verified evidence and transparent engineering limitations
- [System Architecture](docs/ARCHITECTURE.md) — End-to-end integration boundaries
- [Architecture Decision Log (`ADR-001`–`ADR-007`)](docs/DECISIONS.md) — Quantitative engineering trade-offs & stack rationale

---

## Privacy & Open-Source Hygiene

All seven repositories maintain clean single-commit v1.0.0 release snapshots with automated GitHub Actions CI, `MIT License`, zero raw company CCTV media, zero per-image camera annotations, zero internal endpoints/IPs, zero `.env` credentials, and zero binary model weights.
