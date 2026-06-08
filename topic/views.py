from rest_framework import filters, permissions, viewsets

from .models import Topic
from .serializers import TopicSerializer


class TopicViewSet(viewsets.ModelViewSet):
    queryset = Topic.objects.select_related("author", "group")
    serializer_class = TopicSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "body", "author__email", "group__name"]
    ordering_fields = ["created_at", "updated_at", "is_pinned"]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
