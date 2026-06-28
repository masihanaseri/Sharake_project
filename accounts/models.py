from django.db import models
from django.contrib.auth.models import AbstractUser
from core.models import BaseModel
import uuid


class Role(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Permission(models.Model):
    code = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=150)

    roles = models.ManyToManyField(Role, related_name="permissions")

    def __str__(self):
        return self.code


class User(AbstractUser):

    active_township = models.ForeignKey(
        "townships.Township",
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    def get_permissions(self):

        if not self.active_township:
            return Permission.objects.none()

        return Permission.objects.filter(
            roles__memberships__user=self,
            roles__memberships__township=self.active_township,
            roles__memberships__is_active=True
        ).distinct()

    def has_permission(self, code):
        return self.get_permissions().filter(code=code).exists()


class Membership(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="memberships")
    township = models.ForeignKey("townships.Township", on_delete=models.CASCADE, related_name="memberships")
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    is_active = models.BooleanField(default=True)


class Invitation(BaseModel):

    township = models.ForeignKey("townships.Township", on_delete=models.CASCADE)
    email = models.EmailField()
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    token = models.UUIDField(default=uuid.uuid4, unique=True)
    is_used = models.BooleanField(default=False)