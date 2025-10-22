from django.contrib import admin
from .models import UserProfile, VendorProfile, Product, CartItem, ShoppingCart, Order, OrderItem, Review, Address

admin.site.register(UserProfile)
admin.site.register(VendorProfile)
admin.site.register(Product)
admin.site.register(CartItem)
admin.site.register(ShoppingCart)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Review)
admin.site.register(Address)