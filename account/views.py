from django.db import transaction
from django.db.migrations import serializer
from django.shortcuts import get_object_or_404
from rest_framework import status, generics
from rest_framework.decorators import api_view
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ViewSet, ModelViewSet
# from django_filters.rest_framework import DjangoFilterBackend bu ishlashi uchun kerak pip install django-filter
from .serializers import ProductSerializer, OrderSerializer
from .models import Product, Order

# ModelViewSet
# ODDIY
# class ProductModelViewSet(ModelViewSet):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer


# QULAY USUL
# class ProductPagination(PageNumberPagination):
#     page_size = 10 defolt xolatada 10 ta chiqadi
#     page_size_query_param = 'page_size' frontchi page_size_query_param deb surasa 20 ta chiqadi  max 100 ta
#     max_page_size = 100 page_size_query_param shu bilan suraganda max 100 ta
#
# class ProductModelViewSet(ModelViewSet):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#     permission_classes = (IsAuthenticatedOrReadOnly, )
#     pagination_class = ProductPagination
#
#     filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
#     DRF query parametrlardan foydalangan holda filtering, search va ordering’ni shu yerda boshqaradi.
#     search_fields = ['title', 'description']
#     ordering_fields = ['price','created']
#     filterset_fields = ['category','is_active']
# SearchFilter — oddiy qidiruv mexanizmi.
# search_fields ro‘yxati qaysi fieldlarda qidiruv bo‘lishini bildiradi.
# masalan /api/products/?search=laptop
# 👉 name yoki description ichida "laptop" so‘zi bo‘lgan productlarni qaytaradi.
# Asosan full-text search emas, balki LIKE (icontains) qidiruv qiladi.

#OrderingFilter — tartiblash uchun ishlatiladi.
# Foydalanuvchi query param orqali ordering berishi mumkin:
# Masalan
# /api/products/?ordering=price
# /api/products/?ordering=-price
# /api/products/?ordering=created_at
# 👉 -price bo‘lsa → kamayish tartibida (desc).
# 👉 price bo‘lsa → o‘sish tartibida (asc).

# Bu advanced filtering uchun.
# filterset_fields ichida ko‘rsatilgan fieldlarga query param orqali filtr beriladi:
# Masalan
# /api/products/?category=3&is_active=True
# faqat category_id = 3 va is_active=True bo‘lgan productlar chiqadi.


# ViewSet
# ODDIY

# class ProductViewSet(ViewSet):
#
#     def list(self, request):
#         products = Product.objects.all()
#         serializer = ProductSerializer(products, many=True)
#         return Response(serializer.data)
#
#     def retrieve(self, request, pk=None):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializer(product)
#         return Response(serializer.data)
#
#     def create(self, request):
#         serializer = ProductSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def update(self, request, pk=None):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializer(product, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def destroy(self, request, pk=None):
#         product = get_object_or_404(Product, pk=pk)
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# QULAY USUL
# class ProductViewSet(ViewSet):
#     def get_queryset(self):
#         return Product.objects.all()
#
#     def list(self, request):
#         serializer = ProductSerializer(self.get_queryset(), many=True)
#         return Response(serializer.data)
#
#     def retrieve(self, request, pk=None):
#         product = get_object_or_404(self.get_queryset(), pk=pk)
#         serializer = ProductSerializer(product)
#         return Response(serializer.data)
#
#     def create(self, request):
#         serializer = ProductSerializer(data=request.data,context={'request': request})
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     def update(self, request, pk=None):
#         product = get_object_or_404(self.get_queryset(), pk=pk)
#         serializer = ProductSerializer(product, data=request.data, context={'request': request})
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)
#
#     def destroy(self, request, pk=None):
#         product = get_object_or_404(self.get_queryset(), pk=pk)
#         product.delete()
#         return Response({'detail': 'Product deleted successfully'}, status=status.HTTP_204_NO_CONTENT)

# APIView
# ODDIY
# class ProductListCreateAPIView(APIView):
#     def get(self, request):
#         products = Product.objects.all()
#         serializer = ProductSerializer(products, many=True)
#         return Response(serializer.data)
#
#     def post(self, request):
#         serializer = ProductSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
# class ProductDetailAPIView(APIView):
#     def get(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializer(product)
#         return Response(serializer.data)
#
#     def put(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         serializer = ProductSerializer(product, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, pk):
#         product = get_object_or_404(Product, pk=pk)
#         serializer.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# QULAY USUL
# class ProductBaseAPIView(APIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#
#     def get_object(self,pk):
#         return get_object_or_404(self.queryset, pk=pk)
#
#     def serialize(self, *args, **kwargs):
#         return self.serializer_class(*args, **kwargs)
#
# class ProductListCreateAPIView(ProductBaseAPIView):
#     def get(self,request):
#         products = self.request
#         serializer = self.serializer_class(products, many=True)
#         return Response(serializer.data)
#
#     def post(self,request):
#         serializer = self.serializer_class(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
# class ProductDetailAPIView(ProductBaseAPIView):
#     def get(self,request,pk):
#         product = self.get_object(pk)
#         serializer = self.serializer_class(product)
#         return Response(serializer.data)
#
#     def put(self,request,pk):
#         product = self.get_object(pk)
#         serializer = self.serializer_class(product, data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)
#
#     def delete(self,request,pk):
#         product = self.get_object(pk)
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# GENERICS DA
# HAMMASI ALOHIDA VA ODDIY
# class ProductListAPIView(generics.ListAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#
# class ProductDetailAPIView(generics.RetrieveAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#
# class ProductCreateAPIView(generics.CreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#
# class ProductUpdateAPIView(generics.UpdateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#
# class ProductDeleteAPIView(generics.DestroyAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer


# QULAY USUL
# class ProductListCreateAPIView(generics.ListCreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#
#
# class ProductRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer




# CREATE
@api_view(['POST'])
def product_create(request):
    try:
        with transaction.atomic():
            serializer = ProductSerializer(data=request.data,context={'request': request})
            serializer.is_valid(raise_exception=True)
            product = serializer.save()
            return Response({
                "success": True,
                "message": "Product created successfully",
                "data":ProductSerializer(product,context={'request': request}).data
            },
            status=status.HTTP_201_CREATED
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to create product",
            "data": str(e)
        },
        status=status.HTTP_400_BAD_REQUEST
        )


#   UPDATE
@api_view(['PUT','PATCH'])
def product_update(request, pk):
    try:
        with transaction.atomic():
            product = get_object_or_404(Product, pk=pk)
            serializer = ProductSerializer(
                product,
                data=request.data,
                partial=(request.method == 'PATCH'),
                context={'request': request}
            )
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({
                "success": True,
                "message": "Product updated successfully",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to update product",
            "data": str(e)

        })


# DELETE
@api_view(['DELETE'])
def product_delete(request, pk):
    try:
        with transaction.atomic():
            product = get_object_or_404(Product, pk=pk)
            product.delete()
            return Response({
                "success": True,
                "message": "Product deleted successfully",
            },
            status=status.HTTP_204_NO_CONTENT
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to delete product",
            "data": str(e)
        },
        status=status.HTTP_400_BAD_REQUEST
        )

# GET LIST
@api_view(['GET'])
def product_list(request):
    try:
        with transaction.atomic():
            products = Product.objects.all()
            serializer = ProductSerializer(products, many=True)
            return Response({
                "success": True,
                "message": "Product list successfully",
                "data": ProductSerializer(products, many=True).data

            },
            status=status.HTTP_200_OK
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to list products",
            "data": str(e)
        })


# DETAIL
@api_view(['GET'])
def product_detail(request, pk):
    try:
        with transaction.atomic():
            product = get_object_or_404(Product, pk=pk)
            serializer = ProductSerializer(product)
            return Response({
                "success": True,
                "message": "Product detail successfully",
                "data": ProductSerializer(product).data
            },
            status=status.HTTP_200_OK
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to list product",
            "data": str(e)
        })









# ORDER




# CREATE
@api_view(['POST'])
def order_create(request):
    try:
        with transaction.atomic():
            serializer = OrderSerializer(data=request.data,context={'request': request})
            serializer.is_valid(raise_exception=True)
            order = serializer.save()
            return Response({
                "success": True,
                "message": "Order created successfully",
                "data":OrderSerializer(order,context={'request': request}).data
            },
            status=status.HTTP_201_CREATED
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to create order",
            "data": str(e)
        },
        status=status.HTTP_400_BAD_REQUEST
        )



# UPDATE
@api_view(['PUT','PATCH'])
def order_update(request, pk):
    try:
        with transaction.atomic():
            order = get_object_or_404(Order, pk=pk)
            serializer = OrderSerializer(
                order,
                data=request.data,
                partial=(request.method == 'PATCH'),
                context={'request': request}

            )
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({
                "success": True,
                "message": "Order updated successfully",
                "data":OrderSerializer(order,context={'request': request}).data
            },
            status=status.HTTP_200_OK
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to update order",
            "data": str(e)
        },
        status=status.HTTP_400_BAD_REQUEST
        )



# DELETE
@api_view(['DELETE'])
def order_delete(request, pk):
    try:
        with transaction.atomic():
            order = get_object_or_404(Order, pk=pk)
            order.delete()
            return Response({
                "success": True,
                "message": "Order deleted successfully",
            },
            status=status.HTTP_204_NO_CONTENT
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to delete order",
            "data": str(e)
        },
        status=status.HTTP_400_BAD_REQUEST
        )






# GET LIST
@api_view(['GET'])
def order_list(request):
    try:
        with transaction.atomic():
            orders = Order.objects.all()
            serializer = OrderSerializer(orders, many=True)
            return Response({
                "success": True,
                "message": "Order list",
                "data":OrderSerializer(orders, many=True).data
            },
            status=status.HTTP_200_OK
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to list orders",
            "data": str(e)
        })


# DETAIL
@api_view(['GET'])
def order_detail(request, pk):
    try:
        with transaction.atomic():
            order = get_object_or_404(Order, pk=pk)
            serializer = OrderSerializer(order)
            return Response({
                "success": True,
                "message": "Order detail",
                "data":OrderSerializer(order).data
            },
            status=status.HTTP_200_OK
            )
    except Exception as e:
        return Response({
            "success": False,
            "message": "Failed to list orders",
            "data": str(e)
        })

# ModelViewSet
# class OrderModelViewSet(ModelViewSet):
#      queryset = Order.objects.all()
#      serializer_class = OrderSerializer


# ViewSet
# ODDIY

# class OrderViewSet(ViewSet):
#
#     def list(self, request):
#         order = Order.objects.all()
#         serializer = OrderSerializer(order, many=True)
#         return Response(serializer.data)
#
#     def retrieve(self, request, pk=None):
#         order = get_object_or_404(Order, pk=pk)
#         serializer = OrderSerializer(order)
#         return Response(serializer.data)
#
#     def create(self, request):
#         serializer = OrderSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def update(self, request, pk=None):
#         order = get_object_or_404(Product, pk=pk)
#         serializer = OrderSerializer(order, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def destroy(self, request, pk=None):
#         order = get_object_or_404(Product, pk=pk)
#         order.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

# QULAY USUL
# class ProductViewSet(ViewSet):
#     def get_queryset(self):
#         return Order.objects.all()
#
#     def list(self, request):
#         serializer = OrderSerializer(self.get_queryset(), many=True)
#         return Response(serializer.data)
#
#     def retrieve(self, request, pk=None):
#         order = get_object_or_404(self.get_queryset(), pk=pk)
#         serializer = OrderSerializer(order)
#         return Response(serializer.data)
#
#     def create(self, request):
#         serializer = OrderSerializer(data=request.data,context={'request': request})
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#
#     def update(self, request, pk=None):
#         order = get_object_or_404(self.get_queryset(), pk=pk)
#         serializer = OrderSerializer(order, data=request.data, context={'request': request})
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)
#
#     def destroy(self, request, pk=None):
#         order = get_object_or_404(self.get_queryset(), pk=pk)
#         order.delete()
#         return Response({'detail': 'order deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
