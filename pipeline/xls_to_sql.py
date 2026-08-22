import os
import time
from datetime import datetime

import pandas as pd
from supabase import create_client, Client

# Charger le fichier Excel complet
df = pd.read_excel("points_recyclage_france_avec_adresses_final.xlsx")

# Fonction pour convertir les valeurs 'VRAI' et 'FAUX' en boolean
def convert_to_boolean(value):
    if value == 'VRAI':
        return True
    elif value == 'FAUX':
        return False
    return value

# Convertir les colonnes BOOLEAN
boolean_columns = ['glass_bottles', 'paper', 'glass', 'plastic', 'clothes', 'cans', 'plastic_bottles',
                   'plastic_packaging', 'waste', 'cardboard', 'shoes', 'paper_packaging', 'green_waste',
                   'scrap_metal', 'beverage_cartons', 'batteries']
for col in boolean_columns:
    df[col] = df[col].apply(convert_to_boolean)

# Convertir les colonnes contenant des chiffres et du texte en texte
text_columns = ['horaires']
for col in text_columns:
    df[col] = df[col].astype(str)

# Remplacer les NaN par des valeurs par défaut
df = df.fillna("")

# Configuration Supabase (via variables d'environnement, cf. .env à la racine)
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
if not url or not key:
    raise SystemExit("Erreur: définissez SUPABASE_URL et SUPABASE_KEY (voir .env à la racine du projet).")
table_name = "points_recyclage"

# Créer un client Supabase
supabase: Client = create_client(url, key)

# Fonction pour insérer des données en lots dans Supabase avec affichage de la progression
def insert_data_batch(dataframe, batch_size=500):
    total_rows = len(dataframe)
    start_time = datetime.now()
    for start in range(0, total_rows, batch_size):
        end = min(start + batch_size, total_rows)
        batch = dataframe.iloc[start:end].to_dict(orient="records")
        response = supabase.table(table_name).insert(batch).execute()
        if response.data is None or 'error' in response:
            print(f"Erreur lors de l'insertion du batch {start} - {end}: {response}")
        else:
            print(f"Batch {start} - {end} inséré avec succès.")

        # Afficher la progression et le temps restant estimé toutes les 500 lignes
        if end % 500 == 0 or end == total_rows:
            elapsed_time = (datetime.now() - start_time).total_seconds()
            avg_time_per_line = elapsed_time / end
            remaining_time = avg_time_per_line * (total_rows - end)
            print(f"Progress: {end} out of {total_rows}, Estimated time remaining: {remaining_time:.2f} seconds")

# Insérer les données dans Supabase
insert_data_batch(df)

print("Transfert terminé.")
