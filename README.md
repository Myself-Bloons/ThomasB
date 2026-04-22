# 🚀 CPF-Avenir

> **Le catalogue intelligent des formations CPF françaises — classées par qualité et avenir du métier. Focus exhaustif sur les métiers de l'IA.**

Application Streamlit qui croise le **catalogue officiel CPF** (API OpenData Caisse des Dépôts) avec une **sélection curée de 80 formations** enrichies d'un score "métier d'avenir" calculé à partir des données de France Travail, France 2030 et France Stratégie.

![Stack](https://img.shields.io/badge/Python-3.11%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Fonctionnalités

- 📚 **Catalogue de 80 formations curées** : IA/Data (30), Cybersécurité (10), Dev (10), Cloud/DevOps (8), Marketing digital (6), Langues (4), Design (4), Bâtiment (4), Santé (2), Permis/Entreprise (2).
- 🤖 **Focus IA exhaustif** : comparatif OpenClassrooms, DataScientest, Jedha, Wild Code, Simplon, ESGI, EPITA ; certifications Microsoft AI-900/AI-102, AWS AI Practitioner, Google Cloud ML Engineer ; spécialisations émergentes (LLM, RAG, Prompt Engineering, IA Éthique).
- ⭐ **Double notation** : étoiles qualité formation + étoiles avenir du métier.
- 🧮 **Algorithme de scoring transparent** : 6 composants pondérés (croissance 2030, tension BMO, rémunération, résilience IA, pertinence numérique, reconnaissance certification).
- 📊 **Insights data** : graphiques Plotly, top/flop métiers, corrélations prix/score.
- 🧭 **Questionnaire d'orientation** : 3 recommandations personnalisées avec justification.
- 🌐 **Enrichissement API live** : requête de l'API OpenData Caisse des Dépôts à la demande.
- 🎨 **UI moderne** : thème sombre, images Unsplash, emojis catégories.

---

## 🚀 Démarrage rapide

### Prérequis

- Python 3.11+
- pip

### Installation

```bash
git clone https://github.com/Myself-Bloons/ThomasB.git
cd ThomasB
pip install -r requirements.txt
```

### Lancement

```bash
streamlit run app.py
```

L'application s'ouvre à l'adresse [http://localhost:8501](http://localhost:8501).

---

## 🧭 Navigation

| Page | Description |
|------|-------------|
| 🏠 **Accueil** | Dashboard, KPIs, top 10 métiers, graphiques d'ensemble, coups de cœur IA |
| 📚 **Catalogue** | Exploration filtrable des 80 formations + enrichissement API OpenData |
| 🤖 **Focus IA** | Section exhaustive IA : 4 onglets (RNCP niv 7, certif éditeurs, émergentes, managers) + comparatif organismes |
| 📊 **Insights** | Analyses data : top/flop, scatter prix/score, distribution niveaux RNCP, tension BMO |
| 🧭 **Orientation** | Questionnaire 5 questions → 3 recommandations personnalisées |
| ℹ️ **Méthodologie** | Algorithme de scoring détaillé, sources, limites |

---

## 📐 Architecture

```
ThomasB/
├── app.py                      # Point d'entrée Streamlit
├── requirements.txt
├── .streamlit/config.toml      # Thème dark
├── pages/                      # 6 pages Streamlit
├── src/
│   ├── models.py               # Dataclasses
│   ├── data_loader.py          # Chargement JSON avec cache
│   ├── api_client.py           # Client API OpenData CDC
│   ├── enrichment.py           # Fusion cure + API
│   ├── scoring.py              # Algo scoring + étoiles
│   ├── insights.py             # Génération stats / insights
│   └── ui_components.py        # Composants UI réutilisables
├── data/
│   ├── categories.json         # 10 catégories
│   ├── metiers.json            # 40 métiers avec scoring
│   ├── formations_curees.json  # 80 formations curées
│   └── sources.json            # Traçabilité données
└── docs/
    ├── METHODOLOGY.md
    └── DATA_SOURCES.md
```

---

## 📊 Algorithme de scoring

Le score d'avenir d'un métier (0-100) combine 6 composants pondérés :

```
score_futur = 0.25 × croissance_2030
            + 0.20 × tension_recrutement
            + 0.15 × rémunération
            + 0.15 × résilience_automatisation
            + 0.15 × pertinence_IA_numérique
            + 0.10 × reconnaissance_certification
```

Conversion en étoiles :

| Score | Étoiles |
|:---|:---|
| 80-100 | ★★★★★ |
| 65-79 | ★★★★☆ |
| 50-64 | ★★★☆☆ |
| 35-49 | ★★☆☆☆ |
| 0-34 | ★☆☆☆☆ |

Plus de détails dans `docs/METHODOLOGY.md`.

---

## 📚 Sources de données

- [Catalogue OpenData Caisse des Dépôts](https://opendata.caissedesdepots.fr/explore/dataset/moncompteformation_catalogueformation/)
- [BMO France Travail 2026](https://www.francetravail.org/accueil/actualites/2026/enquete-bmo-2026-france-travail-deploie-sa-strategie-sectorielle-face-a-pres-de-2-3-millions-de-projets-de-recrutement.html)
- [France Compétences — Répertoires RNCP/RS](https://www.francecompetences.fr/)
- [France 2030 — Stratégie IA](https://www.enseignementsup-recherche.gouv.fr/fr/france-2030-l-ia-comme-un-accelerateur-et-un-differentiateur-d-innovation-96213)
- [France Travail — Métiers de demain](https://www.francetravail.fr/actualites/le-dossier/les-metiers-de-demain.html)

---

## 🌐 Déploiement — lance ton site depuis n'importe où

### Option 1 — Streamlit Community Cloud (recommandé, gratuit, 2 minutes)

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=Myself-Bloons/ThomasB&branch=main&mainModule=app.py)

1. Va sur [share.streamlit.io](https://share.streamlit.io/) et connecte-toi avec ton compte GitHub.
2. Clique sur **"New app"**.
3. Sélectionne :
   - **Repository** : `Myself-Bloons/ThomasB`
   - **Branch** : `main`
   - **Main file path** : `app.py`
4. Clique **"Deploy"**. URL publique disponible en ~1 minute : `https://myself-bloons-thomasb-app-xxxx.streamlit.app/`

### Option 2 — Docker (machine locale, VPS, cloud)

```bash
# Clone
git clone https://github.com/Myself-Bloons/ThomasB.git
cd ThomasB

# Build
docker build -t cpf-avenir .

# Run
docker run -p 8501:8501 cpf-avenir
```

Ouvre [http://localhost:8501](http://localhost:8501).

Déploiement VPS/cloud (DigitalOcean, AWS EC2, GCP, Scaleway) :
```bash
docker run -d -p 80:8501 --restart unless-stopped --name cpf-avenir cpf-avenir
```

### Option 3 — Hugging Face Spaces (gratuit)

1. Va sur [huggingface.co/new-space](https://huggingface.co/new-space).
2. Choisis **Streamlit** comme SDK.
3. Lie le dépôt `Myself-Bloons/ThomasB` ou importe les fichiers.
4. L'app se déploie automatiquement.

### Option 4 — Local (développement)

```bash
git clone https://github.com/Myself-Bloons/ThomasB.git
cd ThomasB
pip install -r requirements.txt
streamlit run app.py
```

---

## ⚖️ Licence

MIT — utilisable librement pour un usage personnel ou commercial.

---

## 🤝 Contributions

Issues et PRs bienvenues. Suggestions prioritaires :
- Ajouter d'autres organismes CPF (Le Wagon, Ada Tech School, etc.)
- Intégrer l'API France Compétences pour validation automatique des codes RNCP/RS
- Générer un rapport PDF personnalisé après le questionnaire d'orientation
- Tests unitaires sur le scoring

---

## ⚠️ Avertissement

CPF-Avenir est un **outil d'analyse indépendant** et ne remplace pas un conseil personnalisé. Vérifie toujours les informations officielles sur [moncompteformation.gouv.fr](https://www.moncompteformation.gouv.fr/) avant inscription. La réforme CPF 2026 (loi de finances du 20 février 2026) a introduit un reste à charge de 100 € sur certaines formations.
