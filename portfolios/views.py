from django.shortcuts import (
    render,
    get_object_or_404,
)
from .models import Portfolio



def portfolio_details_view(request, portfolio_id):
    portfolio = get_object_or_404(Portfolio, id = portfolio_id)
    return render (
        request,
        'portfolio_details.html',
        {
            'portfolio': portfolio
        }
    )


def post_portfolio_view(request):
    return render(request, 'portfolio_form.html')


def edit_portfolio_view(request):
    return render(request, 'portfolio_form.html')
