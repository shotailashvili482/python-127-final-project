from django.shortcuts import render
from portfolios.models import Portfolio




def home_view(request):
    portfolios = Portfolio.objects.order_by('-created_at')
    return render (
        request,
        'home.html',
        {
            'portfolios': portfolios
        }
    )


def about_view(request):
    return render(request, 'about.html')


def news_view(request):
    return render(request, 'news.html')




