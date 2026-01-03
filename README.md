# Hospital Analytics Dashboard

Dashboard interactif d'analyse de données hospitalières développé avec Dash et Plotly.

## Structure du projet

```
dash_pro/
├── app.py                          # Point d'entrée de l'application
├── config.py                       # Configuration et constantes
├── data_loader.py                  # Chargement et prétraitement des données
├── requirements.txt                # Dépendances Python
│
├── assets/
│   └── style.css                   # Styles CSS personnalisés
│
├── callbacks/
│   ├── __init__.py
│   ├── dashboard_callbacks.py      # Callbacks principaux du dashboard
│   └── filter_callbacks.py         # Callbacks des filtres
│
├── data/
│   └── hospital_data.csv           # Données hospitalières (500 patients)
│
└── layouts/
    ├── __init__.py
    ├── components.py               # Composants réutilisables (header, KPI cards, filtres)
    ├── charts.py                   # Layouts des graphiques
    └── main_layout.py              # Layout principal

```

## Fonctionnalités

### KPIs principaux
- Total des patients
- Coût total des hospitalisations
- Coût moyen par patient
- Durée moyenne de séjour

### Filtres interactifs
- Département médical
- Type de maladie
- Type de traitement
- Sexe
- Catégorie d'âge

### Visualisations
1. **Admissions par département** - Bar chart horizontal
2. **Distribution des maladies** - Donut chart
3. **Évolution des admissions** - Line chart avec area fill
4. **Traitements par département** - Stacked bar chart

### Statistiques supplémentaires
- Top 5 des diagnostics
- Statistiques rapides (durée, coût, âge, ratio H/F)
- Alertes système

## Installation

1. Créer et activer l'environnement virtuel :
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

2. Installer les dépendances :
```bash
pip install -r requirements.txt
```

## Lancement

```bash
python app.py
```

Le dashboard sera accessible à l'adresse : `http://localhost:8050`

## Technologies utilisées

- **Dash 2.14.2** - Framework web pour Python
- **Plotly 5.18.0** - Bibliothèque de visualisation interactive
- **Dash Bootstrap Components 1.5.0** - Composants UI Bootstrap pour Dash
- **Pandas 2.1.4** - Manipulation et analyse de données
- **NumPy 1.26.2** - Calculs numériques

## Palette de couleurs

- Primary (Bleu): `#1E88E5`
- Teal: `#26A69A`
- Orange: `#FF9800`
- Purple: `#891fe5`
- Background: `#F5F7FA`

## Données

Le fichier `hospital_data.csv` contient 500 enregistrements de patients avec les colonnes suivantes :
- PatientID
- Age
- Sexe
- Departement
- Maladie
- DureeSejour
- Cout
- DateAdmission
- DateSortie
- Traitement

## Design

Le dashboard est conçu avec une esthétique médicale moderne et professionnelle :
- Layout responsive (3 colonnes : filtres 20%, graphiques 60%, stats 20%)
- Cartes avec ombres subtiles et effets de hover
- Police Inter pour une lisibilité optimale
- Animations douces et transitions fluides
- Compatible mobile et desktop
