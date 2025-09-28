
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('seller_dashboard/', views.seller_dashboard, name='seller_dashboard'),
    path('making_list/', views.making_list, name='making_list'),
    path('delete_book/<str:book_id>/', views.delete_book, name='delete_book'),
    path('mark_as_sold/<str:book_id>/', views.mark_as_sold, name='mark_as_sold'),
    path('edit_book/<int:book_id>/', views.edit_book, name='edit_book'),
    path('book_image/<str:book_id>/', views.book_image, name='book_image'), 
]
