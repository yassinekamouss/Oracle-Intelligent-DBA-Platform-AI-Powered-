# 🛡️ Oracle Intelligent DBA Platform (AI-Powered)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Oracle](https://img.shields.io/badge/Oracle-23c_Free-red?logo=oracle&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Gemini_2.0_Flash-orange?logo=google&logoColor=white)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Infrastructure-Docker-2496ED?logo=docker&logoColor=white)

> **Une plateforme d'administration de base de données autonome capable d'auditer la sécurité, d'optimiser les performances SQL et de gérer les incidents grâce à l'Intelligence Artificielle Générative (RAG + LLM).**

---

## 📋 Présentation du Projet

Ce projet vise à révolutionner le rôle de l'Administrateur de Base de Données (DBA) en automatisant les tâches complexes d'analyse et de surveillance. En combinant la puissance d'**Oracle Database** avec un moteur d'IA (**Google Gemini**) et une base de connaissance vectorielle (**ChromaDB**), la plateforme agit comme un assistant expert disponible 24/7.

### ✨ Fonctionnalités Clés
* **Audit de Sécurité 360°** : Analyse automatique des utilisateurs, rôles et privilèges pour détecter les violations (Règles de moindre privilège).
* **Optimisation SQL Intelligente** : Détection des requêtes lentes (`V$SQL`), analyse des plans d'exécution (`EXPLAIN PLAN`) et suggestion d'indexs.
* **Cybersécurité & Anomalies** : Détection en temps réel d'injections SQL, d'attaques Brute Force et de commandes destructrices (`DROP`).
* **Backup & Recovery Advisor** : Génération de stratégies RMAN basées sur le RPO/RTO et assistance conversationnelle pour la restauration.
* **Dashboard Interactif** : Interface Streamlit unifiée avec Chatbot DBA intégré.

---

## 🏗️ Architecture Technique

Le projet repose sur une architecture micro-services modulaire :

| Composant | Technologie | Rôle |
| :--- | :--- | :--- |
| **Database** | Oracle 23c Free (Docker) | Instance cible contenant les données et métriques (`V$`). |
| **Backend** | Python 3.x | Orchestration, extraction de données (`oracledb`). |
| **LLM Engine** | Google Gemini 2.0 Flash | Cerveau analytique pour l'interprétation des logs et plans. |
| **RAG Memory** | ChromaDB + HuggingFace | Base vectorielle stockant la documentation technique Oracle. |
| **Frontend** | Streamlit | Interface utilisateur et visualisation des données. |

---

## 🚀 Installation et Démarrage

### Prérequis
* Docker Desktop installé.
* Python 3.9 ou supérieur.
* Une clé API Google Gemini (gratuite).

### 1. Cloner le projet
```bash
git clone [https://github.com/votre-username/projet-dba-ai.git](https://github.com/votre-username/projet-dba-ai.git)
cd projet-dba-ai
```

### 2. Lancer l'infrastructure Oracle (Docker)
```bash
docker run -d --name oracle-db -p 1521:1521 -e ORACLE_PASSWORD=password -v oracle-data:/opt/oracle/oradata gvenzl/oracle-free:latest
```
Attendre que la base soit "HEALTHY" (environ 2 minutes).

### 3. Configuration de l'environnement Python
```bash
# Création de l'environnement virtuel
python -m venv venv

# Activation (Windows)
venv\Scripts\activate
# Activation (Mac/Linux)
source venv/bin/activate

# Installation des dépendances
pip install -r requirements.txt
```

### 4. Configuration des secrets
```Ini,TOML
GOOGLE_API_KEY=votre_clé_api_ici_AIzaSy...
```
--- 

## 📖 Guide d'Utilisation
L'application est divisée en modules indépendants. Vous pouvez les lancer individuellement ou via le Dashboard.

### Étape 1 : Initialiser la "Mémoire" (RAG)
Indexe la documentation Oracle dans la base vectorielle.

```bash
python src/rag_setup.py
```

### Étape 2 : Lancer le Dashboard Global
C'est le point d'entrée principal pour visualiser tous les modules.

```bash
streamlit run src/dashboard.py
```
Le tableau de bord sera accessible sur `http://localhost:8501.`


## 📂 Structure du Projet
```plaintext
PROJET-DBA-AI/
├── chroma_db/             # Base de données vectorielle (Générée)
├── data/
│   ├── docs_knowledge/    # Documentation technique (Source pour le RAG)
│   └── raw/               # Logs bruts et données extraites
├── reports/               # Rapports générés (JSON, Markdown)
├── src/
│   ├── anomaly_detector.py   # Module 6: Détection d'intrusions
│   ├── backup_recommender.py # Module 7: Stratégies RMAN
│   ├── dashboard.py          # Module 9: Interface Streamlit
│   ├── data_extractor.py     # Module 1: Connecteur Oracle
│   ├── llm_engine.py         # Module 3: Moteur Gemini
│   ├── query_optimizer.py    # Module 5: Tuning SQL
│   ├── rag_setup.py          # Module 2: Ingestion RAG
│   ├── recovery_guide.py     # Module 8: Assistant Restauration
│   ├── security_audit.py     # Module 4: Audit Config
│   ├── setup_perf_test.py    # Script de génération de données de test
│   └── simulate_traffic.py   # Simulateur d'activité utilisateur
├── .env                   # Variables d'environnement (Ignoré par Git)
├── requirements.txt       # Dépendances Python
└── README.md              # Documentation

```

## 👤 Auteur
- **Yassine Kamouss**
- **Yahya Ahmane**