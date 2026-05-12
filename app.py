import streamlit as st
import os
import base64
from src.workflow.orchestration import lancer_orchestration_rh
from src.rag.indexer import creer_index_rag

# ==========================================
# CONFIGURATION DE LA PAGE
# ==========================================
st.set_page_config(
    page_title="AI Recruiter Pro",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# STYLE CSS PERSONNALISÉ (PREMIUM)
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }
    
    /* Titre Principal (Gradient Text Bleu/Cyan Professionnel) */
    .main-title {
        font-size: 3.5rem;
        text-align: center;
        font-weight: 800;
        margin-bottom: 0.2rem;
        padding-top: 1rem;
        background: linear-gradient(90deg, #38BDF8 0%, #3B82F6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Sous-titre élégant */
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        font-weight: 400;
        margin-bottom: 3rem;
        letter-spacing: 0.5px;
    }
    
    /* Customisation du bouton de lancement (Dégradé Bleu Océan) */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 100%);
        color: white;
        font-size: 1.1rem;
        font-weight: 600;
        padding: 0.8rem;
        border-radius: 8px;
        border: none;
        box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.2);
        transition: all 0.3s ease;
        margin-top: 1rem;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(37, 99, 235, 0.4);
        background: linear-gradient(135deg, #172554 0%, #1D4ED8 100%);
    }
    
    /* Boîtes de résultats stylisées avec Accent Line colorée */
    .result-box {
        background: rgba(128, 128, 128, 0.05);
        padding: 2rem;
        border-radius: 16px;
        border: 1px solid rgba(128, 128, 128, 0.1);
        border-top: 4px solid #3B82F6;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        height: 100%;
        transition: transform 0.3s ease;
    }
    .result-box:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }
    
    /* Cacher la sidebar complètement */
    [data-testid="stSidebar"] {
        display: none;
    }
    
    /* Custom input areas */
    .stTextArea textarea {
        border-radius: 12px;
        border: 1px solid #CBD5E1;
        padding: 1rem;
        font-size: 1rem;
    }
    .stTextArea textarea:focus {
        border-color: #2563EB;
        box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# EN-TÊTE PRINCIPAL (LOGO ET TITRE)
# ==========================================

# Fonction pour encoder l'image en base64 pour un centrage HTML parfait
def get_base64_of_bin_file(bin_file):
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except:
        return ""

chemin_logo = os.path.join("assets", "logo.png")
logo_base64 = get_base64_of_bin_file(chemin_logo)

if logo_base64:
    st.markdown(f'''
        <div style="display: flex; justify-content: center; margin-top: 1rem;">
            <img src="data:image/png;base64,{logo_base64}" width="120" style="border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
        </div>
    ''', unsafe_allow_html=True)

st.markdown('<div class="main-title">AI Recruiter Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Plateforme d\'Évaluation des Talents par Intelligence Artificielle</div>', unsafe_allow_html=True)

# ==========================================
# ZONE DE SAISIE (Centrée avec des colonnes)
# ==========================================
col_espace_gauche, col_centrale, col_espace_droite = st.columns([1, 4, 1])

with col_centrale:
    st.markdown("<h3 style='color: #60A5FA; font-weight: 600;'>Définissez votre besoin</h3>", unsafe_allow_html=True)
    besoin_rh = st.text_area(
        label="",
        value="",
        height=120,
        placeholder="Décrivez le profil idéal (ex: Chef de Projet Digital avec 5 ans d'expérience, maîtrise de Scrum et anglais courant...)"
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #60A5FA; font-weight: 600;'>Base de Talents</h3>", unsafe_allow_html=True)
    fichiers_cvs = st.file_uploader(
        "Enrichissez votre base de données avec de nouveaux CVs (.txt, .pdf)",
        accept_multiple_files=True,
        type=['txt', 'pdf']
    )

    lancer = st.button("Lancer l'Analyse Intelligente")

# ==========================================
# LANCEMENT DU WORKFLOW
# ==========================================
if lancer:
    if besoin_rh.strip() == "":
        st.error("Veuillez décrire un besoin en recrutement avant de lancer l'analyse.")
    else:
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        with st.status("**Analyse Multi-Agents en cours...**", expanded=True) as status:
            
            # Sauvegarde et Indexation
            if fichiers_cvs:
                st.write("Intégration des nouveaux profils...")
                dossier_cvs = os.path.join("data", "cvs")
                os.makedirs(dossier_cvs, exist_ok=True)
                
                for fichier in fichiers_cvs:
                    chemin_sauvegarde = os.path.join(dossier_cvs, fichier.name)
                    with open(chemin_sauvegarde, "wb") as f:
                        f.write(fichier.getbuffer())
                
                st.write("Mise à jour du réseau neuronal (ChromaDB)...")
                try:
                    creer_index_rag()
                    st.write("Connaissances mises à jour.")
                except Exception as e:
                    st.error(f"Erreur d'indexation : {e}")
            
            st.write("**Agent Sourceur** : Analyse sémantique de la base de données...")
            st.write("**Agent Évaluateur** : Mesure de compatibilité et scoring...")
            st.write("**Agent Rédacteur** : Génération de la communication personnalisée...")
            
            try:
                # Exécution
                resultats = lancer_orchestration_rh(besoin_rh)
                status.update(label="Analyse terminée avec succès !", state="complete", expanded=False)
                
            except Exception as e:
                import traceback
                status.update(label="Erreur lors de l'analyse", state="error", expanded=True)
                st.error(f"Détail : {e}")
                st.code(traceback.format_exc(), language="python")
                st.stop()

        # ==========================================
        # AFFICHAGE DES RÉSULTATS (PREMIUM)
        # ==========================================
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f"<h2 style='text-align: center;'>Candidat Retenu : <span style='color: #3B82F6;'>{resultats['nom_candidat']}</span></h2>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.markdown("### Rapport d'Expertise")
            st.write(resultats['rapport_evaluation'])
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col2:
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.markdown("### E-mail d'Approche")
            st.text_area(
                label="", 
                value=resultats['email'], 
                height=450, 
                disabled=True
            )
            st.markdown('</div>', unsafe_allow_html=True)
