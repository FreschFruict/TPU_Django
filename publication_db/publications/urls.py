from django.urls import path
from . import views

urlpatterns = [
    path('', views.publication_list, name='publication_list'),
    path('publication/<int:pk>/', views.publication_detail, name='publication_detail'),
    path('publication/create/', views.publication_create, name='publication_create'),
    path('publication/<int:pk>/edit/', views.publication_edit, name='publication_edit'),
    path('publication/<int:pk>/delete/', views.publication_delete, name='publication_delete'),
]