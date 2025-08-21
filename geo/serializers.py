from rest_framework import serializers
from geo.models import City, State, Country

class CitySerializer(serializers.ModelSerializer):
    """
    Serializer for the City model.
    """

    get_my_state__name = serializers.SerializerMethodField()

    def get_my_state__name(self, obj):
        return obj.my_state.name if obj.my_state else None
    
    def validate(self, data):
        """
        Custom validation to ensure that avg_age is a positive integer.
        """

        if data['population'] <= data['num_of_adult_males'] + data['num_of_adult_females']:
            raise serializers.ValidationError("Population must exceed the adult counts.")
        
        return data

    class Meta:
        model = City
        fields = '__all__'

class StateSerializer(serializers.ModelSerializer):
    """
    Serializer for the State model.
    """

    my_country__name = serializers.SerializerMethodField(source='my_country.name', read_only=True)
    my_country__my_user__name = serializers.SerializerMethodField()
    cities = CitySerializer(many=True, required=False)

    def get_my_country__name(self, obj):
        return obj.my_country.name if obj.my_country else None
    
    def get_my_country__my_user__name(self, obj):
        return obj.my_country.my_user.name if obj.my_country and obj.my_country.my_user else None

    class Meta:
        model = State
        fields = '__all__'

class CountrySerializer(serializers.ModelSerializer):
    states = StateSerializer(many=True, required=False)

    def create(self, validated_data):
        """
        Create a new country instance.
        """
        states_data = validated_data.pop('states', [])
        country = Country.objects.create(**validated_data)
        
        for state_data in states_data:
            cities_data = state_data.pop('cities', [])
            state = State.objects.create(my_country=country, **state_data)
            
            for city_data in cities_data:
                City.objects.create(my_state=state, **city_data)

            State.objects.create(my_country=country, **state_data)
        
        return country
    
    def update(self, instance, validated_data):
        """
        Update an existing country instance.
        """
        return super().update(instance, validated_data)
    
    class Meta:
        model = Country
        fields = '__all__'