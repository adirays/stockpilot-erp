from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Category, Product, StockMovement

User = get_user_model()


class InventoryAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='wh1', password='StrongPassword123!', role='warehouse')
        self.category = Category.objects.create(name='Hardware')
        self.product = Product.objects.create(
            sku='SKU-001',
            name='Steel Bolt',
            category=self.category,
            unit_price=Decimal('10.00'),
            current_stock=5,
            reorder_level=10,
        )

    def test_categories_and_products_require_auth(self):
        self.assertEqual(self.client.get('/api/inventory/categories/').status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(self.client.get('/api/inventory/products/').status_code, status.HTTP_401_UNAUTHORIZED)

    def test_stock_summary_and_low_stock_live_on_products(self):
        self.client.force_authenticate(self.user)
        summary = self.client.get('/api/inventory/products/stock_summary/')
        self.assertEqual(summary.status_code, status.HTTP_200_OK)
        self.assertEqual(summary.data['total_products'], 1)
        self.assertEqual(summary.data['low_stock_count'], 1)
        self.assertEqual(summary.data['total_stock_value'], 50.0)

        low = self.client.get('/api/inventory/products/low_stock/')
        self.assertEqual(low.status_code, status.HTTP_200_OK)
        self.assertEqual(len(low.data), 1)
        self.assertEqual(low.data[0]['sku'], 'SKU-001')

    def test_adjust_stock_in_out_and_invalid_type(self):
        self.client.force_authenticate(self.user)

        res_in = self.client.post(
            f'/api/inventory/products/{self.product.id}/adjust_stock/',
            {'movement_type': 'IN', 'quantity': 7, 'reference_document': 'ADJ-1'},
            format='json',
        )
        self.assertEqual(res_in.status_code, status.HTTP_200_OK)
        self.assertEqual(res_in.data['current_stock'], 12)

        res_bad = self.client.post(
            f'/api/inventory/products/{self.product.id}/adjust_stock/',
            {'movement_type': 'BOGUS', 'quantity': 3},
            format='json',
        )
        self.assertEqual(res_bad.status_code, status.HTTP_400_BAD_REQUEST)

        res_over = self.client.post(
            f'/api/inventory/products/{self.product.id}/adjust_stock/',
            {'movement_type': 'OUT', 'quantity': 999},
            format='json',
        )
        self.assertEqual(res_over.status_code, status.HTTP_400_BAD_REQUEST)

        self.product.refresh_from_db()
        self.assertEqual(self.product.current_stock, 12)
        self.assertEqual(StockMovement.objects.filter(product=self.product).count(), 1)
