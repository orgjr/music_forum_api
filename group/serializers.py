from rest_framework import serializers

from .models import Group


class GroupSerializer(serializers.ModelSerializer):
    owner_email = serializers.EmailField(source="owner.email", read_only=True)

    class Meta:
        model = Group
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "owner",
            "owner_email",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "owner", "owner_email", "created_at", "updated_at"]
