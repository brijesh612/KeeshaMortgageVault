"""
URL configuration for config project.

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
from django import views
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
import public_site
from public_site.views import home
from django.urls import path, include
from public_site.views import home, about, contact, mortgage_options, calculator, book_consultation

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home, name='home'),
    path('accounts/',include('accounts.urls')),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('accounts/', include('accounts.urls')),
    path('mortgage-options/', mortgage_options, name='mortgage_options'),
    path('calculator/', calculator, name='calculator'),
    path('book-consultation/', book_consultation, name='book_consultation'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)