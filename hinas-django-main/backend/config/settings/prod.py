from config.settings.base import *

DEBUG = True

ALLOWED_HOSTS += ["*"]
CSRF_TRUSTED_ORIGINS = []
CORS_ALLOW_ALL_ORIGINS = True

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("DB_NAME", "hinas"),
        "USER": os.getenv("DB_USER", "hinas"),
        "PASSWORD": os.getenv("DB_PASSWORD", "hinas123!!"),
        "HOST": os.getenv("DB_HOST", "localhost"),
        "PORT": os.getenv("DB_PORT", "5432"),
    },
}


# REDIS
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")

# CACHES
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": f"redis://{REDIS_HOST}:6379",
    }
}

# CHANNELS
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [(REDIS_HOST, 6379)],
            "capacity": 1500,
        },
    },
}

# CELERY
CELERY_BROKER_URL = f"redis://{REDIS_HOST}:6379/0"


# MEDIA
MEDIA_ROOT = BASE_DIR / "_media"
MEDIA_URL = "/_media/"


# STATIC
STATIC_ROOT = BASE_DIR / "_static"
STATIC_URL = "/_static/"

# LOGGING = {
#     "version": 1,
#     "disable_existing_loggers": False,
#     "formatters": {
#         "simple_formatter": {
#             "format": "{message}",
#             "style": "{",
#         },
#     },
#     "handlers": {
#         "simple_console": {
#             "level": "DEBUG",
#             "class": "logging.StreamHandler",
#             "formatter": "simple_formatter",
#         },
#     },
#     "loggers": {
#         "django.db.backends": {
#             "handlers": ["simple_console"],
#             "level": "DEBUG",
#         },
#     },
# }
