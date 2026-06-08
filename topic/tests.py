from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from group.models import Group

from .models import Topic


class TopicAPITests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email="writer@example.com",
            password="testpass123",
        )
        self.group = Group.objects.create(
            owner=self.user,
            name="Indie Brasileiro",
            slug="indie-brasileiro",
        )

    def test_authenticated_user_can_create_topic(self):
        self.client.force_authenticate(self.user)

        response = self.client.post(
            reverse("topic-list"),
            {
                "group": self.group.id,
                "title": "Melhores lancamentos do mes",
                "body": "Quais discos voces estao ouvindo agora?",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        topic = Topic.objects.get()
        self.assertEqual(topic.author, self.user)
        self.assertEqual(topic.group, self.group)

    def test_topics_are_publicly_listed(self):
        Topic.objects.create(
            author=self.user,
            group=self.group,
            title="Topicos fixados aparecem primeiro",
            body="Conteudo do topico.",
            is_pinned=True,
        )

        response = self.client.get(reverse("topic-list"), format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["title"], "Topicos fixados aparecem primeiro")
