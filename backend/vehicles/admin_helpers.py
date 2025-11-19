
from .tasks import es, INDEX_NAME

def get_sync_status(vehicle):
    try:
        if es.exists(index=INDEX_NAME, id=vehicle.id):
            return "Synced"
        else:
            return "Not Synced"
    except Exception:
        return "Unknown"
