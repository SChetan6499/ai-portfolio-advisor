from django.db import models
from django.contrib.auth.models import User


class Sector(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


class Stock(models.Model):
    ticker = models.CharField(
        max_length=20,
        unique=True,
    )

    company_name = models.CharField(
        max_length=200,
    )

    sector = models.ForeignKey(
        Sector,
        on_delete=models.SET_NULL,
        null=True,
        related_name="stocks",
    )

    exchange = models.CharField(
        max_length=10,
        default="NSE",
    )

    yahoo_symbol = models.CharField(
        max_length=20,
        null=True,
        blank=True,
    )

    industry = models.CharField(
    max_length=100,
    null=True,
    blank=True,
)

    currency = models.CharField(
        max_length=10,
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["ticker"]

    def __str__(self):
        return f"{self.ticker} - {self.company_name}"


class Holding(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="holdings",
    )

    stock = models.ForeignKey(
        Stock,
        on_delete=models.PROTECT,
        related_name="holdings",
    )

    quantity = models.PositiveIntegerField()

    buy_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    purchase_date = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["stock__ticker"]

    @property
    def ticker(self):
        return self.stock.ticker

    @property
    def company_name(self):
        return self.stock.company_name

    @property
    def sector(self):
        return self.stock.sector

    @property
    def exchange(self):
        return self.stock.exchange

    def __str__(self):
        return f"{self.user.username} - {self.stock.ticker}"