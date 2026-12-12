from django import forms
from django.forms import inlineformset_factory

from .models import (
    Holding,
    Portfolio,
    Comment,
)

class PortfolioForm(forms.ModelForm):
    class Meta:
        model = Portfolio
        fields = [
            "title",
            "description",
            "category",
            "start_date",
            "target_date",
            "invested_capital",
            "monthly_contribution",
            "risk_tolerance",
        ]
        widgets = {
            "start_date": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
            "target_date": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        }

HoldingFormSet = inlineformset_factory(
    Portfolio,
    Holding,
    fields=["ticker", "weight"],
    labels={"weight": "Weight (%)"},
    widgets={
        "ticker": forms.TextInput(attrs = {"list": "holding-tickers", "placeholder": "e.g. VOO"}),
        "weight": forms.NumberInput(attrs = {"placeholder": "e.g. 60.00"}),
    },
    extra = 1,
    can_delete = False,
)


class PortfolioDeleteForm(forms.ModelForm):
    confirm = forms.BooleanField(required = True)

    class Meta:
        model = Portfolio
        fields = [

        ]

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = [
            'text',
        ]