from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/',    admin.site.urls),
    path('',          include('analytics.urls')),
    path('',          lambda request: redirect('upload_csv'), name='home'),
]
