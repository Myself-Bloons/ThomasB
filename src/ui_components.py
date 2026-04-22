"""Composants UI réutilisables pour Streamlit."""

from __future__ import annotations

import streamlit as st

from .models import Categorie, FormationEnrichie


def render_stars(etoiles: int, max_etoiles: int = 5, label: str = "") -> str:
    etoiles = max(0, min(max_etoiles, etoiles))
    stars = "★" * etoiles + "☆" * (max_etoiles - etoiles)
    return f"{label}{stars}" if label else stars


def badge(text: str, color: str = "#444") -> str:
    return (
        f'<span style="background-color:{color}26;color:{color};'
        f'padding:2px 10px;border-radius:12px;font-size:0.78em;'
        f'font-weight:600;margin-right:4px;">{text}</span>'
    )


def formation_card(enr: FormationEnrichie, show_details: bool = True) -> None:
    f = enr.formation
    cat = enr.categorie

    with st.container(border=True):
        st.image(f.image_url, use_container_width=True)
        st.markdown(
            f"{badge(cat.emoji + ' ' + cat.nom, cat.couleur)} "
            f"{badge(f.organisme, '#6B7280')}",
            unsafe_allow_html=True,
        )
        st.markdown(f"### {f.emoji} {f.titre}")

        col_q, col_a = st.columns(2)
        col_q.markdown(
            f"**Qualité**\n\n<span style='font-size:1.35em;color:#F59E0B'>{render_stars(enr.etoiles_qualite)}</span>",
            unsafe_allow_html=True,
        )
        col_a.markdown(
            f"**Avenir**\n\n<span style='font-size:1.35em;color:#8B5CF6'>{render_stars(enr.etoiles_avenir)}</span>",
            unsafe_allow_html=True,
        )

        col_p, col_d = st.columns(2)
        prix_txt = "Gratuit" if f.prix_euros == 0 else f"{f.prix_euros:,} €"
        col_p.metric("Prix", prix_txt)
        col_d.metric("Durée", f"{f.duree_mois} mois")

        st.write(f.description[:200] + ("…" if len(f.description) > 200 else ""))

        if show_details:
            with st.expander("Détails complets"):
                _render_details(enr)


def _render_details(enr: FormationEnrichie) -> None:
    f = enr.formation
    st.markdown(f"**Organisme** : {f.organisme}")
    if f.code_rncp not in ("N/A", "NONE", ""):
        st.markdown(f"**Code RNCP/RS** : `{f.code_rncp}` — Niveau {f.niveau_rncp}")
    st.markdown(f"**Modalités** : {', '.join(f.modalite)}")
    st.markdown(f"**Durée** : {f.duree_heures}h / {f.duree_mois} mois")
    if f.prix_euros:
        st.markdown(f"**Prix** : {f.prix_euros:,} € TTC ({f.prix_horaire:.1f} €/h)")
    if f.competences:
        st.markdown("**Compétences développées :**")
        st.markdown("- " + "\n- ".join(f.competences))
    if f.debouches:
        st.markdown("**Débouchés :**")
        st.markdown("- " + "\n- ".join(f.debouches))
    if enr.metier:
        st.markdown("---")
        m = enr.metier
        st.markdown(f"### Métier visé : {m.emoji} {m.nom}")
        st.write(m.description)
        st.markdown(
            f"**Salaire** : {m.salaire_min:,} € à {m.salaire_max:,} € bruts/an"
        )
        st.markdown(f"**Score avenir détaillé : {m.score_futur:.0f}/100**")
        st.progress(m.score_futur / 100)

        comp_cols = st.columns(3)
        comp_cols[0].metric("Croissance 2030", f"{m.scoring.croissance_2030:.0f}")
        comp_cols[1].metric("Tension marché", f"{m.scoring.tension_recrutement:.0f}")
        comp_cols[2].metric("Rémunération", f"{m.scoring.remuneration:.0f}")
        comp_cols[0].metric("Résilience IA", f"{m.scoring.resilience_automatisation:.0f}")
        comp_cols[1].metric("Pertinence numérique", f"{m.scoring.pertinence_ia_numerique:.0f}")
        comp_cols[2].metric("Reconnaissance cert.", f"{m.scoring.reconnaissance_certification:.0f}")

    if f.url_officielle:
        st.markdown(f"[→ Lien officiel]({f.url_officielle})")
    if f.taux_insertion > 0:
        st.markdown(f"**Taux d'insertion** : {f.taux_insertion:.0%}")
    if f.avis_note > 0:
        st.markdown(f"**Note moyenne** : {f.avis_note:.1f} / 5")


def kpi_card(label: str, value: str, delta: str | None = None, emoji: str = "") -> None:
    with st.container(border=True):
        st.markdown(f"##### {emoji} {label}")
        st.markdown(f"### {value}")
        if delta:
            st.caption(delta)


def category_pill(categorie: Categorie) -> str:
    return badge(f"{categorie.emoji} {categorie.nom}", categorie.couleur)
