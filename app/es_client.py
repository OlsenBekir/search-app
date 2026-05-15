from elasticsearch import Elasticsearch
from app.config import ELASTICSEARCH_URL

es = Elasticsearch(ELASTICSEARCH_URL)
