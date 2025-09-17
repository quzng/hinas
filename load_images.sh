#!/bin/bash

trap "echo '\nScript interrupted. Exiting...'; exit 1" SIGINT

read -p "Enter the directory to load Docker images from: " load_dir

if [ ! -d "$load_dir" ]; then
  echo "Directory $load_dir does not exist."
  exit 1
fi

tar_files=$(ls "$load_dir"/*.tar 2> /dev/null)

if [ -z "$tar_files" ]; then
  echo "No tar files found in the directory $load_dir."
  exit 1
fi

for tar_file in $tar_files; do
  echo "Loading image from $tar_file"
  docker load -i "$tar_file"
done

builded_services=(
  "redis"
  "postgres"
)

other_services=(
  "web-backend"
  "websocket-backend"
  "poller"
  "celery"
  "celerybeat"
  "ai-server"
  "hiconis"
  "web-frontend"
  "nginx-file-server"
)

echo "Starting Docker containers..."
docker compose up -d --force-recreate ${builded_services[@]}
docker compose up -d --build --force-recreate ${other_services[@]}