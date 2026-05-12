# AI Recruiter Pro (Assistant RH Intelligent Multi-Agents)

## Présentation du Projet
Ce Projet de Fin d'Année (PFA) est un système de recrutement intelligent et autonome basé sur une architecture **Multi-Agents**. Il automatise le processus fastidieux du recrutement : le sourcing, l'évaluation et la première prise de contact avec les candidats à partir d'une base de données locale de CVs.

L'objectif principal est de fournir un "Copilote RH" capable de comprendre un besoin exprimé en langage naturel, de fouiller une base documentaire, d'analyser la compatibilité du candidat et de rédiger une proposition personnalisée.

---

## Fonctionnalités Principales
- **Recherche Sémantique Universelle** : L'utilisateur définit un besoin (ex: Développeur Web, Comptable, ou Ingénieur BTP), et le système trouve dynamiquement le meilleur candidat.
- **Système Multi-Agents (LangChain & LangGraph)** : 
  - **Agent Sourceur** : Parcourt la base de CVs vectorisée pour extraire le profil le plus pertinent au besoin.
  - **Agent Évaluateur** : Compare le profil retenu avec le besoin initial et génère un scoring logique, assorti des points forts et faibles.
  - **Agent Rédacteur** : Rédige automatiquement un e-mail d'approche ciblé pour convier le candidat à un entretien.
- **Sécurité Anti-Hallucination** : Implémentation d'une restriction RAG (Top-K) obligeant le LLM à s'appuyer strictement sur les textes des CVs locaux, bloquant toute invention de faux candidats.
- **Gestion Intelligente de la Base (RAG)** : Indexation automatique de nouveaux CVs (.txt ou .pdf) uploadés depuis l'interface directement dans une base vectorielle persistante.
- **Interface Premium (Streamlit)** : UI moderne et épurée offrant une expérience utilisateur digne d'un véritable logiciel d'entreprise SaaS.

---

## Technologies Utilisées
- **Intelligence Artificielle** : Modèle open-source *Llama-3.1-8b-instant* (via l'API Groq pour une inférence ultra-rapide).
- **Orchestration Multi-Agents** : LangChain et LangGraph.
- **Architecture RAG** : LlamaIndex, ChromaDB (Base vectorielle locale), HuggingFace Embeddings (`all-MiniLM-L6-v2`).
- **Frontend** : Streamlit (personnalisé via CSS).
- **Langage** : Python 3.

---

## Structure du Projet
```text
projet_rh_multi_agents/
│
├── app.py                     # Interface Web principale (Frontend Streamlit)
├── data/
│   ├── chroma_db/             # Base de données vectorielle locale
│   └── cvs/                   # Répertoire de stockage des CVs (.txt, .pdf)
│
├── src/
│   ├── agents/
│   │   ├── extracteur.py      # Logique de l'Agent 1 (Sourceur)
│   │   ├── evaluateur.py      # Logique de l'Agent 2 (Analyste)
│   │   └── redacteur.py       # Logique de l'Agent 3 (Communication)
│   │
│   ├── rag/
│   │   ├── indexer.py         # Script d'ingestion et de vectorisation des CVs
│   │   └── query_engine.py    # Configuration du moteur de recherche vectoriel
│   │
│   └── workflow/
│       └── orchestration.py   # Flux principal coordonnant l'intervention des 3 agents
│
├── .env                       # Variables d'environnement (Clés API)
└── README.md                  # Documentation du projet
```

---

## Installation & Démarrage

### 1. Prérequis
Assurez-vous d'avoir Python installé et une clé API Groq gratuite (disponible sur [console.groq.com](https://console.groq.com/)).

### 2. Configuration
Clonez le dépôt, puis installez les dépendances nécessaires (dans un environnement virtuel de préférence) :
```bash
pip install streamlit langchain langgraph llama-index chromadb llama-index-vector-stores-chroma llama-index-embeddings-huggingface langchain-groq python-dotenv
```

Créez un fichier `.env` à la racine du projet et ajoutez-y votre clé API :
```env
GROQ_API_KEY=votre_cle_api_groq_ici
```

### 3. Exécution
Lancez l'application Streamlit avec la commande :
```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur web par défaut.

---

## Défis Techniques Résolus dans le Cadre du PFA
- **Optimisation des Limites de Tokens (Errors 413 & 429)** : Une architecture RAG naïve sur la version gratuite de Groq engendre des surcharges de contexte (Token per minute limit). La solution a impliqué la restriction du `top_k`, la troncature de contexte, et le "désarmement" ponctuel des outils (Tool schemas) dans la chaîne LangGraph pour maintenir les requêtes extrêmement légères.
- **Domain-Agnostic AI** : Suppression des grilles d'évaluation "hardcodées". Le système évalue désormais la compatibilité du candidat dynamiquement par rapport au prompt exact fourni par le recruteur, rendant le logiciel applicable à tous les secteurs d'activité de l'entreprise.
