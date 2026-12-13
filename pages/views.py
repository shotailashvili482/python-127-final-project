from django.shortcuts import render
from portfolios.models import Portfolio, Category, get_liked_portfolio_ids
from django.db.models import Q

#Final version so far
def home_view(request):
    portfolios = Portfolio.objects.order_by('-created_at')
    categories = Category.objects.all()

    q = request.GET.get('q', '').strip()
    selected_categories = request.GET.getlist('category')
    selected_risks = []
    for risk in request.GET.getlist('risk'):
        if risk in ['1', '2', '3', '4', '5']:
            selected_risks.append(risk)

    if q:
        portfolios = portfolios.filter(
            Q(title__icontains = q) |
            Q(holdings__ticker__iexact = q) |
            Q(category__name__icontains = q)
        ).distinct()

    if selected_categories:
        portfolios = portfolios.filter(
            category__name__in = selected_categories
        )

    if selected_risks:
        portfolios = portfolios.filter(
            risk_tolerance__in = selected_risks
        )

    return render (
        request,
        'home.html',
        {
            'portfolios': portfolios,
            'liked_ids': get_liked_portfolio_ids(request.user),
            'categories': categories,
            'q': q,
            'selected_categories': selected_categories,
            'selected_risks': selected_risks,
        }
    )



#final version
def about_view(request):
    return render(request, 'about.html')



#final version
def news_view(request):
    return render(request, 'news.html')




