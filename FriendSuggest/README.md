# FriendSuggest
A full-stack social-network recommendation demo using two-hop graph BFS and mutual-friend ranking.

## Stack
- Backend: Python 3.10+, Flask, Flask-CORS
- Frontend: React 18, TypeScript, Vite, Recharts
- Algorithms: naive all-user scan and optimized two-hop BFS
- Tests: Python unittest
- Deployment: Render (backend), Vercel (frontend)

## Run locally (Windows PowerShell)

Backend terminal:
```powershell
cd backend
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m unittest discover -s tests -v
python run.py
```
If activation is blocked: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

Frontend terminal:
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. Backend runs at http://localhost:5000.

## Benchmarking
Quick smoke test:
```powershell
cd backend
python -m benchmarks.run_benchmarks --sizes 1000 10000 --queries 5 --repeats 1 --output ../benchmark-results-smoke
```
Required full benchmark:
```powershell
python -m benchmarks.run_benchmarks --queries 100 --repeats 5 --output ../benchmark-results
```
The full run uses the five required datasets: (1,000/3,000), (10,000/30,000), (50,000/200,000), (100,000/500,000), (500,000/2,000,000). The naive algorithm intentionally scans all users; the largest full run can take substantial time and memory. Smoke results are not a substitute for the required benchmark. Rankings are checked for equality before results are saved.

## API
- GET `/api/health`
- GET `/api/stats`
- GET `/api/users?search=1`
- GET `/api/recommendations/<user_id>?algorithm=bfs|naive`
- GET `/api/network/<user_id>`
- POST `/api/benchmark` JSON: `{"users":1000,"friendships":3000,"queries":5,"repeats":1}` (interactive endpoint is bounded for demo responsiveness).

## Benchmark metrics
Average latency, users examined, adjacency relationships inspected, unique candidates, peak traced Python allocation, and ranking equivalence. `tracemalloc` measures Python allocations, not total OS process RSS.

## Deploy
### Render backend
Create a Web Service from GitHub:
- Root directory: `backend`
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn run:app --bind 0.0.0.0:$PORT`
Test `https://YOUR-API.onrender.com/api/health`.

### Vercel frontend
Import the same repo:
- Root directory: `frontend`
- Framework: Vite
- Build: `npm run build`
- Output: `dist`
- Environment variable: `VITE_API_URL=https://YOUR-API.onrender.com/api`
Deploy.

CORS is permissive for this educational demo. Restrict allowed origins to your Vercel domain for production.

## Push to GitHub
Create an empty GitHub repository called `FriendSuggest` (do not initialize README/.gitignore/license). Extract this ZIP, open PowerShell in the extracted `FriendSuggest` folder, then:
```powershell
git init
git branch -M main
git add .
git commit -m "Initial FriendSuggest application"
git remote add origin https://github.com/YOUR-USERNAME/FriendSuggest.git
git push -u origin main
```
Replace `YOUR-USERNAME`. Never commit `.env`, passwords, tokens, or virtual environments.
