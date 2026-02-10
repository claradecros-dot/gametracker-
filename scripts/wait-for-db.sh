#!/bin/bash
set -e

HOST=${DB_HOST:-"db"}
PORT=${DB_PORT:-"3306"}
USER=${DB_USER:-"gametracker_user"}
PASSWORD=${DB_PASSWORD:-"gametracker_pass"}

MAX_TRIES=30
WAIT_SECONDS=2

echo "Attente de la base de donnees $HOST:$PORT..."

counter=1
while [ $counter -le $MAX_TRIES ]; do
    # UNE SEULE FOIS --skip-ssl, avec des espaces autour
    if mysql -h"$HOST" -P"$PORT" -u"$USER" -p"$PASSWORD" --skip_ssl -e "SELECT 1" > /dev/null 2>&1; then
        echo "Base de donnees prete !"
        exit 0
    fi
    echo "Tentative $counter/$MAX_TRIES - Attente..."
    sleep $WAIT_SECONDS
    counter=$((counter + 1))
done

echo "Erreur: La base de donnees n'est pas disponible"
exit 1