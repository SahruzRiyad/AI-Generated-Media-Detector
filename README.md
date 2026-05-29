# AI-Generated-Media-Detector

**Generalized and Explainable Detection of AI-Generated Images and Deepfake Videos Using Deep Learning.**

Deep learning models to classify real vs. AI-generated images/videos, with
cross-generator generalization and explainable predictions (Grad-CAM / attention).
Trained on public datasets using modern architectures (CNNs, Vision Transformers).
A demo, not a production system.

## Components

| Folder      | What it is |
|-------------|------------|
| `ml/`       | Dataset prep, model training, evaluation, explainability, shared inference code |
| `backend/`  | FastAPI service: detection endpoints + visitor/usage stats (Supabase) |
| `frontend/` | React/Next.js UI: upload image/video, view prediction + explanation |
| `supabase/` | Database schema (`schema.sql`) and migrations |
| `scripts/`  | Helper scripts (dataset download, etc.) |
| `docs/`     | Notes, diagrams, write-up |

## Structure

```
AI-Generated-Media-Detector/
├── ml/
│   ├── data/{raw,processed}/      # datasets (gitignored)
│   ├── notebooks/                 # EDA / experiments
│   ├── configs/                   # yaml experiment configs
│   ├── src/
│   │   ├── data/                  # datasets, transforms
│   │   ├── models/                # cnn, vit, video, registry
│   │   ├── training/              # train.py
│   │   ├── evaluation/            # metrics, evaluate (incl. OOD generalization)
│   │   ├── explainability/        # gradcam, attention
│   │   ├── inference/             # predict.py (shared with backend)
│   │   └── utils/
│   ├── checkpoints/               # saved weights (gitignored)
│   └── experiments/               # logs/runs (gitignored)
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/routes/            # detect, stats, health
│   │   ├── core/                  # config, supabase_client
│   │   ├── services/              # detection (wraps ml), stats
│   │   ├── schemas/               # pydantic models
│   │   └── models/
│   ├── uploads/                   # temp media (gitignored)
│   └── .env.example
├── frontend/                      # React/Next.js app (scaffold separately)
├── supabase/
│   ├── schema.sql
│   └── migrations/
├── scripts/
└── docs/
```

## Quickstart

1. **ML** — see `ml/README.md` (train + evaluate models).
2. **Backend** — see `backend/README.md` (`uvicorn app.main:app --reload`).
3. **Frontend** — see `frontend/README.md` (scaffold Next.js, point it at the API).
4. **DB** — run `supabase/schema.sql` in your Supabase project, put keys in `backend/.env`.
