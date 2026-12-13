"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from portfolios.views import (
    portfolio_details_view,
    like_portfolio_view,
    portfolio_form_view,
    delete_portfolio_view,
)
from users.views import (
    register_view,
    login_view,
    profile_view,

)
from pages.views import (
    home_view,
    about_view,
    news_view,
)
from django.contrib.auth.views import LogoutView

urlpatterns = [

    path('admin/', admin.site.urls),
    path('', home_view, name = 'home'),
    path('about/', about_view, name = 'about'),
    path('news/', news_view, name =  'news'),

    path('register/', register_view, name = 'register'),
    path('login/', login_view, name = 'login'),
    path('profile/', profile_view, name =  'profile'),
    path( 'logout/', LogoutView.as_view(next_page =  'home'), name = 'logout'), # to be sent to home page after loging out

    path('portfolios/<int:portfolio_id>/', portfolio_details_view, name = 'portfolio_details'),
    path('portfolios/<int:portfolio_id>/like/', like_portfolio_view, name='like_portfolio'),
    path('post_portfolio/', portfolio_form_view, name = 'post_portfolio'),
    path('portfolios/<int:portfolio_id>/edit/', portfolio_form_view, name = 'edit_portfolio'),
    path("portfolios/<int:portfolio_id>/delete/", delete_portfolio_view, name = "delete_portfolio"),

]
