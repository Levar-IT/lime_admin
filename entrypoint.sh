#!/bin/bash/

docker rm lime_ai_admin -f
docker rmi lime_fastadmin -f

docker compose build --no-cache lime_admin
docker compose up -d --force-recreate lime_admin

echo "Waiting 5 seconds for container to start..."
sleep 2

docker compose ps -a

