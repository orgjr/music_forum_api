from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from group.models import Group
from topic.models import Topic

from .models import Comment


class CommentAPITests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            email="commenter@example.com",
            password="testpass123",
        )
        self.group = Group.objects.create(
            owner=self.user,
            name="Hip Hop",
            slug="hip-hop",
        )
        self.topic = Topic.objects.create(
            author=self.user,
            group=self.group,
            title="Beat favorito",
            body="Compartilhe suas producoes favoritas.",
        )

    def test_authenticated_user_can_create_comment(self):
        self.client.force_authenticate(self.user)

        response = self.client.post(
            reverse("comment-list"),
            {
                "topic": self.topic.id,
                "body": "Esse album tem uma producao excelente.",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        comment = Comment.objects.get()
        self.assertEqual(comment.author, self.user)
        self.assertEqual(comment.topic, self.topic)

    def test_comments_are_publicly_listed(self):
        Comment.objects.create(
            author=self.user,
            topic=self.topic,
            body="Comentario publico.",
        )

        response = self.client.get(reverse("comment-list"), format="json")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]["body"], "Comentario publico.")
