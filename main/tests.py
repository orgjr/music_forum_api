from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class APIIndexTests(APITestCase):
    def test_api_index_lists_available_endpoints(self):
        response = self.client.get(reverse("api-index"), format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["message"], "Music forum API")
        self.assertIn("profiles", response.data["endpoints"])
        self.assertIn("groups", response.data["endpoints"])
        self.assertIn("topics", response.data["endpoints"])
        self.assertIn("comments", response.data["endpoints"])
