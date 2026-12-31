from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='product_page'),
    path('<int:num>', views.index_2, name='product_page_dynamic'),
]