from rest_framework import serializers
from uzbektube.models import Category, VideoContent, Comment

# Класс Сериализации для Категорий
# class CategoryListSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Category
#         fields = ('id', 'title')

# Создание своего Сериалайзера
# class CategoriesSerializer(serializers.Serializer):
#     title = serializers.CharField()
#
#     # Метод Что бы Сериалайзер умел создавть и получать Пост запрос
#     def create(self, validated_data):
#         return Category.objects.create(**validated_data)
#
#
#
# class ContentListSerializer(serializers.Serializer):
#     title = serializers.CharField()
#     image = serializers.ImageField()
#     author = serializers.CharField()
#     category_id = serializers.IntegerField()
#     category = serializers.SlugRelatedField('title', read_only=True)
#     count_views = serializers.IntegerField()
#
# # Сериалайзер что бы видеть все комментарии (сериализовать для просмотра)
# class CommentListSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     text = serializers.CharField()
#     user_id = serializers.IntegerField()
#     user = serializers.SlugRelatedField('username', read_only=True)
#     created_at = serializers.DateTimeField()
#
#
# class ContentDetailSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     title = serializers.CharField()
#     content = serializers.CharField()
#     image = serializers.ImageField()
#     video = serializers.FileField()
#     author = serializers.CharField()
#     category_id = serializers.IntegerField()
#     category = serializers.SlugRelatedField('title', read_only=True)
#     count_views = serializers.IntegerField()
#     created_ad = serializers.DateTimeField()
#     comments = CommentListSerializer(many=True)
#
#
# class CommentCreateSerializer(serializers.Serializer):
#     text = serializers.CharField()
#     user_id = serializers.IntegerField()
#     content_id = serializers.IntegerField()
#
#     def create(self, validated_data):  # validated_data аргумент в который будим получать словарь на созданеи коммента
#         print(validated_data, '+++++++++++++++++++++++++++')
#         return Comment.objects.create(**validated_data)
#
#     #          стар.коммент,   новый коммент
#     def update(self, instance, validated_data):  # Метод для изменения коммента
#         print(instance, '====================')
#         print(validated_data, '++++++++++++++++++++++++++')
#         instance.text = validated_data.get('text', instance.text)
#         instance.user_id = validated_data.get('user_id', instance.user_id)
#         instance.content_id = validated_data.get('content_id', instance.content_id)
#         instance.save()
#         return instance

# ------------- Сериалайзеры на основе класса ModelSerializer -------------

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'title')





class ContentsListSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField('title', read_only=True)
    count_views = serializers.IntegerField()

    class Meta:
        model = VideoContent
        fields = ('title', 'image', 'author', 'category_id', 'category', 'count_views')


# Сериалайзер фильтрации
class FilterCommentSerializer(serializers.ListSerializer):

    def to_representation(self, data):
        data = data.filter(parent=None)
        return super().to_representation(data)

# Сериалайзер для получения дочерних элементов
class RecursiveSerializer(serializers.Serializer):
    # Метод преназначения вывода данных
    def to_representation(self, instance):
        serializer = self.parent.parent.__class__(instance, context=self.context)
        return serializer.data


class CommentListSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField('username', read_only=True)
    children = RecursiveSerializer(many=True)

    class Meta:
        list_serializer_class = FilterCommentSerializer
        model = Comment
        fields = ('id', 'text', 'user_id', 'user', 'created_at', 'parent', 'children')

class ContentDetailSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField('title', read_only=True)
    count_views = serializers.IntegerField()
    comments = CommentListSerializer(many=True)

    class Meta:
        model = VideoContent
        fields = ('title', 'content', 'image', 'video', 'author', 'category_id',
                  'category', 'count_views', 'created_ad', 'comments')


class ContentCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = VideoContent
        fields = ('title', 'content', 'image', 'video', 'category', 'author')



class CommentCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Comment
        fields = '__all__'

