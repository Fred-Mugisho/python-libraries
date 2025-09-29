"""
Ubuntu Image Fetcher 🖼️
Assignment - Python Libraries
Author: Ton Nom

Description:
- Télécharge une image depuis une URL
- Sauvegarde dans le dossier Fetched_Images
- Gère les erreurs de connexion et HTTP proprement
- Suit les principes Ubuntu : Communauté, Respect, Partage, Praticité
"""

import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    try:
        # Créer le répertoire si inexistant
        os.makedirs("Fetched_Images", exist_ok=True)

        # Récupérer l’image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # lève une erreur si mauvais code HTTP

        # Extraire le nom de fichier de l’URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Si aucun nom, générer un hash comme nom de fichier
        if not filename:
            filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Vérifier si déjà téléchargé
        if os.path.exists(filepath):
            print(f"⚠️ Image déjà existante, sautée : {filename}")
            return

        # Sauvegarder en mode binaire
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Permettre plusieurs URLs
    urls = input("Please enter one or more image URLs (separated by space): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
