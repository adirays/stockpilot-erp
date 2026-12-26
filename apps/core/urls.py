from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    CustomTokenObtainPairView,
    MeView,
    UserSignupAPIView,
    UserViewSet
)

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')  # ← This creates /users/ with POST

urlpatterns = [
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('me/', MeView.as_view(), name='me'),
    path('register/', UserSignupAPIView.as_view(), name='register'),
    path('', include(router.urls)),
]