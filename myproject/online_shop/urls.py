from .serializers import CategoryDetailSerializer
from .views import (CategoryListAPIView, CategoryDetailAPIView,
                    SubCategoryListAPIView, SubCategoryDetailAPIView,
                    ProductListAPIView, ProductImageViewSet,
                    CartViewSet, CommentViewSet, CartItemViewSet, ProductDetailAPIView, UserProfileViewSet)
from django.urls import path, include
from rest_framework.routers import SimpleRouter
router =SimpleRouter()
router.register(r'users', UserProfileViewSet, basename='user_names')
router.register(r'product_images', ProductImageViewSet, basename='product_images')
router.register(r'carties', CartViewSet, basename='cart_list')
router.register(r'cart_items', CartItemViewSet, basename='carties')
router.register(r'comments', CommentViewSet, basename='comment_list')

urlpatterns = [
    path('', include(router.urls)),
    path('categories/', CategoryListAPIView.as_view(), name='category_list'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('subcategories/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategories/<int:pk>/', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('products/', ProductListAPIView.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product'),
    path('accounts/', include('allauth.urls'))

]