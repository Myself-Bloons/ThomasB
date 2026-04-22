"""Page Accueil - Dashboard."""

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_loader import load_all_enrichies, load_categories, load_metiers
from src.insights import (
    formations_coup_de_coeur_ia,
    nb_par_categorie,
    tension_par_categorie,
    top_metiers_avenir,
)
from src.ui_components import formation_card, render_stars

st.set_page_config(page_title="Accueil · CPF-Avenir", page_icon="🏠", layout="wide")

enrichies = load_all_enrichies()
categories = load_categories()
metiers = load_metiers()

st.title("🏠 Dashboard CPF-Avenir")
st.markdown("Vue synthétique du marché et des opportunités de formation.")

st.markdown("## 🏆 Top 10 des métiers d'avenir")
top10 = top_metiers_avenir(metiers, limit=10)
rows = []
for m in top10:
    etoiles = "★" * (5 if m.score_futur >= 80 else 4 if m.score_futur >= 65 else 3)
    rows.append(
        {
            "Métier": f"{m.emoji} {m.nom}",
            "Score avenir": round(m.score_futur, 1),
            "Avenir": etoiles,
            "Salaire (moyen)": f"{m.salaire_moyen:,} €",
            "Catégorie": categories[m.categorie].nom if m.categorie in categories else m.categorie,
        }
    )
df_top = pd.DataFrame(rows)
st.dataframe(df_top, use_container_width=True, hide_index=True)

st.markdown("## 📊 Visualisations")
col_left, col_right = st.columns(2)

with col_left:
    st.markdown("### Score avenir vs Prix formation")
    data_scatter = []
    for e in enrichies:
        if e.formation.prix_euros == 0:
            continue
        data_scatter.append(
            {
                "Formation": e.formation.titre,
                "Organisme": e.formation.organisme,
                "Prix (€)": e.formation.prix_euros,
                "Score avenir": e.score_futur,
                "Catégorie": categories[e.formation.categorie].nom,
            }
        )
    df_scatter = pd.DataFrame(data_scatter)
    fig = px.scatter(
        df_scatter,
        x="Prix (€)",
        y="Score avenir",
        color="Catégorie",
        hover_data=["Formation", "Organisme"],
        size_max=12,
        height=420,
    )
    fig.update_layout(legend=dict(orientation="h", y=-0.35))
    st.plotly_chart(fig, use_container_width=True)

with col_right:
    st.markdown("### Tension recrutement par catégorie (BMO 2026)")
    tension_data = tension_par_categorie(categories)
    df_tension = pd.DataFrame(
        [
            {"Catégorie": f"{categories[k].emoji} {categories[k].nom}", "% difficile": v}
            for k, v in tension_data.items()
            if v > 0
        ]
    ).sort_values("% difficile", ascending=True)
    fig_tension = px.bar(
        df_tension,
        x="% difficile",
        y="Catégorie",
        orientation="h",
        color="% difficile",
        color_continuous_scale="Oranges",
        height=420,
    )
    fig_tension.update_layout(showlegend=False, coloraxis_showscale=False)
    st.plotly_chart(fig_tension, use_container_width=True)

st.markdown("## 🎯 Répartition des formations par catégorie")
repartition = nb_par_categorie(enrichies)
df_rep = pd.DataFrame(
    [
        {
            "Catégorie": f"{categories[k].emoji} {categories[k].nom}",
            "Nombre": v,
            "couleur": categories[k].couleur,
        }
        for k, v in repartition.items()
    ]
).sort_values("Nombre", ascending=False)
fig_rep = px.bar(
    df_rep,
    x="Catégorie",
    y="Nombre",
    color="Catégorie",
    color_discrete_sequence=df_rep["couleur"].tolist(),
    height=400,
)
fig_rep.update_layout(showlegend=False)
st.plotly_chart(fig_rep, use_container_width=True)

st.markdown("## 🤖 Coups de cœur IA")
coups = formations_coup_de_coeur_ia(enrichies, limit=6)
cols = st.columns(3)
for idx, enr in enumerate(coups):
    with cols[idx % 3]:
        formation_card(enr, show_details=False)

st.markdown("---")
st.caption(
    "Les étoiles 'Qualité' reflètent le taux d'insertion, les avis et la reconnaissance RNCP. "
    "Les étoiles 'Avenir' reflètent la score du métier visé à l'horizon 2030. "
    "Source : voir page Méthodologie."
)
