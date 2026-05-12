import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.prebuilt import create_react_agent

# Import du retriever LlamaIndex qu'on a créé à l'étape précédente
from src.rag.query_engine import get_retriever

# Charger les clés API depuis le fichier .env
load_dotenv()

# 1. Initialiser le LLM Groq
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# 2. Création de notre outil sur mesure
@tool
def recherche_base_cv(query: str) -> str:
    """Utilise cet outil pour rechercher dans la base de données des CV. 
    L'entrée doit être une question claire sur les compétences recherchées."""
    retriever = get_retriever(top_k=1)
    resultats = retriever.retrieve(query)
    textes_extraits = [res.text for res in resultats]
    texte_final = "\n\n---\n\n".join(textes_extraits)
    return texte_final[:1500] + "\n[...Texte tronqué pour limiter la taille...]"

def creer_agent_extracteur():
    """Crée et configure l'agent sourceur avec LangGraph (Ultra-robuste)."""
    outils = [recherche_base_cv]
    
    # Avec LangGraph, on crée l'agent en une seule ligne !
    agent_executor = create_react_agent(llm, outils)
    return agent_executor

if __name__ == "__main__":
    print("Démarrage de l'Agent Extracteur (Architecture LangGraph)...\n")
    agent_sourceur = creer_agent_extracteur()
    
    # 3. Le Persona et la Requête
    system_prompt = "Tu es un Assistant RH expert en sourcing spécialisé dans les profils techniques (Data Science, IA, Dev). Cherche dans la base de données les candidats correspondants aux besoins et justifie brièvement ton choix. Ignore les profils hors sujet."
    requete = "Je cherche des candidats pour un stage en IA nécessitant Python, Machine Learning et des bases de données. Qui avons-nous en base ?"
    
    # On structure les messages pour le nouveau système
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=requete)
    ]
    
    print("L'agent réfléchit (il interroge ChromaDB)...\n")
    
    # On lance l'agent
    reponse = agent_sourceur.invoke({"messages": messages})
    
    print("\n" + "="*50)
    print("RÉPONSE FINALE DE L'AGENT :")
    print("="*50)
    
    # On affiche le contenu du tout dernier message généré par l'IA
    print(reponse["messages"][-1].content)