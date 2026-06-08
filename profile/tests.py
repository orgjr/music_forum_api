from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Profile


class ProfileAPITests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email="listener@example.com",
            password="testpass123",
        )

    def test_authenticated_user_can_create_profile(self):
        self.client.force_authenticate(self.user)

        response = self.client.post(
            reverse("profile-list"),
            {
                "display_name": "Jazz Listener",
                "bio": "Coleciona discos e recomenda albuns.",
                "favorite_genres": "jazz, soul, blues",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        profile = Profile.objects.get()
        self.assertEqual(profile.user, self.user)
        self.assertEqual(profile.display_name, "Jazz Listener")

    def test_anonymous_user_can_list_profiles(self):
        Profile.objects.create(user=self.user, display_name="Listener")

        response = self.client.get(reverse("profile-list"), format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["display_name"], "Listener")

    def test_anonymous_user_cannot_create_profile(self):
        response = self.client.post(
            reverse("profile-list"),
            {"display_name": "Guest"},
            format="json",
        )

        self.assertIn(
            response.status_code,
            [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN],
        )
