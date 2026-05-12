import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.prebuilt import create_react_agent
from src.agents.extracteur import recherche_base_cv

# Charger les clés API
load_dotenv()

# Initialiser le LLM Groq
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# Création de l'outil pour lire les fichiers
@tool
def lire_fichier(chemin_fichier: str) -> str:
    """Utilise cet outil pour lire le contenu exact d'un fichier texte. 
    L'entrée doit être le chemin relatif du fichier (par exemple : 'data/cvs/cv_candidat_1.txt')."""
    try:
        with open(chemin_fichier, 'r', encoding='utf-8') as fichier:
            contenu = fichier.read()
        return contenu
    except Exception as e:
        return f"Erreur lors de la lecture du fichier : {str(e)}"

def creer_agent_evaluateur():
    """Crée et configure l'agent évaluateur avec LangGraph."""
    outils = []  # AUCUN OUTIL : Économie massive de tokens (évite l'erreur 413)
    agent_executor = create_react_agent(llm, outils)
    return agent_executor

if __name__ == "__main__":
    print("Démarrage de l'Agent Évaluateur...\n")
    agent_analyste = creer_agent_evaluateur()
    
    # Le Persona corrigé (plus directif)
    system_prompt = """Tu es un Analyste RH Senior très rigoureux. 
    Ta mission est d'évaluer l'adéquation entre un CV et une Fiche de Poste.
    Tu dois utiliser ton outil pour lire les deux documents fournis.
    
    IMPORTANT : Tu dois déduire et estimer TOI-MÊME le score final. N'essaie pas d'invoquer un outil de calcul pour cela.
    
    Génère un rapport structuré contenant :
    - Un score de compatibilité sur 100 (estimé logiquement).
    - Les points forts (ce qui correspond).
    - Les points faibles ou manquants.
    - 3 questions techniques à poser en entretien."""
    
    requete = """Évalue le candidat. 
    La fiche de poste se trouve ici : 'data/fiches_poste/fiche_data_scientist.txt'
    Le CV du candidat se trouve ici : 'data/cvs/cv_candidat_1.txt'"""
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=requete)
    ]
    
    print("L'agent lit les documents et rédige son évaluation...\n")
    
    reponse = agent_analyste.invoke({"messages": messages})
    
    print("\n" + "="*60)
    print("ÉVALUATION RH DU CANDIDAT :")
    print("="*60)
    print(reponse["messages"][-1].content)