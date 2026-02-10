# GameTracker - Projet ETL Conteneurisé

## Description
GameTracker est une application qui analyse les performances des joueurs de jeux vidéo.  
Le projet construit un pipeline ETL automatisé qui :

- Nettoie les données brutes des joueurs et des scores
- Charge les données dans une base MySQL
- Génère un rapport de synthèse automatique

Le projet est entièrement conteneurisé avec **Docker Compose** et versionné avec **Git**.

---

## Prérequis techniques

- Docker & Docker Compose installés
- Python 3.11
- Un compte GitHub (pour le versionnement)

---

## Installation et lancement

1. Cloner le dépôt :
```bash
git clone <lien_de_ton_repo>
cd gametracker
