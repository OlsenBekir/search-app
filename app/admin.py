from datetime import datetime
from app.database import messages_collection
from app.es_client import es
from app.config import ELASTICSEARCH_INDEX

def reindex_all():
    es.indices.delete(index=ELASTICSEARCH_INDEX, ignore=[400, 404])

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

    cursor = messages_collection.find({})
    count = 0
    for doc in cursor:
        es.index(
            index=ELASTICSEARCH_INDEX,
            document={
                "melding": doc.get("melding", ""),
                "created_at": doc.get("created_at", datetime.utcnow())
            }
        )
        count += 1

    return {"status": "ok", "reindexed": count}

def reindex_bulk(batch_size: int = 500):
    from elasticsearch.helpers import bulk

    cursor = messages_collection.find({})
    actions = []
    for doc in cursor:
        actions.append({
            "_index": ELASTICSEARCH_INDEX,
            "_source": {
                "melding": doc.get("melding", ""),
                "created_at": doc.get("created_at", datetime.utcnow())
            }
        })

    success, _ = bulk(es, actions)
    return {"status": "ok", "reindexed": success}
