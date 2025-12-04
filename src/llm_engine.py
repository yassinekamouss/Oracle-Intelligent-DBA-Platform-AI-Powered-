import os
import yaml
import google.generativeai as genai
from dotenv import load_dotenv

# Chargement des variables d'environnement (.env)
load_dotenv()

class LLMEngine:
    def __init__(self, prompts_path="src/prompts.yaml"):
        # 1. Configuration de l'API Google Gemini
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("❌ Clé API introuvable dans le fichier .env")
        
        genai.configure(api_key=api_key)
        
        # On utilise le modèle Flash 2.0 (rapide et intelligent)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
        
        # 2. Chargement des templates de prompts
        try:
            with open(prompts_path, "r", encoding="utf-8") as f:
                self.prompts = yaml.safe_load(f)
            print("🧠 LLMEngine initialisé avec succès (Gemini 2.0 Flash).")
        except Exception as e:
            print(f"⚠️ Erreur chargement prompts.yaml : {e}")
            self.prompts = {}

    def generate(self, task_type, **kwargs):
        """
        Méthode générique pour appeler le LLM.
        task_type: clé dans le fichier yaml (ex: 'security_audit')
        kwargs: variables à injecter (ex: context, data, plan)
        """
        # Récupération du template
        template = self.prompts.get(task_type, self.prompts.get("default"))
        
        # Construction du System Prompt
        system_instruction = template.get("system", "")
        
        # Construction du User Prompt avec injection des variables
        try:
            user_prompt = template.get("user", "").format(**kwargs)
        except KeyError as e:
            return f"❌ Erreur: Variable manquante pour le prompt : {e}"

        # Construction du message complet
        full_prompt = f"SYSTEM: {system_instruction}\n\nUSER: {user_prompt}"

        # Appel API avec gestion d'erreur (Retry/Timeout simulé)
        try:
            print(f"🤖 Envoi de la requête Gemini ({task_type})...")
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            return f"❌ Erreur API Gemini : {e}"

    # --- Méthodes Spécifiques (Wrappers) demandées par le sujet ---
    
    def assess_security(self, security_data, context_rag):
        """Module 4 : Audit de sécurité"""
        return self.generate("security_audit", data=security_data, context=context_rag)

    def optimize_query(self, execution_plan, context_rag):
        """Module 5 : Optimisation SQL"""
        return self.generate("sql_optimization", plan=execution_plan, context=context_rag)

# --- TEST UNITAIRE ---
if __name__ == "__main__":
    # Test simple
    bot = LLMEngine()
    
    # Simulation d'un audit de sécurité (Test Module 3 -> 4)
    fake_config = "User: SYSTEM, Pass: admin, Status: OPEN"
    fake_rag = "Règle : Ne jamais utiliser SYSTEM pour les applis."
    
    print("\n--- TEST RÉPONSE ---")
    reponse = bot.assess_security(fake_config, fake_rag)
    print(reponse)