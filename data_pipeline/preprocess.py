import os
import json
import re
import pandas as pd

def extract_url_features(url):
    features = {}
    features['url'] = url
    features['url_length'] = len(str(url))
    features['qty_dot'] = str(url).count('.')
    features['qty_hyphen'] = str(url).count('-')
    
    ip_pattern = r'https?://(?:\d{1,3}\.){3}\d{1,3}'
    features['contains_ip'] = 1 if re.search(ip_pattern, str(url)) else 0
    return features

def preprocess_data():
    print("Début de la création du dataset équilibré...")
    
    datasets_dir = os.path.join("data_pipeline", "datasets")
    phish_raw_file = os.path.join(datasets_dir, "phishtank_raw.json")
    legit_raw_file = os.path.join(datasets_dir, "tranco_legitimate.csv")
    output_file = os.path.join(datasets_dir, "phishing_features.csv")
    
    # 1. Traitement des données Phishing (Label 1)
    print("Extraction des caractéristiques du phishing...")
    with open(phish_raw_file, "r", encoding="utf-8") as f:
        phish_data = json.load(f)
    
    phish_features = []
    for item in phish_data:
        url = item.get('url', '')
        if url:
            feat = extract_url_features(url)
            feat['label'] = 1  # Malveillant
            phish_features.append(feat)
    df_phish = pd.DataFrame(phish_features)
    
    # 2. Traitement des données Légitimes (Label 0)
    print("Extraction des caractéristiques des sites légitimes...")
    df_tranco_raw = pd.read_csv(legit_raw_file)
    
    legit_features = []
    # On prend exactement le même nombre de sites légitimes que de phishing pour un équilibre parfait 50/50
    max_legit = min(len(df_phish), len(df_tranco_raw))
    
    for url in df_tranco_raw['url'].head(max_legit):
        feat = extract_url_features(url)
        feat['label'] = 0  # Sain
        legit_features.append(feat)
    df_legit = pd.DataFrame(legit_features)
    
    # 3. Fusion et mélange des données
    print("Fusion et mélange du dataset final...")
    df_final = pd.concat([df_phish, df_legit], ignore_index=True)
    
    # On mélange les lignes pour que les 0 et les 1 soient mélangés au hasard
    df_final = df_final.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Sauvegarde
    df_final.to_csv(output_file, index=False, encoding="utf-8")
    print(f"\nFélicitations ! Dataset final sauvegardé ici : {output_file}")
    print(f"Total de lignes : {len(df_final)} ({len(df_phish)} phishing et {len(df_legit)} légitimes)")
    print("\nAperçu du dataset mélangé et équilibré :")
    print(df_final[['url', 'url_length', 'contains_ip', 'label']].head(8))

if __name__ == "__main__":
    preprocess_data()