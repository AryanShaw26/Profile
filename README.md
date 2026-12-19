# Aryan Shaw — Portfolio

A responsive personal portfolio with a React + Vite frontend and FastAPI API.

## Run locally

Frontend:

```sh
cd frontend
npm install
npm run dev
```

Backend (Python 3.10+):

```sh
cd backend
python -m pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API routes: `GET /api/health`, `GET /api/profile`, and `GET /api/projects`.

The project cards and theme preference persist in the browser; light/dark mode is controlled from the header. Supplied resume records were used for project descriptions, stacks, credentials, and education. The portfolio links to the LinkedIn and GitHub URLs from the request. Live URLs are presented as supplied and should be checked before sharing.


