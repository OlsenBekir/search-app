import os

# MongoDB
MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "celerydb")

# RabbitMQ
RABBITMQ_USER = os.getenv("RABBITMQ_DEFAULT_USER", "guest")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "celerydb")

# RabbitMQ
RABBITMQ_USER = os.getenv("RABBITMQ_DEFAULT_USER", "guest")
RABBITMQ_PASS = os.getenv("RABBITMQ_DEFAULT_PASS", "guest")
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "rabbitmq")

CELERY_BROKER_URL = f"amqp://{RABBITMQ_USER}:{RABBITMQ_PASS}@{RABBITMQ_HOST}//"
CELERY_RESULT_BACKEND = None  # İstersen Redis/Mongo eklenebilir

# Elasticsearch
ELASTICSEARCH_URL = os.getenv("ELASTICSEARCH_URL", "http://elasticsearch:9200")
ELASTICSEARCH_INDEX = "meldinger"
