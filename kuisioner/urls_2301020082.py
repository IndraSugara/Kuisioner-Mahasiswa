# urls_2301020082.py
# routing admin prodi/mhs, kaprodi, mahasiswa

from django.urls import path
from . import views_2301020082 as views

urlpatterns_2301020082 = [
    # admin - prodi & mahasiswa
    path('admin-panel/prodi/', views.admin_prodi, name='admin_prodi'),
    path('admin-panel/mahasiswa/', views.admin_mahasiswa, name='admin_mahasiswa'),
    
    # kaprodi
    path('kaprodi/', views.kaprodi_dashboard, name='kaprodi_dashboard'),
    path('kaprodi/periode/', views.kaprodi_periode, name='kaprodi_periode'),
    path('kaprodi/pertanyaan/', views.kaprodi_pertanyaan, name='kaprodi_pertanyaan'),
    path('kaprodi/summary/', views.kaprodi_summary, name='kaprodi_summary'),
    path('kaprodi/jawaban/', views.kaprodi_jawaban, name='kaprodi_jawaban'),
    
    # mahasiswa
    path('mahasiswa/', views.mahasiswa_dashboard, name='mahasiswa_dashboard'),
    path('mahasiswa/kuisioner/<int:id_periode>/', views.mahasiswa_kuisioner, name='mahasiswa_kuisioner'),
]
