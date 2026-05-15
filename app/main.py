from bson import ObjectId
from fastapi import FastAPI
from app.models import MeldingIn
from app.tasks import save_message_async
from app.search import (
    search_melding,
    search_melding_highlight,
    search_melding_filter,
)
from app.database import jobs_collection, messages_collection
from app.indexes_mongo import create_mongo_indexes
from app.indexes_es import create_es_index
from app.admin import reindex_all, reindex_bulk

app = FastAPI(title="Messaging Search API", version="1.0.0")


@app.on_event("startup")
def startup_event():
    create_mongo_indexes()
    create_es_index()


# 1) ASYNC MESSAGE CREATE
@app.post("/melding_async", summary="Create Melding Async")
def create_melding_async(melding: MeldingIn):
    task = save_message_async.delay(melding.melding)
    return {"status": "queued", "task_id": task.id}


# 2) JOB STATUS
@app.get("/jobs/{task_id}", summary="Get Job")
def job_status(task_id: str):
    job = jobs_collection.find_one({"task_id": task_id})
    if not job:
        return {"status": "not_found"}

    return {
        "task_id": task_id,
        "status": job["status"],
        "created_at": job.get("created_at"),
        "finished_at": job.get("finished_at"),
    }


# 3) GET MESSAGE BY MONGO ID
@app.get("/messages/{mongo_id}", summary="Get Message")
def get_message(mongo_id: str):
    try:
        doc = messages_collection.find_one({"_id": ObjectId(mongo_id)})
        if not doc:
            return {"status": "not_found"}

        doc["_id"] = str(doc["_id"])
        return doc
    except Exception:
        return {"error": "invalid mongo id"}


# 4) BASIC SEARCH
@app.get("/search", summary="Search Messages")
def search(q: str):
    return search_melding(q)


# 5) SEARCH WITH HIGHLIGHT
@app.get("/search/highlight", summary="Search Messages Highlight")
def search_highlight(q: str):
    return search_melding_highlight(q)


# 6) SEARCH WITH FILTER
@app.get("/search/filter", summary="Search Messages Filter")
def search_filter(
    q: str,
    start_date: str | None = None,
    end_date: str | None = None
):
    return search_melding_filter(q, start_date, end_date)


# 7) ADMIN REINDEX
@app.post("/admin/reindex", summary="Reindex")
def admin_reindex():
    return reindex_all()


# 8) ADMIN BULK REINDEX
@app.post("/admin/reindex-bulk", summary="Reindex Bulk")
def admin_reindex_bulk():
    return reindex_bulk()
