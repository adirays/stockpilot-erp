from django.db import transaction
from django.db.models import F, Sum
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Category, Product, StockMovement
from .serializers import CategorySerializer, ProductSerializer, StockMovementSerializer

VALID_MOVEMENT_TYPES = {'IN', 'OUT', 'ADJ'}


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category').all().order_by('sku')
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_active']
    search_fields = ['sku', 'name', 'description']
    ordering_fields = ['sku', 'name', 'unit_price', 'current_stock', 'created_at']
    ordering = ['sku']

    @action(detail=False, methods=['get'])
    def stock_summary(self, request):
        active_products = Product.objects.filter(is_active=True)
        total_value = active_products.aggregate(
            total=Sum(F('current_stock') * F('unit_price'))
        )['total'] or 0
        low_stock_count = active_products.filter(current_stock__lte=F('reorder_level')).count()

        return Response({
            'total_products': active_products.count(),
            'total_stock_value': float(total_value),
            'low_stock_count': low_stock_count,
        })

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        low_stock_products = Product.objects.filter(
            current_stock__lte=F('reorder_level'),
            is_active=True,
        ).order_by('current_stock')

        page = self.paginate_queryset(low_stock_products)
        if page is not None:
            return self.get_paginated_response(self.get_serializer(page, many=True).data)
        return Response(self.get_serializer(low_stock_products, many=True).data)

    @action(detail=True, methods=['post'])
    def adjust_stock(self, request, pk=None):
        movement_type = request.data.get('movement_type')
        raw_quantity = request.data.get('quantity')

        if movement_type not in VALID_MOVEMENT_TYPES:
            return Response(
                {'error': f"movement_type must be one of {sorted(VALID_MOVEMENT_TYPES)}"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            quantity = int(raw_quantity)
            if quantity <= 0:
                raise ValueError
        except (TypeError, ValueError):
            return Response(
                {'error': 'quantity must be a positive integer'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        with transaction.atomic():
            product = Product.objects.select_for_update().get(pk=self.get_object().pk)
            if movement_type == 'OUT' and product.current_stock < quantity:
                return Response(
                    {'error': f'Insufficient stock. Current stock: {product.current_stock}'},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            StockMovement.objects.create(
                product=product,
                movement_type=movement_type,
                quantity=quantity,
                reference_document=request.data.get('reference_document', ''),
                notes=request.data.get('notes', ''),
                created_by=request.user,
            )

            if movement_type == 'IN':
                product.current_stock += quantity
            elif movement_type == 'OUT':
                product.current_stock -= quantity
            else:
                product.current_stock = quantity
            product.save(update_fields=['current_stock', 'updated_at'])

        return Response(self.get_serializer(product).data, status=status.HTTP_200_OK)


class StockMovementViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = StockMovement.objects.select_related('product', 'created_by').all().order_by('-created_at')
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['product', 'product__category', 'movement_type', 'created_by']
    search_fields = ['product__sku', 'product__name', 'reference_document', 'notes']
    ordering_fields = ['created_at', 'quantity']
    ordering = ['-created_at']
