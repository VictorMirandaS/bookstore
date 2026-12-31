from rest_framework import serializers

from product.models import Product
from product.serializers import ProductSerializer

from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)
    product_ids = serializers.PrimaryKeyRelatedField(
        source='products',
        queryset=Product.objects.all(),
        many=True,
        write_only=True,
        allow_empty=False,
    )
    total = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'user', 'products', 'product_ids', 'total', 'created_at']
        read_only_fields = ['created_at']

    def get_total(self, order):
        return str(sum(product.price for product in order.products.all()))
