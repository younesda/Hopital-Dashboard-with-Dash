import pandas as pd
from datetime import datetime

def load_hospital_data(filepath='data/hospital_data.csv'):
    """
    Charge et pr traite les données hospitalières
    """
    # Charger les données
    df = pd.read_csv(filepath, sep=';')

    # Convertir les dates
    df['DateAdmission'] = pd.to_datetime(df['DateAdmission'], format='%d/%m/%Y')
    df['DateSortie'] = pd.to_datetime(df['DateSortie'], format='%d/%m/%Y')

    # Ajouter des colonnes calculées
    df['Mois'] = df['DateAdmission'].dt.month_name()
    df['Semaine'] = df['DateAdmission'].dt.isocalendar().week
    df['Jour'] = df['DateAdmission'].dt.day_name()
    df['Annee'] = df['DateAdmission'].dt.year

    # Créer des catégories d'âge
    df['CategorieAge'] = pd.cut(df['Age'],
                                bins=[0, 18, 35, 60, 80, 100],
                                labels=['0-18', '19-35', '36-60', '61-80', '80+'])

    return df

# Charger les données au démarrage de l'application
df_global = load_hospital_data()
