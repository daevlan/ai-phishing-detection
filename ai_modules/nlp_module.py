import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pickle

def train_nlp_model():
    print("Démarrage de l'entraînement du module NLP...")
    
    # Chemin du dataset
    dataset_path = os.path.join("data_pipeline", "datasets", "phishing_features.csv")
    
    if not os.path.exists(dataset_path):
        print("Erreur : Le dataset n'existe pas.")
        return
        
    # 1. Chargement des données
    df = pd.read_csv(dataset_path)
    
    # Ici, l'entrée (X) est le texte brut de l'URL, et la cible (y) est toujours le label
    X = df['url'].astype(str)
    y = df['label']
    
    # 2. Division des données (80% entraînement, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Vectorisation : Découper les URLs en morceaux de mots pour que l'IA puisse les lire
    print("Analyse textuelle des URLs (Vectorisation TF-IDF)...")
    vectorizer = TfidfVectorizer(analyzer='char_wb', ngram_range=(3, 5), max_features=5000)
    
    # Transformation des textes en grands tableaux de nombres
    X_train_vectorized = vectorizer.fit_transform(X_train)
    X_test_vectorized = vectorizer.transform(X_test)
    
    # 4. Entraînement d'un modèle adapté au texte (Régression Logistique)
    print("Entraînement du modèle de classification textuelle...")
    nlp_model = LogisticRegression(max_iter=1000)
    nlp_model.fit(X_train_vectorized, y_train)
    
    # 5. Évaluation
    y_pred = nlp_model.predict(X_test_vectorized)
    accuracy = accuracy_score(y_test, y_pred)
    
    print("\n--- RAPPORT D'ENTRAÎNEMENT NLP ---")
    print(f"Précision globale de l'analyse textuelle : {accuracy * 100:.2f}%")
    
    # 6. Sauvegarde du modèle ET du vectoriseur (les deux sont indispensables pour l'API)
    model_dir = "ai_modules"
    with open(os.path.join(model_dir, "nlp_model.pkl"), 'wb') as f:
        pickle.dump(nlp_model, f)
    with open(os.path.join(model_dir, "nlp_vectorizer.pkl"), 'wb') as f:
        pickle.dump(vectorizer, f)
        
    print("Modèle NLP et Vectoriseur sauvegardés avec succès !")

if __name__ == "__main__":
    train_nlp_model()