import os

# S'assurer que le dossier cible existe
dossier_cvs = "data/cvs"
os.makedirs(dossier_cvs, exist_ok=True)

# Liste des faux CV avec des profils très différents
candidats = [
    # Candidat 1 : Le profil parfait (Correspond très bien à la fiche de poste)
    """Nom : Karim Alaoui
Titre : Élève Ingénieur en 4ème année - AI & Data Science
Localisation : Casablanca, Maroc
Langues : Arabe (natif), Français (courant), Anglais (courant)

Compétences techniques :
- Langages : Python, C#, Java, PHP
- Bases de données : SQL Server, MySQL, MongoDB, Neo4j
- IA & Data : Scikit-learn, TensorFlow, Pandas
- Divers : .NET, React Native

Expérience & Projets :
- Projet de Fin d'Année : Conception d'un système de recommandation intelligent.
- Stage : Digitalisation de commandes (Technologies : .NET, SQL Server).
""",

    # Candidat 2 : Le développeur Web (Hors sujet pour le poste IA)
    """Nom : Youssef Rami
Titre : Développeur Web Full-Stack
Localisation : Rabat, Maroc
Langues : Arabe, Français

Compétences techniques :
- Langages : JavaScript, HTML, CSS, PHP
- Frameworks : React.js, Node.js, Laravel
- Bases de données : MySQL

Expérience & Projets :
- Stage : Création d'un site e-commerce sous WordPress/WooCommerce.
- Projet : Application de gestion de stock en React.
""",

    # Candidat 3 : Le profil incomplet (Bon en code, mais pas de NoSQL ni de ML)
    """Nom : Sara Mansouri
Titre : Étudiante en 3ème année Informatique
Localisation : Casablanca, Maroc
Langues : Français, Anglais

Compétences techniques :
- Langages : Python, C++, Java
- Bases de données : Oracle, PostgreSQL

Expérience & Projets :
- Projet académique : Jeu d'échecs en Java.
- Stage observation : Maintenance réseau.
""",

    # Candidat 4 : Le profil Senior (Surqualifié)
    """Nom : Mehdi Tazi
Titre : Data Scientist Senior (8 ans d'expérience)
Localisation : Paris, France
Langues : Français, Anglais bilingue

Compétences techniques :
- Python, R, Scala
- Hadoop, Spark, Cassandra
- Deep Learning avancé, NLP, LLMs

Expérience & Projets :
- Lead Data Scientist chez TechCorp : Déploiement de modèles prédictifs à grande échelle.
- Data Analyst chez BankInvest.
""",

    # Candidat 5 : Le profil Marketing (Totalement hors sujet)
    """Nom : Imane Berrada
Titre : Master en Marketing Digital
Localisation : Marrakech, Maroc
Langues : Français, Espagnol

Compétences techniques :
- SEO, SEA, Google Analytics
- Création de contenu, Réseaux Sociaux
- Pack Office, Canva

Expérience & Projets :
- Campagne publicitaire pour une marque de cosmétiques.
- Gestion de communauté (Community Manager).
"""
]

# Génération des fichiers .txt
for i, contenu in enumerate(candidats):
    nom_fichier = os.path.join(dossier_cvs, f"cv_candidat_{i+1}.txt")
    with open(nom_fichier, "w", encoding="utf-8") as fichier:
        fichier.write(contenu)

print(f"Succès ! {len(candidats)} faux CV ont été générés dans le dossier '{dossier_cvs}'.")