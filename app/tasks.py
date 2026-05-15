import time
from datetime import datetime
from app.celery_app import celery_app
from app.database import messages_collection, jobs_collection
from app.es_client import es
from app.config import ELASTICSEARCH_INDEX

@celery_app.task(queue="celery")
def save_message_async(melding: str):
    task_id = save_message_async.request.id

    jobs_collection.insert_one({
        "task_id": task_id,
        "status": "processing",
        "created_at": datetime.utcnow()
    })

    time.sleep(1)

    msg_doc = {
        "melding": melding,
        "created_at": datetime.utcnow()
    }
    inserted = messages_collection.insert_one(msg_doc)

    es.index(
        index=ELASTICSEARCH_INDEX,
        document={
            "melding": melding,
            "created_at": msg_doc["created_at"]
        }
    )

    jobs_collection.update_one(
        {"task_id": task_id},
        {"$set": {"status": "completed", "finished_at": datetime.utcnow()}}
    )

    return str(inserted.inserted_id)
