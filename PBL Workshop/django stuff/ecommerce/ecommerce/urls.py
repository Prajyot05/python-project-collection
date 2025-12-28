from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', views.hello),
    path('home/', views.home),
    path('cart/', include('apps.cart.urls')),
    path('addProduct/', include('apps.home.urls'))
]