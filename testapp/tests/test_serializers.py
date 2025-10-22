from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import UserProfile, VendorProfile, Product, CartItem, ShoppingCart, Address, Order, OrderItem, Review
from testapp.serializers import UserSerializer, UserProfileSerializer, VendorProfileSerializer, ProductSerializer, CartItemSerializer, ShoppingCartSerializer, AddressSerializer, OrderSerializer, OrderItemSerializer, ReviewSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

        self.vendor = User.objects.create_user(
            username='vendoruser',
            email='vendor@example.com',
            password='testpass123',
            is_staff=True
        )
        self.product = Product.objects.create(
            name='Test Product',
            description='This is a test product',
            price=10.00,
            stock_level=100,
            vendor=self.vendor
        )

        self.address_data = {
            'street': '123 Test St',
            'city': 'Testville',
            'state': 'TS',
            'zip_code': '12345',
            'country': 'Testland'
        }
        self.address = Address.objects.create(**self.address_data)

    def test_user_serializer_valid_data(self):
        data = {'username': 'newuser', 'email': 'new@example.com', 'password': 'newpassword'}
        serializer = UserSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        user = serializer.save()
        self.assertEqual(user.username, 'newuser')
        self.assertTrue(user.check_password('newpassword'))

    def test_user_serializer_invalid_data(self):
        data = {'username': '', 'email': 'invalid-email', 'password': ''}
        serializer = UserSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('username', serializer.errors)
        self.assertIn('email', serializer.errors)
        self.assertIn('password', serializer.errors)

    def test_user_profile_serializer_valid_data(self):
        user_profile = UserProfile.objects.create(user=self.user, billing_info='Test billing', shipping_info='Test shipping')
        serializer = UserProfileSerializer(user_profile)
        self.assertEqual(serializer.data['billing_info'], 'Test billing')
        self.assertEqual(serializer.data['shipping_info'], 'Test shipping')

    def test_vendor_profile_serializer_valid_data(self):
        vendor_profile = VendorProfile.objects.create(user=self.user, vendor_name='Test Vendor')
        serializer = VendorProfileSerializer(vendor_profile)
        self.assertEqual(serializer.data['vendor_name'], 'Test Vendor')

    def test_product_serializer_valid_data(self):
        data = {'name': 'New Product', 'description': 'New description', 'price': 20.00, 'stock_level': 50, 'vendor': self.vendor.id}
        serializer = ProductSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        product = serializer.save()
        self.assertEqual(product.name, 'New Product')

    def test_product_serializer_invalid_data(self):
        data = {'name': '', 'description': '', 'price': -10.00, 'stock_level': -5, 'vendor': self.vendor.id}
        serializer = ProductSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)
        self.assertIn('description', serializer.errors)
        self.assertIn('price', serializer.errors)

    def test_cart_item_serializer_valid_data(self):
        data = {'product_id': self.product.id, 'quantity': 3, 'price_at_time_of_adding': 10.00}
        serializer = CartItemSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        cart_item = serializer.save()
        self.assertEqual(cart_item.quantity, 3)

    def test_cart_item_serializer_invalid_data(self):
        data = {'product_id': self.product.id, 'quantity': -1, 'price_at_time_of_adding': -10.00}
        serializer = CartItemSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('quantity', serializer.errors)

    def test_shopping_cart_serializer_valid_data(self):
        shopping_cart = ShoppingCart.objects.create(user=self.user)
        serializer = ShoppingCartSerializer(shopping_cart)
        self.assertEqual(serializer.data['user']['username'], 'testuser')

    def test_address_serializer_valid_data(self):
        serializer = AddressSerializer(data=self.address_data)
        self.assertTrue(serializer.is_valid())
        address = serializer.save()
        self.assertEqual(address.city, 'Testville')

    def test_order_item_serializer_valid_data(self):
        order = Order.objects.create(
            user=self.user,
            total_amount=20.00,
            billing_address=self.address,
            shipping_address=self.address,
            payment_details="Credit Card"
        )

        data = {'product_id': self.product.id, 'quantity': 2, 'price_at_time_of_order': 10.00}
        serializer = OrderItemSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        order_item = serializer.save()
        self.assertEqual(order_item.quantity, 2)

    def test_review_serializer_valid_data(self):
        data = {'product': self.product.id, 'rating': 4, 'comment': 'Good product'}
        serializer = ReviewSerializer(data=data, context={'request': None}) # Mock request is needed for user assignment which we skip in this test
        self.assertTrue(serializer.is_valid())
        review = serializer.save(user=self.user)  # User must be provided explicitly
        self.assertEqual(review.rating, 4)
        self.assertEqual(review.user.username, self.user.username)