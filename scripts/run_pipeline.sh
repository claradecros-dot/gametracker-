#!/bin/bash
set -e

echo " Attente de MySQL..."
./scripts/wait-for-db.sh

echo " Création des tables..."
mysql -h"$DB_HOST" -u"$DB_USER" -p"$DB_PASSWORD"--ship-ssl "$DB_NAME" < scripts/init-db.sql

echo " Lancement du pipeline ETL..."
python -m src.main

echo " Génération du rapport terminée !"
