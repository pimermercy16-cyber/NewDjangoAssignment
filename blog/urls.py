from django.urls import path

from . import views


urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('category/<int:category_id>/', views.category_posts, name='category_posts'),
    path('add/', views.add_post, name='add_post'),
    path('edit/<int:post_id>/', views.edit_post, name='edit_post'),
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),
]