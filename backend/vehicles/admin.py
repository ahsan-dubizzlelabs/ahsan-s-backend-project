from django.contrib import admin
from .models import Vehicles
from .tasks import sync_vehicles_users_to_es, delete_selected_vehicles_from_es
from .admin_helpers import get_sync_status

def sync_to_elasticsearch(modeladmin, request, queryset):
    
    vehicle_ids = list(queryset.values_list('id', flat=True))

    if not vehicle_ids:
        modeladmin.message_user(request, "No vehicles selected.", level="warning")
        return

    sync_vehicles_users_to_es.delay(vehicle_ids)
    modeladmin.message_user(request, f"{len(vehicle_ids)} vehicle(s) queued for sync.")
    
sync_to_elasticsearch.short_description = "Sync selected vehicles to Elasticsearch"


def sync_single_user_to_es(modeladmin, request, queryset):
    if queryset.count() != 1:
        modeladmin.message_user(request, "Can select only one vehicle.", level="warning")
        return
    
    vehicle = queryset.first()
    sync_vehicles_users_to_es.delay([vehicle.id])
    modeladmin.message_user(request, "Selected vehicle queued for sync.")

sync_single_user_to_es.short_description = "Sync only one vehicle to Elasticsearch"
    

def delete_vehicles_from_es(modeladmin, request, queryset):
    vehicle_ids = list(queryset.values_list('id', flat=True))
    if not vehicle_ids:
        modeladmin.message_user(request, "No vehicles selected.", level="warning")
        return

    delete_selected_vehicles_from_es.delay(vehicle_ids)  
    modeladmin.message_user(request, f"{len(vehicle_ids)} vehicle(s) queued for deletion.") 

delete_vehicles_from_es.short_description= "Delete vehicles from ElasticSearch"



@admin.register(Vehicles)
class VehiclesAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "mobile_number", "vehicle_number", "created_at","sync_status")
    readonly_fields = ("sync_status",)
    actions = [sync_to_elasticsearch, sync_single_user_to_es, delete_vehicles_from_es]

    def sync_status(self, obj):
        return get_sync_status(obj)
      

