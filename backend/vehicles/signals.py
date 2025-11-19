from django.db.models.signals import post_save, post_delete
from .tasks import sync_vehicles_users_to_es, delete_selected_vehicles_from_es
from .models import Vehicles
from django.dispatch import receiver

@receiver(post_save, sender=Vehicles)
def sync_vehicle_after_create(sender, instance, **kwargs):
    sync_vehicles_users_to_es.delay([instance.id])
   
        

@receiver(post_delete, sender=Vehicles)
def sync_vehicle_after_deletiom(sender, instance, **kwargs):
    delete_selected_vehicles_from_es([instance.id])

            
      