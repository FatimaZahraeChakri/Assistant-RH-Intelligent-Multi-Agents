from langchain_core.messages import SystemMessage, HumanMessage
import re

# On importe les fonctions de création de tes TROIS agents
from src.agents.extracteur import creer_agent_extracteur
from src.agents.evaluateur import creer_agent_evaluateur
from src.agents.redacteur import creer_agent_redacteur

def lancer_orchestration_rh(besoin_rh):
    print("="*60)
    print(" DÉMARRAGE DU SYSTÈME MULTI-AGENTS RH COMPLET")
    print("="*60)
    
    # 1. Initialisation de l'équipe RH virtuelle
    agent_sourceur = creer_agent_extracteur()
    agent_evaluateur = creer_agent_evaluateur()
    agent_redacteur = creer_agent_redacteur()
    
    # ==========================================
    # ÉTAPE 1 : LE SOURCING (Extracteur)
    # ==========================================
    print("\n[Agent 1] Le Sourceur fouille la base de CV (RAG)...")
    
    if not besoin_rh or besoin_rh.strip() == "":
        besoin_rh = "Recherche générale de profil"
        
    # SÉCURITÉ ANTI-HALLUCINATION : On récupère les vrais CVs directement depuis ChromaDB
    from src.rag.query_engine import get_retriever
    from langchain_groq import ChatGroq
    
    # On met top_k=3 pour être sûr d'avoir au moins un CV, mais on LIMITE la taille du texte !
    retriever = get_retriever(top_k=3)
    docs_trouves = retriever.retrieve(besoin_rh)
    # On ne garde que les 800 premiers caractères de chaque document pour éviter l'erreur 413 (Token Limit)
    vrais_textes_cvs = "\n\n---\n\n".join([doc.text[:800] for doc in docs_trouves])
    
    # On force l'Agent 1 à lire CES textes exacts et à n'extraire que le nom (ou à refuser)
    prompt_securise = f"""Voici le texte EXACT des CVs présents dans notre base de données :
{vrais_textes_cvs}

MISSION :
Lis ces textes et cherche le candidat le plus adapté pour le besoin suivant : "{besoin_rh}".
RÈGLE ABSOLUE 1 : Si AUCUN des CVs ne correspond au domaine de compétence de ce besoin, tu DOIS répondre EXACTEMENT par le mot "AUCUN".
RÈGLE ABSOLUE 2 : S'il y a un candidat pertinent, tu DOIS répondre UNIQUEMENT par son nom complet exact tel qu'il est écrit dans le texte. N'invente aucun nom. Ne fais aucune phrase."""

    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    reponse = llm.invoke(prompt_securise)
    
    nom_candidat = reponse.content.strip().replace('"', '').replace('*', '')
    
    # Nettoyage si l'IA rajoute "Nom : " devant
    if "nom" in nom_candidat.lower() and ":" in nom_candidat:
        nom_candidat = nom_candidat.split(":")[1].strip()
        
    # ARRÊT SI AUCUN CANDIDAT NE CORRESPOND
    if "aucun" in nom_candidat.lower():
        print(f" Aucun candidat trouvé pour le besoin : {besoin_rh}")
        return {
            "nom_candidat": "Aucun candidat trouvé",
            "rapport_evaluation": f"⚠️ Aucun profil dans la base de données ne correspond aux critères de l'offre : '{besoin_rh}'. Veuillez uploader de nouveaux CVs.",
            "email": "Aucun e-mail à générer."
        }
    
    print(f" Candidat retenu : {nom_candidat}")
    
    # ==========================================
    # ÉTAPE 2 : L'ÉVALUATION (Évaluateur)
    # ==========================================
    print(f"\n[Agent 2] L'Évaluateur analyse le profil de {nom_candidat}...")
    
    system_prompt_eval = """Tu es un Analyste RH. 
    Tu as reçu le Besoin en Recrutement de l'entreprise et le texte du CV d'un candidat.
    IMPORTANT : Estime le score de compatibilité TOI-MÊME logiquement entre le CV et ce besoin spécifique.
    Génère un résumé court : Score sur 100, Points forts, Points faibles, et une Conclusion personnalisée."""
    
    requete_eval = f"Besoin en Recrutement :\n{besoin_rh}\n\nTexte du CV :\n{vrais_textes_cvs}\n\nÉvalue la compatibilité du candidat {nom_candidat} pour ce poste."
    reponse_evaluateur = agent_evaluateur.invoke({
        "messages": [SystemMessage(content=system_prompt_eval), HumanMessage(content=requete_eval)]
    })
    
    evaluation_finale = reponse_evaluateur["messages"][-1].content
    print(" Évaluation terminée.")
    
    # ==========================================
    # ÉTAPE 3 : LA COMMUNICATION (Rédacteur)
    # ==========================================
    print(f"\n[Agent 3] Le Rédacteur prépare l'e-mail pour {nom_candidat}...")
    system_prompt_redacteur = """Tu es l'Assistant RH Communication.
    Lis l'évaluation fournie et rédige un e-mail d'invitation à un entretien pour le candidat.
    OBLIGATOIRE : Utilise ton outil 'sauvegarder_email' pour enregistrer le texte généré sur le disque dur. Le nom du candidat doit être correct pour le nom du fichier."""
    
    requete_redac = f"Voici l'évaluation de {nom_candidat} :\n{evaluation_finale}\n\nRédige et sauvegarde l'e-mail."
    reponse_redacteur = agent_redacteur.invoke({
        "messages": [SystemMessage(content=system_prompt_redacteur), HumanMessage(content=requete_redac)]
    })
    
    email_genere = reponse_redacteur['messages'][-1].content
    print(" E-mail rédigé.")
    
    print("\n" + "="*60)
    print(" PROCESSUS TERMINÉ AVEC SUCCÈS")
    print("="*60)
    
    return {
        "nom_candidat": nom_candidat,
        "rapport_evaluation": evaluation_finale,
        "email": email_genere
    }

if __name__ == "__main__":
    lancer_orchestration_rh()