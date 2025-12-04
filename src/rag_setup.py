# Module 2
# Ce module gérera la configuration du RAG (Retrieval-Augmented Generation)

import chromadb
from chromadb.utils import embedding_functions
import os
import glob

# Configuration des chemins
CHROMA_PATH = "chroma_db"
DOCS_PATH = "data/docs_knowledge"

class RAGKnowledgeBase:
    def __init__(self):
        print("🧠 Initialisation du moteur RAG (ChromaDB + HuggingFace)...")
        
        # 1. Client ChromaDB persistant (sauvegarde sur disque)
        self.client = chromadb.PersistentClient(path=CHROMA_PATH)
        
        # 2. Fonction d'embedding Locale (Gratuite & Rapide)
        # Le modèle 'all-MiniLM-L6-v2' est excellent pour le français/anglais technique
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        
        # 3. Création de la collection (si elle existe, on la charge)
        self.collection = self.client.get_or_create_collection(
            name="oracle_knowledge_base",
            embedding_function=self.embedding_fn
        )

    def ingest_documents(self):
        """Lit les fichiers TXT et les indexe dans la base vectorielle."""
        if not os.path.exists(DOCS_PATH):
            os.makedirs(DOCS_PATH)
            print(f"⚠️ Dossier {DOCS_PATH} créé. Mettez-y vos fichiers .txt !")
            return

        files = glob.glob(f"{DOCS_PATH}/*.txt")
        print(f"📚 {len(files)} documents trouvés. Indexation en cours...")

        documents = []
        ids = []
        metadatas = []

        for i, file_path in enumerate(files):
            filename = os.path.basename(file_path)
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
                
                # On ajoute le document à la liste
                documents.append(text)
                ids.append(filename) # L'ID est le nom du fichier
                metadatas.append({"source": filename})

        if documents:
            # Upsert = Update ou Insert
            self.collection.upsert(
                documents=documents,
                ids=ids,
                metadatas=metadatas
            )
            print(f"✅ Indexation terminée ! La base de connaissance est à jour.")
        else:
            print("⚠️ Aucun fichier à indexer.")

    def query_knowledge(self, question, n_results=1):
        """Cherche le passage le plus pertinent pour répondre à la question."""
        print(f"\n🔎 Recherche sémantique pour : '{question}'")
        
        results = self.collection.query(
            query_texts=[question],
            n_results=n_results
        )
        
        # Extraction propre du résultat
        if results['documents']:
            best_doc = results['documents'][0][0]
            source = results['metadatas'][0][0]['source']
            return best_doc, source
        else:
            return None, None

if __name__ == "__main__":
    rag = RAGKnowledgeBase()
    
    # 1. On nourrit l'IA
    rag.ingest_documents()
    
    # 2. On teste si elle comprend (Recherche Sémantique)
    # Notez que je ne dis pas "Index" ou "Tuning", je pose une question naturelle.
    doc, source = rag.query_knowledge("Ma base de données est très lente sur les jointures")
    
    print("-" * 50)
    print(f"📄 Source trouvée : {source}")
    print(f"📝 Contenu pertinent :\n{doc}")
    print("-" * 50)
    
    if doc:
        print("✅ MODULE 2 VALIDÉ : Le système RAG fonctionne !")
    else:
        print("❌ ECHEC : Aucune réponse trouvée.")