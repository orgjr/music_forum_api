from django.contrib.auth import login, logout
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from user.serializer import AuthSerializer, UserSerializer


# Create your views here.
class UserViewSet(ViewSet):
    def create(self, request):
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response({"created": user.email}, status=status.HTTP_200_OK)


class AuthViewSet(ViewSet):
    @action(detail=False, methods=["GET"])
    def session(self, request):
        return Response(
            {
                "authenticated": request.user.is_authenticated,
                "email": request.user.email if request.user.is_authenticated else None,
            },
            status=status.HTTP_200_OK,
        )

    @action(detail=False, methods=["POST"])
    def login(self, request):
        serializer = AuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        login(request, serializer.validated_data["user"])

        return Response({"login": "ok"}, status=status.HTTP_200_OK)

    @action(detail=False, methods=["POST"], permission_classes=[IsAuthenticated])
    def logout(self, request):
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)
