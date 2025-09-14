from  rest_framework import serializers
from .models import (UserProfile, Category, SubCategory,
                     Product, ProductImage, Comment, Cart, CartItem)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class ProductImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']


class ProductCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['user', 'text', 'stars', 'created_date']



class ProductUserNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user']



class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_image', 'category_name']


class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id', 'sub_category_name']


class SubCategoryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['sub_category_name']


class ProductListSerializer(serializers.ModelSerializer):
    avg_rating = serializers.ModelSerializer()
    count_people = serializers.ModelSerializer()
    images = ProductImagesSerializer(read_only=True, many=True)

    class Meta:
        model = Product
        fields = ['id', 'images', 'product_name', 'price', 'product_type', 'avg_rating',
                  'count_people']

    def avg_rating(self, obj):
        return obj.avg_rating()

    def count_people(self, obj):
        return obj.count_people()


class SubCategoryDetailSerializer(serializers.ModelSerializer):
    products = ProductListSerializer(many=True, read_only=True)

    class Meta:
        model = SubCategory
        fields = ['sub_category_name', 'products']



class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_categories = SubCategoryListSerializer(read_only=True, many=True)


    class Meta:
        model = Category
        fields = ['category_name', 'sub_categories']

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'




class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'




class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'


class ProductDetailSerializer(serializers.ModelSerializer):
    sub_category = SubCategoryNameSerializer()
    images = ProductImageSerializer(read_only=True, many=True)
    comments = ProductCommentSerializer(read_only=True, many=True)
    user_name = ProductUserNameSerializer(read_only=True, many=True)

    class Meta:
        model = Product
        fields = ['product_name', 'sub_category', 'price', 'video',
                  'article_number', 'product_type', 'description',
                  'images', 'comments', 'user_name']
