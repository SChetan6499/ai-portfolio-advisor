from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    RISK_CHOICES = [
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    risk_tolerance = models.CharField(
        max_length=10,
        choices=RISK_CHOICES,
        default="Medium"
    )

    investment_goal = models.CharField(
        max_length=100,
        blank=True
    )

    preferred_market = models.CharField(
        max_length=50,
        default="NSE"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username