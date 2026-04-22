"""Génération d'insights et de statistiques pour le dashboard."""

from __future__ import annotations

from collections import Counter
from statistics import mean

from .models import FormationEnrichie, Metier


def global_stats(enrichies: list[FormationEnrichie]) -> dict[str, float | int]:
    if not enrichies:
        return {
            "nb_formations": 0,
            "prix_moyen": 0,
            "score_moyen": 0,
            "top_categorie": "",
        }

    prix_valides = [e.formation.prix_euros for e in enrichies if e.formation.prix_euros > 0]
    scores = [e.score_futur for e in enrichies]
    categories_count = Counter(e.formation.categorie for e in enrichies)
    top = categories_count.most_common(1)[0][0] if categories_count else ""

    return {
        "nb_formations": len(enrichies),
        "prix_moyen": int(mean(prix_valides)) if prix_valides else 0,
        "score_moyen": round(mean(scores), 1) if scores else 0,
        "top_categorie": top,
    }


def top_metiers_avenir(metiers: dict[str, Metier], limit: int = 10) -> list[Metier]:
    return sorted(metiers.values(), key=lambda m: m.score_futur, reverse=True)[:limit]


def flop_metiers_avenir(metiers: dict[str, Metier], limit: int = 5) -> list[Metier]:
    return sorted(metiers.values(), key=lambda m: m.score_futur)[:limit]


def formations_coup_de_coeur_ia(
    enrichies: list[FormationEnrichie], limit: int = 6
) -> list[FormationEnrichie]:
    ia_formations = [e for e in enrichies if e.formation.categorie == "ia_data"]
    return sorted(
        ia_formations,
        key=lambda e: (e.etoiles_qualite + e.etoiles_avenir, -e.formation.prix_euros),
        reverse=True,
    )[:limit]


def nb_par_categorie(enrichies: list[FormationEnrichie]) -> dict[str, int]:
    counter: Counter = Counter(e.formation.categorie for e in enrichies)
    return dict(counter)


def tension_par_categorie(categories: dict) -> dict[str, float]:
    return {cat_id: cat.tension_bmo_2026 for cat_id, cat in categories.items()}


def text_insights(enrichies: list[FormationEnrichie], metiers: dict[str, Metier]) -> list[str]:
    """Génère 5 phrases clés auto à partir des données."""
    if not enrichies or not metiers:
        return []

    top_metier = max(metiers.values(), key=lambda m: m.score_futur)
    nb_ia = sum(1 for e in enrichies if e.formation.categorie == "ia_data")
    avg_prix_ia = [
        e.formation.prix_euros
        for e in enrichies
        if e.formation.categorie == "ia_data" and e.formation.prix_euros > 0
    ]
    prix_moyen_ia = int(mean(avg_prix_ia)) if avg_prix_ia else 0

    nb_5_etoiles = sum(1 for e in enrichies if e.etoiles_avenir == 5)

    best_insertion = max(enrichies, key=lambda e: e.formation.taux_insertion)

    return [
        f"Le métier le mieux positionné est **{top_metier.nom}** avec un score avenir de {top_metier.score_futur:.0f}/100.",
        f"Le catalogue contient **{nb_ia} formations IA/Data** sélectionnées pour leur qualité et employabilité.",
        f"Le prix moyen d'une formation IA curée s'élève à **{prix_moyen_ia:,} €** TTC.",
        f"**{nb_5_etoiles}** formations affichent un score 'avenir' maximal (5★).",
        f"La formation avec le meilleur taux d'insertion est **{best_insertion.formation.titre}** chez {best_insertion.formation.organisme} ({best_insertion.formation.taux_insertion:.0%}).",
    ]


def orientation_recommend(
    enrichies: list[FormationEnrichie],
    budget_max: int,
    secteurs: list[str],
    modalite_pref: str,
    niveau_min: int,
    limit: int = 3,
) -> list[FormationEnrichie]:
    """Retourne jusqu'à `limit` formations recommandées selon les contraintes."""
    def score_recommandation(e: FormationEnrichie) -> float:
        bonus_cat = 20 if e.formation.categorie in secteurs else 0
        bonus_modalite = 10 if modalite_pref == "toutes" or modalite_pref in e.formation.modalite else 0
        bonus_niveau = 5 if e.formation.niveau_rncp >= niveau_min else 0
        return (
            (e.etoiles_qualite + e.etoiles_avenir) * 10
            + bonus_cat
            + bonus_modalite
            + bonus_niveau
            - min(20, e.formation.prix_euros / 1000)
        )

    filtered = [e for e in enrichies if e.formation.prix_euros <= budget_max]
    if niveau_min > 0:
        filtered = [e for e in filtered if e.formation.niveau_rncp >= niveau_min]
    if modalite_pref != "toutes":
        filtered = [e for e in filtered if modalite_pref in e.formation.modalite]

    ranked = sorted(filtered, key=score_recommandation, reverse=True)
    return ranked[:limit]
