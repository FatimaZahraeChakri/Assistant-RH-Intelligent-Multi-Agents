import os
import chromadb
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# 1. Configuration du modèle d'embedding (Local et Gratuit)
# Ce modèle va transformer notre texte en vecteurs mathématiques.
# "all-MiniLM-L6-v2" est très léger et parfait pour notre cas d'usage.
print("Chargement du modèle d'embedding HuggingFace...")
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

# On désactive le LLM pour cette étape car on veut juste indexer (pas générer de texte)
Settings.llm = None 

def creer_index_rag():
    print("Initialisation de la base de données vectorielle ChromaDB...")
    # 2. Création de la base ChromaDB qui sera sauvegardée dans le dossier data/chroma_db
    chemin_db = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/chroma_db"))
    db = chromadb.PersistentClient(path=chemin_db)
    
    # On crée une "collection" (l'équivalent d'une table SQL) pour nos candidats
    chroma_collection = db.get_or_create_collection("candidats_rh")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    print("Lecture des CVs et de la fiche de poste...")
    # 3. Ingestion des données (LlamaIndex lit tous les .txt dans les dossiers)
    dossier_cvs = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/cvs"))
    dossier_fiches = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/fiches_poste"))
    
    documents = SimpleDirectoryReader(input_dir=dossier_cvs).load_data()
    documents += SimpleDirectoryReader(input_dir=dossier_fiches).load_data()

    print(f"{len(documents)} documents chargés. Création des embeddings et indexation en cours...")
    
    # 4. Création de l'index (Découpage en chunks et stockage des vecteurs)
    index = VectorStoreIndex.from_documents(
        documents, 
        storage_context=storage_context,
        show_progress=True
    )
    
    print("Succès ! L'indexation est terminée. Les données sont prêtes à être interrogées par les agents.")
    return index

if __name__ == "__main__":
    creer_index_rag()