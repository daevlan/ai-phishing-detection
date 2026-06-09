# 🛡️ SYSTEME DE DETECTION ANTI-PHISHING PAR IA & SIMULATEUR DE MESSAGERIE

> 💡 **Présentation du Projet :**
>
> Ce projet est une plateforme de simulation cyber-sécurisée et pédagogique conçue pour intercepter, analyser et bloquer les attaques par Phishing en temps réel. Elle combine une interface utilisateur imitant un client de messagerie et une API d'Intelligence Artificielle multi-modules.


---

## 📂 1. ARCHITECTURE DE L'APPLICATION

```ai-phishing-detection/
│
├── ⚙️ .venv/                      # Environnement virtuel Python (À NE PAS COPIER)
│
├── 🧠 ai_modules/                 # --- COUCHE D'ANALYSE INTELLIGENCE ARTIFICIELLE ---
│   ├── __init__.py
│   ├── fusion.py               # Orchestrateur de l'analyse croisée (Verdict final)
│   ├── nlp_module.py           # Analyse textuelle sémantique (TF-IDF & Régression Logistique)
│   ├── nlp_model.pkl           # Modèle de classification textuelle sauvegardé
│   ├── nlp_vectorizer.pkl      # Vocabulaire vectorisé sauvegardé
│   ├── technical_module.py     # Analyse lexicale des caractéristiques structurelles de l'URL
│   ├── technical_model.pkl     # Modèle RandomForest sauvegardé pour l'analyse lexicale
│   └── vision_module.py        # Module de traitement d'images (Template/Vision optionnel)
│
├── 🔌 backend/                    # --- API / LOGIQUE SERVEUR (FASTAPI) ---
│   ├── __init__.py
│   ├── app.py                  # Point d'entrée principal du serveur FastAPI & Configuration CORS
│   └── routes.py               # Définition de la route d'analyse (/api/predict)
│
├── 📊 data_pipeline/              # --- GESTION DES DONNÉES & ENTRAÎNEMENT ---
│   ├── datasets/
│   │   ├── phishing_features.csv # Dataset combiné contenant les structures d'URLs
│   │   ├── phishtank_raw.json    # Flux de données brutes PhishTank
│   │   └── tranco_legitimate.csv # Liste des domaines légitimes de confiance (Tranco)
│   ├── __init__.py
│   ├── collect.py              # Script de récupération des flux de menaces
│   └── preprocess.py           # Nettoyage, ingénierie des caractéristiques et préparation
│
├── 💻 web_interface/              # --- INTERFACE UTILISATEUR (À placer dans htdocs de MAMP) ---
│   ├── css/
│   │   └── style.css           # Design moderne de l'application (Effet sombre & Glassmorphism)
│   ├── js/
│   │   └── app.js              # Logique de simulation des e-mails, écouteurs et requêtes API
│   └── index.php               # Interface de la boîte de réception sécurisée (Bootstrap)
│
├── 📝 .gitignore                  # Fichiers à ignorer par Git (.venv, __pycache__, logs)
├── 📕 README.md                   # Documentation principale du projet
└── 📋 requirements.txt            # Dépendances et bibliothèques Python requises
```


---

## 🧠 2. FONCTIONNEMENT DE L'INTELLIGENCE ARTIFICIELLE
    L'application s'appuie sur une analyse hybride en deux étapes pour maximiser le taux de détection :

### 🔍 Analyse Lexicale (Structurelle)
Gérée par `technical_module.py` via un modèle Random Forest.
Il inspecte la structure fine de l'URL cliquée (présence d'adresses IP, longueur totale du domaine, nombre de sous-domaines, présence de tirets ou de mots-clés suspects comme `secure`, `login`, `bank`).

### 📝 Analyse Sémantique (NLP)
Gérée par `nlp_module.py` via une vectorisation TF-IDF (N-grams) couplée à une Régression Logistique.
Ce module découpe l'URL et ses composants textuels pour repérer les suites de caractères et les associations sémantiques caractéristiques des campagnes de phishing connues.


---

## 🚀 3. GUIDE D'INSTALLATION ET DE LANCEMENT (PAS À PAS)

### 📌 A. Prérequis Système
* **Python 3.10+** (Disponible sur le site officiel de Python)
* **Serveur Web Local :** MAMP, WAMP ou XAMPP (Pour faire tourner l'interface de messagerie en PHP)


---

### 💻 B. Déploiement de l'Interface Web (Frontend)

1. Ouvrez le dossier de votre serveur local (MAMP, WAMP ou XAMPP).
2. Déplacez ou copiez l'intégralité du contenu du dossier `web_interface/` directement dans le répertoire racine de votre serveur :
   * 📂 Pour **MAMP** : Dans le dossier `htdocs/`
   * 📂 Pour **WAMP** : Dans le dossier `www/`
   * 📂 Pour **XAMPP** : Dans le dossier `htdocs/`
3. Démarrez le serveur **Apache** depuis le panneau de contrôle de votre logiciel.
4. L'interface de messagerie est désormais accessible sur votre navigateur à l'adresse :  
   👉 `http://localhost/ai-phishing-detection/web_interface/`


---

### 🐍 C. Configuration et Lancement du Moteur d'IA (Backend Python)

1. Ouvrez un terminal de commandes (ou PowerShell) directement dans le dossier racine du projet `ai-phishing-detection` et suivez ces 4 étapes :
    Création de votre propre environnement virtuel isolé
    ` python -m venv .venv `

2. Activation de l'environnement virtuel
    **Sur Windows (PowerShell) :**
    ` .venv\Scripts\activate `

    **Sur macOS / Linux :**
    ` source .venv/bin/activate `

3. Installation automatique de toutes les bibliothèques d'IA requises
    ` pip install -r requirements.txt `

4. Démarrage du serveur d'analyse IA
    ` uv run uvicorn backend.app:app --reload `

💡 Le serveur backend démarre instantanément avec succès sur l'adresse locale :
`http://127.0.0.1:8000`


---

## 🛠️ 4. TECHNOLOGIES UTILISEES

### ⚙️ Backend / IA
* Python
* FastAPI
* Scikit-Learn (RandomForest, LogisticRegression, TF-IDF)
* Pickle
* Uvicorn

### 💻 Frontend
* PHP
* HTML5 / CSS
* JavaScript
* Bootstrap 5
* Bootstrap Icons
