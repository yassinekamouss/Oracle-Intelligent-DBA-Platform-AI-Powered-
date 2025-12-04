import streamlit as st
from streamlit_option_menu import option_menu
import json
import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from llm_engine import LLMEngine
from rag_setup import RAGKnowledgeBase

# Configuration de la page (Doit être la première commande)
st.set_page_config(
    page_title="Oracle AI Admin Platform",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- STYLE CSS PROFESSIONNEL ---
st.markdown("""
<style>
    .reportview-container {
        background: #0e1117;
    }
    .main {
        background-color: #0e1117; 
    }
    h1, h2, h3 {
        font-family: 'Helvetica Neue', sans-serif;
    }
    .metric-card {
        background-color: #262730;
        border: 1px solid #41424C;
        padding: 15px;
        border-radius: 5px;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# --- FONCTIONS UTILITAIRES ---
def load_json(filepath):
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            return json.load(f)
    return None

def load_markdown(filepath):
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    return "Aucun rapport disponible. Veuillez lancer le module correspondant."

# --- NAVIGATION ---
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/5/50/Oracle_logo.svg", width=150)
    st.markdown("### 🤖 AI DBA Assistant")
    selected = option_menu(
        menu_title="Navigation",
        options=["Vue d'ensemble", "Audit Sécurité", "Performance SQL", "Détection Menaces", "Sauvegardes", "Assistant Chat"],
        icons=["speedometer2", "shield-check", "lightning-charge", "incognito", "hdd-network", "chat-dots"],
        menu_icon="cast",
        default_index=0,
    )
    st.markdown("---")
    st.info("Status: **Online** 🟢")
    st.caption("Version 1.0.0 | Connected to Docker")

# --- PAGE 1: VUE D'ENSEMBLE ---
if selected == "Vue d'ensemble":
    st.title("📊 Tableau de Bord Global")
    
    # Chargement des données (simulées ou lues des derniers rapports)
    security_report = load_json("reports/security_audit_latest.json") # A adapter si le nom change avec le timestamp
    # Astuce : On cherche le fichier le plus récent dans reports/
    files = [f for f in os.listdir("reports") if f.startswith("security_audit") and f.endswith(".json")]
    last_audit = {}
    if files:
        files.sort(reverse=True)
        last_audit = load_json(os.path.join("reports", files[0]))

    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(label="Instance Status", value="Running", delta="Up 24h")
    with col2:
        score = 0
        if last_audit:
            # Calcul approximatif du score basé sur les risques
            risks = len(last_audit.get("auditResults", {}).get("criticalRisks", []))
            score = max(0, 100 - (risks * 10))
        st.metric(label="Score Sécurité", value=f"{score}/100", delta=f"{'-' if score < 80 else '+'}", delta_color="normal" if score > 80 else "inverse")
    with col3:
        st.metric(label="Requêtes Lentes", value="3", delta="-1", delta_color="inverse")
    with col4:
        st.metric(label="Menaces Détectées", value="2", delta="High Risk", delta_color="inverse")

    st.markdown("---")
    
    c1, c2 = st.columns([2, 1])
    with c1:
        st.subheader("Activité Récente (Logs)")
        # Simulation d'un chart d'activité
        chart_data = pd.DataFrame({
            "Heure": ["10:00", "11:00", "12:00", "13:00", "14:00"],
            "Transactions": [120, 340, 150, 400, 230],
            "Erreurs": [2, 5, 1, 8, 2]
        })
        fig = px.area(chart_data, x="Heure", y=["Transactions", "Erreurs"], color_discrete_sequence=["#00CC96", "#EF553B"])
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("Santé Système")
        fig_gauge = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = score,
            title = {'text': "Sécurité Globale"},
            gauge = {'axis': {'range': [None, 100]}, 'bar': {'color': "#00CC96" if score > 70 else "#EF553B"}}
        ))
        fig_gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="white", height=300)
        st.plotly_chart(fig_gauge, use_container_width=True)

# --- PAGE 2: SÉCURITÉ ---
elif selected == "Audit Sécurité":
    st.title("🛡️ Audit de Sécurité Automatisé")
    
    if st.button("🔄 Relancer un Audit (Live)"):
        with st.spinner('Audit en cours...'):
            os.system("python src/security_audit.py")
        st.success("Audit terminé !")
        st.rerun()

    # Recherche du dernier rapport
    files = [f for f in os.listdir("reports") if f.startswith("security_audit") and f.endswith(".json")]
    if files:
        files.sort(reverse=True)
        report_path = os.path.join("reports", files[0])
        data = load_json(report_path)
        
        st.subheader(f"Rapport du : {files[0].split('_')[2]}")
        
        risks = data.get("audit_results", {}).get("issues", [])
        if not risks:
             # Fallback structure si le JSON est différent
             risks = data.get("auditResults", {}).get("criticalRisks", [])

        for risk in risks:
            with st.expander(f"🔴 {risk.get('issue', risk.get('riskTitle'))}", expanded=True):
                st.write(f"**Description:** {risk.get('description', risk.get('riskDescription'))}")
                st.write(f"**Remédiation:** {risk.get('remediation')}")
                st.code(f"Règle violée : {risk.get('rule_violated', 'N/A')}")
    else:
        st.warning("Aucun rapport d'audit trouvé. Veuillez lancer le scan.")

# --- PAGE 3: PERFORMANCE ---
elif selected == "Performance SQL":
    st.title("⚡ Optimisation SQL")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.markdown("### Actions")
        if st.button("🚀 Analyser V$SQL"):
            with st.spinner("Analyse des plans d'exécution..."):
                os.system("python src/query_optimizer.py")
            st.success("Optimisation terminée !")
            st.rerun()
    
    with col2:
        report = load_markdown("reports/global_optimization_report.md")
        st.markdown(report)

# --- PAGE 4: MENACES ---
elif selected == "Détection Menaces":
    st.title("🕵️ Détection d'Anomalies")
    
    if st.button("Run Anomaly Detector"):
        os.system("python src/anomaly_detector.py")
        st.rerun()

    # Affichage du rapport brut
    st.subheader("Dernières Alertes")
    alerts = load_markdown("reports/security_alerts.md")
    st.markdown(alerts)
    
    # Si on a le JSON brut, on peut faire un graph
    logs_path = "data/raw/synthetic_audit_logs.json"
    if os.path.exists(logs_path):
        logs = load_json(logs_path)
        df = pd.DataFrame(logs)
        if "type_attaque" in df.columns: # Seulement si le dataset contient des attaques marquées
            st.subheader("Répartition des types d'événements")
            fig = px.pie(df, names='action', title='Actions par Type')
            st.plotly_chart(fig)

# --- PAGE 5: SAUVEGARDES ---
elif selected == "Sauvegardes":
    st.title("💾 Stratégie de Sauvegarde & Restauration")
    
    tab1, tab2 = st.tabs(["Stratégie Recommandée", "Assistant Restauration"])
    
    with tab1:
        strategy = load_markdown("reports/backup_strategy.md")
        st.markdown(strategy)
        st.download_button("Télécharger le script RMAN", strategy, file_name="backup_script.rman")
    
    with tab2:
        st.info("Utilisez l'assistant Chat pour obtenir une procédure de restauration interactive.")
        st.markdown("Exemples de commandes :")
        st.code("FLASHBACK TABLE SALES_DATA TO BEFORE DROP;")
        st.code("RESTORE DATABASE;")

# --- PAGE 6: CHATBOT ---
elif selected == "Assistant Chat":
    st.title("💬 Oracle Virtual DBA")
    
    # Initialisation de l'historique
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Affichage de l'historique
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Zone de saisie
    if prompt := st.chat_input("Posez votre question (ex: Comment restaurer une table ?)"):
        # 1. Affiche le message utilisateur
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # 2. Appel à l'IA
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            
            with st.spinner("Réflexion en cours..."):
                try:
                    # On utilise votre moteur RAG et LLM existant
                    rag = RAGKnowledgeBase()
                    context, _ = rag.query_knowledge(prompt)
                    
                    llm = LLMEngine()
                    # On utilise la méthode générique ou on appelle directement generate
                    # On construit un prompt contextuel simple
                    final_prompt = f"Question: {prompt}\nContexte technique Oracle: {context}\nRéponds en tant qu'expert DBA."
                    full_response = llm.model.generate_content(final_prompt).text
                except Exception as e:
                    full_response = f"Erreur : {e}"

            message_placeholder.markdown(full_response)
        
        # 3. Sauvegarde la réponse
        st.session_state.messages.append({"role": "assistant", "content": full_response})