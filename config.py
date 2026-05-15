import os

# Modo de ejecucion: DEBUG o PROD
ENV = os.getenv("APP_ENV","DEBUG") # Por defecto DEBUG

LOG_LEVEL = "DEBUG" if ENV == "DEBUG" else "INFO"