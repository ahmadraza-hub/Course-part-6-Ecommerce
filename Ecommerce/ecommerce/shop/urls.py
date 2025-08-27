from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('product/<int:pk>/', views.product_detail, name="product_detail"),
    path('cart/', views.cart_view, name="cart"),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name="add_to_cart"),
    path('checkout/', views.checkout, name="checkout"),
    path('order_success/<int:order_id>/', views.order_success, name="order_success"),
    path("remove-from-cart/<int:pk>/", views.remove_from_cart, name="remove_from_cart"),

]
