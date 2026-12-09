from django.shortcuts import render
from django.contrib.auth import login
from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
)
from django.shortcuts import (
    redirect,
    render,
)
from django.contrib.auth.decorators import login_required
from portfolios.models import Portfolio




def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(
        request,
        'register.html',
        {
            'form': form
        }
    )


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            login(request, form.get_user())

            return redirect('profile')
    else:
        form = AuthenticationForm(request)

    return render(
        request,
        'login.html',
        {
            'form': form
        }
    )


@login_required(login_url = 'login')
def profile_view(request):
    portfolios = Portfolio.objects.filter( author = request.user).order_by( 'created_at')
    return render (
        request,
        'profile.html',
        {
            'portfolios': portfolios
        }
    )
