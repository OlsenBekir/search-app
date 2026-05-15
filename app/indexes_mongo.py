from app.database import db

def create_mongo_indexes():
    db.jobs.create_index("task_id", unique=True)
    db.meldinger.create_index("melding")
