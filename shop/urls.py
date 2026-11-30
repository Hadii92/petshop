from django.urls import path
from rest_framework.routers import DefaultRouter

from shop.views import ProductViewSet, OrderViewSet, AssistantView

router = DefaultRouter()
router.register(r'products',ProductViewSet)
router.register(r"orders",OrderViewSet)
urlpatterns = router.urls + [path('assistant/',AssistantView.as_view())]
