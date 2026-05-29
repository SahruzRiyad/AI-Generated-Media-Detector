# ML

Training, evaluation, and explainability for real vs. AI-generated image /
deepfake video detection.

## Setup

```bash
cd ml
python -m venv .venv && .venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

## Workflow

```bash
python scripts/download_data.py            # (from repo root) fetch datasets -> ml/data/raw
python -m src.training.train --config configs/base.yaml
python -m src.evaluation.evaluate --checkpoint checkpoints/best.pth --config configs/base.yaml
```

## Layout

```
data/raw, data/processed   # datasets (gitignored)
notebooks/                 # EDA / experiments
configs/                   # yaml experiment configs
src/
  data/          # datasets.py, transforms.py
  models/        # cnn.py, vit.py, video.py, registry.py
  training/      # train.py
  evaluation/    # metrics.py, evaluate.py  (incl. cross-generator/OOD eval)
  explainability/# gradcam.py (Grad-CAM, attention rollout)
  inference/     # predict.py (shared with backend)
  utils/         # seed.py
checkpoints/               # saved weights (gitignored)
experiments/               # logs/runs (gitignored)
```

The "generalization" goal: train on some generators, evaluate on *unseen*
generators via `eval.ood_datasets` in the config.
