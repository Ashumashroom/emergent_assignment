# BizIntel AI

Map-based business research and streaming business chat.

## Features
- Leaflet/OpenStreetMap map, draggable selected point, area search and 100-3000 m radius (500 m default).
- OSM category matches and demand anchors filtered by straight-line radius. Web search provides broader context, not guaranteed radius-specific evidence.
- Map queries try the [Private.coffee Overpass instance](https://overpass.private.coffee/) if the primary instance times out or returns an outage/incomplete response. Access and quota errors are not retried on another instance. Failed queries remain unavailable rather than being cached as zero shops.
- Groq + Tavily eight-agent reports with streamed progress, citations, partial failures and JSON export.
- Token-streaming chat, business-brief extraction, report-aware follow-ups and stale-report indicators.
- Candidate areas use a transparent exploratory heuristic, not verified vacant properties or proven commercial feasibility. Score: 60% min(anchor count/5, 1) + 40%/(1+competitor count), using 250 m around each mapped anchor.
- Optional financial calculations from user-entered estimates only.

## Local development
From repository root:
```
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python manage.py migrate
.venv/Scripts/python manage.py runserver
```
Create ignored root `.env` with `GROQ_API_KEY`, `TAVILY_API_KEY` and `GROQ_MODEL=openai/gpt-oss-20b`. Existing shell variables override `.env`.
In another terminal: `cd frontend`, `npm install`, `npm run dev`.
Frontend API base is configured with `VITE_API_BASE_URL`. Never put provider keys in Vite variables.

## Test
`.venv/Scripts/python manage.py test apps.research.tests`
`cd frontend` then `npm run build`.

## Hosted preview
Frontend: https://bizintel-ai-ashumashroom.web.app
API: https://bizintel-ai-api.onrender.com
Firebase project: bizintel-ai-ashumashroom.
Render: one worker, four threads; use production settings, generated DJANGO_SECRET_KEY and both Firebase HTTPS origins in CORS_ALLOWED_ORIGINS. Add provider keys in Render environment settings. Deploy the tested commit from codex/bizintel-foundation.

To publish frontend, set NODE_ENV=production and VITE_API_BASE_URL=https://bizintel-ai-api.onrender.com before building. Then run `npx firebase-tools deploy --only hosting --project bizintel-ai-ashumashroom` from repository root.

## Demo limits
Anonymous demonstration with one concurrent analysis, per-IP throttles and configurable daily process caps (20 analyses/100 chat messages). These reset on restart and are not a billing guarantee. Before larger deployment use authentication, a shared persistent rate-limit store and background jobs. No persistent chat/report history. Public map infrastructure has no availability guarantee. Cached search/map responses reduce calls. OSM does not provide complete shop coverage, product inventories, footfall, rent, income or vacancy data. All recommendations require independent local validation. Legacy Gemini endpoint remains local-only.
