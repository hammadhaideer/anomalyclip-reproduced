# AnomalyCLIP Reproduced

<p align="center">
  <img src="assets/evidence-archive.svg" alt="AnomalyCLIP public evidence archive" width="100%">
</p>

[![Verify public archive](https://github.com/hammadhaideer/anomalyclip-reproduced/actions/workflows/verify.yml/badge.svg)](https://github.com/hammadhaideer/anomalyclip-reproduced/actions/workflows/verify.yml)

Independent reproduction archive for **AnomalyCLIP: Object-agnostic Prompt Learning for Zero-shot Anomaly Detection**.

This repository focuses on the zero-shot industrial anomaly-detection evaluation used in our research workflow. It publishes cleaned result logs, aggregate summaries, source/checkpoint provenance notes, and a lightweight verification script.

## Reproduction status

The main reported configuration here is the paper-compatible final-layer evaluation. Multi-layer outputs are kept separately as diagnostic evidence because they were useful during reproduction debugging.

| Dataset | Protocol | Source checkpoint | Pixel AUROC | Pixel AUPRO | Image AUROC | Image AP |
|---|---|---:|---:|---:|---:|---:|
| MVTec-AD | final-layer | VisA | 91.1 | 81.4 | 91.6 | 96.4 |
| VisA | final-layer | MVTec-AD | 95.5 | 86.7 | 82.0 | 85.3 |
| MVTec-AD | multi-layer diagnostic | VisA | 88.2 | 80.5 | 91.6 | 96.4 |
| VisA | multi-layer diagnostic | MVTec-AD | 93.9 | 83.6 | 82.0 | 85.3 |

All values are percentages. Complete per-category tables are available in `results/raw/` and `results/diagnostic_raw/`.

## Scope

Included:

- Zero-shot anomaly detection on MVTec-AD and VisA.
- Image-level AUROC/AP.
- Pixel-level AUROC/AUPRO.
- Final-layer paper-compatible logs.
- Multi-layer diagnostic logs.
- Reproducibility/provenance documentation.

Not included:

- Upstream AnomalyCLIP source code.
- Pretrained checkpoint binaries.
- Dataset files.
- Training scripts beyond the original upstream implementation.

## Upstream source

Official project:

<https://github.com/zqhang/AnomalyCLIP>

Please obtain the upstream code and checkpoints from the official source and follow the authors' license and usage instructions.

## Results

Aggregate results are stored in:

```text
results/summary.csv
```

Raw sanitized logs are stored in:

```text
results/raw/
results/diagnostic_raw/
```

## Reproduction boundary

This is an evidence archive and verification wrapper, rather than a standalone AnomalyCLIP training or inference implementation. My public contribution here is the organization of final-layer and diagnostic records, aggregate tables, provenance notes, and the repository verifier; the original method belongs to the cited authors.

For a fresh inference run, obtain the upstream code, licensed data, and checkpoints separately. [SOURCE_PROVENANCE.md](SOURCE_PROVENANCE.md) records the backbone and evaluation settings, but does not pin an upstream commit or checkpoint digest. An exact source-and-weight reproduction cannot therefore be reconstructed from this archive alone. The lightweight `environment.yml` is for working with the archive, not the full upstream inference stack.

## Verification

Run:

GitHub Actions runs this archive verifier on pushes and pull requests. The check validates the published files and summary records; it does not rerun AnomalyCLIP inference.

```bash
python scripts/verify_repository.py
```

Expected output:

```text
Repository verification: PASSED
```

The verifier checks that required logs exist, aggregate results are present, no checkpoint binaries are included, and no local machine/user paths are leaked. It does not run the model or independently re-estimate the reported metrics from images.

## Repository layout

```text
.
├── assets/
│   └── evidence-archive.svg
├── results/
│   ├── raw/                    final-layer logs
│   ├── diagnostic_raw/          multi-layer diagnostic logs
│   └── summary.csv
├── scripts/
│   └── verify_repository.py
├── SOURCE_PROVENANCE.md
├── CITATION.cff
└── README.md
```

## Citation

If you use this repository, please cite the original AnomalyCLIP paper and this reproduction wrapper.

```bibtex
@inproceedings{zhou2024anomalyclip,
  title     = {AnomalyCLIP: Object-agnostic Prompt Learning for Zero-shot Anomaly Detection},
  author    = {Zhou, Qihang and Pang, Guansong and Tian, Yu and He, Shibo and Chen, Jiming},
  booktitle = {International Conference on Learning Representations},
  year      = {2024}
}
```

## License

The independently written documentation and verification utilities in this repository are released under the MIT License. This license does not apply to AnomalyCLIP, its checkpoints, CLIP, or benchmark datasets.
