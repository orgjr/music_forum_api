from rest_framework import filters, permissions, viewsets

from .models import Profile
from .serializers import ProfileSerializer


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.select_related("user")
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["display_name", "bio", "favorite_genres", "user__email"]
    ordering_fields = ["display_name", "created_at", "updated_at"]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
