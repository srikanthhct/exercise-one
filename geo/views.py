from rest_framework import viewsets, permissions, gener
from rest_framework.viewsets import ModelViewSet
from geo.models import City, State, Country
from geo.serializers import CitySerializer, StateSerializer, CountrySerializer

# Create your views here.
class CountryViewSet(ModelViewSet):
    """
    View to list and create countries.
    """
    queryset = Country.objects.all()
    serializer_class = CountrySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(my_user=self.request.user)

class StateViewSet(ModelViewSet):
    """
    View to list and create states.
    """
    queryset = State.objects.all()
    serializer_class = StateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(my_country=self.request.data.get('my_country'), my_user=self.request.user)

class CityViewSet(ModelViewSet):
    """
    View to list and create cities.
    """
    queryset = City.objects.all()
    serializer_class = CitySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(my_state=self.request.data.get('my_state'), my_user=self.request.user)
