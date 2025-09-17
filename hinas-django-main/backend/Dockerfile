FROM backend-base

COPY . .
RUN sed -i 's/\r$//' ./wait-for-it.sh
RUN python manage.py collectstatic --no-input --settings=config.settings.prod
