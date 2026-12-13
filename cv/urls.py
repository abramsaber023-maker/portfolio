from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    # path('con/', views.contact, name='con'),
    # path('c:linke', views.index, name='category_detail'),
]