from django.urls import path
from . import views

urlpatterns = [
    path('addProduct/', views.addProduct, name='addProduct'),
    path('saveProduct/', views.saveProduct, name='saveProduct'),
    path('viewProducts/', views.viewProducts, name='viewProducts')
]