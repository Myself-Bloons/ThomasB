"""Point d'entrée de l'application Streamlit CPF-Avenir."""

import streamlit as st

from src.data_loader import load_all_enrichies, load_categories, load_metiers, load_sources
from src.insights import global_stats, text_insights

st.set_page_config(
    page_title="CPF-Avenir · Formations CPF & métiers d'avenir",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🚀 CPF-Avenir")
st.markdown(
    "### Le catalogue intelligent des formations CPF françaises, "
    "classées par **qualité** et **avenir du métier** — focus IA exhaustif"
)

enrichies = load_all_enrichies()
categories = load_categories()
metiers = load_metiers()
sources = load_sources()

stats = global_stats(enrichies)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
col1.metric("📚 Formations curées", f"{stats['nb_formations']}")
col2.metric("🎯 Métiers analysés", f"{len(metiers)}")
col3.metric("💶 Prix moyen", f"{stats['prix_moyen']:,} €")
col4.metric("⭐ Score avenir moyen", f"{stats['score_moyen']} / 100")

st.markdown("---")

st.markdown("## 🌟 Insights clés")
insights_box = st.container(border=True)
with insights_box:
    for phrase in text_insights(enrichies, metiers):
        st.markdown(f"- {phrase}")

st.markdown("## 🧭 Navigation")
col_a, col_b, col_c = st.columns(3)
with col_a:
    st.markdown(
        "### 🏠 Accueil\nVue d'ensemble et top métiers d'avenir. "
        "Découvre les 10 métiers les plus porteurs et les coups de cœur IA."
    )
with col_b:
    st.markdown(
        "### 📚 Catalogue\nExplore les 80 formations curées avec filtres avancés. "
        "Tri par qualité, avenir, prix. Enrichissement via API officielle."
    )
with col_c:
    st.markdown(
        "### 🤖 Focus IA\nSection exhaustive dédiée à l'IA : 30 formations, "
        "comparatif OpenClassrooms / DataScientest / Jedha, certifs Microsoft/AWS/Google."
    )

col_d, col_e, col_f = st.columns(3)
with col_d:
    st.markdown(
        "### 📊 Insights\nAnalyses data basées sur BMO France Travail 2026, "
        "France Stratégie et France 2030."
    )
with col_e:
    st.markdown(
        "### 🧭 Orientation\nQuestionnaire personnalisé. "
        "Entre tes contraintes, reçois 3 recommandations justifiées."
    )
with col_f:
    st.markdown(
        "### ℹ️ Méthodologie\nAlgorithme de scoring détaillé, sources, "
        "AI Act, évolutions CPF 2026."
    )

st.markdown("---")
st.caption(
    f"**Dernière mise à jour des données** : {sources.get('date_derniere_maj', '—')} · "
    f"Version {sources.get('version', '1.0.0')}"
)
st.caption(
    "⚠️ CPF-Avenir est un projet d'analyse indépendant. Toutes les données sont indicatives "
    "et à vérifier sur [moncompteformation.gouv.fr](https://www.moncompteformation.gouv.fr/) "
    "avant inscription."
)
