"""Page Catalogue - exploration et filtres."""

import streamlit as st

from src.data_loader import load_all_enrichies, load_categories, load_metiers
from src.enrichment import fetch_and_enrich_api
from src.ui_components import formation_card

st.set_page_config(page_title="Catalogue · CPF-Avenir", page_icon="📚", layout="wide")

enrichies = load_all_enrichies()
categories = load_categories()
metiers = load_metiers()

st.title("📚 Catalogue des formations CPF")
st.markdown(
    "Explore **80 formations curées** + possibilité d'enrichir via l'API "
    "[OpenData Caisse des Dépôts](https://opendata.caissedesdepots.fr/)."
)

with st.sidebar:
    st.header("🔍 Filtres")
    cat_options = ["Toutes"] + [f"{c.emoji} {c.nom}" for c in categories.values()]
    selected_cat_label = st.selectbox("Catégorie", cat_options)

    niveau_max = st.slider("Niveau RNCP minimum", 0, 7, 0)
    prix_max = st.slider("Prix maximum (€)", 0, 25000, 15000, step=500)
    modalite = st.selectbox(
        "Modalité",
        ["Toutes", "en_ligne", "presentiel", "alternance", "bootcamp", "hybride", "gratuit_pe"],
    )
    score_min = st.slider("Score avenir minimum (0-100)", 0, 100, 0)

    st.markdown("---")
    sort_option = st.radio(
        "Trier par",
        ["Score avenir (desc)", "Qualité (desc)", "Prix (asc)", "Alphabétique"],
    )

# Apply filters
filtered = list(enrichies)
if selected_cat_label != "Toutes":
    label_to_id = {f"{c.emoji} {c.nom}": cid for cid, c in categories.items()}
    selected_cat_id = label_to_id[selected_cat_label]
    filtered = [e for e in filtered if e.formation.categorie == selected_cat_id]

if niveau_max > 0:
    filtered = [e for e in filtered if e.formation.niveau_rncp >= niveau_max]

filtered = [e for e in filtered if e.formation.prix_euros <= prix_max]

if modalite != "Toutes":
    filtered = [e for e in filtered if modalite in e.formation.modalite]

filtered = [e for e in filtered if e.score_futur >= score_min]

# Sort
if sort_option == "Score avenir (desc)":
    filtered.sort(key=lambda e: e.score_futur, reverse=True)
elif sort_option == "Qualité (desc)":
    filtered.sort(key=lambda e: e.etoiles_qualite, reverse=True)
elif sort_option == "Prix (asc)":
    filtered.sort(key=lambda e: e.formation.prix_euros)
else:
    filtered.sort(key=lambda e: e.formation.titre.lower())

st.markdown(f"**{len(filtered)} formations** correspondent à tes critères.")

st.markdown("---")
st.markdown("### 🌐 Enrichir depuis le catalogue officiel")
col_search, col_btn = st.columns([3, 1])
with col_search:
    search_query = st.text_input(
        "Recherche libre (optionnel)",
        placeholder="ex: intelligence artificielle, cybersécurité…",
    )
with col_btn:
    st.write("")
    st.write("")
    load_api = st.button("🔄 Enrichir via API", type="primary", use_container_width=True)

if load_api:
    api_results = fetch_and_enrich_api(
        search_query=search_query or None, limit=30, categories=categories
    )
    st.success(f"✅ {len(api_results)} formations ajoutées depuis l'API officielle.")
    if api_results:
        with st.expander(f"Voir les {len(api_results)} formations API", expanded=True):
            for enr in api_results[:12]:
                with st.container(border=True):
                    st.markdown(
                        f"**{enr.formation.emoji} {enr.formation.titre}** · {enr.formation.organisme}"
                    )
                    cols = st.columns([1, 1, 1])
                    cols[0].markdown(f"**Catégorie** : {enr.categorie.nom}")
                    cols[1].markdown(f"**Score avenir** : {enr.score_futur:.0f}/100")
                    cols[2].markdown(f"**Avenir** : {'★' * enr.etoiles_avenir}")

st.markdown("---")

if not filtered:
    st.warning("Aucune formation ne correspond à tes critères.")
else:
    cols_per_row = 3
    for row_start in range(0, len(filtered), cols_per_row):
        cols = st.columns(cols_per_row)
        for col_idx, enr in enumerate(filtered[row_start:row_start + cols_per_row]):
            with cols[col_idx]:
                formation_card(enr)
