from django.contrib import admin
from django.urls import path
from foodapp import views

urlpatterns = [
    path('', views.interface),
    path('interface/',views.interface,name='interface'),
    path('signup/',views.signup,name='signup'),
    path('login', views.login_v, name='login'),
    path('logout', views.logout_v, name='logout'),
    path('menu',views.menu,name='menu'),
    path('dscounts',views.discounts,name='discounts'),
    path('cart/increase/<int:id>/', views.increase_quantity, name='cart-increase'),
    path('cart/decrease/<int:id>/', views.decrease_quantity, name='cart-decrease'),
    path('delete/<int:id>/',views.delete,name='delete'),
    path('menu/category/<int:id>/', views.menu_section, name='category')
]
