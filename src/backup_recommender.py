import json
import os
from llm_engine import LLMEngine
from rag_setup import RAGKnowledgeBase

def generate_backup_strategy():
    print("💾 MODULE 7 : GÉNÉRATEUR DE STRATÉGIE DE SAUVEGARDE")
    print("="*50)

    # 1. Simulation des entrées utilisateur (Inputs du Dashboard futur)
    # Dans le vrai dashboard, ce seront des champs de formulaire
    user_requirements = {
        "database_size": "500 GB",
        "rpo_target": "15 minutes (Maximum de perte acceptée)",
        "rto_target": "2 heures (Temps max pour relancer)",
        "budget": "Moyen (Stockage disque standard)",
        "compliance": "Rétention de 30 jours obligatoire"
    }
    
    print("📋 Besoins du client :")
    for k, v in user_requirements.items():
        print(f"   - {k}: {v}")

    # 2. Récupération de l'expertise RMAN via RAG
    rag = RAGKnowledgeBase()
    context, source = rag.query_knowledge("Quelle stratégie backup pour RPO faible RMAN ?")
    
    # 3. Génération par l'IA
    print("\n🤖 Conception de la stratégie en cours...")
    llm = LLMEngine()
    
    # Prompt spécifique pour le Module 7 [cite: 143]
    prompt = f"""
    Tu es un Architecte Oracle DBA expert.
    
    CONTEXTE CLIENT :
    {json.dumps(user_requirements, indent=2)}
    
    DOCUMENTATION TECHNIQUE (RAG) :
    {context}
    
    TACHE :
    Génère une stratégie de sauvegarde complète au format JSON.
    Le JSON doit contenir :
    1. "strategy_name" : Un titre pro.
    2. "frequency" : Détail (Full vs Incrémental).
    3. "rman_script" : Le code RMAN exact à copier-coller.
    4. "estimated_storage" : Estimation de la taille nécessaire.
    5. "justification" : Pourquoi ce choix (lien avec RPO/RTO).
    """
    
    response = llm.model.generate_content(prompt).text
    
    # 4. Affichage et Sauvegarde
    print("\n✅ STRATÉGIE RECOMMANDÉE :")
    print(response)
    
    os.makedirs("reports", exist_ok=True)
    with open("reports/backup_strategy.md", "w", encoding="utf-8") as f:
        f.write("# 🛡️ Stratégie de Sauvegarde Oracle\n\n")
        f.write(response)
        
    print("\n📄 Rapport sauvegardé dans reports/backup_strategy.md")

if __name__ == "__main__":
    generate_backup_strategy()