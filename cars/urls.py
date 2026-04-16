from django.urls import path

from .views import BrandListCreateView,BrandDetailView,CarListCreateView,CarDetailView



urlpatterns = [
    path('brands/', BrandListCreateView.as_view(), name='brand_list_create'),
    path('brands/<int:id>/', BrandDetailView.as_view(), name='brand_detail'),
    path('cars/', CarListCreateView.as_view(), name='car_list_create'),
    path('cars/<int:id>/', CarDetailView.as_view(), name='car_detail'),
]
