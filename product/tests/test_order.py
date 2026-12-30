from django.contrib.auth.models import User
from django.test import TestCase

from product.factories import ProductFactory
from product.serializers import OrderSerializer


class OrderSerializerTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='cliente')
        self.products = [ProductFactory(price='10.00'), ProductFactory(price='25.50')]
        self.data = {'user': self.user.id, 'product_ids': [p.id for p in self.products]}

    def create_order(self):
        serializer = OrderSerializer(data=self.data)
        self.assertTrue(serializer.is_valid(), serializer.errors)
        return serializer.save()

    def test_creates_order_with_products(self):
        order = self.create_order()
        self.assertEqual(order.user, self.user)
        self.assertCountEqual(order.products.all(), self.products)

    def test_returns_fields_products_and_total(self):
        data = OrderSerializer(self.create_order()).data
        self.assertEqual(set(data), {'id', 'user', 'products', 'total', 'created_at'})
        self.assertEqual(len(data['products']), 2)
        self.assertEqual(data['total'], '35.50')

    def test_requires_user_and_products(self):
        serializer = OrderSerializer(data={})
        self.assertFalse(serializer.is_valid())
        self.assertIn('user', serializer.errors)
        self.assertIn('product_ids', serializer.errors)

    def test_rejects_invalid_relations(self):
        for field, value in (('user', 999), ('product_ids', []), ('product_ids', [999])):
            with self.subTest(field=field, value=value):
                serializer = OrderSerializer(data={**self.data, field: value})
                self.assertFalse(serializer.is_valid())
                self.assertIn(field, serializer.errors)
