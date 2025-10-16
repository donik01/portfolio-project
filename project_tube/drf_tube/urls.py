from django.urls import path
from .views import *

urlpatterns = [
    # path('api/v1/categories/', category_list_view),
    # path('api/v1/contents/', content_list_view),
    # path('api/v1/contents/<int:pk>/', content_by_category),
    # path('api/v1/content/<int:pk>/', content_detail),
    # path('api/v1/comment_create/', comment_create),
    # path('api/v1/comment_update_del/<int:pk>/', comment_update_delete),

    # ------- пути для вьюшек на классе APIView -----------
    # path('api/v1/categories/', CategoryListView.as_view()),
    # path('api/v1/contents/', ContentListView.as_view()),
    # path('api/v1/contents/<int:pk>/', ContentCategoryView.as_view()),
    # path('api/v1/content/<int:pk>/', ContentDetailView.as_view()),
    # path('api/v1/content_create/', NewContentVideoView.as_view()),
    # path('api/v1/comment_create/<int:pk>/', CommentCrearteView.as_view()),

    # ------- пути для вьюшек на классах generics -----------
    path('api/v1/categories/', CategoryListApiView.as_view()),
    path('api/v1/contents/', ContentListApiView.as_view()),
    path('api/v1/content/<int:pk>/', ContentDetailApiView.as_view()),
    path('api/v1/contents/<int:pk>/', ContentCategoryListApiView.as_view()),
    path('api/v1/comment_create/', CommentCreateApiView.as_view()),
    path('api/v1/comment_update_del/<int:pk>/', CommentUpdateDestroyApiView.as_view()),
]
