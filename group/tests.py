from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Group


class GroupAPITests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email="moderator@example.com",
            password="testpass123",
        )

    def test_authenticated_user_can_create_group(self):
        self.client.force_authenticate(self.user)

        response = self.client.post(
            reverse("group-list"),
            {
                "name": "Rock Progressivo",
                "slug": "rock-progressivo",
                "description": "Discussao sobre albuns, bandas e shows.",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        group = Group.objects.get()
        self.assertEqual(group.owner, self.user)
        self.assertEqual(group.slug, "rock-progressivo")

    def test_groups_are_publicly_listed(self):
        Group.objects.create(
            owner=self.user,
            name="MPB",
            slug="mpb",
            description="Musica popular brasileira.",
        )

        response = self.client.get(reverse("group-list"), format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["name"], "MPB")
