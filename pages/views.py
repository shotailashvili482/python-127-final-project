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

#final version
def about_view(request):
    return render(request, 'about.html')

#final version
def news_view(request):
    return render(request, 'news.html')




