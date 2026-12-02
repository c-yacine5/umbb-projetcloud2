# UMBB · Annonces du campus

Application Flask/PostgreSQL pour les annonces de l'Université M'Hamed Bougara de Boumerdès. L'interface française adopte une identité éditoriale vive : bleu nuit, indigo, turquoise et jaune safran, illustration de campus originale, ruban animé et mises en page asymétriques. Elle s'adapte aux écrans mobiles. Elle comprend l'accueil, les départements, les actualités publiques et une administration protégée par mot de passe.

## Lancer sur Ubuntu avec Docker

Dans la VM Ubuntu, installez Docker Engine et le plugin Docker Compose, puis placez ce dossier sur la VM. Depuis ce dossier :

```sh
cp .env.example .env
# Modifiez SECRET_KEY et ADMIN_PASSWORD dans .env
sudo docker compose up --build -d
sudo docker compose ps
```

Ouvrez `http://localhost:5000` dans la VM. Pour y accéder depuis l'hôte, configurez le réseau VirtualBox (redirection du port 5000 en NAT, ou réseau ponté) et utilisez l'adresse de la VM. L'administration est sur `/admin/login`.

PostgreSQL conserve les données dans le volume Docker `university_data`. Arrêtez les services avec `docker compose down` (le volume reste). `docker compose down -v` supprime également les données.

## Déployer sur Render

1. Poussez ce dossier dans un dépôt GitHub accessible à Render.
2. Dans Render, créez un **Blueprint** et sélectionnez le dépôt et le fichier `render.yaml`.
3. Renseignez `ADMIN_PASSWORD` dans les paramètres du service, puis lancez le déploiement.
4. Vérifiez l'URL publique et connectez-vous sur `/admin/login`.

Le Blueprint crée un service web Docker et une base PostgreSQL. Render fournit l'URL de base et génère la clé de session. Le compte Render et le dépôt source doivent être accessibles pour publier le site.

## Variables d'environnement

`DATABASE_URL`, `SECRET_KEY`, `ADMIN_PASSWORD`, `PORT` (par défaut 5000). Pour Docker Compose local, les identifiants de démonstration de la base sont définis dans `compose.yaml`; modifiez-les avant un usage réel.

## Lancement manuel

Python 3.12+, PostgreSQL puis :

```sh
pip install -r requirements.txt
export DATABASE_URL='postgresql://university:university@localhost:5432/university'
export SECRET_KEY='une-cle-longue-et-aleatoire'
export ADMIN_PASSWORD='un-mot-de-passe-fort'
python app.py
```

