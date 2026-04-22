"""Algorithme de scoring 'métier d'avenir' et conversion étoiles."""

from __future__ import annotations

from .models import Formation, Metier, ScoreComponents


def score_to_stars(score: float) -> int:
    """Convertit un score (0-100) en nombre d'étoiles (1-5)."""
    if score >= 80:
        return 5
    if score >= 65:
        return 4
    if score >= 50:
        return 3
    if score >= 35:
        return 2
    return 1


def compute_quality_stars(formation: Formation) -> int:
    """Calcule les étoiles de qualité d'une formation (1-5).

    Base : taux_insertion (40%) + avis_note sur 5 (30%) + reconnaissance RNCP (30%).
    """
    insertion_score = formation.taux_insertion * 100
    avis_score = (formation.avis_note / 5.0) * 100

    # Reconnaissance RNCP : niveau plus élevé = meilleur
    if formation.niveau_rncp >= 7:
        rncp_score = 100
    elif formation.niveau_rncp == 6:
        rncp_score = 85
    elif formation.niveau_rncp == 5:
        rncp_score = 70
    elif formation.niveau_rncp == 4:
        rncp_score = 60
    elif formation.niveau_rncp == 3:
        rncp_score = 55
    else:
        rncp_score = 45

    # Si taux_insertion inexploitable (formations non professionnalisantes type langues/permis)
    if formation.taux_insertion == 0.0:
        final = 0.5 * avis_score + 0.5 * rncp_score
    else:
        final = 0.4 * insertion_score + 0.3 * avis_score + 0.3 * rncp_score

    return score_to_stars(final)


def compute_future_stars(metier: Metier | None) -> int:
    """Calcule les étoiles d'avenir du métier visé (1-5)."""
    if metier is None:
        return 3  # neutre si métier indéterminé (ex: langue, permis)
    return score_to_stars(metier.score_futur)


def compute_score_for_api_formation(
    niveau_rncp: int, categorie: str, tension_categorie: float
) -> ScoreComponents:
    """Calcule un score approximatif pour une formation provenant de l'API OpenData
    (sans enrichissement manuel). Basé sur catégorie + niveau.
    """
    # Croissance : IA=95, cyber=88, cloud=90, dev=75, marketing=70, langue=40, trad=45
    croissance_map = {
        "ia_data": 95,
        "cybersecurite": 88,
        "cloud_devops": 90,
        "dev_web_mobile": 75,
        "marketing_digital": 70,
        "design_ux": 65,
        "metiers_manuels": 80,
        "sante_social": 82,
        "langues": 40,
        "permis_entreprise": 30,
    }
    pertinence_map = {
        "ia_data": 100,
        "cybersecurite": 80,
        "cloud_devops": 90,
        "dev_web_mobile": 80,
        "marketing_digital": 75,
        "design_ux": 70,
        "metiers_manuels": 25,
        "sante_social": 40,
        "langues": 40,
        "permis_entreprise": 30,
    }
    resilience_map = {
        "ia_data": 85,
        "cybersecurite": 90,
        "cloud_devops": 88,
        "dev_web_mobile": 65,
        "marketing_digital": 60,
        "design_ux": 55,
        "metiers_manuels": 95,
        "sante_social": 90,
        "langues": 50,
        "permis_entreprise": 30,
    }
    croissance = croissance_map.get(categorie, 60)
    pertinence = pertinence_map.get(categorie, 60)
    resilience = resilience_map.get(categorie, 60)
    rncp_score = min(100, 50 + niveau_rncp * 7)

    return ScoreComponents(
        croissance_2030=croissance,
        tension_recrutement=min(100, tension_categorie * 1.8),
        remuneration=60,
        resilience_automatisation=resilience,
        pertinence_ia_numerique=pertinence,
        reconnaissance_certification=rncp_score,
    )


def render_stars_html(etoiles: int, max_etoiles: int = 5) -> str:
    """Rendu texte/HTML simple d'un nombre d'étoiles."""
    etoiles = max(0, min(max_etoiles, etoiles))
    return "★" * etoiles + "☆" * (max_etoiles - etoiles)
