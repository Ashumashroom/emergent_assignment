# BizIntel AI

Continued in https://github.com/Ashumashroom/emergent_assignment.

## Implemented
- Responsive business brief and report interface; financial scenario and Gemini research modes.
- Validated API inputs, deterministic financial calculations, report JSON download for scenarios.
- Gemini orchestrator: five discovery specialists, followed by financial, risk and location synthesis (eight total). Each uses Google Search grounding; partial failures and missing citations are explicit.
- Existing experimental LangGraph code is preserved but not used by the new API. Its placeholder connectors must not be treated as real data.

## Run locally (two terminals)
```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python manage.py migrate
$env:GEMINI_API_KEY = "your-key"
.venv/Scripts/python manage.py runserver 127.0.0.1:8000
```
Do not commit your key. `.env.example` lists settings; `.env` is loaded automatically without overriding existing environment variables. Gemini model defaults to `gemini-3.5-flash-lite`; override with `GEMINI_MODEL` if needed.

```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. Optional frontend `.env.local`: `VITE_API_BASE_URL=http://127.0.0.1:8000`.

## Verification
```powershell
.venv/Scripts/python manage.py test apps.research.tests
cd frontend
npm run build
```
Tests cover financial outcomes, validation, credential/production gates, eight-agent sequencing and provider failures. Live Gemini calls require a valid key and available quota; mocked tests do not validate live results.

## Deployment preparation
Firebase Hosting configuration is included. Build the frontend with `VITE_API_BASE_URL` set to the HTTPS backend URL before deploying. No Firebase project is selected or deployed yet.

Render backend build: `pip install -r requirements.txt`; start: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`. Set `DJANGO_SECRET_KEY`, `ALLOWED_HOSTS` to the Render hostname, and `CORS_ALLOWED_ORIGINS` to the Firebase HTTPS origin. The scenario API is stateless. No production research history storage is enabled.

Live Gemini research is local-only until authenticated access, provider usage limits and durable job execution are implemented. A request can run multiple minutes and issue eight provider calls. Do not expose the development server publicly. Firebase/Render hosting plans do not determine Gemini usage charges.

## Remaining before production
Authenticated users, background jobs, saved reports and persistent database; live provider verification; claim-level citation review; comparable location scoring with verified inputs; source accuracy evaluation; Firebase and Render deployment.

Financial scenarios use user assumptions in a single selected currency, with constant monthly costs/revenue and full-budget investment. They exclude unentered startup costs, taxes and financing. Missing research is never replaced with invented location rankings.

## Hosted preview
Frontend: https://bizintel-ai-ashumashroom.web.app
Backend: https://bizintel-ai-api.onrender.com/api/health/

The public preview enables financial scenarios only. Gemini research remains unavailable in production. Render uses free compute and may take a minute to wake up.

Rebuild frontend with `VITE_API_BASE_URL=https://bizintel-ai-api.onrender.com`, then run `npx firebase-tools deploy --only hosting --project bizintel-ai-ashumashroom`. Render deploys branch `codex/bizintel-foundation`; trigger manual deployments from the dashboard for this public-repository connection.
