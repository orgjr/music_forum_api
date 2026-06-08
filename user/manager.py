from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.password_validation import validate_password


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            return ValueError("email is required")
        if not password:
            return ValueError("email is required")

        email = self.normalize_email(email).lower().strip()
        user = self.model(email=email, **extra_fields)
        validate_password(password)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_superuser", True)

        if extra_fields["is_superuser"] is not True:
            raise AttributeError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)
