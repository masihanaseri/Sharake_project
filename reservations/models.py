from django.db import models
from core.models import BaseModel
from django.conf import settings
from townships.models import Township
from core.managers import SafeTownshipManager


class Reservation(BaseModel):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reservations",
    )

    township = models.ForeignKey(
        Township,
        on_delete=models.CASCADE,
        related_name="reservations",
    )

    title = models.CharField(max_length=100)

    date = models.DateTimeField()

    class Meta:
        db_table = "reservations"

    def __str__(self):
        return self.title
    
    objects = SafeTownshipManager()