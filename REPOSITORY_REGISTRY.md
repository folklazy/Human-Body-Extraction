# Repository Registry (`v1.0.0` — 2026-12-03)

Complete technical registry of all seven repositories, pinned release commits, model SHA256 digests, and automated CI test suites.

## Pinned Portfolio Matrix

| # | Module | Repository | Pinned Commit (`main`) | Files | Selected Model / Artifact SHA256 | Automated Tests |
|---:|---|---|---:|---:|---|---|
| 1 | **YOLO Segmentation** | [YOLO-Instance-Segmentation](https://github.com/folklazy/YOLO-Instance-Segmentation) | `4014c7bd77ffd85c4919d832cc5e5e69278f6880` | 83 | `YOLO26x-Seg` (`92b3de0065766a17180d6219858717dc9d03cdce8a3ca9576c97fd75aabb64f3`) | 24 unittest checks + GitHub Actions CI |
| 2 | **Human Parsing** | [Human-Parsing](https://github.com/folklazy/Human-Parsing) | `23a8330e14ae5544f8c05658b5094f9e1c240335` | 71 | `QANet_CIHP_HRNetW48_512x384` (`cf7374ea109e05c18f06f9b6aa4747336914fa0523663b01cc771513c1cec365`) | 6/6 pytest (CIHP 5,000 + CCTV600) + CI |
| 3 | **Clothing Color** | [Clothing-Color-Extraction](https://github.com/folklazy/Clothing-Color-Extraction) | `a4a2bf7472dc3c1638483fc678a6d74d05144cf4` | 98 | Web Live: `M4` (`a61547fe...`) · Strict Acc #1: `T4_MLP` (`4145b416...`) | 30 unittest + 3 pytest + CI |
| 4 | **CCTV Dataset & QA** | [CCTV-Ground-Truth-Dataset](https://github.com/folklazy/CCTV-Ground-Truth-Dataset) | `62fc350e78b9e48decdec175c25086f8a3a0452f` | 71 | CCTV600 Spec, JSON Schemas, Data Card & QA (`0` raw CCTV files) | 61 unittest + 3 pytest + CI |
| 5 | **Web Platform** | [Human-Body-Extraction-Web-Platform](https://github.com/folklazy/Human-Body-Extraction-Web-Platform) | `4900c5059f1a4fc9ba32b0cc0bfe928c7ef51aa1` | 180 | React/TS + FastAPI (`api-contract-3`) + PostgreSQL + Smart 4-Lane Worker | 262 full-suite tests; 14 pure-CPU CI checks |
| 6 | **Portfolio Hub** | [Human-Body-Extraction](https://github.com/folklazy/Human-Body-Extraction) | `HEAD` | — | Architecture overview, registry & `ADR-001`–`ADR-007` | `scripts/validate_hub.py` + CI |
| 7 | **End-to-End Capstone** | [A-Comparative-Study-of-YOLO-Based-Instance-Segmentation](https://github.com/folklazy/A-Comparative-Study-of-YOLO-Based-Instance-Segmentation) | `8042784eae2113e5ab1667438ee1d9f354bd55fa` | 14 | Pinned `RELEASE_MANIFEST.json`, `CONTRACTS.md` & Consolidated QA | 3/3 pytest contract & privacy checks + CI |

## Scientific & Privacy Boundaries

- **Zero binary model weights** (`*.pt`, `*.pth`, `*.safetensors`, `*.onnx`, `*.engine`) are stored in Git; exact SHA256 digests are pinned in `models/MANIFEST.json` and `manifests/RELEASE_MANIFEST.json`.
- **Zero raw CCTV media, per-image camera annotations, internal endpoints/IPs, or `.env` secrets** exist anywhere in repository contents or history.
