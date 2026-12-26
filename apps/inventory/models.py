from django.db import models
from django.core.validators import MinValueValidator


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    sku = models.CharField(max_length=50, unique=True, db_index=True)
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    description = models.TextField(blank=True)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    current_stock = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    supplier = models.ForeignKey(
        'purchase.Supplier',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
        help_text="Preferred supplier for this product"
    )

    def check_stock_alert(self):
        """Check if stock is low and create notifications if needed."""
        if self.current_stock <= self.reorder_level and self.is_active:
            from apps.notifications.models import Notification
            from django.contrib.auth import get_user_model
            User = get_user_model()

            warehouse_users = User.objects.filter(role='warehouse')
            for user in warehouse_users:
                existing = Notification.objects.filter(
                    user=user,
                    type='stock_alert',
                    message__icontains=self.name,
                    is_read=False
                ).first()

                if not existing:
                    Notification.objects.create(
                        user=user,
                        type='stock_alert',
                        title=f'Low Stock Alert: {self.name}',
                        message=f'{self.name} is low on stock. Current: {self.current_stock}, Reorder at: {self.reorder_level}',
                        link=f'/products/{self.pk}/'
                    )

    def __str__(self):
        return f"{self.sku} - {self.name}"


class StockMovement(models.Model):
    MOVEMENT_TYPES = [
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
        ('ADJ', 'Adjustment'),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='movements')
    movement_type = models.CharField(max_length=3, choices=MOVEMENT_TYPES)
    quantity = models.PositiveIntegerField()
    reference_document = models.CharField(max_length=50, blank=True, help_text="PO Number or SO Number")
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey('core.User', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.sku} - {self.movement_type} ({self.quantity})"