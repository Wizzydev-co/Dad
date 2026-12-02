from django.urls import path
from . import views

urlpatterns = [
    path('', views.home , name = 'home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('categories/', views.categories, name='categories'),
    path('shop-parts/', views.shop_parts, name='shop_parts'),
    path('gallery/', views.gallery, name='gallery'),
]
