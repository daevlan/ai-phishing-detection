from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import router

app = FastAPI(title="API Détection Phishing IA")

# Permet à l'interface web (HTML/PHP) de communiquer avec l'API sans blocage de sécurité
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclusion des routes
app.include_router(router, prefix="/api")

@app.get("/")
def read_root():
    return {"status": "L'API de détection de phishing est en ligne et opérationnelle !"}