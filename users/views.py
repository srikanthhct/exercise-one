from rest_framework.permissions import AllowAny
from rest_framework import viewsets
from users.models import MyUser
from users.serializers import UserSerializer

# Create your views here.
class UserCreateView(viewsets.ModelViewSet):
    """
    View to create a new user.
    """
    queryset = MyUser.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        serializer.save()