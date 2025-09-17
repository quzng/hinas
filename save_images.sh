#!/bin/bash

trap "echo '\nScript interrupted. Exiting...'; exit 1" SIGINT

read -p "Enter the directory to save Docker images: " save_dir

mkdir -p "$save_dir"

if [ ! -d "$save_dir" ]; then
  echo "Failed to create directory $save_dir."
  exit 1
fi

docker_hub_images=(
  "redis:6"
  "postgres:12.14"
)

echo "Pulling Docker images from Docker Hub..."
for image in "${docker_hub_images[@]}"; do
  docker pull $image
done

local_images=(
  "backend-base:latest"
  "frontend-base:latest"
)

echo "Building Docker images..."
docker build -t backend-base:latest -f hinas-django-main/backend/Dockerfile-base hinas-django-main/backend
docker build -t frontend-base:latest -f hinas-next-main/Dockerfile-base hinas-next-main

images=("${docker_hub_images[@]}" "${local_images[@]}")

for image in "${images[@]}"; do
  image_name=$(echo $image | cut -d':' -f1 | tr '/' '_')
  image_tag=$(echo $image | cut -d':' -f2)
  
  if [ -z "$image_tag" ]; then
    tar_file="${save_dir}/${image_name}.tar"
  else
    tar_file="${save_dir}/${image_name}-${image_tag}.tar"
  fi

  echo "Saving $image to $tar_file"
  docker save -o $tar_file $image
done
