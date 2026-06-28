from rest_framework.permissions import BasePermission

class HasPermission(BasePermission):

    def has_permission(self, request, view):
        permission_code = getattr(view, "required_permission", None)

        if not permission_code:
            return True

        return request.user.has_permission(permission_code)