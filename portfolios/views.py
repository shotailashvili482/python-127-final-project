from django.shortcuts import render

def portfolio_details_view(request):
    return render(request, 'portfolio_details.html')

def post_portfolio_view(request):
    return render(request, 'portfolio_form.html')

def edit_portfolio_view(request):
    return render(request, 'portfolio_form.html')
