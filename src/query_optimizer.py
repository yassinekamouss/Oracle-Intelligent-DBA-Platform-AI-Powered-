import json
import os
import time
from data_extractor import OracleExtractor
from rag_setup import RAGKnowledgeBase
from llm_engine import LLMEngine

def optimize_all_slow_queries():
    print("🚀 DÉMARRAGE DE L'OPTIMISEUR DYNAMIQUE (V$SQL)")
    print("="*50)

    extractor = OracleExtractor()
    
    # 1. On cherche les coupables (Dynamique !)
    slow_queries = extractor.get_slow_queries(limit=3)
    
    if not slow_queries:
        print("✅ Aucune requête lente trouvée dans le cache pour l'instant.")
        extractor.close()
        return

    print(f"🎯 {len(slow_queries)} requêtes candidates identifiées.\n")

    # On prépare le cerveau (RAG + LLM)
    rag = RAGKnowledgeBase()
    llm = LLMEngine()
    
    # Contexte global (on le charge une seule fois pour gagner du temps)
    context, _ = rag.query_knowledge("Comment optimiser une requête Oracle lente ?")

    reports = []

    # 2. Boucle d'analyse sur chaque requête trouvée
    for q in slow_queries:
        sql_text = q['sql_text']
        sql_id = q['sql_id']
        
        print(f"👉 Analyse de la requête ID: {sql_id}")
        print(f"   SQL: {sql_text[:60]}...") # On affiche juste le début
        
        # A. On capture son plan spécifique
        plan = extractor.get_execution_plan(sql_text)
        
        if not plan:
            print("   ⚠️ Impossible d'obtenir le plan (requête trop complexe ou vide).")
            continue

        # B. On demande l'avis de l'Expert Gemini
        print("   🤖 Demande d'analyse à Gemini...")
        analysis = llm.optimize_query(execution_plan=plan, context_rag=context)
        
        # C. Stockage du résultat
        report_entry = {
            "sql_id": sql_id,
            "sql_text": sql_text,
            "analysis": analysis
        }
        reports.append(report_entry)
        print("   ✅ Analyse terminée.\n")
        time.sleep(1) # Petite pause pour ne pas spammer l'API

    extractor.close()

    # 3. Génération du rapport final global
    save_reports(reports)

def save_reports(reports):
    os.makedirs("reports", exist_ok=True)
    filename = "reports/global_optimization_report.md"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write("# 🏗️ Rapport d'Optimisation Automatisé\n\n")
        for item in reports:
            f.write(f"## Requête ID : {item['sql_id']}\n")
            f.write(f"```sql\n{item['sql_text']}\n```\n")
            f.write("### 💡 Analyse & Recommandations\n")
            f.write(f"{item['analysis']}\n")
            f.write("---\n")
            
    print(f"📄 Rapport complet généré : {filename}")

if __name__ == "__main__":
    optimize_all_slow_queries()