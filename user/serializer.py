from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.utils import IntegrityError
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from user.models import User


class UserSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(max_length=128)
    repassword = serializers.CharField(max_length=128)

    def create(self, validated_data):
        email = validated_data["email"]
        password = validated_data["password"]
        repassword = validated_data["repassword"]

        if password and repassword and password != repassword:
            raise ValidationError(
                {
                    "code": "passwords_do_not_match.",
                    "detail": "Passwords do not match.",
                }
            )
        try:
            return User.objects.create_user(email=email, password=password)
        except DjangoValidationError as e:
            raise ValidationError({"detail": "".join(e) or e})
        except IntegrityError:
            raise ValidationError(
                {
                    "code": "email_already_exists",
                    "detail": "User with this e-mail already exists.",
                }
            )


class AuthSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(max_length=128)

    def validate(self, data):
        try:
            user = authenticate(**data)
            if user is not None:
                data["user"] = user
                return data
        except DjangoValidationError as e:
            raise ValidationError(e)
