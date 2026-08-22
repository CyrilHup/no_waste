import pandas as pd
import re
import time
from datetime import datetime
from arcgis.gis import GIS
from arcgis.geocoding import reverse_geocode

# Charger le fichier Excel existant
df = pd.read_excel("points_recyclage_france_avec_adresses_temp_30000.xlsx")

# Initialiser les compteurs et les horodatages
total_lines = len(df)
start_time = datetime.now()

# Initialiser la connexion à ArcGIS
gis = GIS()

# Fonction pour obtenir l'adresse depuis les coordonnées avec gestion des erreurs 502
def get_address(lat, lon):
    location = {"x": lon, "y": lat}
    attempts = 0
    while attempts < 5:
        try:
            result = reverse_geocode(location)
            if result:
                address = result['address']
                return f"{address.get('Address', '')}, {address.get('City', '')}, {address.get('Region', '')}, {address.get('Postal', '')}, {address.get('CountryCode', '')}"
        except Exception as e:
            if '502' in str(e):
                print(f"Erreur 502: tentative {attempts + 1}")
                time.sleep(2 ** attempts)  # Délai exponentiel entre les tentatives
                attempts += 1
            else:
                print(f"Erreur: {e}")
                break
    return ''

# Fonction pour nettoyer les adresses
def clean_address(address):
    # Remplacer les caractères non alphanumériques par des underscores, sauf les espaces, virgules et tirets
    address = re.sub(r'[^a-zA-Z0-9 ,\-]', '', address)
    return address[:255]

# Parcourir les points de recyclage pour générer les adresses
for index, row in df.iterrows():
    # Vérifier si l'adresse est déjà présente
    if pd.isna(row['adresse']) or row['adresse'] == '':
        lat = row['latitude']
        lon = row['longitude']
        address = get_address(lat, lon)
        address = clean_address(address)
        df.at[index, 'adresse'] = address
    
    # Afficher la progression toutes les 5000 lignes
    if (index + 1) % 5000 == 0 or index + 1 == total_lines:
        elapsed_time = (datetime.now() - start_time).total_seconds()
        avg_time_per_line = elapsed_time / (index + 1)
        remaining_time = avg_time_per_line * (total_lines - (index + 1))
        print(f"Progress: {index + 1} out of {total_lines}, Estimated time remaining: {remaining_time / 60:.2f} minutes")
        
        # Sauvegarder temporairement toutes les 5000 lignes
        temp_output_file = f"points_recyclage_france_avec_adresses_temp_{index + 1}.xlsx"
        try:
            df.to_excel(temp_output_file, index=False)
            print(f"Fichier temporaire sauvegardé: '{temp_output_file}'.")
        except Exception as e:
            print(f"Erreur lors de la sauvegarde du fichier temporaire Excel: {e}")

# Sauvegarder le DataFrame mis à jour dans un nouveau fichier Excel
output_file = "points_recyclage_france_avec_adresses_final.xlsx"
try:
    df.to_excel(output_file, index=False)
    print(f"Adresses ajoutées et enregistrées dans '{output_file}'.")
except Exception as e:
    print(f"Erreur lors de la sauvegarde du fichier Excel: {e}")
