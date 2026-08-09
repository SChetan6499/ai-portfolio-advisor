from django import forms

from .models import Holding, Stock


class HoldingForm(forms.ModelForm):

    purchase_date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "class": "form-control",
            }
        )
    )

    stock = forms.ModelChoiceField(
        queryset=Stock.objects.all().order_by("ticker"),
        empty_label="Select Stock",
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    class Meta:
        model = Holding

        fields = [
            "stock",
            "quantity",
            "buy_price",
            "purchase_date",
        ]

        widgets = {
            "quantity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                }
            ),
            "buy_price": forms.NumberInput(
                attrs={
                    "class": "form-control",
                }
            ),
        }