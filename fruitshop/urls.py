
from django.contrib import admin
from django.urls import path
from store.views import *




urlpatterns = [
    path('admin/', admin.site.urls),
    path('',main,name="main"),
    path('ffff/',fark,name="fark"),
    path('gal/',mam,name="help"),
]
