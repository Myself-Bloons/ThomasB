"""Modèles de données pour l'application CPF-Avenir."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ScoreComponents:
    croissance_2030: float
    tension_recrutement: float
    remuneration: float
    resilience_automatisation: float
    pertinence_ia_numerique: float
    reconnaissance_certification: float

    def total(self) -> float:
        return (
            0.25 * self.croissance_2030
            + 0.20 * self.tension_recrutement
            + 0.15 * self.remuneration
            + 0.15 * self.resilience_automatisation
            + 0.15 * self.pertinence_ia_numerique
            + 0.10 * self.reconnaissance_certification
        )


@dataclass
class Metier:
    id: str
    nom: str
    categorie: str
    emoji: str
    description: str
    salaire_min: int
    salaire_max: int
    competences_cles: list[str]
    scoring: ScoreComponents

    @property
    def score_futur(self) -> float:
        return self.scoring.total()

    @property
    def salaire_moyen(self) -> int:
        return (self.salaire_min + self.salaire_max) // 2


@dataclass
class Formation:
    id: str
    titre: str
    organisme: str
    categorie: str
    sous_categorie: str
    code_rncp: str
    niveau_rncp: int
    duree_heures: int
    duree_mois: int
    prix_euros: int
    modalite: list[str]
    metier_cible: str
    description: str
    competences: list[str]
    debouches: list[str]
    image_url: str
    emoji: str
    url_officielle: str
    taux_insertion: float
    avis_note: float
    derniere_maj: str
    source: str = "cure"  # "cure" ou "api"

    @property
    def is_curee(self) -> bool:
        return self.source == "cure"

    @property
    def prix_horaire(self) -> float:
        if self.duree_heures == 0:
            return 0.0
        return self.prix_euros / self.duree_heures


@dataclass
class Categorie:
    id: str
    nom: str
    emoji: str
    couleur: str
    description: str
    image_url: str
    tension_bmo_2026: float
    est_metier_avenir: bool


@dataclass
class FormationEnrichie:
    """Formation + calcul du score avenir et étoiles."""
    formation: Formation
    metier: Optional[Metier]
    categorie: Categorie
    score_futur: float
    etoiles_qualite: int
    etoiles_avenir: int

    @property
    def titre(self) -> str:
        return self.formation.titre

    @property
    def organisme(self) -> str:
        return self.formation.organisme
