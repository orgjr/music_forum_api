from rest_framework import serializers

from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(source="author.email", read_only=True)
    topic_title = serializers.CharField(source="topic.title", read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "topic",
            "topic_title",
            "author",
            "author_email",
            "parent",
            "body",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "author",
            "author_email",
            "topic_title",
            "created_at",
            "updated_at",
        ]
