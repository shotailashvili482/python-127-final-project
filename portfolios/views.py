from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import (
    render,
    get_object_or_404,
    redirect,
)
from .forms import (
    HoldingFormSet,
    PortfolioForm,
    PortfolioDeleteForm,
    CommentForm,
)
from .models import Holding, Portfolio
from django.views.decorators.http import require_POST




def portfolio_details_view(request, portfolio_id):
    portfolio = get_object_or_404(Portfolio, id = portfolio_id)

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')

        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit = False)
            comment.portfolio = portfolio
            comment.author = request.user
            comment.save()
            return redirect('portfolio_details', portfolio_id = portfolio.id)
    else:
        form = CommentForm()

    return render (
        request,
        'portfolio_details.html',
        {
            'portfolio': portfolio,
            'comments': portfolio.comment_set.order_by('-created_at'),
            'comment_form': form,
        }
    )






@login_required(login_url = 'login')
def post_portfolio_view(request):
    if request.method == 'POST':
        form = PortfolioForm(request.POST)
        holding_formset = HoldingFormSet(request.POST)
        portfolio_is_valid = form.is_valid()
        holdings_are_valid = holding_formset.is_valid()
        if portfolio_is_valid and holdings_are_valid:
            # Save the portfolio and its holdings together.
            with transaction.atomic():
                portfolio = form.save(commit=False)
                portfolio.author = request.user
                portfolio.save()
                holding_formset.instance = portfolio
                holding_formset.save()

            return redirect('portfolio_details', portfolio_id = portfolio.id)
    else:
        form = PortfolioForm()
        holding_formset = HoldingFormSet()

    return render (
        request,
        'portfolio_form.html',
        {
            'form': form,
            'holding_formset': holding_formset,
            'tickers': Holding.objects.order_by('ticker').values_list('ticker', flat = True).distinct(),
        }
    )




@login_required(login_url = 'login')
def edit_portfolio_view(request, portfolio_id):
    portfolio = get_object_or_404(Portfolio, id = portfolio_id, author = request.user)

    if request.method == 'POST':
        form = PortfolioForm(request.POST, instance = portfolio)
        holding_formset = HoldingFormSet(request.POST, instance = portfolio)
        portfolio_is_valid = form.is_valid()
        holdings_are_valid = holding_formset.is_valid()

        if portfolio_is_valid and holdings_are_valid:
            with transaction.atomic():
                form.save()
                holding_formset.save()

            return redirect('portfolio_details', portfolio_id=portfolio.id)
    else:
        form = PortfolioForm(instance = portfolio)
        holding_formset = HoldingFormSet(instance = portfolio)

    return render (
        request,
        'portfolio_form.html',
        {
            'form': form,
            'holding_formset': holding_formset,
            'tickers': Holding.objects.order_by('ticker').values_list('ticker', flat = True).distinct(),
            'page_title': 'Edit Portfolio',
            'button_text': 'Save Changes',
        }
    )





@login_required(login_url = 'login')
@require_POST
def delete_portfolio_view(request, portfolio_id):
    portfolio = get_object_or_404(Portfolio, id = portfolio_id, author = request.user)
    form = PortfolioDeleteForm(request.POST, instance = portfolio)

    if form.is_valid():
        portfolio.delete()
        return redirect('home')

    return redirect('portfolio_details', portfolio_id = portfolio.id)



