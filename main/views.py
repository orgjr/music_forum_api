from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def api_index(request):
    print(request.COOKIES)
    return Response(
        {
            "message": "Music forum API",
            "endpoints": {
                "profiles": request.build_absolute_uri("/api/profiles/"),
                "groups": request.build_absolute_uri("/api/groups/"),
                "topics": request.build_absolute_uri("/api/topics/"),
                "comments": request.build_absolute_uri("/api/comments/"),
            },
        }
    )
