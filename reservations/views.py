from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.api.base import TownshipRequiredAPIView
from accounts.permissions import HasPermission
from .models import Reservation
from .serializers import ReservationSerializer

class ReservationCreateView(APIView):

    permission_classes = [HasPermission]
    required_permission = "CREATE_RESERVATION"

    def post(self, request):

        serializer = ReservationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ReservationCreateView(TownshipRequiredAPIView):

    def post(self, request):

        serializer = ReservationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(
                user=request.user,
                township=request.township
            )
            return Response(serializer.data)

        return Response(serializer.errors)    