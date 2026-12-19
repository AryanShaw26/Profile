from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Aryan Shaw Portfolio API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["GET"], allow_headers=["*"])

PROJECTS = [
    {"name":"Sendora","category":"Full-stack","description":"Email campaign scheduling with delayed jobs, sender-aware limits, retry handling, and queue recovery.","technologies":["React","TypeScript","Express","Redis","BullMQ"],"github":"https://github.com/AryanShaw26/Sendora","demo":"https://sendora-nu.vercel.app/"},
    {"name":"RepoPilot","category":"AI & ML","description":"Repository analysis with configurable LLM providers, validated structured output, and optional semantic search.","technologies":["React","FastAPI","PostgreSQL","pgvector"],"github":"https://github.com/AryanShaw26/RepoPilot-","demo":"https://repo-pilot-isiv.vercel.app/"},
    {"name":"DocLens","category":"AI & ML","description":"Assistive lab-report information extraction with deterministic checks and plain-language explanations; not a diagnostic system.","technologies":["React","FastAPI","Gemini","Pydantic"],"github":"https://github.com/AryanShaw26/DocLens","demo":"https://doc-lens-frontend-rho.vercel.app/"},
    {"name":"ManageHub","category":"Full-stack","description":"Multi-tenant academic management with institution-scoped workspaces and role-based permissions.","technologies":["React","Node.js","PostgreSQL","Prisma"],"github":"https://github.com/AryanShaw26/ManageHub","demo":"https://managehub-1iou.onrender.com/"},
    {"name":"SmartPay","category":"Full-stack","description":"Digital wallet workflows for payments, QR transactions, transaction history, and spending analytics.","technologies":["React","Django REST Framework","PostgreSQL","JWT"],"github":"https://github.com/AryanShaw26/SmartPay","demo":"https://smart-pay-dusky.vercel.app/"},
    {"name":"AgroAI","category":"AI & ML","description":"Plant-image classification across 38 crop conditions with Grad-CAM and source-backed agricultural information.","technologies":["Python","PyTorch","FastAPI","Grad-CAM"],"github":"https://github.com/AryanShaw26/Agro-AI"},
]

class Profile(BaseModel):
    name: str = "Aryan Shaw"
    title: str = "Software Engineer"
    skills: list[str] = ["Python", "JavaScript", "React.js"]
    linkedin: str = "https://www.linkedin.com/in/aryan-shaw-923678286"
    github: str = "https://github.com/AryanShaw26"

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/projects")
def projects():
    return PROJECTS

@app.get("/api/profile", response_model=Profile)
def profile():
    return Profile()


