# Backend (FastAPI)

Inference API for image/video AI-generation detection + visitor stats (Supabase).

## Run

```bash
cd backend
python -m venv .venv && .venv\Scripts\activate   # Windows
pip install -r requirements.txt
cp .env.example .env        # then fill in Supabase keys
uvicorn app.main:app --reload
```

Docs at http://localhost:8000/docs

## Layout

```
app/
  main.py            # FastAPI app + CORS + routers
  api/routes/        # detect.py, stats.py, health.py
  core/              # config (env), supabase_client
  services/          # detection (wraps ml inference), stats
  schemas/           # pydantic request/response models
  models/            # model loading wrappers / registry
uploads/             # temp uploaded media (gitignored)
```

The detection service imports the trained model from `../ml` (see
`ml/src/inference/predict.py`). Keep torch/timm versions in sync between
`backend/requirements.txt` and `ml/requirements.txt`.
