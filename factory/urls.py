from django.urls import path
from django.views.decorators.cache import cache_page

from factory.apps import FactoryConfig
from factory import views
from factory.views import (ProductListView, ProductCreateView, ProductDetailView, ProductUpdateView, ProductDeleteView)

app_name = FactoryConfig.name

urlpatterns = [
    path("", views.index, name='index'),
    path("contacts/", views.contacts, name='contacts'),

    path('product/', ProductListView.as_view(), name='products_list'),
    path('product/create/', ProductCreateView.as_view(), name='product_create'),
    path('product/<int:pk>', cache_page(60)(ProductDetailView.as_view()), name='product_detail'),
    path('product/<int:pk>/update/', ProductUpdateView.as_view(), name='product_update'),
    path('product/<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete'),
]
