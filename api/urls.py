from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from api.views import HealthCheckAPIView

app_name = 'api'

urlpatterns = [
    path('health/', HealthCheckAPIView.as_view(), name='health-check'),
    path('auth/token/', TokenObtainPairView.as_view(), name='token-obtain-pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
]