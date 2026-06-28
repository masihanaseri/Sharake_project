from rest_framework.views import APIView
from rest_framework.exceptions import PermissionDenied


class TownshipRequiredAPIView(APIView):

    def dispatch(self, request, *args, **kwargs):

        if not request.user.is_authenticated:
            raise PermissionDenied("Auth required")

        if not request.user.active_township:
            raise PermissionDenied("Township not selected")

        request.township = request.user.active_township

        return super().dispatch(request, *args, **kwargs)