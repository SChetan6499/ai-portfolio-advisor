from django import forms
from .models import Holding


class HoldingForm(forms.ModelForm):
    purchase_date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "class": "form-control"
            }
        )
    )

    class Meta:
        model = Holding

        fields = [
            "ticker",
            "company_name",
            "sector",
            "quantity",
            "buy_price",
            "purchase_date",
            "exchange",
        ]

        widgets = {
            "ticker": forms.TextInput(attrs={"class": "form-control"}),
            "company_name": forms.TextInput(attrs={"class": "form-control"}),
            "sector": forms.Select(attrs={"class": "form-select"}),
            "quantity": forms.NumberInput(attrs={"class": "form-control"}),
            "buy_price": forms.NumberInput(attrs={"class": "form-control"}),
            "exchange": forms.Select(attrs={"class": "form-select"}),
        }