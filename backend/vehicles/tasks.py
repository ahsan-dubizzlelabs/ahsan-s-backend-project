from celery import shared_task
from elasticsearch import Elasticsearch
from django.conf import settings
from .models import Vehicles

INDEX_NAME = "vehicle_users"


es = Elasticsearch(hosts=[settings.ELASTICSEARCH_HOSTS])


@shared_task
def sync_vehicles_users_to_es(vehicle_ids):
    
    if not es.indices.exists(index=INDEX_NAME):
        es.indices.create(index=INDEX_NAME)
       

    
    vehicles = Vehicles.objects.filter(id__in=vehicle_ids)
    print('vehicles to sync:', len(vehicles))

   
    for v in vehicles:
        doc = {
            "name": v.name,
            "email": v.email,
            "mobile_number": v.mobile_number,
            "vehicle_number": v.vehicle_number,
            "created_at": v.created_at.isoformat(),
        }
        es.index(index=INDEX_NAME, id=v.id, document=doc)

    return f"{vehicles.count()} vehicle(s) synced to Elasticsearch."

@shared_task
def delete_selected_vehicles_from_es(vehicle_ids):

    for v_id in vehicle_ids:
        es.delete(index=INDEX_NAME,id=v_id, ignore=[404])

    return "vehicle(s) Deleted From Elasticsearch."    

