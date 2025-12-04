import sys
from llm_engine import LLMEngine
from rag_setup import RAGKnowledgeBase

def run_recovery_assistant():
    print("🚑 MODULE 8 : ASSISTANT DE RESTAURATION ORACLE")
    print("="*50)
    print("Quel est votre problème ?")
    print("1. J'ai supprimé une table par erreur (DROP TABLE)")
    print("2. La base de données ne démarre plus (Crash Total)")
    print("3. Je veux revenir en arrière à une heure précise (PITR)")
    
    choice = input("\n👉 Votre choix (1-3) : ")
    
    details = ""
    scenario = ""
    
    if choice == "1":
        scenario = "SCENARIO_TABLE_DROP"
        table_name = input("Quel est le nom de la table ? ")
        details = f"Table supprimée : {table_name}"
        
    elif choice == "2":
        scenario = "SCENARIO_CRASH_TOTAL"
        details = "La base est en panne, fichiers inaccessibles."
        
    elif choice == "3":
        scenario = "SCENARIO_POINT_IN_TIME"
        target_time = input("À quelle date/heure voulez-vous revenir (Format YYYY-MM-DD HH:MM) ? ")
        details = f"Objectif : Revenir à l'état de {target_time}"
    else:
        print("❌ Choix invalide.")
        return

    # 1. Recherche de la solution technique dans le RAG
    print(f"\n📚 Recherche de la procédure pour : {scenario}...")
    rag = RAGKnowledgeBase()
    # On cherche directement le nom du scénario dans la doc qu'on vient de créer
    context, _ = rag.query_knowledge(f"Comment faire {scenario} Oracle ?")

    # 2. Génération du Playbook par Gemini
    print("🤖 Génération du Playbook de récupération...")
    llm = LLMEngine()
    
    prompt = f"""
    Tu es un expert Oracle en gestion de crise.
    
    INCIDENT SIGNALÉ :
    {details}
    
    PROCÉDURE TECHNIQUE (RAG) :
    {context}
    
    TACHE :
    Génère un guide étape par étape (Playbook) pour résoudre ce problème.
    Donne les commandes EXACTES (SQL ou RMAN) en adaptant les variables (nom de la table, date).
    Sois rassurant mais précis.
    """
    
    response = llm.model.generate_content(prompt).text
    
    print("\n✅ PLAYBOOK DE RÉCUPÉRATION :")
    print("-" * 30)
    print(response)
    print("-" * 30)

if __name__ == "__main__":
    run_recovery_assistant()