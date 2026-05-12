import os
import chromadb
from llama_index.core import VectorStoreIndex, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# 1. On doit charger EXACTEMENT le même modèle d'embedding que lors de l'indexation
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

# On désactive le LLM interne de LlamaIndex car nos agents LangChain s'en chargeront
Settings.llm = None

def get_retriever(top_k=2):
    """
    Connecte la base ChromaDB et retourne un 'retriever' (moteur de recherche).
    top_k=2 signifie qu'il va ramener les 2 extraits de CV les plus pertinents.
    """
    chemin_db = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/chroma_db"))
    
    # 2. On se connecte à la base existante (on ne recrée rien !)
    db = chromadb.PersistentClient(path=chemin_db)
    chroma_collection = db.get_collection("candidats_rh")
    
    # 3. On reconstruit l'index à partir des vecteurs stockés
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    index = VectorStoreIndex.from_vector_store(vector_store)
    
    # 4. On crée le retriever
    retriever = index.as_retriever(similarity_top_k=top_k)
    return retriever

if __name__ == "__main__":
    # --- TEST POUR VÉRIFIER QUE LE RAG FONCTIONNE ---
    print("Démarrage du test de recherche sémantique...\n")
    retriever = get_retriever(top_k=2)
    
    # Imaginons que l'agent sourceur fasse cette requête :
    question = "Je cherche un profil avec des compétences en Python, Machine Learning, et Base de données"
    print(f"Requête : '{question}'\n")
    
    # On lance la recherche dans notre base ChromaDB
    resultats = retriever.retrieve(question)
    
    for i, res in enumerate(resultats):
        print(f"--- Top {i+1} ---")
        print(res.text) # Affiche le texte du CV trouvé
        print("-" * 40)