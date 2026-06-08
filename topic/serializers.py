from rest_framework import serializers

from .models import Topic


class TopicSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(source="author.email", read_only=True)
    group_name = serializers.CharField(source="group.name", read_only=True)

    class Meta:
        model = Topic
        fields = [
            "id",
            "group",
            "group_name",
            "author",
            "author_email",
            "title",
            "body",
            "is_pinned",
            "is_locked",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "author",
            "author_email",
            "group_name",
            "created_at",
            "updated_at",
        ]
