from rest_framework.response import Response
from core.api.base import TownshipRequiredAPIView


class DashboardHomeView(TownshipRequiredAPIView):

    def get(self, request):

        township = request.township
        settings_obj = township.settings

        return Response({
            "name": township.name,
            "logo": request.build_absolute_uri(township.logo.url) if township.logo else None,
            "primary_color": settings_obj.primary_color,
            "secondary_color": settings_obj.secondary_color,
            "reservation_enabled": settings_obj.reservation_enabled,
            "online_payment_enabled": settings_obj.online_payment_enabled,
            "guest_access_enabled": settings_obj.guest_access_enabled,
        })