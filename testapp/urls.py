from django.urls import path
from . import views
from rest_framework.authtoken import views as rest_framework_views

urlpatterns = [
    path('users/', views.UserCreate.as_view(), name='user-create'),
    path('users/<int:pk>/', views.UserDetail.as_view(), name='user-detail'),
    path('profiles/', views.UserProfileCreate.as_view(), name='profile-create'),
    path('profiles/<int:pk>/', views.UserProfileDetail.as_view(), name='profile-detail'),
    path('vendor-profiles/', views.VendorProfileCreate.as_view(), name='vendor-profile-create'),
    path('vendor-profiles/<int:pk>/', views.VendorProfileDetail.as_view(), name='vendor-profile-detail'),
    path('products/', views.ProductListCreate.as_view(), name='product-list-create'),
    path('products/<int:pk>/', views.ProductDetail.as_view(), name='product-detail'),
    path('cart-items/', views.CartItemListCreate.as_view(), name='cart-item-list-create'),
    path('cart-items/<int:pk>/', views.CartItemDetail.as_view(), name='cart-item-detail'),
    path('shopping-cart/', views.ShoppingCartCreate.as_view(), name='shopping-cart-create'),
    path('shopping-cart/<int:pk>/', views.ShoppingCartDetail.as_view(), name='shopping-cart-detail'),
    path('orders/', views.OrderListCreate.as_view(), name='order-list-create'),
    path('orders/<int:pk>/', views.OrderDetail.as_view(), name='order-detail'),
    path('reviews/', views.ReviewListCreate.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', views.ReviewDetail.as_view(), name='review-detail'),
    path('addresses/', views.AddressListCreate.as_view(), name='address-list-create'),
    path('addresses/<int:pk>/', views.AddressDetail.as_view(), name='address-detail'),

    path('manage-orders/', views.ManageOrderView.as_view(), name='manage-orders'),
    path('manage-reviews/', views.ManageReviewView.as_view(), name='manage-reviews'),
    path('manage-users/', views.ManageUserView.as_view(), name='manage-users'),

    path('api-token-auth/', rest_framework_views.obtain_auth_token) # Authentication
]