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
from .models import Like, Portfolio, get_liked_portfolio_ids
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
            'liked_ids': get_liked_portfolio_ids(request.user),
            'comments': portfolio.comment_set.order_by('-created_at'),
            'comment_form': form,
        }
    )


@login_required(login_url='login')
@require_POST
def like_portfolio_view(request, portfolio_id):
    portfolio = get_object_or_404(Portfolio, id=portfolio_id)
    action = request.POST.get('action')

    if action == 'like':
        Like.objects.get_or_create(author=request.user, portfolio=portfolio)
    elif action == 'unlike':
        Like.objects.filter(author=request.user, portfolio=portfolio).delete()

    if request.POST.get('from_feed'):
        return redirect('home')
    return redirect('portfolio_details', portfolio_id=portfolio.id)


@login_required(login_url = 'login')
def portfolio_form_view(request, portfolio_id=None):
    if portfolio_id is None:
        portfolio = Portfolio(author=request.user)
        page_title = 'Post Portfolio'
        button_text = 'Post Portfolio'
    else:
        portfolio = get_object_or_404(Portfolio, id=portfolio_id, author=request.user)
        page_title = 'Edit Portfolio'
        button_text = 'Save Changes'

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
            'page_title': page_title,
            'button_text': button_text,
        }
    )


@login_required(login_url = 'login')
def delete_portfolio_view(request, portfolio_id):
    portfolio = get_object_or_404(Portfolio, id = portfolio_id, author = request.user)

    if request.method == 'POST':
        form = PortfolioDeleteForm(request.POST, instance = portfolio)
        if form.is_valid():
            portfolio.delete()
            return redirect('home')
    else:
        form = PortfolioDeleteForm(instance = portfolio)

    return render(request, 'portfolio_delete.html', {'portfolio': portfolio, 'form': form})



