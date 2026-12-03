from django.shortcuts import render
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from .models import Product
from .serializers import ProductListSerializer, ProductDetailSerializer
# def index(request):
#     return render(request, 'shop/index.html')


class ProductsByCategoryView(APIView):
    def get(self, request, category_id):
        products = Product.objects.filter(category_id=category_id)
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data)

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]


    filterset_fields = {
        'price': ['gte', 'lte'],  # Диапазон цен: ?price_gte=100&price_lte=500
        'stock': ['exact'],  # Наличие: ?stock__gt=0
    }


    def get_serializer_class(self):
        if self.action == 'list':
            return ProductListSerializer
        return ProductDetailSerializer


    @action(detail=False, methods=['get'])
    def popular(self, request):
        # Логика "популярности": например, топ-5 по наличию или цене
        # Здесь пример: товары с остатком > 10, отсортированные по убыванию цены
        popular_products = self.queryset.filter(stock__gt=10).order_by('-price')[:5]

        serializer = self.get_serializer(popular_products, many=True)
        return Response(serializer.data)