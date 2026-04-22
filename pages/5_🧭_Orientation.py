"""Page Orientation - questionnaire personnalisé."""

import streamlit as st

from src.data_loader import load_all_enrichies, load_categories
from src.insights import orientation_recommend
from src.ui_components import formation_card

st.set_page_config(page_title="Orientation · CPF-Avenir", page_icon="🧭", layout="wide")

enrichies = load_all_enrichies()
categories = load_categories()

st.title("🧭 Trouve ta formation idéale")
st.markdown(
    "Remplis ce petit questionnaire — reçois **3 formations recommandées** adaptées à ton profil."
)

with st.form("orientation_form"):
    col_a, col_b = st.columns(2)

    with col_a:
        budget_max = st.slider(
            "💶 Budget CPF disponible (€)",
            0, 25000, 6000, step=500,
            help="Utilise la valeur actuelle de tes droits CPF + complément éventuel.",
        )
        modalite_pref = st.selectbox(
            "📍 Modalité préférée",
            ["toutes", "en_ligne", "presentiel", "alternance", "bootcamp", "hybride"],
            help="Alternance = salaire pendant formation. Bootcamp = intensif court."
        )
        niveau_min = st.selectbox(
            "🎓 Niveau RNCP souhaité minimum",
            [0, 3, 5, 6, 7],
            index=0,
            format_func=lambda n: "Aucune préférence" if n == 0 else f"Niveau {n}{' (Bac)' if n==4 else ' (Bac+5)' if n==7 else ' (Bac+3/4)' if n==6 else ''}",
        )

    with col_b:
        secteurs_options = {cid: f"{c.emoji} {c.nom}" for cid, c in categories.items()}
        secteurs = st.multiselect(
            "🎯 Secteurs d'intérêt",
            options=list(secteurs_options.keys()),
            default=["ia_data", "cybersecurite"],
            format_func=lambda cid: secteurs_options[cid],
        )
        objectif = st.radio(
            "🚀 Quel est ton objectif ?",
            ["Reconversion complète", "Évolution dans mon métier", "Acquérir une compétence IA"],
        )

    submit = st.form_submit_button("🔮 Générer mes recommandations", type="primary", use_container_width=True)

if submit:
    recos = orientation_recommend(
        enrichies=enrichies,
        budget_max=budget_max,
        secteurs=secteurs or list(categories.keys()),
        modalite_pref=modalite_pref,
        niveau_min=niveau_min,
        limit=3,
    )

    if not recos:
        st.warning(
            "Aucune formation ne correspond strictement à tes critères. "
            "Essaie d'élargir le budget ou d'accepter plusieurs modalités."
        )
    else:
        st.success(f"🎯 Voici {len(recos)} recommandations alignées sur ton profil :")

        for idx, enr in enumerate(recos, start=1):
            st.markdown(f"### 🏅 Recommandation #{idx}")
            with st.container(border=True):
                col_img, col_txt = st.columns([1, 2])
                with col_img:
                    st.image(enr.formation.image_url, use_container_width=True)
                with col_txt:
                    st.markdown(f"## {enr.formation.emoji} {enr.formation.titre}")
                    st.markdown(f"**Organisme** : {enr.formation.organisme}")
                    st.markdown(
                        f"**Qualité** {'★' * enr.etoiles_qualite}  —  "
                        f"**Avenir** {'★' * enr.etoiles_avenir}"
                    )
                    prix = "Gratuit" if enr.formation.prix_euros == 0 else f"{enr.formation.prix_euros:,} €"
                    st.markdown(f"**Prix** : {prix}  ·  **Durée** : {enr.formation.duree_mois} mois  ·  **Niveau RNCP** : {enr.formation.niveau_rncp}")

                    # Justification textuelle
                    raisons = []
                    if enr.formation.categorie in secteurs:
                        raisons.append(f"correspond à ton secteur d'intérêt **{enr.categorie.nom}**")
                    if enr.formation.prix_euros <= budget_max:
                        raisons.append(f"**reste dans ton budget** ({enr.formation.prix_euros:,} € ≤ {budget_max:,} €)")
                    if modalite_pref != "toutes" and modalite_pref in enr.formation.modalite:
                        raisons.append(f"disponible en **{modalite_pref}**")
                    if enr.etoiles_avenir >= 4:
                        raisons.append(f"**métier d'avenir confirmé** (score {enr.score_futur:.0f}/100)")
                    if enr.formation.taux_insertion >= 0.85:
                        raisons.append(f"**taux d'insertion excellent** ({enr.formation.taux_insertion:.0%})")

                    if raisons:
                        st.markdown("**Pourquoi ce choix :** " + ", ".join(raisons) + ".")

                    st.caption(enr.formation.description[:300])
                    if enr.formation.url_officielle:
                        st.markdown(f"[→ Voir sur {enr.formation.organisme}]({enr.formation.url_officielle})")
else:
    st.info(
        "Remplis le formulaire ci-dessus puis clique sur **Générer mes recommandations**. "
        "L'algorithme tient compte de la qualité de formation, de l'avenir du métier, "
        "de tes contraintes budgétaires et de ta modalité préférée."
    )
