from rest_framework.views import APIView
from rest_framework.response import Response


class AppConfigView(APIView):

    def get(self, request):

        township = request.user.active_township

        if not township:
            return Response({
                "error": "No active township selected"
            }, status=400)

        settings_obj = township.settings

        return Response({
            "township": {
                "name": township.name,
                "logo": request.build_absolute_uri(settings_obj.township.logo.url) if township.logo else None,
                "primary_color": settings_obj.primary_color,
                "secondary_color": settings_obj.secondary_color,
            },

            "features": {
                "reservation": settings_obj.reservation_enabled,
                "online_payment": settings_obj.online_payment_enabled,
                "guest_access": settings_obj.guest_access_enabled,
            }
        })