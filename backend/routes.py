from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import pickle
import re

router = APIRouter()

# Structure attendue pour la requête
class UrlRequest(BaseModel):
    url: str

# Fonction pour extraire les caractéristiques de l'URL à la volée
def extract_url_features(url):
    return {
        'url_length': len(str(url)),
        'qty_dot': str(url).count('.'),
        'qty_hyphen': str(url).count('-'),
        'contains_ip': 1 if re.search(r'https?://(?:\d{1,3}\.){3}\d{1,3}', str(url)) else 0
    }

# Chargement des modèles d'IA au démarrage
try:
    with open(os.path.join("ai_modules", "technical_model.pkl"), 'rb') as f:
        tech_model = pickle.load(f)
    with open(os.path.join("ai_modules", "nlp_model.pkl"), 'rb') as f:
        nlp_model = pickle.load(f)
    with open(os.path.join("ai_modules", "nlp_vectorizer.pkl"), 'rb') as f:
        nlp_vectorizer = pickle.load(f)
    print("Modèles d'IA chargés avec succès dans l'API Backend !")
except Exception as e:
    print(f"Attention, erreur de chargement des modèles : {e}")

@router.post("/predict")
async def predict_url(request: UrlRequest):
    url = request.url
    if not url:
        raise HTTPException(status_code=400, detail="L'URL ne peut pas être vide.")
    
    # 1. Prédiction via le Module Technique
    features = extract_url_features(url)
    features_input = [[features['url_length'], features['qty_dot'], features['qty_hyphen'], features['contains_ip']]]
    tech_pred = int(tech_model.predict(features_input)[0])
    
    # 2. Prédiction via le Module NLP
    url_vectorized = nlp_vectorizer.transform([url])
    nlp_pred = int(nlp_model.predict(url_vectorized)[0])
    
    # Vote majoritaire simple : si l'un des deux détecte un phishing, on lève l'alerte
    is_phishing = 1 if (tech_pred == 1 or nlp_pred == 1) else 0
    
    return {
        "url": url,
        "is_phishing": bool(is_phishing),
        "details": {
            "technical_module_phishing": bool(tech_pred),
            "nlp_module_phishing": bool(nlp_pred)
        }
    }