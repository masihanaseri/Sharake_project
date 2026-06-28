from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Invitation, User, Membership


class SetActiveTownshipView(APIView):

    def post(self, request):

        township_id = request.data.get("township_id")

        township = request.user.memberships.filter(
            township_id=township_id
        ).first()

        request.user.active_township = township.township if township else None
        request.user.save()

        return Response({"message": "OK"})


class SignupView(APIView):

    def post(self, request):

        return Response(
            {"error": "Public signup disabled"},
            status=403
        )


class CreateInvitationView(APIView):

    def post(self, request):

        township = request.user.active_township

        if not request.user.has_permission("CREATE_INVITATION"):
            return Response({"error": "Not allowed"}, status=403)

        invitation = Invitation.objects.create(
            township=township,
            email=request.data["email"],
            role_id=request.data["role_id"]
        )

        return Response({
            "invite_link": f"/invite/{invitation.token}"
        })


class AcceptInviteView(APIView):

    def post(self, request, token):

        invitation = Invitation.objects.filter(token=token, is_used=False).first()

        if not invitation:
            return Response({"error": "Invalid invite"}, status=404)

        if invitation.email != request.data["email"]:
            return Response({"error": "Email mismatch"}, status=403)

        user = User.objects.create_user(
            username=request.data["username"],
            email=invitation.email,
            password=request.data["password"]
        )

        Membership.objects.create(
            user=user,
            township=invitation.township,
            role=invitation.role
        )

        invitation.is_used = True
        invitation.save()

        return Response({"message": "Account created"})