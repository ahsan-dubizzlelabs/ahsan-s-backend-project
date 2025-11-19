from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.pagination import PageNumberPagination
from .models import Vehicles
from .seralizers import UserLoginSerializer, VehiclesListSerializer
from django.contrib.auth import authenticate
from django.db.models import Q


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)  
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token)
    }

class LoginAPIView(APIView):
    permission_classes = []  

    def post(self, request):
        print('data',request.data)
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({"detail": "Username and password required"}, status=400)

       
        user=authenticate(username=username, password=password) # For my understanding  it checks from user table like 
        print("user",user)                                      #Select user_name from user if exist check passwords if it is ok then return user otherwise none
          

        if user is None:
            return Response({"detail": "Invalid credentials"}, status=401)

        tokens = get_tokens_for_user(user)
        serializer = UserLoginSerializer(user)
        print("serializer:", serializer.data)
        response_data = serializer.data
        response_data.update(tokens)
        print("Respone Data", response_data)

        return Response(response_data, status=200)

class VehiclesListView(APIView):

    def get(self, request, *args, **kwargs):
        id = kwargs.get('id')

        if id:
            try:
                vehicle = Vehicles.objects.get(id=id)
            except Vehicles.DoesNotExist:
                return Response({"detail": "Not found"}, status=404)
            serializer = VehiclesListSerializer(vehicle)
            return Response(serializer.data, status=200)

        else:
            search_q = request.query_params.get('search', '').strip()
            if search_q:
                vehicles = Vehicles.objects.filter(
                    Q(name__icontains=search_q) |
                    Q(email__icontains=search_q) |
                    Q(mobile_number__icontains=search_q) |
                    Q(vehicle_number__icontains=search_q)
                )
            else:
                vehicles = Vehicles.objects.all()

            paginator = PageNumberPagination()
            result = paginator.paginate_queryset(vehicles, request)
            serializer = VehiclesListSerializer(result, many=True)
            return paginator.get_paginated_response(serializer.data)



    def post(self, request):

        seralizer= VehiclesListSerializer(data=request.data)
        if seralizer.is_valid():
            seralizer.save()
            return Response(seralizer.data, status=200)
        else:
            return Response(seralizer.error, status=400)    

    def patch(self, request, *args, **kwargs):

        id = kwargs.get("id")
        if not id:
            return Response({"detail": "ID required for update"}, status=400)

        try:
            vehicle=Vehicles.objects.get(id=id)
        except Vehicles.DoesNotExist:
            return Response({"detail": "Not found"}, status=404)   
        
        serializer=VehiclesListSerializer(vehicle,request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=200)
 
        else:
            return Response(serializer.erros, status=400)

    def delete(self, request, *args, **kwargs): 
        id = kwargs.get('id')
        print(id)

        if not id:
            return Response({"details": "Id not found to delete"}, status=404)

        try:
            vehicle=Vehicles.objects.get(id=id)         
        except:
             return Response({"detail": "Not found"}, status=404) 
       
        vehicle.delete()
        return Response({"detail": "Deleted Successfully"}, status=200) 



