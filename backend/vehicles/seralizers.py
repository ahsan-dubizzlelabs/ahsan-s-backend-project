from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Vehicles

class UserLoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']

class VehiclesListSerializer(serializers.ModelSerializer):       
      
    class Meta:
        model = Vehicles
        fields = '__all__'