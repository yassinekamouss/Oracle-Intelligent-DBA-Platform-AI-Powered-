import json
import os
from datetime import datetime
from data_extractor import OracleExtractor
from rag_setup import RAGKnowledgeBase
from llm_engine import LLMEngine

# Dossier pour les rapports
REPORT_DIR = "reports"
os.makedirs(REPORT_DIR, exist_ok=True)

def run_audit():
    print("🛡️ DÉMARRAGE DE L'AUDIT DE SÉCURITÉ AUTOMATISÉ 🛡️")
    print("="*50)

    # 1. Connexion & Extraction des données réelles
    extractor = OracleExtractor()
    security_data = extractor.get_security_snapshot()
    extractor.close()

    if not security_data:
        print("❌ Audit annulé : Impossible de récupérer les données Oracle.")
        return

    print(f"📊 Données extraites : {len(security_data)} utilisateurs à analyser.")

    # 2. Récupération du Contexte (RAG)
    rag = RAGKnowledgeBase() # Charge ChromaDB
    # On pose une question générique pour récupérer les règles de sécurité
    context_doc, source = rag.query_knowledge("Quelles sont les règles de sécurité pour les utilisateurs SYSTEM et SYS ?")
    
    if not context_doc:
        print("⚠️ Warning: Pas de contexte RAG trouvé. L'audit sera moins précis.")
        context_doc = "Règle générique : Sécuriser les comptes administrateurs."

    # 3. Analyse par l'IA (Gemini)
    print("\n🤖 Analyse en cours par Gemini (cela peut prendre quelques secondes)...")
    llm = LLMEngine()
    
    # Conversion des données en texte pour le prompt
    data_str = json.dumps(security_data, indent=2)
    
    # Appel au Module 3
    audit_report_raw = llm.assess_security(security_data=data_str, context_rag=context_doc)

    # 4. Sauvegarde du Rapport
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{REPORT_DIR}/security_audit_{timestamp}.json"

    # Nettoyage de la réponse (Gemini met parfois des ```json au début)
    clean_report = audit_report_raw.replace("```json", "").replace("```", "").strip()

    try:
        # Vérification que c'est bien du JSON valide
        json_obj = json.loads(clean_report)
        
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(json_obj, f, indent=4, ensure_ascii=False)
            
        print(f"\n✅ SUCCÈS : Rapport d'audit généré !")
        print(f"📄 Fichier : {filename}")
        print("-" * 30)
        # Affichage d'un aperçu
        print("Scores de Risque identifiés :")
        for risk in json_obj.get("auditResults", {}).get("criticalRisks", []):
            print(f"🔴 [{risk['riskScore']}/100] {risk['riskTitle']}")
            
    except json.JSONDecodeError:
        print("⚠️ La réponse de l'IA n'était pas un JSON parfait. Sauvegarde brute.")
        with open(filename.replace(".json", ".txt"), "w", encoding="utf-8") as f:
            f.write(audit_report_raw)

if __name__ == "__main__":
    run_audit()