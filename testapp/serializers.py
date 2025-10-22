from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, VendorProfile, Product, CartItem, ShoppingCart, Order, OrderItem, Review, Address

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password', 'is_staff')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        instance = self.Meta.model(**validated_data)
        if password is not None:
            instance.set_password(password)
        instance.save()
        return instance

class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = UserProfile
        fields = ('id', 'user', 'billing_info', 'shipping_info')

class VendorProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = VendorProfile
        fields = ('id', 'user', 'vendor_name')

class ProductSerializer(serializers.ModelSerializer):
    vendor = serializers.PrimaryKeyRelatedField(queryset=User.objects.filter(is_staff=True), write_only=True) # Limit to staff users
    class Meta:
        model = Product
        fields = ('id', 'name', 'description', 'price', 'stock_level', 'images', 'vendor')

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), write_only=True, source='product') # Added to accept product ID on create

    class Meta:
        model = CartItem
        fields = ('id', 'product', 'quantity', 'price_at_time_of_adding', 'product_id')

class ShoppingCartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    user = UserSerializer(read_only=True)

    class Meta:
        model = ShoppingCart
        fields = ('id', 'user', 'items', 'discount_code')

class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ('id', 'street', 'city', 'state', 'zip_code', 'country')

class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), write_only=True, source='product')

    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'quantity', 'price_at_time_of_order', 'product_id')

class OrderSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    billing_address = AddressSerializer()
    shipping_address = AddressSerializer()
    order_items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ('id', 'user', 'order_date', 'status', 'total_amount', 'billing_address', 'shipping_address', 'payment_details', 'discount_code_applied', 'order_items')
        read_only_fields = ('user', 'order_date', 'total_amount')

    def create(self, validated_data):
        billing_address_data = validated_data.pop('billing_address')
        shipping_address_data = validated_data.pop('shipping_address')

        billing_address = Address.objects.create(**billing_address_data)
        shipping_address = Address.objects.create(**shipping_address_data)

        order = Order.objects.create(billing_address=billing_address, shipping_address=shipping_address, user=self.context['request'].user, **validated_data)

        return order

class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Review
        fields = ('id', 'product', 'user', 'rating', 'comment', 'review_date', 'status')
        read_only_fields = ('user', 'review_date')