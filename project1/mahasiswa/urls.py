from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.custom_logout, name='logout'),
    path('input/', views.input_mahasiswa, name='input_mahasiswa'),
    path('detail/<int:pk>/', views.mahasiswa_detail, name='mahasiswa_detail'),
    path('edit/<int:pk>/', views.edit_mahasiswa, name='edit_mahasiswa'),
    path('delete/<int:pk>/', views.delete_mahasiswa, name='delete_mahasiswa'),
    
    # Dosen URLs
    path('dosen/', views.dosen_list, name='dosen_list'),
    path('dosen/detail/<int:pk>/', views.dosen_detail, name='dosen_detail'),
    path('dosen/input/', views.input_dosen, name='input_dosen'),
    path('dosen/edit/<int:pk>/', views.edit_dosen, name='edit_dosen'),
    path('dosen/delete/<int:pk>/', views.delete_dosen, name='delete_dosen'),
    
    # Mata Kuliah URLs
    path('matakuliah/', views.matakuliah_list, name='matakuliah_list'),
    path('matakuliah/detail/<int:pk>/', views.matakuliah_detail, name='matakuliah_detail'),
    path('matakuliah/input/', views.input_matakuliah, name='input_matakuliah'),
    path('matakuliah/edit/<int:pk>/', views.edit_matakuliah, name='edit_matakuliah'),
    path('matakuliah/delete/<int:pk>/', views.delete_matakuliah, name='delete_matakuliah'),
    
    # Mahasiswa Pilih Mata Kuliah
    path('pilih-matakuliah/<int:pk>/', views.mahasiswa_pilih_matakuliah, name='pilih_matakuliah'),
]
