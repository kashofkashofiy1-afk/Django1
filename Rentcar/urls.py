from django.urls import path
from .views import (
    UyListView, TaomListView,
    UyView, UyCreateView, UyUpdateView, UyDeleteView,
    TaomView, TaomCreateView, TaomUpdateView, TaomDeleteView
)



urlpatterns = [
    path('uylar/', UyListView.as_view(), name='uylar_list'),
    path('taomlar/', TaomListView.as_view(), name='taomlar_list'),

    path('uy/<int:pk>/', UyView.as_view(), name='uy_detail'),
    path('taom/<int:pk>/', TaomView.as_view(), name='taom_detail'),

    path('uy/yangi/', UyCreateView.as_view(), name='uy_create'),
    path('taom/yangi/', TaomCreateView.as_view(), name='taom_create'),

    path('uy/tahrirlash/<int:pk>/', UyUpdateView.as_view(), name='uy_update'),
    path('taom/tahrirlash/<int:pk>/', TaomUpdateView.as_view(), name='taom_update'),

    path('uy/ochirish/<int:pk>/', UyDeleteView.as_view(), name='uy_delete'),
    path('taom/ochirish/<int:pk>/', TaomDeleteView.as_view(), name='taom_delete'),
    path('', UyListView.as_view(), name='home')
]
