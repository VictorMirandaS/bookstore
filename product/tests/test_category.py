from django.test import TestCase

from product.models import Category
from product.serializers import CategorySerializer


class CategorySerializerTest(TestCase):
    def test_creates_category(self):
        serializer = CategorySerializer(data={'name': 'Livros', 'description': 'Impressos'})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertEqual(serializer.save().name, 'Livros')

    def test_requires_name(self):
        serializer = CategorySerializer(data={})
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)

    def test_rejects_duplicate_name(self):
        Category.objects.create(name='Livros')
        serializer = CategorySerializer(data={'name': 'Livros'})
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)

    def test_returns_expected_fields(self):
        category = Category.objects.create(name='Livros')
        self.assertEqual(set(CategorySerializer(category).data), {'id', 'name', 'description'})
