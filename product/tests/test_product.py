from django.test import TestCase

from product.factories import ProductFactory
from product.models import Category
from product.serializers import ProductSerializer


class ProductSerializerTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Livros')
        self.data = {
            'name': 'Livro Python',
            'description': 'Um livro sobre Python',
            'price': '49.90',
            'stock': 10,
            'category_ids': [self.category.id],
        }

    def test_creates_product_with_category(self):
        serializer = ProductSerializer(data=self.data)
        self.assertTrue(serializer.is_valid(), serializer.errors)
        product = serializer.save()
        self.assertEqual(list(product.categories.all()), [self.category])

    def test_returns_expected_fields(self):
        data = ProductSerializer(ProductFactory()).data
        self.assertEqual(
            set(data),
            {'id', 'name', 'description', 'price', 'stock', 'categories'},
        )

    def test_represents_category(self):
        product = ProductFactory()
        product.categories.add(self.category)
        data = ProductSerializer(product).data
        self.assertEqual(data['categories'][0]['name'], 'Livros')

    def test_requires_fields(self):
        serializer = ProductSerializer(data={})
        self.assertFalse(serializer.is_valid())
        for field in ('name', 'description', 'price'):
            self.assertIn(field, serializer.errors)

    def test_rejects_invalid_values(self):
        for field, value in (('price', '0.00'), ('stock', -1), ('category_ids', [999])):
            with self.subTest(field=field):
                serializer = ProductSerializer(data={**self.data, field: value})
                self.assertFalse(serializer.is_valid())
                self.assertIn(field, serializer.errors)
