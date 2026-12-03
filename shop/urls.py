from django.urls import path, include
from shop import views
from .admin import shop_admin_site
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, ProductsByCategoryView

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')

urlpatterns = [
    # path('', views.index),
    # path('shop-admin/', shop_admin_site.urls),
    path('', include(router.urls)),
path('category/<int:category_id>/', ProductsByCategoryView.as_view(), name='products-by-category'),

]