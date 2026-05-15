from celery import Celery
from app.config import CELERY_BROKER_URL

celery_app = Celery("worker", broker=CELERY_BROKER_URL)

# 🔥 En kritik satır: Celery tüm task dosyalarını otomatik bulsun
celery_app.autodiscover_tasks(['app'])

celery_app.conf.update(
    task_queues={
        "celery": {
            "exchange": "celery",
            "binding_key": "celery",
        }
    },
    task_default_queue="celery",
)
