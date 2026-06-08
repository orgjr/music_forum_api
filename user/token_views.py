from django.conf import settings
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


ACCESS_COOKIE = "access_token"
REFRESH_COOKIE = "refresh_token"


def cookie_options():
    secure = not settings.DEBUG
    return {
        "httponly": True,
        "samesite": "Lax",
        "secure": secure,
    }


def set_token_cookies(response, access=None, refresh=None):
    options = cookie_options()

    if access:
        response.set_cookie(
            ACCESS_COOKIE,
            access,
            max_age=60 * 5,
            path="/",
            **options,
        )

    if refresh:
        response.set_cookie(
            REFRESH_COOKIE,
            refresh,
            max_age=60 * 60 * 24,
            path="/",
            **options,
        )


def clear_token_cookies(response):
    response.delete_cookie(ACCESS_COOKIE, path="/", samesite="Lax")
    response.delete_cookie(REFRESH_COOKIE, path="/", samesite="Lax")


class CookieTokenObtainPairView(TokenObtainPairView):
    permission_classes = [AllowAny]

    def finalize_response(self, request, response, *args, **kwargs):
        if response.status_code == status.HTTP_200_OK:
            access = response.data.pop("access", None)
            refresh = response.data.pop("refresh", None)
            set_token_cookies(response, access=access, refresh=refresh)
            response.data["login"] = "ok"

        return super().finalize_response(request, response, *args, **kwargs)


class CookieTokenRefreshView(TokenRefreshView):
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        refresh = request.COOKIES.get(REFRESH_COOKIE)

        if refresh and "refresh" not in request.data:
            request.data["refresh"] = refresh

        return super().post(request, *args, **kwargs)

    def finalize_response(self, request, response, *args, **kwargs):
        if response.status_code == status.HTTP_200_OK:
            access = response.data.pop("access", None)
            refresh = response.data.pop("refresh", None)
            set_token_cookies(response, access=access, refresh=refresh)
            response.data["refresh"] = "ok"

        return super().finalize_response(request, response, *args, **kwargs)


class CookieTokenLogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        response = Response(status=status.HTTP_204_NO_CONTENT)
        clear_token_cookies(response)
        return response
