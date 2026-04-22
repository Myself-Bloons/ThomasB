"""Chargement des données curées depuis les fichiers JSON locaux."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import streamlit as st

from .models import Categorie, Formation, FormationEnrichie, Metier, ScoreComponents
from .scoring import compute_future_stars, compute_quality_stars

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


@st.cache_data(ttl=3600)
def load_categories() -> dict[str, Categorie]:
    raw = _read_json(DATA_DIR / "categories.json")
    return {
        key: Categorie(id=key, **values)
        for key, values in raw.items()
    }


@st.cache_data(ttl=3600)
def load_metiers() -> dict[str, Metier]:
    raw = _read_json(DATA_DIR / "metiers.json")
    result: dict[str, Metier] = {}
    for key, values in raw.items():
        scoring = ScoreComponents(**values.pop("scoring"))
        result[key] = Metier(id=key, scoring=scoring, **values)
    return result


@st.cache_data(ttl=3600)
def load_formations_curees() -> list[Formation]:
    raw = _read_json(DATA_DIR / "formations_curees.json")
    formations = []
    for values in raw:
        formations.append(Formation(source="cure", **values))
    return formations


@st.cache_data(ttl=3600)
def load_sources() -> dict[str, Any]:
    return _read_json(DATA_DIR / "sources.json")


def enrich_formations(
    formations: list[Formation],
    metiers: dict[str, Metier],
    categories: dict[str, Categorie],
) -> list[FormationEnrichie]:
    enrichies = []
    for f in formations:
        metier = metiers.get(f.metier_cible) if f.metier_cible else None
        categorie = categories.get(f.categorie)
        if categorie is None:
            continue
        score_futur = metier.score_futur if metier else 50.0
        enrichies.append(
            FormationEnrichie(
                formation=f,
                metier=metier,
                categorie=categorie,
                score_futur=score_futur,
                etoiles_qualite=compute_quality_stars(f),
                etoiles_avenir=compute_future_stars(metier),
            )
        )
    return enrichies


@st.cache_data(ttl=3600)
def load_all_enrichies() -> list[FormationEnrichie]:
    """Charge le catalogue curé + enrichi en une seule fonction cachée."""
    formations = load_formations_curees()
    metiers = load_metiers()
    categories = load_categories()
    return enrich_formations(formations, metiers, categories)
