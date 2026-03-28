from django.urls import path
from .import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add/', views.add_book, name='add_book'),
    path('book_details/<int:id>', views.book_detail, name="book_detail"),
    path('edit/<int:id>/', views.edit_book, name='edit_book'),
    path('delete/<int:id>/', views.delete_book, name='delete_book'),


    path('scrape/', views.scrape_view, name='scrape'),
]