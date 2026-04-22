"""Fusion des données curées et des données API OpenData en objets unifiés."""

from __future__ import annotations

import hashlib
from typing import Any

from .api_client import detect_category_from_text, fetch_catalogue
from .models import Categorie, Formation, FormationEnrichie
from .scoring import compute_future_stars, compute_quality_stars, compute_score_for_api_formation, score_to_stars


IMAGE_FALLBACKS_BY_CATEGORY = {
    "ia_data": "https://images.unsplash.com/photo-1677442136019-21780ecad995?w=800&auto=format&fit=crop",
    "cybersecurite": "https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&auto=format&fit=crop",
    "dev_web_mobile": "https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=800&auto=format&fit=crop",
    "cloud_devops": "https://images.unsplash.com/photo-1544197150-b99a580bb7a8?w=800&auto=format&fit=crop",
    "marketing_digital": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=800&auto=format&fit=crop",
    "design_ux": "https://images.unsplash.com/photo-1561070791-2526d30994b8?w=800&auto=format&fit=crop",
    "langues": "https://images.unsplash.com/photo-1546410531-bb4caa6b424d?w=800&auto=format&fit=crop",
    "metiers_manuels": "https://images.unsplash.com/photo-1504307651254-35680f356dfd?w=800&auto=format&fit=crop",
    "sante_social": "https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=800&auto=format&fit=crop",
    "permis_entreprise": "https://images.unsplash.com/photo-1449824913935-59a10b8d2000?w=800&auto=format&fit=crop",
}


def _safe_int(value: Any, default: int = 0) -> int:
    try:
        return int(value) if value is not None else default
    except (TypeError, ValueError):
        return default


def _safe_str(value: Any, default: str = "") -> str:
    if value is None:
        return default
    return str(value)


def _record_to_formation(record: dict[str, Any]) -> Formation | None:
    """Convertit un record de l'API en Formation."""
    titre = _safe_str(record.get("intitule_formation"))
    if not titre:
        return None

    organisme = _safe_str(record.get("nom_of")) or _safe_str(record.get("libelle_organisme_formation"))
    text_for_cat = f"{titre} {organisme}"
    categorie = detect_category_from_text(text_for_cat)

    code_rncp = _safe_str(record.get("code_certifinfo")) or _safe_str(record.get("code_rncp"))
    niveau_rncp = _safe_int(record.get("niveau_sortie_formation"), default=0)
    duree_heures = _safe_int(record.get("duree_heures_formation"), default=0)
    prix = _safe_int(record.get("prix_ttc"), default=0)

    modalites_raw = record.get("modalites_enseignement") or ""
    modalite = [m.strip().lower() for m in str(modalites_raw).split(",") if m.strip()]
    if not modalite:
        modalite = ["non_precise"]

    # ID unique basé sur titre + organisme
    raw_id = f"api-{titre}-{organisme}".lower().replace(" ", "-")
    stable_hash = hashlib.md5(raw_id.encode()).hexdigest()[:8]
    formation_id = f"api-{stable_hash}"

    return Formation(
        id=formation_id,
        titre=titre,
        organisme=organisme or "Organisme non renseigné",
        categorie=categorie,
        sous_categorie="auto",
        code_rncp=code_rncp or "N/A",
        niveau_rncp=niveau_rncp,
        duree_heures=duree_heures,
        duree_mois=max(1, duree_heures // 100) if duree_heures else 1,
        prix_euros=prix,
        modalite=modalite,
        metier_cible="",
        description=f"Formation issue du catalogue officiel CPF. {record.get('libelle_objectif_formation', '')[:200]}",
        competences=[],
        debouches=[],
        image_url=IMAGE_FALLBACKS_BY_CATEGORY.get(categorie, IMAGE_FALLBACKS_BY_CATEGORY["dev_web_mobile"]),
        emoji="🎓",
        url_officielle="https://www.moncompteformation.gouv.fr/",
        taux_insertion=0.0,
        avis_note=0.0,
        derniere_maj="2026-04-22",
        source="api",
    )


def fetch_and_enrich_api(
    search_query: str | None,
    limit: int,
    categories: dict[str, Categorie],
) -> list[FormationEnrichie]:
    """Récupère des formations via l'API et les enrichit avec un scoring approximatif."""
    records = fetch_catalogue(search_query=search_query, limit=limit)
    enrichies: list[FormationEnrichie] = []
    for record in records:
        formation = _record_to_formation(record)
        if formation is None:
            continue
        categorie = categories.get(formation.categorie)
        if categorie is None:
            continue

        score_components = compute_score_for_api_formation(
            niveau_rncp=formation.niveau_rncp,
            categorie=formation.categorie,
            tension_categorie=categorie.tension_bmo_2026,
        )
        score_futur = score_components.total()

        enrichies.append(
            FormationEnrichie(
                formation=formation,
                metier=None,
                categorie=categorie,
                score_futur=score_futur,
                etoiles_qualite=max(2, compute_quality_stars(formation)),
                etoiles_avenir=score_to_stars(score_futur),
            )
        )
    return enrichies
