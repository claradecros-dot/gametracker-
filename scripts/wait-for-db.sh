#!/bin/bash

echo "Waiting for MySQL..."

for i in {1..30}; do
  mysql -h"$DB_HOST" -u"$DB_USER" -p"$DB_PASSWORD" -e "SELECT 1" &> /dev/null && break
  echo "MySQL not ready yet... ($i)"
  sleep 2
done

echo "MySQL is ready!"
