from django.db import models
import uuid
from typing import Optional
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser


User: AbstractUser = get_user_model()

# Create your models here.
class Country(models.Model):
    """
    Model representing a country.
    """
    id: uuid.UUID = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    country_code = models.CharField(max_length=10, unique=True, blank=True, null=True)
    curr_symbol = models.CharField(max_length=10, blank=True, null=True)
    phone_code = models.CharField(max_length=10, blank=True, null=True)
    my_user: Optional[User: AbstractUser] = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.name} ({self.country_code})"
    
    class Meta:
        verbose_name = "Country"
        verbose_name_plural = "Countries" 
    
class State(models.Model):
    """
    Model representing a state.
    """
    id: uuid.UUID = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name: str = models.CharField(max_length=100)
    state_code: str = models.CharField(max_length=10, unique=True, blank=True, null=True)
    gst_code: str = models.CharField(max_length=15, unique=True, blank=True, null=True)
    my_country: Country = models.ForeignKey(Country, null=True, blank=True, on_delete=models.CASCADE, related_name='Countries')

    def __str__(self):
        return f"{self.name}, {self.state_code}"
    
class City(models.Model):
    """
    Model representing a city.
    """
    id: uuid.UUID = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name: str = models.CharField(max_length=100)
    city_code: str = models.CharField(max_length=10, unique=True, blank=True, null=True)
    phone_code: str = models.CharField(max_length=10, unique=True, blank=True)
    population: int = models.IntegerField(default=0)
    avg_age: float = models.IntegerField(default=30)
    num_of_adult_males: int = models.IntegerField(null=True, blank=True)
    num_of_adult_females: int = models.IntegerField(null=True, blank=True)
    my_state: State = models.ForeignKey(State, null=True, blank=True, on_delete=models.CASCADE, related_name='States')

    def __str__(self):
        return f"{self.name}, {self.my_state.name if self.my_state else 'Unknown State'}"
