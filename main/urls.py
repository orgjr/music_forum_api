from profile.views import ProfileViewSet

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from comment.views import CommentViewSet
from group.views import GroupViewSet
from topic.views import TopicViewSet
from user.token_views import (
    CookieTokenLogoutView,
    CookieTokenObtainPairView,
    CookieTokenRefreshView,
)
from user.views import AuthViewSet, UserViewSet

from .views import api_index

router = DefaultRouter()
router.register(r"user", UserViewSet, basename="user")
router.register(r"auth", AuthViewSet, basename="auth")
router.register("profiles", ProfileViewSet, basename="profile")
router.register("groups", GroupViewSet, basename="group")
router.register("topics", TopicViewSet, basename="topic")
router.register("comments", CommentViewSet, basename="comment")

urlpatterns = [
    path("", api_index, name="api-index"),
    path("api/", include(router.urls)),
    path("api/token/", CookieTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", CookieTokenRefreshView.as_view(), name="token_refresh"),
    path("api/token/logout/", CookieTokenLogoutView.as_view(), name="token_logout"),
]
