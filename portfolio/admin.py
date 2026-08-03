from django.contrib import admin

from .models import Sector, Holding


@admin.register(Sector)
class SectorAdmin(admin.ModelAdmin):

    search_fields = ("name",)


@admin.register(Holding)
class HoldingAdmin(admin.ModelAdmin):

    list_display = (
        "ticker",
        "company_name",
        "user",
        "quantity",
        "buy_price",
        "exchange",
    )

    list_filter = (
        "exchange",
        "sector",
    )

    search_fields = (
        "ticker",
        "company_name",
    )