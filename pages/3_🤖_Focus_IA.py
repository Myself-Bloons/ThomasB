"""Page Focus IA - section exhaustive sur les métiers IA."""

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_loader import load_all_enrichies, load_categories, load_metiers
from src.ui_components import formation_card

st.set_page_config(page_title="Focus IA · CPF-Avenir", page_icon="🤖", layout="wide")

enrichies = load_all_enrichies()
categories = load_categories()
metiers = load_metiers()

st.title("🤖 Focus : Métiers de l'Intelligence Artificielle")

st.markdown(
    """
    > **France 2030 a investi 2,5 milliards d'euros dans la stratégie IA et vise
    > 100 000 spécialistes IA formés d'ici 2030** — dont 20 000 en formation continue.
    > Les ingénieurs IT vont représenter +115 000 nouveaux postes d'ici 2030 (**+26%**).

    Cette page recense **toutes les formations IA éligibles CPF** du catalogue curé,
    leur positionnement, et un comparatif des organismes majeurs.
    """
)

st.markdown("---")

ia_formations = [e for e in enrichies if e.formation.categorie == "ia_data"]
ia_metiers = {k: m for k, m in metiers.items() if m.categorie == "ia_data"}

st.markdown("## 🗺️ Cartographie des métiers IA")
df_metiers_ia = pd.DataFrame(
    [
        {
            "Métier": f"{m.emoji} {m.nom}",
            "Croissance 2030": m.scoring.croissance_2030,
            "Tension": m.scoring.tension_recrutement,
            "Rémunération": m.scoring.remuneration,
            "Score": m.score_futur,
            "Salaire médian": (m.salaire_min + m.salaire_max) // 2,
        }
        for m in ia_metiers.values()
    ]
).sort_values("Score", ascending=False)
fig = px.scatter(
    df_metiers_ia,
    x="Croissance 2030",
    y="Rémunération",
    size="Score",
    color="Score",
    hover_name="Métier",
    color_continuous_scale="Viridis",
    height=500,
)
fig.update_layout(
    title="Plus un métier est en haut à droite, plus il combine forte demande et salaire élevé",
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("## 📈 Top métiers IA par score avenir")
top_ia = sorted(ia_metiers.values(), key=lambda m: m.score_futur, reverse=True)
rows = [
    {
        "Rang": i + 1,
        "Métier": f"{m.emoji} {m.nom}",
        "Score avenir": round(m.score_futur, 1),
        "Salaire min - max": f"{m.salaire_min:,} - {m.salaire_max:,} €",
    }
    for i, m in enumerate(top_ia)
]
st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("## 🎓 Les parcours IA éligibles CPF")

tabs = st.tabs(
    [
        "🎓 Parcours RNCP niv 7 (Bac+5)",
        "🧑‍💻 Certifications éditeurs Cloud",
        "🆕 Spécialisations émergentes",
        "💼 Pour managers / dirigeants",
    ]
)

with tabs[0]:
    st.markdown("### Parcours diplômants niveau 7 — référence du marché")
    st.caption(
        "Ces parcours délivrent un titre reconnu Bac+5 équivalent Mastère. "
        "Idéal pour reconversion en profondeur ou spécialisation d'un Bac+3/4."
    )
    rncp7 = [e for e in ia_formations if e.formation.niveau_rncp == 7 and "manager" not in e.formation.sous_categorie.lower()]
    cols = st.columns(2)
    for idx, enr in enumerate(rncp7):
        with cols[idx % 2]:
            formation_card(enr, show_details=True)

with tabs[1]:
    st.markdown("### Certifications éditeurs — Microsoft, AWS, Google, HashiCorp")
    st.caption(
        "Les certifications officielles des éditeurs cloud sont éligibles CPF via des organismes "
        "certifiés Qualiopi partenaires. Elles sont reconnues mondialement."
    )
    editeurs = [
        e for e in ia_formations if e.formation.sous_categorie == "certification_editeur"
    ]
    cols = st.columns(2)
    for idx, enr in enumerate(editeurs):
        with cols[idx % 2]:
            formation_card(enr, show_details=True)

with tabs[2]:
    st.markdown("### Spécialisations émergentes — LLM, RAG, Prompt, Ethics, CV, NLP")
    st.caption(
        "Les nouvelles spécialisations nées avec l'IA générative et l'AI Act. "
        "Formation courte, certifications RS (Répertoire Spécifique)."
    )
    emergentes = [
        e
        for e in ia_formations
        if e.formation.sous_categorie
        in {"llm_rag", "prompt_engineering", "ia_generative", "ia_ethique", "nlp", "computer_vision", "mlops"}
    ]
    cols = st.columns(2)
    for idx, enr in enumerate(emergentes):
        with cols[idx % 2]:
            formation_card(enr, show_details=True)

with tabs[3]:
    st.markdown("### Certificats executive pour managers & dirigeants")
    st.caption(
        "Les grandes écoles françaises (X, Télécom Paris, HEC) proposent des certificats "
        "courts mais prestigieux pour piloter la transformation IA."
    )
    management = [e for e in ia_formations if e.formation.sous_categorie == "management_ia"]
    cols = st.columns(2)
    for idx, enr in enumerate(management):
        with cols[idx % 2]:
            formation_card(enr, show_details=True)

st.markdown("---")
st.markdown("## ⚖️ Comparatif des grands organismes IA")

organismes_principaux = ["OpenClassrooms", "DataScientest", "Jedha", "Wild Code School", "Simplon.co", "ESGI"]
comp_rows = []
for org in organismes_principaux:
    formations_org = [e for e in ia_formations if e.formation.organisme == org]
    if not formations_org:
        continue
    prix_list = [e.formation.prix_euros for e in formations_org if e.formation.prix_euros > 0]
    insertion_list = [e.formation.taux_insertion for e in formations_org if e.formation.taux_insertion > 0]
    avis_list = [e.formation.avis_note for e in formations_org if e.formation.avis_note > 0]
    comp_rows.append(
        {
            "Organisme": org,
            "Nb formations IA": len(formations_org),
            "Prix moyen (€)": int(sum(prix_list) / len(prix_list)) if prix_list else 0,
            "Taux insertion moyen": f"{sum(insertion_list) / len(insertion_list):.0%}" if insertion_list else "—",
            "Note moyenne": round(sum(avis_list) / len(avis_list), 2) if avis_list else "—",
            "Spécialité": ", ".join({e.formation.sous_categorie for e in formations_org}),
        }
    )
st.dataframe(pd.DataFrame(comp_rows), use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("## 💡 5 insights clés sur l'IA en 2026")
insights = [
    ("🧠", "Les postes RAG / LLM Engineer explosent en 2026 — salaires 65k à 120k€.", "RAG / LLM"),
    ("⚖️", "L'AI Act européen crée un nouveau métier : AI Ethics Officer.", "Régulation"),
    ("🎯", "Les formations certifiantes RNCP niveau 7 sont les plus valorisées par les recruteurs.", "Certification"),
    ("📈", "Data Engineer est plus pénurique que Data Scientist — 93 vs 88 en tension.", "Pénurie"),
    ("🌍", "France 2030 finance les IA-Clusters à hauteur de 360 M€.", "Investissement"),
]
cols = st.columns(5)
for idx, (emoji, texte, tag) in enumerate(insights):
    with cols[idx]:
        with st.container(border=True):
            st.markdown(f"# {emoji}")
            st.markdown(f"**{tag}**")
            st.caption(texte)

st.markdown("---")
st.markdown("## 🧭 Quel parcours IA pour ton profil ?")
with st.container(border=True):
    st.markdown(
        """
        - **Étudiant / débutant total** → Microsoft AI-900 (1,2k€, 2 mois) → progression vers OpenClassrooms ou DataScientest
        - **Développeur expérimenté** → Spécialisation IA (Wild Code) ou LLM/RAG (Jedha) → certifs Azure AI-102 / AWS ML
        - **Manager / dirigeant** → Certificat HEC ou X Exed → culture IA, gouvernance, ROI
        - **Data Analyst → Data Scientist** → Parcours DataScientest Data Scientist ou Jedha Fullstack Data Science
        - **Reconversion (demandeur d'emploi)** → Simplon Développeur IA (gratuit) → alternance en entreprise
        - **Focus LLM & IA générative** → Prompt Engineering (Elitek) + LLM/RAG (Jedha) + AI-102
        - **Ambition recherche** → Mastère EPITA ou ESGI niveau 7 + doctorat IA-Cluster
        """
    )
