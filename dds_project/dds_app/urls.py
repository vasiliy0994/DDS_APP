from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Главная
    path('transaction/new/', views.transaction_create_edit, name='transaction_new'),
    path('transaction/<int:pk>/edit/', views.transaction_create_edit, name='transaction_edit'),
    path('transaction/<int:pk>/delete/', views.transaction_delete, name='transaction_delete'),
    path('api/subcategories/', views.get_subcategories, name='get_subcategories'),
    path('api/categories/', views.get_categories, name='get_categories'),
]
