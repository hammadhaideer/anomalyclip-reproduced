# Source provenance

This repository is an independent reproduction wrapper for AnomalyCLIP.

Official upstream repository:

<https://github.com/zqhang/AnomalyCLIP>

The upstream source code, checkpoints, CLIP backbone, and datasets are not redistributed here. Users should obtain those resources from their official sources and comply with their respective licenses.

## Reproduced evaluations

The reproduced logs were produced from an existing local AnomalyCLIP checkout using:

- Backbone: CLIP ViT-L/14@336px
- Image size: 518
- Context length: `n_ctx = 12`
- Text context length: `t_n_ctx = 4`
- Depth: 9
- Seed: 111
- Sigma: 4
- Metrics: image-pixel-level

Two protocol variants are archived:

1. `final-layer`: `feature_map_layer=[3]`
2. `multi-layer diagnostic`: `feature_map_layer=[0,1,2,3]`

The final-layer logs are the primary paper-compatible reproduction records.

## Archived outputs

Primary final-layer logs:

- `results/raw/mvtec.log`
- `results/raw/visa.log`

Diagnostic multi-layer logs:

- `results/diagnostic_raw/mvtec_multilayer.log`
- `results/diagnostic_raw/visa_multilayer.log`

Aggregate summary:

- `results/summary.csv`

No local machine paths, usernames, checkpoint binaries, or datasets should be committed.
