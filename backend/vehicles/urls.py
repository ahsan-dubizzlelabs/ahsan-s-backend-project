from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from vehicles.views import LoginAPIView, VehiclesListView

urlpatterns = [
    path('api/token/', LoginAPIView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/vehicle-users/', VehiclesListView.as_view(), name='vehicle-users'),
    path('api/vehicle-users/<int:id>/', VehiclesListView.as_view(), name='particular-vehicle-users')
    
]