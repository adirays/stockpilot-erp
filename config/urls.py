from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.core.urls')),
    path('api/admin/', include('apps.core.urls')),
    path('api/inventory/', include('apps.inventory.urls')),
    path('api/purchase/', include('apps.purchase.urls')),
    path('api/sales/', include('apps.sales.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
    path('api/', include('apps.reports.urls')),
    path('api/ai-analytics/', include('apps.ai_analytics.urls')),
]