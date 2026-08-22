import os

import pandas as pd
from geopy.distance import geodesic
from supabase import create_client, Client

# Connexion à la base de données Supabase (via variables d'environnement, cf. .env à la racine)
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
if not url or not key:
    raise SystemExit("Erreur: définissez SUPABASE_URL et SUPABASE_KEY (voir .env à la racine du projet).")
supabase: Client = create_client(url, key)

# Récupération des données (utilisez le nom exact de votre table)
print("Récupération des données depuis Supabase...")
response = supabase.table('recycling_points').select('*').execute()
data = response.data
print(f"{len(data)} lignes récupérées.")

# Chargement des données dans un DataFrame
df = pd.DataFrame(data)

# Fonction pour déterminer si deux points sont proches
def are_locations_close(lat1, lon1, lat2, lon2, threshold=0.01):
    return geodesic((lat1, lon1), (lat2, lon2)).km < threshold

# Fusion des lignes proches géographiquement et ayant la même adresse
def merge_rows(df):
    merged_df = pd.DataFrame(columns=df.columns)
    skip_indices = set()
    total_rows = len(df)

    for i, row1 in df.iterrows():
        if i in skip_indices:
            continue
        merge_row = row1.copy()
        for j, row2 in df.iterrows():
            if i != j and row1['adresse'] == row2['adresse'] and are_locations_close(row1['latitude'], row1['longitude'], row2['latitude'], row2['longitude']):
                skip_indices.add(j)
                for col in df.columns:
                    if col not in ['id', 'latitude', 'longitude', 'adresse', 'type', 'horaires', 'itineraire_maps']:
                        merge_row[col] = merge_row[col] or row2[col]
        merged_df = merged_df.append(merge_row, ignore_index=True)
        print(f"Ligne {i+1}/{total_rows} fusionnée.")

    return merged_df

# Appliquer la fusion
print("Fusion des lignes...")
merged_df = merge_rows(df)
print("Fusion terminée.")

# Optionnel : Supprimer les anciennes entrées
print("Suppression des anciennes entrées...")
for idx in df['id']:
    supabase.table('recycling_points').delete().eq('id', idx).execute()
print("Suppression terminée.")

# Ajouter les nouvelles entrées fusionnées
print("Ajout des nouvelles entrées fusionnées...")
for i, row in merged_df.iterrows():
    supabase.table('recycling_points').insert(row.to_dict()).execute()
    print(f"Entrée {i+1}/{len(merged_df)} ajoutée.")
print("Ajout terminé.")
