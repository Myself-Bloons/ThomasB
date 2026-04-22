# Sources de données CPF-Avenir

Toutes les données utilisées dans CPF-Avenir proviennent de sources publiques officielles françaises ou européennes.

## 🎓 Catalogue des formations

### Mon Compte Formation - Catalogue officiel

- **URL** : https://opendata.caissedesdepots.fr/explore/dataset/moncompteformation_catalogueformation/
- **Fournisseur** : Caisse des Dépôts et Consignations (opérateur du CPF)
- **Type** : Dataset OpenData, rafraîchi quotidiennement
- **Endpoint API** : `https://opendata.caissedesdepots.fr/api/explore/v2.1/catalog/datasets/moncompteformation_catalogueformation/records`
- **Licence** : Open Licence Etalab 2.0

### Champs utilisés
- `intitule_formation` : titre de la formation
- `nom_of` : nom de l'organisme de formation
- `code_rncp` / `code_certifinfo` : identifiant de la certification
- `niveau_sortie_formation` : niveau RNCP
- `duree_heures_formation` : durée en heures
- `prix_ttc` : prix TTC
- `modalites_enseignement` : présentiel, distanciel, hybride

## 🏆 Certifications officielles

### France Compétences - Répertoires RNCP et RS
- **URL** : https://www.francecompetences.fr/
- **Rôle** : autorité nationale qui gère les répertoires RNCP (certifications professionnelles) et RS (certifications spécifiques).

## 💼 Marché de l'emploi

### BMO France Travail 2026
- **URL** : https://www.francetravail.org/accueil/actualites/2026/enquete-bmo-2026-france-travail-deploie-sa-strategie-sectorielle-face-a-pres-de-2-3-millions-de-projets-de-recrutement.html
- **Publié** : 2026-03
- **Chiffres clés** : 2,3 M d'intentions de recrutement, 43,8 % jugées difficiles. Numérique : 84 227 projets dont 49,5 % difficiles.

### France Stratégie / Dares — Les métiers en 2030
- **URL** : https://www.strategie.gouv.fr/publications/metiers-2030
- **Chiffre clé** : +115 000 ingénieurs IT d'ici 2030 (+26 %).

### France Travail — Les métiers de demain
- **URL** : https://www.francetravail.fr/actualites/le-dossier/les-metiers-de-demain.html
- **Objectif** : analyse prospective des tendances emploi.

## 🤖 Stratégie IA

### France 2030 — Stratégie nationale IA
- **URL** : https://www.enseignementsup-recherche.gouv.fr/fr/france-2030-l-ia-comme-un-accelerateur-et-un-differentiateur-d-innovation-96213
- **Montant** : 2,5 Md€
- **Objectif** : 100 000 spécialistes IA formés d'ici 2030 (dont 20 000 en formation continue)
- **Déclinaison** : 9 IA-Clusters (360 M€) + appels à projets « Compétences et Métiers d'Avenir »

## ⚖️ Réglementation

### AI Act européen
- **URL** : https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- **Entrée en vigueur** : août 2024, obligations progressives 2024-2027
- **Impact CPF** : création du métier d'AI Ethics / Compliance Officer

### Loi de finances 2026 - Réforme CPF
- **URL** : https://www.moncompteformation.gouv.fr/espace-public/de-nouvelles-regles-pour-mobiliser-votre-cpf
- **Date d'effet** : 20 février 2026
- **Changements** : plafonnement de certaines formations, reste à charge de 100 €, conditions d'éligibilité renforcées.

## 💰 Rémunérations

Les fourchettes de salaires sont consolidées à partir des études publiques 2026 de :
- Michael Page (études tech annuelles)
- Robert Half Salary Guide
- Hays Salary Guide
- Glassdoor (indicatif)
- APEC

## 🖼️ Images

- **Unsplash** : https://unsplash.com — images libres de droits (Unsplash License)

## 🔄 Fréquence de mise à jour

| Source | Fréquence |
|--------|:---:|
| Catalogue CPF (API) | Quotidien |
| BMO France Travail | Annuel (mars) |
| France Stratégie | Triennal |
| France Compétences (RNCP/RS) | Continu |
| Rémunérations | Annuel |
| Dataset curé CPF-Avenir | Mensuel (maintenance manuelle) |
