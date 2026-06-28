from django.contrib import admin

from .models import Township


@admin.register(Township)
class TownshipAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "name",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "code",
        "name",
    )

    ordering = (
        "name",
    )

    readonly_fields = (
        "uuid",
        "created_at",
        "updated_at",
    )
    def get_readonly_fields(self, request, obj=None):
      readonly = list(self.readonly_fields)

      if obj:
          readonly.append("code")

      return readonly

