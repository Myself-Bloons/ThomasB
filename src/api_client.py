"""Client pour l'API OpenData Caisse des Dépôts (catalogue CPF)."""

from __future__ import annotations

from typing import Any

import requests
import streamlit as st

API_BASE = "https://opendata.caissedesdepots.fr/api/explore/v2.1/catalog"
DATASET_ID = "moncompteformation_catalogueformation"
ENDPOINT_RECORDS = f"{API_BASE}/datasets/{DATASET_ID}/records"


@st.cache_data(ttl=3600, show_spinner="Récupération du catalogue officiel CPF…")
def fetch_catalogue(
    search_query: str | None = None,
    limit: int = 30,
    where: str | None = None,
) -> list[dict[str, Any]]:
    """Interroge l'API OpenData Caisse des Dépôts.

    Renvoie une liste de records (dict) conformes au schéma
    `moncompteformation_catalogueformation`.
    """
    params: dict[str, Any] = {"limit": max(1, min(100, limit))}
    if search_query:
        params["q"] = search_query
    if where:
        params["where"] = where

    try:
        resp = requests.get(ENDPOINT_RECORDS, params=params, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as exc:
        st.warning(f"API OpenData indisponible : {exc}")
        return []

    payload = resp.json()
    return payload.get("results", [])


def detect_category_from_text(text: str) -> str:
    """Heuristique simple pour classer une formation API dans nos catégories."""
    low = (text or "").lower()
    if any(k in low for k in ("intelligence artificielle", " ia ", "ia,", "ia.", "machine learning", "data scien", "data analyst", "deep learning", "data engineer")):
        return "ia_data"
    if any(k in low for k in ("cyber", "sécurité", "pentest", "soc ", "rssi")):
        return "cybersecurite"
    if any(k in low for k in ("cloud", "aws", "azure", "gcp", "kubernetes", "devops", "docker")):
        return "cloud_devops"
    if any(k in low for k in ("développeur", "developpeur", "developer", "full stack", "front-end", "frontend", "back-end", "backend", "react", "python", "javascript")):
        return "dev_web_mobile"
    if any(k in low for k in ("marketing", "seo", "growth", "community manager", "social media", "ads ")):
        return "marketing_digital"
    if any(k in low for k in ("ux", "ui", "figma", "design", "graphiste", "motion")):
        return "design_ux"
    if any(k in low for k in ("anglais", "toeic", "espagnol", "allemand", "langue", "linguaskill")):
        return "langues"
    if any(k in low for k in ("électr", "plomb", "couvreur", "menuisi", "maçon", "soudeur")):
        return "metiers_manuels"
    if any(k in low for k in ("soignant", "infirmier", "aide à la personne", "médical")):
        return "sante_social"
    if any(k in low for k in ("permis", "création d'entreprise", "bilan de compétences", "vae")):
        return "permis_entreprise"
    return "dev_web_mobile"  # fallback
