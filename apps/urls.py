from django.urls import path
from .views import (
    CategoryListCreateView,
    MedicineListCreateView,
    MedicineDetailView,
    SupplierListCreateView
)

urlpatterns = [
    path('api/v1/category', CategoryListCreateView.as_view(), name='category-list-create'),

    path('api/v1/medicine', MedicineListCreateView.as_view(), name='medicine-list-create'),
    path('api/v1/medicine/<int:pk>', MedicineDetailView.as_view(), name='medicine-detail'),

    path('api/v1/supplier', SupplierListCreateView.as_view(), name='supplier-list-create'),
]