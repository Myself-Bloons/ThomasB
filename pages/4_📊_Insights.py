"""Page Insights - analyses data."""

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_loader import load_all_enrichies, load_categories, load_metiers, load_sources
from src.insights import flop_metiers_avenir, top_metiers_avenir

st.set_page_config(page_title="Insights · CPF-Avenir", page_icon="📊", layout="wide")

enrichies = load_all_enrichies()
categories = load_categories()
metiers = load_metiers()
sources = load_sources()

st.title("📊 Insights : marché de l'emploi & formations")

st.markdown(
    "Analyses basées sur **BMO France Travail 2026**, **France Stratégie** et **France 2030**."
)

st.markdown("## 🔑 Chiffres clés 2026")
insights_cles = sources.get("insights_cles_2026", [])
cols = st.columns(3)
for idx, insight in enumerate(insights_cles):
    with cols[idx % 3]:
        with st.container(border=True):
            st.markdown(f"### {insight['chiffre']}")
            st.markdown(f"**{insight['titre']}**")
            st.caption(insight["unite"])
            st.caption(f"Source : {insight['source']}")

st.markdown("---")
st.markdown("## 📈 Top vs Flop : quels métiers pour 2030 ?")

col_a, col_b = st.columns(2)
with col_a:
    st.markdown("### 🚀 Top 5 métiers en expansion")
    top = top_metiers_avenir(metiers, limit=5)
    df_top = pd.DataFrame(
        [
            {
                "Métier": f"{m.emoji} {m.nom}",
                "Score": m.score_futur,
                "Salaire médian": (m.salaire_min + m.salaire_max) // 2,
            }
            for m in top
        ]
    )
    fig_top = px.bar(
        df_top,
        x="Score",
        y="Métier",
        orientation="h",
        color="Score",
        color_continuous_scale="Greens",
        height=350,
    )
    fig_top.update_layout(showlegend=False, coloraxis_showscale=False, yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig_top, use_container_width=True)

with col_b:
    st.markdown("### ⚠️ 5 métiers à risque")
    flop = flop_metiers_avenir(metiers, limit=5)
    df_flop = pd.DataFrame(
        [
            {
                "Métier": f"{m.emoji} {m.nom}",
                "Score": m.score_futur,
                "Salaire médian": (m.salaire_min + m.salaire_max) // 2,
            }
            for m in flop
        ]
    )
    fig_flop = px.bar(
        df_flop,
        x="Score",
        y="Métier",
        orientation="h",
        color="Score",
        color_continuous_scale="Reds_r",
        height=350,
    )
    fig_flop.update_layout(showlegend=False, coloraxis_showscale=False, yaxis=dict(autorange="reversed"))
    st.plotly_chart(fig_flop, use_container_width=True)

st.markdown("---")
st.markdown("## 💰 Prix formation vs Score avenir")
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
            "Niveau RNCP": e.formation.niveau_rncp,
        }
    )
df_scatter = pd.DataFrame(data_scatter)
fig_scatter = px.scatter(
    df_scatter,
    x="Prix (€)",
    y="Score avenir",
    color="Catégorie",
    size="Niveau RNCP",
    hover_data=["Formation", "Organisme"],
    height=480,
)
st.plotly_chart(fig_scatter, use_container_width=True)
st.caption(
    "📌 Les formations IA/Data dominent la partie haute du graphique (score avenir élevé). "
    "Corrélation prix-score positive mais modeste : l'intensité formation ne fait pas tout."
)

st.markdown("---")
st.markdown("## 🎯 Distribution des niveaux RNCP")
df_niveau = pd.DataFrame(
    [{"Niveau RNCP": e.formation.niveau_rncp} for e in enrichies if e.formation.niveau_rncp > 0]
)
fig_niveau = px.histogram(
    df_niveau,
    x="Niveau RNCP",
    nbins=8,
    color_discrete_sequence=["#8B5CF6"],
    height=350,
)
fig_niveau.update_layout(
    xaxis_title="Niveau RNCP (3 = CAP, 6 = Bac+3/4, 7 = Bac+5)",
    yaxis_title="Nombre de formations",
)
st.plotly_chart(fig_niveau, use_container_width=True)

st.markdown("---")
st.markdown("## 🏭 Tension recrutement par secteur (BMO France Travail 2026)")
tension_data = pd.DataFrame(
    [
        {
            "Secteur": f"{c.emoji} {c.nom}",
            "Tension (% de projets difficiles)": c.tension_bmo_2026,
            "Métier d'avenir ?": "✅ Oui" if c.est_metier_avenir else "❌ Non",
        }
        for c in categories.values()
        if c.tension_bmo_2026 > 0
    ]
).sort_values("Tension (% de projets difficiles)", ascending=False)

fig_tension = px.bar(
    tension_data,
    x="Tension (% de projets difficiles)",
    y="Secteur",
    orientation="h",
    color="Tension (% de projets difficiles)",
    color_continuous_scale="Reds",
    height=420,
)
fig_tension.update_layout(coloraxis_showscale=False, yaxis=dict(autorange="reversed"))
st.plotly_chart(fig_tension, use_container_width=True)

st.markdown("---")
st.markdown("## 📰 Conclusions principales")
with st.container(border=True):
    st.markdown(
        """
        - **La santé et le bâtiment** affichent les plus fortes tensions (≥ 60 % de projets difficiles),
          mais avec des rémunérations modérées. Ces métiers sont extrêmement résilients à l'automatisation.
        - **Le numérique (IA, cyber, cloud)** combine tension élevée, salaire important et score avenir fort.
          C'est le meilleur ROI pour un investissement CPF en 2026.
        - **Les métiers en décroissance** (secrétariat, comptabilité classique) subissent une automatisation IA accélérée
          — reconversion recommandée vers conseil et analyse.
        - **Les formations à moins de 3 000 €** (certifications éditeurs, RS courtes) offrent d'excellents ratios prix/score avenir.
        - **Les parcours RNCP niveau 7** tirent clairement les salaires vers le haut — amortissement en 6 à 18 mois.
        """
    )
