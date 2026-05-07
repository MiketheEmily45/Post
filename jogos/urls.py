"""
URL configuration for jogos project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from jogo.views import jogo_view, new_jogo_view
from accounts.views import register_view, login_view, logout_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', jogo_view, name='home'),
    path('jogo/', jogo_view, name='jogo_list'),
    path('new_jogo', new_jogo_view, name='new_jogo'),
    path ('register/', register_view, name = 'register'),
    path ('login/', login_view, name = 'login') ,
    path ('logout/' , logout_view , name = 'logout') ,
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)