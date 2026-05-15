from app.es_client import es
from app.config import ELASTICSEARCH_INDEX

def create_es_index():
    body = {
        "settings": {
            "analysis": {
                "analyzer": {
                    "default": {"type": "standard"}
                }
            }
        },
        "mappings": {
            "properties": {
                "melding": {"type": "text"},
                "created_at": {"type": "date"}
            }
        }
    }

    es.indices.create(index=ELASTICSEARCH_INDEX, body=body, ignore=400)
