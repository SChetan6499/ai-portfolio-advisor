from django.contrib import admin

from .models import Sector, Stock, Holding


@admin.register(Sector)
class SectorAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = (
        "ticker",
        "company_name",
        "sector",
        "exchange",
        "yahoo_symbol",
        "currency",
    )

    list_filter = (
        "sector",
        "exchange",
        "currency",
    )

    search_fields = (
        "ticker",
        "company_name",
        "yahoo_symbol",
    )

    ordering = ("ticker",)

@admin.register(Holding)
class HoldingAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "stock",
        "quantity",
        "buy_price",
        "purchase_date",
    )

    list_filter = (
        "stock__sector",
        "stock__exchange",
    )

    search_fields = (
        "user__username",
        "stock__ticker",
        "stock__company_name",
    )

    autocomplete_fields = ("stock",)

    ordering = (
        "user",
        "stock",
    )