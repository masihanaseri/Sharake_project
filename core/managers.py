from django.db import models


class SafeTownshipQuerySet(models.QuerySet):

    def for_township(self, township):
        return self.filter(township=township)

    def all(self):
        raise Exception("Use for_township() instead of all()")


class SafeTownshipManager(models.Manager):

    def get_queryset(self):
        return SafeTownshipQuerySet(self.model, using=self._db)

    def for_township(self, township):
        return self.get_queryset().for_township(township)