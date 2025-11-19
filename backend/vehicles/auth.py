
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework import exceptions
from .models import Vehicles

class VehiclesJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        try:
            vehicle_id = validated_token["user_id"]
            vehicle = Vehicles.objects.get(id=vehicle_id)
        except Vehicles.DoesNotExist:
            raise exceptions.AuthenticationFailed("Vehicle not found")

        vehicle.is_authenticated = True
        return vehicle
