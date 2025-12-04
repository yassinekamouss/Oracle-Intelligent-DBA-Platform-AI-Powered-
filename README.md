# 🛡️ Oracle Intelligent DBA Platform (AI-Powered)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Oracle](https://img.shields.io/badge/Oracle-23c_Free-red?logo=oracle&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Gemini_2.0_Flash-orange?logo=google&logoColor=white)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Infrastructure-Docker-2496ED?logo=docker&logoColor=white)

> **Une plateforme d'administration de base de données autonome (Autonomous DBA) capable d'auditer la sécurité, d'optimiser les performances SQL et de gérer les incidents grâce à l'Intelligence Artificielle Générative (RAG + LLM).**

---

## 🖼️ Aperçu de l'Interface

![Dashboard de l'application](public/capture.png)
*Vue d'ensemble du Dashboard unifié permettant la surveillance en temps réel.*

---

## 📑 Table des Matières

1. [📋 Présentation du Projet](#-présentation-du-projet)
2. [✨ Fonctionnalités Clés](#-fonctionnalités-clés-modules)
3. [🏗️ Architecture Technique](#-architecture-technique)
4. [🚀 Installation et Démarrage](#-installation-et-démarrage)
5. [📖 Guide d'Utilisation](#-guide-dutilisation)
6. [📂 Structure du Projet](#-structure-du-projet)
7. [👤 Auteur](#-auteur)

---

## 📋 Présentation du Projet

Ce projet vise à révolutionner le rôle de l'Administrateur de Base de Données (DBA) en automatisant les tâches complexes d'analyse et de surveillance. Contrairement aux outils de monitoring classiques qui se contentent d'afficher des courbes, cette plateforme **analyse, raisonne et propose des solutions**.

En combinant la puissance d'**Oracle Database** avec un moteur d'IA (**Google Gemini**) et une base de connaissance vectorielle (**ChromaDB**), le système agit comme un assistant expert disponible 24/7 pour :
* **Sécuriser** l'instance (Audit & Détection d'intrusions).
* **Optimiser** les requêtes lentes (Tuning SQL).
* **Préserver** les données (Stratégies de Backup & Restauration).

---

## ✨ Fonctionnalités Clés (Modules)

Le projet est divisé en 9 modules interconnectés :

### 🔐 Sécurité & Conformité
* **Audit de Configuration (Module 4)** : Analyse des utilisateurs, profils et privilèges pour détecter les violations des bonnes pratiques (ex: compte `SYSTEM` utilisé pour des applis).
* **Détection d'Anomalies (Module 6)** : Surveillance des logs d'audit en temps réel pour identifier les injections SQL, les attaques Brute Force et les suppressions de données (`DROP TABLE`).

### ⚡ Performance & Optimisation
* **Analyseur de Requêtes (Module 5)** : Capture dynamique des requêtes lentes via `V$SQL`, récupération du plan d'exécution (`EXPLAIN PLAN`) et recommandation automatique d'indexs par l'IA.

### 💾 Résilience des Données
* **Architecte de Sauvegarde (Module 7)** : Génération de scripts RMAN sur-mesure basés sur les contraintes métier (RPO/RTO).
* **Assistant de Restauration (Module 8)** : Chatbot interactif guidant l'utilisateur pas à pas pour récupérer des données après un incident (Flashback, PITR).

### 🧠 Intelligence Artificielle (RAG)
* **Base de Connaissance Vectorielle** : Le système "lit" la documentation Oracle officielle (ingérée dans ChromaDB) pour justifier ses décisions techniques et éviter les hallucinations.

---

## 🏗️ Architecture Technique

L'application repose sur une architecture micro-services modulaire :

| Composant | Technologie | Rôle |
| :--- | :--- | :--- |
| **Database** | Oracle 23c Free (Docker) | Instance cible contenant les données et métriques (`V$`). |
| **Backend** | Python 3.x | Orchestration, extraction de données (`oracledb`). |
| **LLM Engine** | Google Gemini 2.0 Flash | Cerveau analytique pour l'interprétation des logs et plans. |
| **RAG Memory** | ChromaDB + HuggingFace | Mémoire long-terme stockant les règles DBA. |
| **Frontend** | Streamlit + Plotly | Interface utilisateur interactive et Data Visualization. |

---

## 🚀 Installation et Démarrage

Suivez ces étapes pour déployer la plateforme en local.

### 1. Prérequis
* Docker Desktop installé et lancé.
* Python 3.9 ou supérieur.
* Une clé API Google Gemini (gratuite via Google AI Studio).

### 2. Cloner le projet
```bash
git clone [https://github.com/votre-username/projet-dba-ai.git](https://github.com/votre-username/projet-dba-ai.git)
cd projet-dba-ai
```

### 3. Lancer l'infrastructure Oracle (Docker)
Nous utilisons une image légère d'Oracle 23c Free.
```bash
docker run -d --name oracle-db -p 1521:1521 -e ORACLE_PASSWORD=password -v oracle-data:/opt/oracle/oradata gvenzl/oracle-free:latest
```
⏳ Attendre environ 2 minutes que la base soit affichée comme "HEALTHY".

### 4. Configuration de l'environnement Python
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

### 5. Configuration des secrets
```Ini,TOML
GOOGLE_API_KEY=votre_clé_api_ici_AIzaSy...
```
--- 

## 📖 Guide d'Utilisation
L'application est divisée en modules indépendants. Vous pouvez les lancer individuellement ou via le Dashboard.

### Étape 1 : Initialiser la "Mémoire" (RAG)

#### 1. Ingestion RAG (Création du cerveau) :
Indexe la documentation Oracle dans la base vectorielle.

```bash
python src/rag_setup.py
```

#### 2. Génération de données (Création de la table de test) :

```bash
python src/setup_perf_test.py
```

### Étape 2 : Lancer le Dashboard Global
C'est le point d'entrée principal pour visualiser tous les modules.

```bash
streamlit run src/dashboard.py
```
Le tableau de bord sera accessible sur `http://localhost:8501.`


### Étape 3 : Simulation (Pour tester les modules)

Pour voir le dashboard réagir en temps réel, vous pouvez lancer ces scripts dans un autre terminal :

- Simuler du trafic (Requêtes lentes) : `python src/simulate_traffic.py`

- Simuler une attaque (Injection SQL) : `python src/generate_anomalies.py`
---

## 📂 Structure du Projet
```plaintext
PROJET-DBA-AI/
├── chroma_db/             # Base vectorielle (Mémoire de l'IA)
├── data/
│   ├── docs_knowledge/    # Documentation technique (Source pour le RAG)
│   └── raw/               # Logs bruts et données extraites
├── reports/               # Rapports générés (JSON, Markdown)
├── src/
│   # --- MODULES CŒUR ---
│   ├── dashboard.py          # Interface Graphique (Streamlit)
│   ├── llm_engine.py         # Connecteur Gemini
│   ├── security_audit.py     # Module Audit
│   ├── query_optimizer.py    # Module Performance
│   ├── anomaly_detector.py   # Module Menaces
│   ├── backup_recommender.py # Module Backup
│   ├── recovery_guide.py     # Module Restauration
│   # --- OUTILS DE DÉMO ---
│   ├── setup_perf_test.py    # Initialisation DB
│   ├── simulate_traffic.py   # Générateur de charge
│   └── generate_anomalies.py # Générateur de logs
├── .env                   # Clés API (Ignoré par Git)
├── requirements.txt       # Liste des librairies
└── README.md              # Documentation

```

## 👤 Auteur
- **Yassine Kamouss**
- **Yahya Ahmane**
---

© 2026 - Oracle AI Platform Project. Tous droits réservés.