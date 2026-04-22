# Méthodologie de scoring CPF-Avenir

## Objectif

Le score d'avenir d'un métier (0-100) vise à répondre à la question : **ce métier sera-t-il porteur à l'horizon 2030 ?** Il combine des données quantitatives publiques (BMO France Travail, France Stratégie) et une analyse qualitative de l'exposition aux transformations technologiques.

## Formule

```
score_futur = 0.25 × croissance_2030
            + 0.20 × tension_recrutement
            + 0.15 × rémunération
            + 0.15 × résilience_automatisation
            + 0.15 × pertinence_IA_numérique
            + 0.10 × reconnaissance_certification
```

Chaque composant est noté sur 0-100. Le score final est aussi borné à 0-100.

## Détail des composants

### 1. Croissance projetée 2030 (25%)

Basée sur le rapport France Stratégie / Dares « Les métiers en 2030 » et les lauréats France 2030 « Compétences et Métiers d'Avenir ».

| Catégorie | Score croissance |
|-----------|:---:|
| IA / Data Science | 95-100 |
| Cybersécurité | 88-92 |
| Cloud / DevOps | 88-92 |
| Dev web / mobile | 72-80 |
| Santé / social | 80-85 |
| Bâtiment (rénovation énergétique) | 78-88 |
| Marketing digital | 62-80 |
| Design / UX | 60-75 |
| Langues | 40 |
| Comptabilité / secrétariat | 25-40 |

### 2. Tension recrutement (20%)

Issu de l'enquête **Besoins en Main d'Œuvre (BMO) France Travail 2026** : pourcentage de projets de recrutement jugés difficiles par les employeurs.

- Numérique : 49,5 % (49 % score)
- Santé-social : 68 % (95 score)
- Bâtiment : 61 % (92 score)
- Langues : 20 % (20 score)

### 3. Rémunération (15%)

Basée sur les grilles de salaires 2026 (Michael Page, Robert Half, Hays, PageGroup). Normalisée de 20 000 € (score 0) à 150 000 € (score 100) en brut annuel.

### 4. Résilience à l'automatisation (15%)

Score inversé : plus un métier est automatisable, plus le score est bas. S'appuie sur :
- Rapports **WEF Future of Jobs**
- Études **Dares** sur les métiers exposés à l'IA

Les métiers créant de l'IA (ML Engineer, Research) ont une résilience quasi maximale. Les métiers purement routiniers (saisie, reporting basique) sont les plus exposés.

### 5. Pertinence IA / numérique (15%)

Notation experte reflétant à quel point le métier utilise ou crée de l'IA/numérique. Bonus maximal pour les métiers qui :
- Développent l'IA (ML Eng, Data Scientist, Researcher) → 95-100
- Utilisent intensivement l'IA comme outil (Growth Hacker, AI PM) → 85-95
- Ont une composante numérique moyenne (Dev, Design) → 70-85
- Sont peu liés au numérique (Bâtiment, Santé) → 25-50

### 6. Reconnaissance certification (10%)

Basé sur le niveau RNCP de la certification associée :
- Niveau 7 (Bac+5) : 90-100
- Niveau 6 (Bac+3/4) : 80-90
- Niveau 5 (Bac+2) : 70-80
- Niveau 4 et moins : 55-70

## Conversion en étoiles

### Étoiles "Avenir" (1-5)

| Score | Étoiles |
|:---:|:---:|
| 80-100 | ★★★★★ |
| 65-79 | ★★★★☆ |
| 50-64 | ★★★☆☆ |
| 35-49 | ★★☆☆☆ |
| 0-34 | ★☆☆☆☆ |

### Étoiles "Qualité formation" (1-5)

Indépendantes du score avenir, basées sur :
- Taux d'insertion post-formation (40%)
- Note moyenne des apprenants (30%)
- Reconnaissance RNCP (30%)

Pour les formations non-professionnalisantes (langues, permis, création d'entreprise) : seuls les avis et la reconnaissance sont utilisés.

## Formations issues de l'API OpenData

Les formations enrichies via l'API officielle n'ont pas de score manuel. Leur score est calculé automatiquement à partir de :
- La catégorie détectée (via mots-clés dans le titre)
- Le niveau RNCP annoncé
- La tension BMO de la catégorie

Ces formations affichent au moins 2 étoiles qualité par défaut (`max(2, ...)`), car la reconnaissance Qualiopi est garantie mais le taux d'insertion et les avis ne sont pas dans l'API.

## Limites connues

- **Biais de sélection** : les 80 formations curées ne représentent pas l'exhaustivité du marché.
- **Projection 2030** : les scores reflètent la meilleure estimation disponible en avril 2026.
- **Impact IA générative** : encore mal mesuré statistiquement, surtout sur les métiers créatifs.
- **Rémunérations** : fourchettes Île-de-France / grandes villes ; régions à ajuster.

## Reproductibilité

L'algorithme est entièrement codé dans `src/scoring.py`. Les scores peuvent être reproduits en appelant `Metier.scoring.total()` sur les objets construits depuis `data/metiers.json`.
