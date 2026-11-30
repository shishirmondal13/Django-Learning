
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


def home(request):
    return render(request, 'base.html')


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('payments/', include('payments.urls')),
    path('administration/', include('administration.urls')),
]
