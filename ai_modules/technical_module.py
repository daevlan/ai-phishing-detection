import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import pickle

def train_technical_model():
    print("Démarrage de l'entraînement du module technique (IA)...")
    
    # Chemin du dataset
    dataset_path = os.path.join("data_pipeline", "datasets", "phishing_features.csv")
    
    if not os.path.exists(dataset_path):
        print("Erreur : Le dataset n'existe pas. Lancez d'abord preprocess.py.")
        return
        
    # 1. Chargement des données
    df = pd.read_csv(dataset_path)
    
    # Séparation des fonctionnalités (X) et de la cible à prédire (y)
    X = df[['url_length', 'qty_dot', 'qty_hyphen', 'contains_ip']]
    y = df['label']
    
    # 2. Division des données : 80% pour l'entraînement, 20% pour tester l'IA
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Création et entraînement de l'IA (Random Forest)
    print("Entraînement de la Forêt Aléatoire en cours...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # 4. Évaluation du modèle
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print("\n--- RAPPORT D'ENTRAÎNEMENT ---")
    print(f"Précision globale du modèle (Accuracy) : {accuracy * 100:.2f}%")
    print("\nDétails des performances :")
    print(classification_report(y_test, y_pred, target_names=['Légitime (0)', 'Phishing (1)']))
    
    # 5. Sauvegarde du modèle entraîné pour pouvoir l'utiliser dans notre API
    model_dir = os.path.join("ai_modules")
    model_path = os.path.join(model_dir, "technical_model.pkl")
    
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    print(f"Modèle sauvegardé avec succès dans : {model_path}")

if __name__ == "__main__":
    train_technical_model()