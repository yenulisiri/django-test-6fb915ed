from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import UserProfile, VendorProfile, Product, CartItem, ShoppingCart, Address, Order, OrderItem, Review
from decimal import Decimal

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

        self.product = Product.objects.create(
            name='Test Product',
            description='This is a test product',
            price=Decimal('10.00'),
            stock_level=100,
            vendor=self.user
        )

        self.address = Address.objects.create(
            street='123 Test St',
            city='Testville',
            state='TS',
            zip_code='12345',
            country='Testland'
        )

        self.order = Order.objects.create(
            user=self.user,
            total_amount=Decimal('20.00'),
            billing_address=self.address,
            shipping_address=self.address,
            payment_details='Test payment details'
        )
    
    def test_user_profile_creation(self):
        user_profile = UserProfile.objects.create(user=self.user)
        self.assertEqual(str(user_profile), 'testuser')
        self.assertEqual(user_profile.user.username, 'testuser')

    def test_vendor_profile_creation(self):
        vendor_profile = VendorProfile.objects.create(user=self.user, vendor_name='Test Vendor')
        self.assertEqual(str(vendor_profile), 'Test Vendor')
        self.assertEqual(vendor_profile.vendor_name, 'Test Vendor')
    
    def test_product_creation(self):
        self.assertEqual(str(self.product), 'Test Product')
        self.assertEqual(self.product.name, 'Test Product')

    def test_cart_item_creation(self):
        cart_item = CartItem.objects.create(product=self.product, quantity=2, price_at_time_of_adding=Decimal('10.00'))
        self.assertEqual(str(cart_item), '2 x Test Product')
        self.assertEqual(cart_item.quantity, 2)

    def test_shopping_cart_creation(self):
        shopping_cart = ShoppingCart.objects.create(user=self.user)
        self.assertEqual(str(shopping_cart), 'Cart for testuser')
        self.assertEqual(shopping_cart.user.username, 'testuser')
        self.assertEqual(shopping_cart.discount_code, None)

    def test_address_creation(self):
        self.assertEqual(str(self.address), '123 Test St, Testville, TS 12345, Testland')
        self.assertEqual(self.address.city, 'Testville')

    def test_order_creation(self):
        self.assertEqual(str(self.order), 'Order #1 for testuser')
        self.assertEqual(self.order.user.username, 'testuser')
        self.assertEqual(self.order.status, 'Pending')

    def test_order_item_creation(self):
        order_item = OrderItem.objects.create(order=self.order, product=self.product, quantity=1, price_at_time_of_order=Decimal('10.00'))
        self.assertEqual(str(order_item), '1 x Test Product in Order #1')
        self.assertEqual(order_item.quantity, 1)

    def test_review_creation(self):
        review = Review.objects.create(product=self.product, user=self.user, rating=5, comment='Great product!')
        self.assertEqual(str(review), 'Review for Test Product by testuser')
        self.assertEqual(review.rating, 5)
        self.assertEqual(review.status, 'Pending')
        self.assertEqual(review.comment, 'Great product!')

    def test_product_price_validation(self):
        with self.assertRaises(ValidationError):
            Product.objects.create(name='Invalid Product', description='Invalid', price=Decimal('-10.00'), stock_level=10, vendor=self.user).full_clean()

    def test_review_rating_validation(self):
        with self.assertRaises(ValidationError):
            Review.objects.create(product=self.product, user=self.user, rating=6, comment='Invalid rating').full_clean()