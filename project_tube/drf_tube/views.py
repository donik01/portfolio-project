from django.shortcuts import render
from rest_framework import status
from rest_framework.generics import get_object_or_404

from uzbektube.models import *
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import CategoryListSerializer, ContentsListSerializer, ContentDetailSerializer, \
    ContentCreateSerializer, CommentCreateSerializer
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveAPIView, CreateAPIView, RetrieveUpdateDestroyAPIView

# Create your views here.

# @api_view(['GET', 'POST'])
# def category_list_view(request):
#     categories = Category.objects.all()
#     serializer = CategoriesSerializer(categories, many=True)
#
#     if request.method == 'POST':
#         serializer = CategoriesSerializer(data=request.data)
#         serializer.is_valid()
#         serializer.save()
#
#     return Response(serializer.data)
#
#
# @api_view()
# def content_list_view(request):
#     contents = VideoContent.objects.all().annotate(
#         count_views=models.Count(models.F('views'))
#     ).order_by('-created_ad')
#     serializer = ContentListSerializer(contents, many=True)
#     return Response(serializer.data)
#
# @api_view()
# def content_by_category(request, pk):
#     contents = VideoContent.objects.filter(category=pk).annotate(
#         count_views=models.Count(models.F('views'))
#     ).order_by('-created_ad')
#     serializer = ContentListSerializer(contents, many=True)
#     return Response(serializer.data)
#
#
# @api_view(['GET', 'POST'])
# def content_detail(request, pk):
#     content = VideoContent.objects.annotate(
#         count_views=models.Count(models.F('views'))
#     ).get(pk=pk)
#
#     if request.method == 'POST' and request.user.is_authenticated:
#         data = request.data
#         data['user_id'] = request.user.id
#         data['content_id'] = content.id
#         serializer = CommentCreateSerializer(data=data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#
#     serializer = ContentDetailSerializer(content)
#     return Response(serializer.data)
#
#
#
# # Вьюшка отдельная и отдельная API дял добавления коммента
# @api_view(['POST'])
# def comment_create(request):
#     if request.user.is_authenticated:
#         if request.method == 'POST':
#             data = request.data
#             data['user_id'] = request.user.id
#             serializer = CommentCreateSerializer(data=data)
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#             return Response(serializer.data)
#     else:
#         return Response({'error': "No authentication"})
#
# @api_view(['GET', 'PUT', 'DELETE'])  # Вьюшка для Получения коммента и его Изменения и Удаления
# def comment_update_delete(request, pk):
#     if request.user.is_authenticated:
#         comment = get_object_or_404(Comment, pk=pk, user=request.user)  # Comment.objects.get(pk=pk)
#         if request.method == 'GET':
#             serializer = CommentCreateSerializer(comment)
#             return Response(serializer.data)
#         elif request.method == 'PUT':
#             serializer = CommentCreateSerializer(comment, data=request.data)
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
#         elif request.method == 'DELETE':
#             if not comment:
#                 return Response({'error': 'Comment not found'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
#
#             comment.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)

# ------------- Вьюшка на классе APIView --------------------

# class CategoryListView(APIView):
#
#     def get(self, request):
#         categories = Category.objects.all()
#         serializer = CategoryListSerializer(categories, many=True)
#         return Response(serializer.data)
#
# class ContentListView(APIView):
#
#     def get(self, request):
#         contents = VideoContent.objects.all().annotate(
#             count_views=models.Count(models.F('views'))
#         )
#         serializer = ContentsListSerializer(contents, many=True)
#         return Response(serializer.data)
#
#
# class ContentCategoryView(APIView):
#
#     def get(self, request, pk):
#         contents = VideoContent.objects.filter(category=pk).annotate(
#             count_views=models.Count(models.F('views'))
#         )
#         serializer = ContentsListSerializer(contents, many=True)
#         return Response(serializer.data)
#
#
# class ContentDetailView(APIView):
#     permission_classes = [IsAuthenticatedOrReadOnly]
#
#     def get(self, request, pk):
#         content = VideoContent.objects.annotate(
#             count_views=models.Count(models.F('views'))
#         ).get(pk=pk)
#         serializer = ContentDetailSerializer(content)
#         return Response(serializer.data)
#
#     def post(self, request, pk):
#         content = get_object_or_404(VideoContent, pk=pk)
#         data = request.data
#         data['user'] = request.user.id
#         data['content'] = content.id
#         serializer = CommentCreateSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         else:
#             return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)
#
#
#
# class NewContentVideoView(APIView):
#     permission_classes = [IsAuthenticated]
#
#     def post(self, request):
#         data = request.data
#         data['author'] = request.user.id
#         serializer = ContentCreateSerializer(data=data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)
#
#
#
# # Вьюшкка для добавления комментария
# class CommentCrearteView(APIView):
#
#     def post(self, request, pk):
#         content = get_object_or_404(VideoContent, pk=pk)
#         data = request.data
#         data['user'] = request.user.id
#         data['content'] = content.id
#         serializer = CommentCreateSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         else:
#             return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)


# Вьюшки по классу generics
class CategoryListApiView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer



class ContentListApiView(ListAPIView):
    serializer_class = ContentsListSerializer

    def get_queryset(self):
        contents = VideoContent.objects.all().annotate(
            count_views=models.Count(models.F('views'))
        )
        return contents

class ContentDetailApiView(RetrieveAPIView):
    serializer_class = ContentDetailSerializer

    def get_queryset(self):
        content = VideoContent.objects.annotate(
            count_views=models.Count(models.F('views'))
        )
        return content


class ContentCategoryListApiView(ListAPIView):
    serializer_class = ContentsListSerializer

    def get_queryset(self):
        contents = VideoContent.objects.filter(category=self.kwargs['pk']).annotate(
            count_views=models.Count(models.F('views'))
        )
        return contents


class CommentCreateApiView(CreateAPIView):
    serializer_class = CommentCreateSerializer
    permission_classes = [IsAuthenticated]


class CommentUpdateDestroyApiView(RetrieveUpdateDestroyAPIView):
    serializer_class = CommentCreateSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Comment

    def get_queryset(self):  # В методе сдеалли проверку на Авторство комментария
        comment = get_object_or_404(Comment, pk=self.kwargs['pk'])
        if comment.user == self.request.user:
            return super(CommentUpdateDestroyApiView, self).get_queryset()

















