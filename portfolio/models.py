from django.db import models
from django.contrib.auth.models import User

class Sector(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name
    
    
class Holding(models.Model):

    MARKET_CHOICES = [
        ("NSE", "NSE"),
        ("BSE", "BSE"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="holdings"
    )

    ticker = models.CharField(
        max_length=20
    )

    company_name = models.CharField(
        max_length=200
    )

    sector = models.ForeignKey(
        Sector,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    quantity = models.PositiveIntegerField()

    buy_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    purchase_date = models.DateField()

    exchange = models.CharField(
        max_length=10,
        choices=MARKET_CHOICES,
        default="NSE"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["ticker"]

    def __str__(self):
        return f"{self.ticker} ({self.user.username})"