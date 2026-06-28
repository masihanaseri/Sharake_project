from accounts.models import Membership
from django.utils.deprecation import MiddlewareMixin



class TownshipMiddleware(MiddlewareMixin):

    def process_request(self, request):

        if not request.user.is_authenticated:
            request.township = None
            return

        request.township = request.user.active_township