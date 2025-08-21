from rest_framework import serializers
from users.models import MyUser

class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for the MyUser model.
    """

    class Meta:
        model = MyUser
        fields = ('id', 'email', 'name', 'is_active', 'is_staff')
        read_only_fields = ('id',)

    def create(self, validated_data):
        """
        Create a new user instance.
        """
        return MyUser.objects.create_user(**validated_data)

    def update(self, instance, validated_data):
        """
        Update an existing user instance.
        """
        instance.email = validated_data.get('email', instance.email)
        instance.name = validated_data.get('name', instance.name)
        instance.is_active = validated_data.get('is_active', instance.is_active)
        instance.is_staff = validated_data.get('is_staff', instance.is_staff)
        instance.save()
        return instance