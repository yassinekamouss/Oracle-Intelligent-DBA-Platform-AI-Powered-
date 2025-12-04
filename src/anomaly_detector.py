import json
import os
from llm_engine import LLMEngine
from rag_setup import RAGKnowledgeBase

INPUT_LOGS = "data/raw/synthetic_audit_logs.json"

def detect_anomalies():
    print("🕵️  DÉMARRAGE DE LA DÉTECTION D'ANOMALIES")
    print("="*50)
    
    # 1. Chargement des logs
    if not os.path.exists(INPUT_LOGS):
        print("❌ Erreur: Lancez d'abord generate_anomalies.py")
        return

    with open(INPUT_LOGS, "r") as f:
        logs = json.load(f)
    
    # On isole uniquement les logs suspects pour la démo (sinon ça coûte cher en API d'analyser les 50 normaux)
    # Dans la vraie vie, on ferait un premier filtre par regex.
    # Ici, on prend les 10 derniers logs (qui contiennent nos attaques) + 2 normaux
    sample_logs = logs[-10:] 
    
    print(f"📊 Analyse d'un échantillon de {len(sample_logs)} logs...")

    # 2. Init IA
    rag = RAGKnowledgeBase()
    llm = LLMEngine()
    
    # On récupère les signatures d'attaques depuis le RAG
    context, _ = rag.query_knowledge("Quels sont les patterns d'attaque SQL injection et brute force ?")

    # 3. Analyse
    print("🤖 Analyse en cours par Gemini...")
    
    # On envoie le batch de logs à l'IA
    prompt_data = json.dumps(sample_logs, indent=2)
    
    # On utilise un nouveau prompt spécifique (ou une adaptation du prompt sécurité)
    # Pour simplifier, on utilise une méthode directe ici via le LLMEngine
    # On triche un peu sur le prompt pour aller vite, on l'injecte directement
    custom_prompt = f"""
    Tu es un expert en cybersécurité Oracle. Analyse les logs suivants.
    
    RÈGLES DE CLASSIFICATION :
    1. NORMAL : Les requêtes SELECT/INSERT/UPDATE simples par des utilisateurs métiers (HR, FINANCE, APP_USER) sont NORMALES. Ne les signale PAS.
    2. SUSPECT : Échecs de connexion répétés (Brute Force), accès hors heures ouvrées.
    3. CRITIQUE : Injection SQL (OR 1=1, --), DROP TABLE, modifications par utilisateurs non autorisés, accès à des tables systèmes.

    TACHE :
    Renvoie UNIQUEMENT un tableau JSON contenant les anomalies détectées (Catégories 2 et 3). 
    Ignore totalement les logs normaux (Catégorie 1).
    
    Format JSON attendu : [{{ "timestamp": "...", "user": "...", "type_attaque": "...", "severité": "HIGH/MEDIUM" }}]

    LOGS À ANALYSER :
    {prompt_data}
    
    CONTEXTE RAG : {context}
    """
    
    response = llm.model.generate_content(custom_prompt).text
    
    print("\n🚨 ALERTES DE SÉCURITÉ DÉTECTÉES :")
    print(response)
    
    # Sauvegarde rapport
    with open("reports/security_alerts.md", "w", encoding="utf-8") as f:
        f.write("# 🚨 Rapport d'Incidents de Sécurité\n\n")
        f.write(response)

if __name__ == "__main__":
    detect_anomalies()