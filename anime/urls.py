from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('anime/',views.ListAnimeView.as_view(), name='list-anime'),
    path('anime/<int:pk>/detail/',views.anime_detail, name='detail-anime'),
    path('anime/create/',views.CreateAnimeView.as_view(), name='create-anime'),
    path('anime/<int:pk>/delete/',views.DeleteAnimeView.as_view(), name='delete-anime'),
    path('anime/<int:pk>/update/',views.UpdateAnimeView.as_view(), name='update-anime'),
    path('<int:pk>/', views.anime_detail, name='anime_detail'),
    path('review/create/', views.review_create, name='review_create'),
    path('review/<int:pk>/delete/', views.review_delete, name='review_delete'),
    path('recommend/', views.recommend, name='recommend'),
]