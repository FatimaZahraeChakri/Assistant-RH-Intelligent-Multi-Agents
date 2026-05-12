import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage
from langgraph.prebuilt import create_react_agent

# Charger les clés API
load_dotenv()

# 1. Initialiser le LLM Groq
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# 2. Création de l'outil pour sauvegarder l'e-mail
@tool
def sauvegarder_email(contenu_email: str, nom_candidat: str) -> str:
    """Utilise cet outil UNIQUEMENT pour sauvegarder l'e-mail une fois qu'il est rédigé. 
    Tu dois fournir le texte complet de l'e-mail et le nom du candidat."""
    try:
        # On crée un dossier pour les emails s'il n'existe pas
        dossier_emails = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/emails"))
        os.makedirs(dossier_emails, exist_ok=True)
        
        # On formate le nom du fichier (ex: email_Karim_Alaoui.txt)
        nom_fichier = f"email_{nom_candidat.replace(' ', '_')}.txt"
        chemin_complet = os.path.join(dossier_emails, nom_fichier)
        
        with open(chemin_complet, 'w', encoding='utf-8') as fichier:
            fichier.write(contenu_email)
            
        return f"Succès : L'e-mail a été sauvegardé dans le fichier {nom_fichier}."
    except Exception as e:
        return f"Erreur lors de la sauvegarde : {str(e)}"

def creer_agent_redacteur():
    """Crée et configure l'agent Rédacteur avec LangGraph."""
    outils = [sauvegarder_email]
    agent_executor = create_react_agent(llm, outils)
    return agent_executor

if __name__ == "__main__":
    print("Démarrage de l'Agent Rédacteur...\n")
    agent_communication = creer_agent_redacteur()
    
    # 3. Le Persona 
    system_prompt = """Tu es un Assistant RH spécialisé en communication. 
    Tu vas recevoir l'évaluation d'un candidat. 
    Ta mission :
    1. Rédiger un e-mail professionnel adressé au candidat.
    2. Si l'évaluation est très positive (bons points forts), rédige un e-mail l'invitant à un entretien technique.
    3. Si l'évaluation est négative, rédige un e-mail de refus poli.
    4. OBLIGATOIRE : Utilise ton outil 'sauvegarder_email' pour enregistrer ton texte.
    
    Termine ta réponse en confirmant que l'e-mail a bien été généré."""
    
    # On simule ce que l'Évaluateur aurait produit
    requete = """Voici l'évaluation du candidat Karim Alaoui :
    Score de compatibilité : 95/100.
    Points forts : Excellente maîtrise de Python, des bases de données et du Machine Learning. Le profil correspond parfaitement à notre offre de stage.
    Merci de lui rédiger une invitation à un entretien."""
    
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=requete)
    ]
    
    print("L'agent rédige l'e-mail et le sauvegarde...\n")
    
    reponse = agent_communication.invoke({"messages": messages})
    
    print("\n" + "="*60)
    print("RÉPONSE DU RÉDACTEUR :")
    print("="*60)
    print(reponse["messages"][-1].content)