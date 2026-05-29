# Frontend

React/Next.js app for uploading images/videos and viewing predictions with
explainability overlays (Grad-CAM heatmaps), plus a small visitor/stats widget.

## Scaffold (pick one)

Next.js (recommended):

```bash
npx create-next-app@latest . --typescript --eslint --app
```

Or Vite + React:

```bash
npm create vite@latest . -- --template react-ts
```

## Talking to the backend

The FastAPI backend runs at `http://localhost:8000`. Set the base URL via an
env var (e.g. `NEXT_PUBLIC_API_URL`) and call:

- `POST /api/detect/image` — multipart upload, returns label + confidence + explanation URL
- `POST /api/detect/video`
- `GET  /api/stats/visitors`

Suggested structure once scaffolded:

```
src/
  components/      # Uploader, ResultCard, HeatmapView, StatsWidget
  lib/api.ts       # fetch wrappers for the backend
  app/ (or pages/) # routes
```
