from django.urls import path
from . import views

urlpatterns = [
    path('dokumen', views.daftar_dokumen, name='daftar_dokumen'),
    path('upload/', views.upload_dokumen, name='upload_dokumen'),
    path('test/', views.test_view, name='test'),
    
    path('edit/<int:pk>/', views.edit_dokumen, name='edit_dokumen'),
    path('hapus/<int:pk>/', views.hapus_dokumen, name='hapus_dokumen'),
]