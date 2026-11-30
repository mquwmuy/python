from rest_framework.viewsets import ModelViewSet
from .models import ApiUser
from .serializers import ApiUserSerializer


class ApiUserViewSet(ModelViewSet):
    queryset = ApiUser.objects.all()
    serializer_class = ApiUserSerializer
