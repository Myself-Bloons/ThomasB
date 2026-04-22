"""Page Méthodologie - transparence scoring et sources."""

import streamlit as st

from src.data_loader import load_sources

st.set_page_config(page_title="Méthodologie · CPF-Avenir", page_icon="ℹ️", layout="wide")

sources = load_sources()

st.title("ℹ️ Méthodologie & Sources")

st.markdown(
    """
    **CPF-Avenir** est un projet d'analyse indépendant qui croise :
    - Le **catalogue officiel des formations CPF** (via l'API OpenData Caisse des Dépôts)
    - La **prospective métiers** de France Stratégie / Dares / France 2030
    - Les **données de recrutement** (BMO France Travail 2026)
    - Une **sélection qualitative** de 80 formations curées, avec focus sur l'IA.
    """
)

st.markdown("---")
st.markdown("## 🧮 Algorithme de scoring 'Métier d'avenir'")

st.markdown(
    """
    Le score d'avenir d'un métier (0-100) est calculé comme suit :
    """
)
st.latex(
    r"""
\text{score\_futur} = 0.25 \cdot \text{croissance}_{2030}
+ 0.20 \cdot \text{tension}_{\text{recrutement}}
+ 0.15 \cdot \text{rémunération}
+ 0.15 \cdot \text{résilience}_{\text{auto}}
+ 0.15 \cdot \text{pertinence}_{\text{IA/num}}
+ 0.10 \cdot \text{reconnaissance}_{\text{cert}}
    """
)

st.markdown("### Détail des 6 composants (chacun noté 0-100)")

st.markdown(
    """
    | Composant | Poids | Source de référence |
    |-----------|:----:|-----|
    | **Croissance projetée 2030** | 25% | France Stratégie, France 2030 |
    | **Tension recrutement** | 20% | BMO France Travail 2026 |
    | **Rémunération** | 15% | Enquêtes salariales 2026 (Michael Page, Robert Half) |
    | **Résilience à l'automatisation** | 15% | Rapports Dares et WEF Future of Jobs |
    | **Pertinence IA / numérique** | 15% | Analyse experte (usage ou création IA) |
    | **Reconnaissance certification** | 10% | France Compétences, niveau RNCP/RS |
    """
)

st.markdown("### Conversion score → étoiles avenir (1-5)")

st.markdown(
    """
    | Score | Étoiles | Interprétation |
    |:---|:---|---|
    | 80-100 | ★★★★★ | Métier très fortement porteur en 2030 |
    | 65-79 | ★★★★☆ | Métier porteur |
    | 50-64 | ★★★☆☆ | Métier stable |
    | 35-49 | ★★☆☆☆ | Métier à risque |
    | 0-34 | ★☆☆☆☆ | Métier en déclin |
    """
)

st.markdown("### Étoiles de qualité formation (1-5)")
st.markdown(
    """
    Indépendamment, la qualité d'une formation est évaluée à partir de :
    - **Taux d'insertion** (40%)
    - **Note moyenne des apprenants** (30%)
    - **Reconnaissance RNCP** (30%) — niveau plus élevé = meilleur
    """
)

st.markdown("---")
st.markdown("## 📚 Sources de données")

for s in sources.get("sources", []):
    with st.container(border=True):
        st.markdown(f"### {s['nom']}")
        st.caption(f"Type : **{s['type']}**")
        st.write(s["description"])
        st.markdown(f"[→ Consulter la source]({s['url']})")
        if "endpoint_api" in s:
            st.code(s["endpoint_api"], language="text")

st.markdown("---")
st.markdown("## ⚠️ Limites et précautions")
st.info(
    """
    - **Ce n'est pas une recommandation officielle.** CPF-Avenir est un outil indicatif, à croiser
      avec un conseiller en évolution professionnelle (CEP) ou un bilan de compétences.
    - **Les prix affichés** sont des ordres de grandeur ; le financement CPF est individuel.
    - **La réforme CPF 2026** (loi de finances du 20 février 2026) a plafonné certaines formations
      et introduit un reste à charge de 100 €.
    - **Les scores métiers** sont une projection. Ils restent sensibles aux évolutions technologiques
      (notamment l'impact de l'IA générative, difficile à prédire avec précision).
    - **Les certifications éditeurs** (AWS, Microsoft, Google) ne sont éligibles CPF que via
      des organismes partenaires certifiés Qualiopi.
    """
)

st.markdown("---")
st.markdown("## 🛠️ Reproductibilité & open source")
st.markdown(
    """
    Le code complet est disponible sur [GitHub](https://github.com/Myself-Bloons/ThomasB).
    Contributions bienvenues (issues, PRs).

    **Stack technique :**
    - Python 3.11+
    - Streamlit (UI)
    - Plotly (graphiques)
    - API OpenData Caisse des Dépôts (enrichissement)
    - Images : [Unsplash](https://unsplash.com) (libres de droits)
    """
)
